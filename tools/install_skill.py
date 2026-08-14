#!/usr/bin/env python3
"""Install this repository as a local Agent Skill without third-party dependencies."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "seedance-2-5-director"
INSTALL_ITEMS = (
    "SKILL.md",
    "README.md",
    "NOTICE.md",
    "SUPPORT.md",
    "VERSION",
    "CHANGELOG.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "Makefile",
    "SECURITY.md",
    "发布说明.md",
    "assets",
    "docs",
    "evals",
    "references",
    "templates",
    "examples",
    "library",
    "production",
    "projects",
    "schemas",
    "tools",
    "tests",
    "web",
)
TARGETS = {
    "agents": Path.home() / ".agents" / "skills" / SKILL_NAME,
    "claude": Path.home() / ".claude" / "skills" / SKILL_NAME,
    "codex": Path.home() / ".codex" / "skills" / SKILL_NAME,
}


def resolve_destination(target: str, custom_path: str | None) -> Path:
    if target == "custom":
        if not custom_path:
            raise ValueError("使用 --target custom 时必须提供 --path")
        return Path(custom_path).expanduser().resolve()
    return TARGETS[target]


def install(destination: Path, force: bool = False, dry_run: bool = False) -> list[str]:
    destination = destination.expanduser().resolve()
    unsafe = {Path("/").resolve(), Path.home().resolve(), ROOT.resolve()}
    if destination in unsafe or destination.name != SKILL_NAME:
        raise ValueError(f"目标必须是名为 {SKILL_NAME} 的专用目录，当前为：{destination}")
    if destination.exists() and not force:
        raise FileExistsError(f"目标已存在：{destination}；确认覆盖时加 --force")

    operations = [f"{ROOT / item} -> {destination / item}" for item in INSTALL_ITEMS]
    if dry_run:
        return operations

    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    for item in INSTALL_ITEMS:
        source = ROOT / item
        target = destination / item
        if source.is_dir():
            shutil.copytree(
                source,
                target,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
            )
        else:
            shutil.copy2(source, target)
    return operations


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="安装 Seedance 2.5 Director Agent Skill")
    parser.add_argument(
        "--target",
        choices=(*TARGETS.keys(), "custom"),
        default="agents",
        help="安装目标：agents（默认）、claude、codex 或 custom",
    )
    parser.add_argument("--path", help="自定义目标目录，仅与 --target custom 一起使用")
    parser.add_argument("--force", action="store_true", help="覆盖已存在的安装目录")
    parser.add_argument("--dry-run", action="store_true", help="只显示将复制的内容")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        destination = resolve_destination(args.target, args.path)
        operations = install(destination, force=args.force, dry_run=args.dry_run)
    except (ValueError, FileExistsError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(f"将安装到：{destination}")
        for operation in operations:
            print(f"- {operation}")
    else:
        print(f"安装完成：{destination}")
        print("现在可以向 Agent 提出 Seedance、即梦视频或视频提示词任务。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
