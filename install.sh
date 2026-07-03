#!/usr/bin/env bash
# Install the better-coding skills for Claude Code, OpenAI Codex, Cursor, and Windsurf.
#
# Installs into BOTH .claude/skills and .agents/skills — together these two
# locations are read by all four tools:
#   .claude/skills  -> Claude Code (also read by Cursor and Windsurf)
#   .agents/skills  -> OpenAI Codex, Cursor, Windsurf
#
# Usage:
#   ./install.sh                   # global: available in ALL coding sessions
#   ./install.sh --project [dir]   # project only (default dir: current directory)
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
src="$here/skills"
[ -d "$src" ] || { echo "error: $src not found — run this from the repo root"; exit 1; }

mode="${1:---global}"
case "$mode" in
  --global)  base="$HOME" ;;
  --project) base="$(cd "${2:-.}" && pwd)" ;;
  *) echo "usage: $0 [--global | --project [dir]]"; exit 1 ;;
esac

for dir in "$base/.claude/skills" "$base/.agents/skills"; do
  mkdir -p "$dir"
  cp -R "$src"/. "$dir"/
  echo "installed -> $dir"
done

echo ""
echo "Done. Restart your coding tool (or start a new session) to pick up the skills."
echo "Verify: ask 'how do the better-coding skills work?' — /better-coding-help should load."
