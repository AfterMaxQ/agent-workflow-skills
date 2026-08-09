#!/usr/bin/env python3
"""Run deterministic, runtime-independent checks for repository Skills."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KEY_PATTERN = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$")
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ABSOLUTE_PATH_PATTERN = re.compile(
    r"(?i)(?:[A-Z]:[\\/]|\\\\(?:users|home|private|var|tmp)[\\/]|/(?:users|home|private|var|tmp)/)"
)
SECRET_PATTERN = re.compile(
    r"(?i)(?:-----BEGIN [^-]+ PRIVATE KEY-----|(?:sk|ghp|github_pat)_[A-Za-z0-9]{20,}|"
    r"(?:password|api[_ -]?key|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9_./+=-]{8,})"
)


def relative(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing YAML frontmatter")
        return {}

    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append(f"{path}: frontmatter is not closed")
        return {}

    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = KEY_PATTERN.match(line)
        if not match:
            errors.append(f"{path}: unsupported frontmatter line: {line}")
            continue
        key, value = match.groups()
        if key in values:
            errors.append(f"{path}: duplicate frontmatter key: {key}")
        values[key] = value.strip().strip('"').strip("'")

    for required in ("name", "description"):
        if not values.get(required):
            errors.append(f"{path}: missing frontmatter field: {required}")
    unexpected = set(values) - {"name", "description"}
    if unexpected:
        errors.append(f"{path}: unsupported frontmatter fields: {', '.join(sorted(unexpected))}")
    return values


def check_links(path: Path, root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for raw_target in LINK_PATTERN.findall(text):
        target = raw_target.strip().strip("<>").split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
            continue
        if target.startswith("/") or ABSOLUTE_PATH_PATTERN.search(target):
            errors.append(f"{relative(path, root)}: link must be repository-relative: {raw_target}")
            continue
        resolved = (path.parent / target).resolve()
        try:
            resolved.relative_to(root)
        except ValueError:
            errors.append(f"{relative(path, root)}: link leaves repository root: {raw_target}")
            continue
        if not resolved.exists():
            errors.append(f"{relative(path, root)}: broken local link: {raw_target}")


def check_interface(path: Path, root: Path, errors: list[str]) -> None:
    values: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        match = KEY_PATTERN.match(line.strip())
        if match:
            values[match.group(1)] = match.group(2).strip().strip('"').strip("'")
    for required in ("display_name", "short_description", "default_prompt"):
        if not values.get(required):
            errors.append(f"{relative(path, root)}: missing interface field: {required}")


def check_privacy(path: Path, root: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    if ABSOLUTE_PATH_PATTERN.search(text):
        errors.append(f"{relative(path, root)}: contains a local absolute path")
    if SECRET_PATTERN.search(text):
        errors.append(f"{relative(path, root)}: contains a credential-like value")


def validate(root: Path) -> list[str]:
    skills_root = root / "skills"
    errors: list[str] = []
    if not skills_root.is_dir():
        return [f"{skills_root}: skills directory not found"]

    packages = sorted(path for path in skills_root.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())
    if not packages:
        return [f"{skills_root}: no Skill packages found"]

    for package in packages:
        skill_file = package / "SKILL.md"
        metadata = parse_frontmatter(skill_file, errors)
        name = metadata.get("name", "")
        description = metadata.get("description", "")
        if name and name != package.name:
            errors.append(f"{relative(skill_file, root)}: name does not match folder: {name}")
        if name and (len(name) > 64 or not NAME_PATTERN.fullmatch(name)):
            errors.append(f"{relative(skill_file, root)}: invalid Skill name: {name}")
        if description and not description.lower().startswith("use when"):
            errors.append(f"{relative(skill_file, root)}: description should start with 'Use when'")
        if len(skill_file.read_text(encoding="utf-8").splitlines()) >= 500:
            errors.append(f"{relative(skill_file, root)}: SKILL.md must stay under 500 lines")

        for markdown_file in package.rglob("*.md"):
            check_links(markdown_file, root, errors)
            check_privacy(markdown_file, root, errors)
        interface = package / "agents" / "openai.yaml"
        if interface.exists():
            check_interface(interface, root, errors)
            check_privacy(interface, root, errors)

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate repository Skill packages without a plugin runtime.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="repository root")
    args = parser.parse_args()
    root = args.root.resolve()
    errors = validate(root)
    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    package_count = sum(1 for path in (root / "skills").iterdir() if path.is_dir() and (path / "SKILL.md").is_file())
    print(f"Validated {package_count} Skill packages: metadata, links, line counts, interfaces, and privacy checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
