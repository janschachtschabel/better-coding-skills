#!/usr/bin/env python3
"""Measure instruction size; whitespace words and bytes are not model tokens."""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = {"better-coding-" + part for part in ("plan", "workflow", "review", "audit")}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True, encoding="utf-8")


def measure(texts):
    return {
        "files": len(texts),
        "utf8_bytes": sum(len(t.encode("utf-8")) for t in texts),
        "whitespace_words": sum(len(t.split()) for t in texts),
        "lines": sum(len(t.splitlines()) for t in texts),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--baseline", required=True, help="Git commit/ref for the previous collection")
    args = ap.parse_args()
    if args.baseline.startswith("-"):
        ap.error("Invalid baseline")
    revision = git("rev-parse", "--verify", args.baseline + "^{commit}").strip()
    paths = git("ls-tree", "-r", "--name-only", revision, "--", "skills").splitlines()
    paths = [p for p in paths if len(Path(p).parts) == 3 and p.endswith("/SKILL.md")]
    before = {Path(p).parent.name: git("show", revision + ":" + p) for p in paths}
    after = {p.parent.name: p.read_text(encoding="utf-8")
             for p in sorted((ROOT / "skills").glob("*/SKILL.md"))}
    refs = [p.read_text(encoding="utf-8") for p in (ROOT / "skills").glob("*/references/*.md")]
    output = {
        "baseline": revision,
        "method": "UTF-8 text with normalized newlines; whitespace-split words; not model tokens",
        "before_all_entrypoints": measure(list(before.values())),
        "after_all_entrypoints": measure(list(after.values())),
        "before_four_core_entrypoints": measure([t for n, t in before.items() if n in CORE]),
        "after_four_core_entrypoints": measure([t for n, t in after.items() if n in CORE]),
        "after_references_if_all_loaded": measure(refs),
        "after_complete_skill_markdown": measure(list(after.values()) + refs),
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
