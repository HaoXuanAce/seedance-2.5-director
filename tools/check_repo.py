#!/usr/bin/env python3
"""Validate repository metadata, recipe paths, and relative Markdown links."""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path

from project_cli import validate_project


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")


def main() -> int:
    errors: list[str] = []
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or "name: seedance-2-5-director" not in skill:
        errors.append("SKILL.md 缺少合法 frontmatter 或固定 skill name")
    frontmatter_match = re.match(r"^---\n(.*?)\n---", skill, flags=re.DOTALL)
    if frontmatter_match:
        frontmatter_lines = frontmatter_match.group(1).splitlines()
        frontmatter = {
            key.strip(): value.strip()
            for line in frontmatter_lines
            if ":" in line
            for key, value in [line.split(":", 1)]
        }
        allowed = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
        unexpected = sorted(set(frontmatter) - allowed)
        if unexpected:
            errors.append(f"SKILL.md frontmatter 存在未知字段: {', '.join(unexpected)}")
        description = frontmatter.get("description", "")
        if not description or len(description) > 1024 or "<" in description or ">" in description:
            errors.append("SKILL.md description 缺失、过长或包含非法尖括号")
        compatibility = frontmatter.get("compatibility", "")
        if len(compatibility) > 500:
            errors.append("SKILL.md compatibility 超过500字符")
    if len(skill.splitlines()) > 500:
        errors.append("SKILL.md 超过500行，应把专业知识继续下沉到 references/")

    library_path = ROOT / "library" / "recipes.json"
    try:
        library = json.loads(library_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"recipes.json 无法读取: {exc}")
        library = {"recipes": []}

    ids: set[str] = set()
    required = {
        "id", "title", "category", "task", "duration_seconds", "aspect_ratio",
        "template", "example", "required_assets", "optional_assets", "risk_tags",
    }
    for index, recipe in enumerate(library.get("recipes", [])):
        missing = sorted(required - recipe.keys())
        if missing:
            errors.append(f"recipe[{index}] 缺少字段: {', '.join(missing)}")
        recipe_id = recipe.get("id")
        if recipe_id in ids:
            errors.append(f"重复 recipe id: {recipe_id}")
        ids.add(recipe_id)
        for key in ("template", "example"):
            value = recipe.get(key)
            if value and not (ROOT / value).is_file():
                errors.append(f"{recipe_id}: {key} 文件不存在: {value}")
        if not isinstance(recipe.get("risk_tags"), list) or not recipe.get("risk_tags"):
            errors.append(f"{recipe_id}: risk_tags 必须是非空数组")

    evals_path = ROOT / "evals" / "evals.json"
    try:
        eval_data = json.loads(evals_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"evals.json 无法读取: {exc}")
        eval_data = {"evals": []}
    eval_ids: set[int] = set()
    for index, item in enumerate(eval_data.get("evals", [])):
        missing = sorted({"id", "prompt", "expected_output", "files", "assertions"} - item.keys())
        if missing:
            errors.append(f"eval[{index}] 缺少字段: {', '.join(missing)}")
        eval_id = item.get("id")
        if eval_id in eval_ids:
            errors.append(f"重复 eval id: {eval_id}")
        eval_ids.add(eval_id)
        if not item.get("assertions"):
            errors.append(f"eval[{index}] 缺少可验证 assertions")

    trigger_path = ROOT / "evals" / "trigger-evals.json"
    try:
        trigger_data = json.loads(trigger_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"trigger-evals.json 无法读取: {exc}")
        trigger_data = {"queries": []}
    trigger_ids: set[int] = set()
    positive = negative = 0
    for index, item in enumerate(trigger_data.get("queries", [])):
        missing = sorted({"id", "query", "should_trigger"} - item.keys())
        if missing:
            errors.append(f"trigger[{index}] 缺少字段: {', '.join(missing)}")
        trigger_id = item.get("id")
        if trigger_id in trigger_ids:
            errors.append(f"重复 trigger id: {trigger_id}")
        trigger_ids.add(trigger_id)
        if item.get("should_trigger") is True:
            positive += 1
        elif item.get("should_trigger") is False:
            negative += 1
        else:
            errors.append(f"trigger[{index}] should_trigger 必须是布尔值")
    if not positive or not negative:
        errors.append("trigger-evals.json 必须同时包含正例和负例")

    project_count = 0
    for project_path in (ROOT / "projects").glob("*.project.json"):
        project_count += 1
        try:
            project = json.loads(project_path.read_text(encoding="utf-8"))
            for error in validate_project(project):
                errors.append(f"{project_path.relative_to(ROOT)}: {error}")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{project_path.relative_to(ROOT)} 无法读取: {exc}")

    for web_file in ("index.html", "styles.css", "app.js", "README.md"):
        if not (ROOT / "web" / web_file).is_file():
            errors.append(f"Web 工作台缺少文件: web/{web_file}")

    preview_path = ROOT / "assets" / "social-preview.png"
    try:
        preview = preview_path.read_bytes()
        if preview[:8] != b"\x89PNG\r\n\x1a\n" or len(preview) < 24:
            errors.append("assets/social-preview.png 不是有效PNG")
        else:
            width, height = struct.unpack(">II", preview[16:24])
            if (width, height) != (1280, 640):
                errors.append(f"社交预览应为1280×640，当前为{width}×{height}")
            if len(preview) >= 1_000_000:
                errors.append("社交预览必须小于1MB")
    except OSError as exc:
        errors.append(f"社交预览无法读取: {exc}")

    if not (ROOT / "assets" / "workbench-preview.jpg").is_file():
        errors.append("缺少 README 工作台截图: assets/workbench-preview.jpg")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if "<你的用户名>" in readme or "example.invalid" in readme:
        errors.append("README 仍包含发布占位符或虚假示例域名")
    reference_count = len(list((ROOT / "references").glob("*.md"))) - 1
    template_count = len(list((ROOT / "templates").glob("*.md"))) - 1
    example_count = len(list((ROOT / "examples").glob("*.md"))) - 1
    test_count = sum(
        len(re.findall(r"^\s+def test_", path.read_text(encoding="utf-8"), flags=re.MULTILINE))
        for path in (ROOT / "tests").glob("test_*.py")
    )
    expected_stats = (
        f"**{reference_count} 个专业知识模块、{template_count} 类行业模板、"
        f"{example_count} 个完整案例、{len(ids)} 条机器可读配方、"
        f"{len(eval_ids)} 个任务评测、{len(trigger_ids)} 个正负触发评测、"
        f"{project_count} 个结构化项目**"
    )
    if expected_stats not in readme:
        errors.append(f"README 规模统计未同步，应包含：{expected_stats}")
    if f"tests-{test_count}%20passed" not in readme or f"# {test_count}项工具与仓库结构测试" not in readme:
        errors.append(f"README 测试数字未同步，当前应为{test_count}")

    for required_doc in ("NOTICE.md", "SUPPORT.md", "CONTRIBUTING.md", "SECURITY.md", "CODE_OF_CONDUCT.md"):
        if not (ROOT / required_doc).is_file():
            errors.append(f"缺少社区健康文件: {required_doc}")

    try:
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        if not re.fullmatch(r"\d+\.\d+\.\d+", version):
            errors.append(f"VERSION 不是语义化版本号: {version}")
        if f"## [{version}]" not in changelog:
            errors.append(f"CHANGELOG 缺少 VERSION 对应版本: {version}")
    except OSError as exc:
        errors.append(f"版本文件无法读取: {exc}")

    for folder in ("templates", "examples"):
        index_path = ROOT / folder / "README.md"
        index_text = index_path.read_text(encoding="utf-8")
        for item_path in (ROOT / folder).glob("*.md"):
            if item_path.name == "README.md":
                continue
            if f"({item_path.name})" not in index_text:
                errors.append(f"{item_path.relative_to(ROOT)} 未加入 {folder}/README.md 导航")

    for markdown in ROOT.rglob("*.md"):
        if ".firecrawl" in markdown.parts:
            continue
        content = markdown.read_text(encoding="utf-8")
        for target in MARKDOWN_LINK.findall(content):
            clean = target.strip().split("#", 1)[0]
            if not clean or clean.startswith(("http://", "https://", "mailto:", "#", "<")):
                continue
            candidate = (markdown.parent / clean).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{markdown.relative_to(ROOT)}: 链接越出仓库: {target}")
                continue
            if not candidate.exists():
                errors.append(f"{markdown.relative_to(ROOT)}: 本地链接不存在: {target}")

    if errors:
        print("Repository validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        "Repository validation passed: "
        f"{len(ids)} recipes, {len(eval_ids)} task evals, {len(trigger_ids)} trigger evals, "
        f"{project_count} projects, {test_count} tests, assets, indexes and Markdown links OK"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
