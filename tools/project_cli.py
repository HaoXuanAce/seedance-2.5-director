#!/usr/bin/env python3
"""Validate and render repeatable Seedance Director JSON projects."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REQUIRED_TOP = {"spec", "story", "start_state", "beats", "continuity", "end_state"}
REQUIRED_SPEC = {"platform", "task", "duration", "aspect_ratio"}
REQUIRED_STORY = {"subject", "location", "event", "style"}


def read_project(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_project(project: dict) -> list[str]:
    errors: list[str] = []
    missing = sorted(REQUIRED_TOP - project.keys())
    if missing:
        errors.append(f"顶层缺少字段: {', '.join(missing)}")
        return errors

    spec = project.get("spec", {})
    missing_spec = sorted(REQUIRED_SPEC - spec.keys())
    if missing_spec:
        errors.append(f"spec 缺少字段: {', '.join(missing_spec)}")
    duration = spec.get("duration")
    if not isinstance(duration, int) or not 1 <= duration <= 30:
        errors.append("spec.duration 必须是1-30的整数")

    story = project.get("story", {})
    missing_story = sorted(REQUIRED_STORY - story.keys())
    if missing_story:
        errors.append(f"story 缺少字段: {', '.join(missing_story)}")

    assets = project.get("assets", [])
    seen_assets: set[str] = set()
    for index, asset in enumerate(assets):
        if not asset.get("id") or not asset.get("role"):
            errors.append(f"assets[{index}] 必须包含 id 和 role")
        if asset.get("id") in seen_assets:
            errors.append(f"素材ID重复: {asset.get('id')}")
        seen_assets.add(asset.get("id"))

    beats = project.get("beats", [])
    if not beats:
        errors.append("beats 至少需要一个时间段")
    else:
        ordered = sorted(beats, key=lambda item: item.get("start", -1))
        if ordered[0].get("start") != 0:
            errors.append("时间轴必须从0秒开始")
        for index, beat in enumerate(ordered):
            start, end = beat.get("start"), beat.get("end")
            if not isinstance(start, int) or not isinstance(end, int) or end <= start:
                errors.append(f"beats[{index}] 时间区间无效")
            if not beat.get("action"):
                errors.append(f"beats[{index}] 缺少 action")
            if index and start != ordered[index - 1].get("end"):
                errors.append(f"时间轴在{ordered[index - 1].get('end')}秒与{start}秒之间不连续")
        if isinstance(duration, int) and ordered[-1].get("end") != duration:
            errors.append(f"时间轴结束于{ordered[-1].get('end')}秒，目标时长为{duration}秒")

    platform = spec.get("platform", "")
    if platform == "即梦网页端" and len(assets) > 12:
        errors.append(f"即梦网页端素材数{len(assets)}超过当前页面标注的12个")
    if platform == "BytePlus ModelArk" and len(assets) > 50:
        errors.append(f"BytePlus素材数{len(assets)}超过50个")
    return errors


def clean(value: str) -> str:
    return str(value).rstrip("。；;，, \n")


def render_project(project: dict) -> str:
    spec = project["spec"]
    story = project["story"]
    channel_suffix = f"，用于{spec['channel']}" if spec.get("channel") else ""
    output = [
        "【交付规格】",
        f"{spec['duration']}秒，{spec['aspect_ratio']}，{spec['task']}，{clean(spec.get('shot_structure', '按时间轴合理编排镜头'))}"
        f"{channel_suffix}；{clean(spec.get('subtitle_policy', '字幕策略按项目要求执行'))}。",
    ]
    assets = project.get("assets", [])
    if assets:
        output.extend(["", "【素材绑定】"])
        for asset in assets:
            exclusion = f"；不参考{clean(asset['exclude'])}" if asset.get("exclude") else ""
            output.append(f"{asset['id']}：只参考{clean(asset['role'])}{exclusion}。")

    output.extend([
        "", "【一句话梗概】",
        f"{clean(story['subject'])}在{clean(story['location'])}经历{clean(story['event'])}，整体为{clean(story['style'])}。",
        "", "【起始状态】", f"第0秒：{clean(project['start_state'])}。",
        "", "【时间轴】",
    ])
    for beat in sorted(project["beats"], key=lambda item: item["start"]):
        parts = [clean(beat["action"])]
        if beat.get("camera"):
            parts.append(f"镜头：{clean(beat['camera'])}")
        if beat.get("audio"):
            parts.append(f"声音：{clean(beat['audio'])}")
        output.append(f"{beat['start']}-{beat['end']}秒：{'；'.join(parts)}。")

    if project.get("audio"):
        output.extend(["", "【全局声音】", f"{clean(project['audio'])}。"])
    output.extend(["", "【连续性与结束状态】", f"{clean(project['continuity'])}。", f"最终状态：{clean(project['end_state'])}。"])
    if project.get("constraints"):
        output.append(f"{clean(project['constraints'])}。")
    return "\n".join(output)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="验证和渲染 Seedance Director JSON 项目")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="验证项目结构和时间轴")
    validate.add_argument("project")
    render = sub.add_parser("render", help="渲染为中文提示词")
    render.add_argument("project")
    render.add_argument("-o", "--output")
    summary = sub.add_parser("summary", help="显示项目摘要")
    summary.add_argument("project")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = Path(args.project)
    if not path.is_file():
        print(f"error: 找不到项目文件 {path}", file=sys.stderr)
        return 2
    try:
        project = read_project(path)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: 无法读取JSON: {exc}", file=sys.stderr)
        return 2
    errors = validate_project(project)

    if args.command == "validate":
        if errors:
            print("项目验证失败：")
            for error in errors:
                print(f"- {error}")
            return 1
        print(f"项目验证通过：{len(project.get('assets', []))}个素材，{len(project['beats'])}个时间段")
        return 0

    if args.command == "summary":
        spec, story = project.get("spec", {}), project.get("story", {})
        print(f"{story.get('subject', '未命名主体')} — {story.get('event', '未命名事件')}")
        print(f"{spec.get('platform')} / {spec.get('task')} / {spec.get('duration')}秒 / {spec.get('aspect_ratio')}")
        print(f"素材: {len(project.get('assets', []))}，时间段: {len(project.get('beats', []))}，错误: {len(errors)}")
        return 1 if errors else 0

    if errors:
        print("error: 项目验证失败，拒绝渲染：", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    prompt = render_project(project)
    if args.output:
        Path(args.output).write_text(prompt + "\n", encoding="utf-8")
        print(f"已写入 {args.output}")
    else:
        print(prompt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
