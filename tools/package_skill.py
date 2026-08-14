#!/usr/bin/env python3
"""Build a deterministic .skill archive for GitHub Releases."""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "seedance-2-5-director"
PACKAGE_ITEMS = (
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
EXCLUDED_PARTS = {"__pycache__", ".DS_Store"}


def package_files() -> list[Path]:
    files: list[Path] = []
    for item in PACKAGE_ITEMS:
        path = ROOT / item
        candidates = path.rglob("*") if path.is_dir() else [path]
        for candidate in candidates:
            if not candidate.is_file():
                continue
            if any(part in EXCLUDED_PARTS for part in candidate.parts) or candidate.suffix == ".pyc":
                continue
            files.append(candidate)
    return sorted(files, key=lambda path: path.relative_to(ROOT).as_posix())


def build_archive(output: Path) -> int:
    output = output.expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    files = package_files()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            archive_name = f"{SKILL_NAME}/{relative}"
            info = zipfile.ZipInfo(archive_name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    return len(files)


def parse_args() -> argparse.Namespace:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    parser = argparse.ArgumentParser(description="打包 Seedance 2.5 Director Agent Skill")
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "dist" / f"{SKILL_NAME}-v{version}.skill",
        help="输出 .skill 文件路径",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    count = build_archive(args.output)
    print(f"已打包 {count} 个文件：{args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
