#!/usr/bin/env python3
"""Static checks for Chinese Seedance 2.5 prompts. No third-party packages."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Finding:
    level: str
    rule: str
    message: str


TIMELINE_RE = re.compile(r"(?<!\d)(\d{1,3})\s*[-–—~至]\s*(\d{1,3})\s*(?:秒|s\b)", re.I)
REFERENCE_RE = re.compile(r"@\s*(图片|图像|图|视频|音频|image|video|audio)\s*(\d+)", re.I)
DIALOGUE_RE = re.compile(r"[“\"]([^”\"\n]{1,200})[”\"]")

ROLE_WORDS = (
    "只参考", "锁定", "负责", "作为", "身份", "外观", "服装", "场景", "风格",
    "动作", "表演", "运镜", "镜头", "节奏", "特效", "音色", "对白", "音乐",
    "旋律", "关键帧", "首帧", "尾帧", "不参考", "不继承", "对应",
)
CAMERA_WORDS = (
    "镜头", "景别", "特写", "近景", "中景", "全景", "远景", "机位", "推近",
    "拉远", "跟拍", "环绕", "摇镜", "俯拍", "仰拍", "手持", "焦点", "一镜到底",
)
AUDIO_WORDS = (
    "声音", "音效", "环境声", "动作声", "音乐", "背景音乐", "BGM", "对白", "台词",
    "旁白", "音色", "节拍", "重拍", "静默", "无音频",
)
CONTINUITY_WORDS = (
    "连续", "一致", "保持", "不变", "同一", "不镜像", "不复制", "不变形", "其余",
)
START_WORDS = ("第0秒", "第 0 秒", "0秒", "起始状态", "开场", "开始时")
END_WORDS = ("最终", "最后", "结束时", "尾帧", "稳定保持", "停稳", "收束")


def normalize_kind(kind: str) -> str:
    value = kind.lower()
    if value in {"图片", "图像", "图", "image"}:
        return "image"
    if value in {"视频", "video"}:
        return "video"
    return "audio"


def extract_references(text: str) -> dict[str, set[int]]:
    refs = {"image": set(), "video": set(), "audio": set()}
    for match in REFERENCE_RE.finditer(text):
        refs[normalize_kind(match.group(1))].add(int(match.group(2)))
    return refs


def reference_binding_ratio(text: str) -> tuple[int, int]:
    unique = {(normalize_kind(m.group(1)), int(m.group(2))) for m in REFERENCE_RE.finditer(text)}
    bound: set[tuple[str, int]] = set()
    for match in REFERENCE_RE.finditer(text):
        left = max(0, match.start() - 35)
        right = min(len(text), match.end() + 80)
        window = text[left:right]
        if any(word in window for word in ROLE_WORDS):
            bound.add((normalize_kind(match.group(1)), int(match.group(2))))
    return len(bound), len(unique)


def lint_prompt(text: str, duration: int | None, platform: str, max_dialogue_cps: float = 4.0) -> dict:
    findings: list[Finding] = []
    score = 0
    intervals = [(int(a), int(b)) for a, b in TIMELINE_RE.findall(text)]
    refs = extract_references(text)
    total_refs = sum(len(items) for items in refs.values())

    # References: 15 points.
    if total_refs == 0:
        score += 15
        findings.append(Finding("pass", "references", "未发现参考素材；按纯文本生成检查"))
    else:
        bound, total = reference_binding_ratio(text)
        ratio = bound / total if total else 1
        score += round(15 * ratio)
        if bound == total:
            findings.append(Finding("pass", "references", f"{total} 个素材引用均出现明确职责"))
        else:
            findings.append(Finding("warn", "references", f"{total - bound}/{total} 个素材引用可能缺少明确职责或排除项"))

    if platform == "jimeng" and total_refs > 12:
        findings.append(Finding("error", "platform_limit", f"即梦网页端发现 {total_refs} 个不同引用，超过产品页标注的 12 个参考素材"))
    if platform == "byteplus":
        limits = {"image": 30, "video": 10, "audio": 10}
        for kind, limit in limits.items():
            if len(refs[kind]) > limit:
                findings.append(Finding("error", "platform_limit", f"BytePlus 的 {kind} 引用数 {len(refs[kind])} 超过 {limit}"))
        if total_refs > 50:
            findings.append(Finding("error", "platform_limit", f"BytePlus 的不同引用总数 {total_refs} 超过 50"))

    # Timeline: 20 points.
    if intervals:
        ordered = sorted(set(intervals), key=lambda item: (item[0], item[1]))
        timeline_ok = True
        if ordered[0][0] != 0:
            findings.append(Finding("warn", "timeline", f"时间轴从 {ordered[0][0]} 秒开始，而不是 0 秒"))
            timeline_ok = False
        for index, (start, end) in enumerate(ordered):
            if end <= start:
                findings.append(Finding("error", "timeline", f"无效区间 {start}-{end} 秒"))
                timeline_ok = False
            if index:
                previous_end = ordered[index - 1][1]
                if start > previous_end:
                    findings.append(Finding("warn", "timeline_gap", f"时间轴在 {previous_end}-{start} 秒存在空档"))
                    timeline_ok = False
                elif start < previous_end:
                    findings.append(Finding("warn", "timeline_overlap", f"时间轴在 {start} 秒发生重叠"))
                    timeline_ok = False
        final_end = max(end for _, end in ordered)
        if duration is not None and final_end != duration:
            level = "error" if final_end > duration else "warn"
            findings.append(Finding(level, "duration", f"时间轴结束于 {final_end} 秒，目标时长是 {duration} 秒"))
            timeline_ok = False
        if duration and len(ordered) > max(4, math.ceil(duration / 2)):
            findings.append(Finding("warn", "timeline_load", f"{duration} 秒内有 {len(ordered)} 个时间段，可能导致高频切换"))
        if timeline_ok:
            score += 20
            target = f"到 {duration} 秒" if duration is not None else f"到 {final_end} 秒"
            findings.append(Finding("pass", "timeline", f"时间轴从 0 秒连续覆盖{target}"))
        else:
            score += 10
    elif duration is not None and duration > 8:
        findings.append(Finding("warn", "timeline", f"{duration} 秒提示词未发现整数秒时间区间"))
        score += 5
    else:
        findings.append(Finding("pass", "timeline", "短镜头可使用连续动作描述，未强制要求分段"))
        score += 18

    # Conflicts.
    one_take = "一镜到底" in text or "全程无切镜" in text
    cut_words = any(word in text for word in ("快切", "硬切", "切到", "切镜", "蒙太奇"))
    if one_take and cut_words:
        findings.append(Finding("error", "camera_conflict", "同时要求一镜到底/无切镜和切镜/快切"))
    locked = "固定镜头" in text or "锁定镜头" in text or "机位不动" in text
    moving = any(word in text for word in ("跟拍", "环绕", "镜头推近", "镜头拉远", "镜头升", "镜头穿"))
    if locked and moving:
        findings.append(Finding("warn", "camera_conflict", "同时出现固定机位与移动镜头；若分属不同时间段请明确分段"))

    # Dialogue pacing and subtitle intent.
    dialogues = DIALOGUE_RE.findall(text)
    dialogue_chars = sum(len(re.findall(r"[\u4e00-\u9fff]", line)) for line in dialogues)
    if duration and dialogue_chars:
        max_chars = duration * max_dialogue_cps
        if dialogue_chars > max_chars:
            findings.append(Finding(
                "warn",
                "dialogue_pacing",
                f"发现约 {dialogue_chars} 个中文台词字，超过按 {max_dialogue_cps:g} 字/秒估算的 {max_chars:g} 字；还未计入停顿和表演",
            ))
    if dialogues and not any(word in text for word in ("无字幕", "不要添加字幕", "字幕策略", "生成字幕", "带字幕")):
        findings.append(Finding("warn", "subtitle_policy", "存在对白但未明确字幕策略"))

    vague_quality_words = re.findall(r"高级感|电影感|大片感|震撼|极致|顶级|超高清|8K|最佳质量|史诗感", text)
    if len(vague_quality_words) >= 5:
        findings.append(Finding("warn", "style_overload", f"发现 {len(vague_quality_words)} 个抽象质量/风格词；优先改成光线、材质、构图和运动"))

    negative_terms = re.findall(r"(?:不要|不允许|禁止|避免|无)[^，。；\n]{1,18}", text)
    if len(negative_terms) > 10:
        findings.append(Finding("warn", "negative_overload", f"发现 {len(negative_terms)} 条负向约束；删除与当前任务无关的通用负面词"))

    # Structural score.
    if any(word in text for word in START_WORDS):
        score += 15
        findings.append(Finding("pass", "start_state", "已描述起始状态"))
    else:
        findings.append(Finding("warn", "start_state", "缺少明确的第 0 秒主体、道具或镜头状态"))

    if any(word in text for word in CAMERA_WORDS):
        score += 15
        findings.append(Finding("pass", "camera", "已包含景别、机位或镜头运动"))
    else:
        findings.append(Finding("warn", "camera", "缺少可执行的摄影描述"))

    if any(word.lower() in text.lower() for word in AUDIO_WORDS):
        score += 15
        findings.append(Finding("pass", "audio", "已包含人声、环境声、动作声或音乐策略"))
    else:
        findings.append(Finding("warn", "audio", "未说明声音策略；如需静音也应明确"))

    if any(word in text for word in CONTINUITY_WORDS):
        score += 10
        findings.append(Finding("pass", "continuity", "已声明主体、道具、方向或环境连续性"))
    else:
        findings.append(Finding("warn", "continuity", "缺少身份、道具、方向或光线连续性约束"))

    if any(word in text for word in END_WORDS):
        score += 10
        findings.append(Finding("pass", "end_state", "已描述结束状态或镜头收束"))
    else:
        findings.append(Finding("warn", "end_state", "缺少明确的最终人物、道具和镜头状态"))

    score = max(0, min(100, score))
    errors = sum(item.level == "error" for item in findings)
    warnings = sum(item.level == "warn" for item in findings)
    return {
        "score": score,
        "summary": {"errors": errors, "warnings": warnings, "references": total_refs, "timeline_segments": len(set(intervals))},
        "findings": [asdict(item) for item in findings],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="检查 Seedance 2.5 中文提示词的结构问题")
    parser.add_argument("file", nargs="?", help="提示词文本文件；省略时从 stdin 读取")
    parser.add_argument("--duration", type=int, help="目标时长（秒）")
    parser.add_argument("--platform", choices=("auto", "jimeng", "byteplus"), default="auto")
    parser.add_argument("--max-dialogue-cps", type=float, default=4.0, help="中文台词每秒字数警告阈值，默认4")
    parser.add_argument("--strict", action="store_true", help="存在警告时也返回退出码1")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.duration is not None and args.duration <= 0:
        print("error: --duration 必须大于 0", file=sys.stderr)
        return 2
    if args.max_dialogue_cps <= 0:
        print("error: --max-dialogue-cps 必须大于 0", file=sys.stderr)
        return 2
    if args.file:
        path = Path(args.file)
        if not path.is_file():
            print(f"error: 找不到文件: {path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    if not text.strip():
        print("error: 提示词为空", file=sys.stderr)
        return 2

    result = lint_prompt(text, args.duration, args.platform, args.max_dialogue_cps)
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Seedance Prompt Score: {result['score']}/100")
        for finding in result["findings"]:
            label = {"pass": "PASS", "warn": "WARN", "error": "ERROR"}[finding["level"]]
            print(f"{label:<5} {finding['rule']:<18} {finding['message']}")
        summary = result["summary"]
        print(f"\n{summary['errors']} error(s), {summary['warnings']} warning(s)")
    has_failure = result["summary"]["errors"] or (args.strict and result["summary"]["warnings"])
    return 1 if has_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
