#!/usr/bin/env python3
"""Cross-platform installer for the better-coding skills (Linux, macOS, Windows).

Usage:
    python install.py                          # interactive
    python install.py --yes                    # global install, standard targets
    python install.py --project [DIR] --yes    # project install, standard targets
    python install.py --targets all --yes      # also fill Windsurf/Cursor native dirs

Targets:
    standard   .claude/skills + .agents/skills - together read by all four
               tools (Claude Code, OpenAI Codex, Cursor, Windsurf)
    windsurf   standard + Windsurf-native dir (~/.codeium/windsurf/skills
               global, .windsurf/skills project)
    cursor     standard + Cursor-native dir (~/.cursor/skills or .cursor/skills)
    all        standard + windsurf + cursor

Requires Python 3.8+. No third-party packages.
"""
import argparse
import shutil
import sys
from pathlib import Path


def find_skills(repo: Path):
    src = repo / "skills"
    if not src.is_dir():
        sys.exit(f"error: {src} not found - run this from the repo root")
    skills = sorted(d for d in src.iterdir() if (d / "SKILL.md").is_file())
    if not skills:
        sys.exit(f"error: no skill folders with SKILL.md found in {src}")
    return skills


def copy_skills(skills, dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    for skill in skills:
        target = dest / skill.name
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(skill, target)
    print(f"  installed {len(skills)} skills -> {dest}")


def main():
    ap = argparse.ArgumentParser(description="Install the better-coding skills")
    scope = ap.add_mutually_exclusive_group()
    scope.add_argument("--global", dest="global_", action="store_true",
                       help="install for all sessions (default with --yes)")
    scope.add_argument("--project", nargs="?", const=".", metavar="DIR",
                       help="install into a project directory (default: current)")
    ap.add_argument("--targets", choices=["standard", "windsurf", "cursor", "all"],
                    help="standard = .claude + .agents (covers all four tools)")
    ap.add_argument("--yes", "-y", action="store_true",
                    help="non-interactive: accept defaults for anything not given")
    args = ap.parse_args()

    skills = find_skills(Path(__file__).resolve().parent)

    # Scope: global (home) or project directory
    if args.project is not None:
        base, project = Path(args.project).resolve(), True
    elif args.global_ or args.yes:
        base, project = Path.home(), False
    else:
        ans = input("Scope - [G]lobal (all sessions) or [p]roject? ").strip().lower()
        if ans.startswith("p"):
            d = input("Project directory [.]: ").strip() or "."
            base, project = Path(d).resolve(), True
        else:
            base, project = Path.home(), False

    # Targets
    targets = args.targets
    if targets is None:
        if args.yes:
            targets = "standard"
        else:
            print("Targets:")
            print("  1) standard - .claude/skills + .agents/skills"
                  " (covers Claude Code, Codex, Cursor, Windsurf)")
            print("  2) all      - standard + Windsurf-native + Cursor-native dirs")
            print("  3) windsurf - standard + Windsurf-native dir")
            print("  4) cursor   - standard + Cursor-native dir")
            choice = input("Choose [1]: ").strip() or "1"
            targets = {"1": "standard", "2": "all",
                       "3": "windsurf", "4": "cursor"}.get(choice, "standard")

    dests = [base / ".claude" / "skills", base / ".agents" / "skills"]
    if targets in ("windsurf", "all"):
        dests.append(base / ".windsurf" / "skills" if project
                     else base / ".codeium" / "windsurf" / "skills")
    if targets in ("cursor", "all"):
        dests.append(base / ".cursor" / "skills")

    where = f"project {base}" if project else f"global ({base})"
    print(f"\nInstalling to {where}:")
    for dest in dests:
        copy_skills(skills, dest)

    print("\nDone. Restart your coding tool (or start a new session).")
    print("Note: Cursor/Windsurf read several locations - if a skill is listed"
          " twice, remove one copy.")
    print("Verify: /better-coding-help (Claude Code/Cursor), $better-coding-help"
          " (Codex), @better-coding-help (Windsurf).")


if __name__ == "__main__":
    main()
