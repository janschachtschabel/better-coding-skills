#!/usr/bin/env python3
"""Install portable coding skills with explicit selection and reversible updates.

Python 3.8+. No third-party dependencies. See INSTALL.md for examples.
"""
import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

CORE = ("plan", "workflow", "review", "audit")
RETIRED = ("start", "orient", "verify", "help")
PREFIX = "better-coding-"


def find_skills(repo):
    source = repo / "skills"
    if not source.is_dir():
        raise ValueError(f"Skill source not found: {source}")
    result = {}
    for path in sorted(source.iterdir()):
        if (path / "SKILL.md").is_file():
            if path.is_symlink() or any(p.is_symlink() for p in path.rglob("*")):
                raise ValueError(f"Refusing symlinked skill source: {path}")
            result[path.name] = path
    if not result:
        raise ValueError("No skill folders found.")
    return result


def select_skills(available, profile="core", names=None):
    chosen = names if names is not None else (CORE if profile == "core" else available)
    keys = [name if name.startswith(PREFIX) else PREFIX + name for name in chosen]
    missing = set(keys) - set(available)
    if missing:
        raise ValueError("Unknown skills: " + ", ".join(sorted(missing)))
    return [available[key] for key in dict.fromkeys(keys)]


def destinations(base, project, targets):
    locations = {
        "claude": base / ".claude" / "skills",
        "codex": base / ".agents" / "skills",
        "cursor": base / ".cursor" / "skills",
        "windsurf": (base / ".windsurf" / "skills" if project
                     else base / ".codeium" / "windsurf" / "skills"),
    }
    names = {"standard": ("claude", "codex"), "all": tuple(locations)}
    return [locations[name] for name in names.get(targets, (targets,))]


def within(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def check_destination(dest, base):
    # The user may intentionally select a symlinked base. Resolve that once,
    # but never follow symlinks in directories managed by this installer.
    if not within(dest, base):
        raise ValueError(f"Destination escapes selected base: {dest}")
    if base.exists() and not base.is_dir():
        raise ValueError(f"Selected base is not a directory: {base}")
    current = dest
    while current != base:
        if current.is_symlink():
            raise ValueError(f"Refusing symlinked destination: {current}")
        if current.exists() and not current.is_dir():
            raise ValueError(f"Destination is not a directory: {current}")
        current = current.parent


def identical(source, target):
    if not target.is_dir() or target.is_symlink():
        return False
    source_files = {p.relative_to(source) for p in source.rglob("*")}
    target_files = {p.relative_to(target) for p in target.rglob("*")}
    if source_files != target_files:
        return False
    for rel in source_files:
        left, right = source / rel, target / rel
        if right.is_symlink() or left.is_dir() != right.is_dir():
            return False
        if left.is_file() and left.read_bytes() != right.read_bytes():
            return False
    return True


def plan_actions(skills, dests, base, replace=False, migrate=False):
    actions = []
    for dest in dests:
        check_destination(dest, base)
        backup_root = dest.parent / "better-coding-backups"
        check_destination(backup_root, base)
        for source in skills:
            resolved = source.resolve()
            if within(dest, resolved) or within(resolved, dest):
                raise ValueError(f"Source and destination overlap: {source}, {dest}")
            target = dest / source.name
            if target.is_symlink():
                raise ValueError(f"Refusing symlinked skill destination: {target}")
            if target.exists() and not target.is_dir():
                raise ValueError(f"Skill destination is not a directory: {target}")
            if target.exists() and identical(source, target):
                actions.append(("unchanged", source, target))
            elif target.exists() and not replace:
                raise ValueError(f"{target} differs; use --replace to update with a backup.")
            else:
                actions.append(("replace" if target.exists() else "install", source, target))
        if migrate:
            for short in RETIRED:
                target = dest / (PREFIX + short)
                if target.is_symlink():
                    raise ValueError(f"Refusing symlinked retired skill: {target}")
                if not target.exists():
                    continue
                entry = target / "SKILL.md"
                if not entry.is_file() or entry.is_symlink():
                    raise ValueError(f"Not a recognizable retired skill: {target}")
                if not re.search(r"^name:\s*['\"]?" + re.escape(target.name)
                                 + r"['\"]?\s*$", entry.read_text(encoding="utf-8"), re.M):
                    raise ValueError(f"Retired skill name mismatch: {entry}")
                actions.append(("retire", None, target))
    return actions


def backup_path(target):
    root = target.parent.parent / "better-coding-backups"
    root.mkdir(parents=True, exist_ok=True)
    group = Path(tempfile.mkdtemp(prefix="update-", dir=str(root)))
    return group / target.name


def apply_action(action, source, target):
    if action == "unchanged":
        return
    if action == "retire":
        backup = backup_path(target)
        target.rename(backup)
        print(f"  backup: {backup}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    # Stage outside the skill discovery directory, on the same filesystem.
    with tempfile.TemporaryDirectory(prefix=".bcs-stage-", dir=str(target.parent.parent)) as tmp:
        staged = Path(tmp) / target.name
        shutil.copytree(source, staged)
        backup = None
        if target.exists():
            backup = backup_path(target)
            target.rename(backup)
        try:
            staged.rename(target)
        except OSError:
            if backup is not None:
                backup.rename(target)
            raise
        if backup is not None:
            print(f"  backup: {backup}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    scope = ap.add_mutually_exclusive_group()
    scope.add_argument("--global", dest="global_", action="store_true")
    scope.add_argument("--project", nargs="?", const=".", metavar="DIR")
    ap.add_argument("--targets", choices=("claude", "codex", "cursor", "windsurf",
                                         "standard", "all"), default="standard")
    selection = ap.add_mutually_exclusive_group()
    selection.add_argument("--profile", choices=("core", "all"), default="core")
    selection.add_argument("--skills", nargs="+", metavar="NAME")
    ap.add_argument("--replace", action="store_true", help="back up and replace differing skills")
    ap.add_argument("--migrate-retired", action="store_true", help="back up the four retired v2 skills")
    ap.add_argument("--dry-run", action="store_true", help="show actions without writing")
    ap.add_argument("--yes", "-y", action="store_true", help="use global scope if scope is omitted")
    args = ap.parse_args(argv)
    if args.project is None and not (args.global_ or args.yes or args.dry_run):
        if not sys.stdin.isatty():
            ap.error("Choose --project DIR or --global (or --yes for global defaults).")
        answer = input("Scope: [g]lobal or [p]roject? ").strip().lower()
        if answer.startswith("p"):
            args.project = input("Project directory [.]: ").strip() or "."
    base = (Path(args.project).expanduser() if args.project is not None else Path.home()).resolve()
    try:
        available = find_skills(Path(__file__).resolve().parent)
        skills = select_skills(available, args.profile, args.skills)
        dests = destinations(base, args.project is not None, args.targets)
        actions = plan_actions(skills, dests, base, args.replace, args.migrate_retired)
        for action, source, target in actions:
            print(f"{action}: {target}")
            if not args.dry_run:
                apply_action(action, source, target)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("Dry run; nothing written." if args.dry_run else "Done. Check the skills in your agent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
