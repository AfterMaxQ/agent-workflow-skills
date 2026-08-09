#!/usr/bin/env python3
"""Install the repository's Skill packages into an Agent skills directory."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parent
SOURCE_ROOT = REPOSITORY_ROOT / "skills"
TARGETS = ("auto", "codex", "claude", "qwen", "agents")


class InstallerError(Exception):
    """An expected, user-correctable installer error."""


def _env_path(name: str) -> Path | None:
    value = os.environ.get(name)
    return Path(value).expanduser() if value else None


def resolve_destination(target: str, explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser().resolve()

    if target == "codex":
        return ((_env_path("CODEX_HOME") or Path.home() / ".codex") / "skills").resolve()
    if target == "claude":
        return ((_env_path("CLAUDE_HOME") or Path.home() / ".claude") / "skills").resolve()
    if target == "agents":
        return ((_env_path("AGENTS_HOME") or Path.home() / ".agents") / "skills").resolve()
    if target == "qwen":
        skills_dir = _env_path("QWEN_SKILLS_DIR")
        if skills_dir:
            return skills_dir.resolve()
        qwen_home = _env_path("QWEN_HOME")
        if qwen_home:
            return (qwen_home / "skills").resolve()
        raise InstallerError(
            "Qwen Code has no universal skills path. Set QWEN_SKILLS_DIR or "
            "QWEN_HOME, or pass --destination explicitly."
        )

    # auto: use an explicitly configured runtime when exactly one is present.
    configured = []
    if os.environ.get("CODEX_HOME"):
        configured.append("codex")
    if os.environ.get("CLAUDE_HOME"):
        configured.append("claude")
    if os.environ.get("QWEN_SKILLS_DIR") or os.environ.get("QWEN_HOME"):
        configured.append("qwen")
    if os.environ.get("AGENTS_HOME"):
        configured.append("agents")

    if len(configured) == 1:
        return resolve_destination(configured[0], None).resolve()
    if len(configured) > 1:
        names = ", ".join(configured)
        raise InstallerError(
            f"Multiple runtimes are configured ({names}). Use --target or "
            "--destination to choose one."
        )

    # ~/.agents/skills is the portable cross-runtime convention documented by
    # the Skill format. Users can always pass --destination for another tool.
    return (Path.home() / ".agents" / "skills").resolve()


def discover_skills() -> dict[str, Path]:
    if not SOURCE_ROOT.is_dir():
        raise InstallerError(f"Skill source directory not found: {SOURCE_ROOT}")

    skills = {
        path.name: path
        for path in sorted(SOURCE_ROOT.iterdir())
        if path.is_dir() and (path / "SKILL.md").is_file()
    }
    if not skills:
        raise InstallerError(f"No Skill packages found under {SOURCE_ROOT}")
    return skills


def remove_existing(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    else:
        shutil.rmtree(path)


def install_skill(source: Path, destination: Path, mode: str, replace: bool) -> None:
    if destination.exists() or destination.is_symlink():
        if not replace:
            raise InstallerError(
                f"Destination already exists: {destination}. "
                "Use --replace only when it is safe to replace that Skill."
            )
        remove_existing(destination)

    destination.parent.mkdir(parents=True, exist_ok=True)
    if mode == "copy":
        shutil.copytree(source, destination)
        return

    try:
        os.symlink(source, destination, target_is_directory=True)
    except OSError as exc:
        raise InstallerError(
            "Could not create a Skill link. On Windows, enable Developer Mode "
            "or run with permission to create directory symlinks; otherwise use --mode copy."
        ) from exc


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install this repository's SKILL.md packages into an Agent skills directory."
    )
    parser.add_argument(
        "--target",
        choices=TARGETS,
        default="auto",
        help="Known runtime target. Use --destination for an explicit path.",
    )
    parser.add_argument(
        "--destination",
        metavar="PATH",
        help="Explicit Agent skills directory; overrides --target.",
    )
    parser.add_argument(
        "--skill",
        action="append",
        dest="skills",
        metavar="NAME",
        help="Install only this Skill. Repeat for multiple Skills; default is all Skills.",
    )
    parser.add_argument(
        "--mode",
        choices=("copy", "link"),
        default="copy",
        help="Copy packages for stable use, or link them for repository development.",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Replace existing same-named Skill directories after an explicit choice.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show the planned installation without changing the filesystem.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List available Skills and exit.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    skills = discover_skills()

    if args.list:
        for name in skills:
            print(name)
        return 0

    selected_names = args.skills or list(skills)
    unknown = [name for name in selected_names if name not in skills]
    if unknown:
        available = ", ".join(skills)
        raise InstallerError(
            f"Unknown Skill(s): {', '.join(unknown)}. Available: {available}"
        )

    destination_root = resolve_destination(args.target, args.destination)
    source_root = SOURCE_ROOT.resolve()
    repository_root = REPOSITORY_ROOT.resolve()
    if destination_root == repository_root or repository_root in destination_root.parents:
        raise InstallerError(
            "The destination points to this repository. Choose the Agent skills "
            "directory, not the repository root or its skills directory."
        )

    destinations = [destination_root / name for name in selected_names]
    conflicts = [path for path in destinations if path.exists() or path.is_symlink()]
    if conflicts and not args.replace and not args.dry_run:
        conflict_names = ", ".join(str(path) for path in conflicts)
        raise InstallerError(
            f"Existing Skill directories would not be overwritten: {conflict_names}. "
            "Use --replace only after reviewing them."
        )

    print(f"Source: {source_root}")
    print(f"Destination: {destination_root}")
    print(f"Mode: {args.mode}")
    print(f"Skills: {', '.join(selected_names)}")
    if args.dry_run:
        has_unapproved_conflict = False
        for name in selected_names:
            existing = destination_root / name
            if existing.exists() or existing.is_symlink():
                if not args.replace:
                    has_unapproved_conflict = True
                    print(f"DRY RUN: conflict {name} (use --replace to proceed)")
                else:
                    print(f"DRY RUN: replace and {args.mode} {name}")
            else:
                print(f"DRY RUN: {args.mode} {name}")
        return 2 if has_unapproved_conflict else 0

    for name in selected_names:
        install_skill(skills[name], destination_root / name, args.mode, args.replace)
        print(f"Installed: {name}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except InstallerError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)
