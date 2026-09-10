# Install and update

Use Python 3.8+ from a checkout of the desired branch/version. Installation uses
only the standard library. PyYAML is needed only for contributor validation.

## Select a destination

    python install.py --project /path/to/project --targets codex
    python install.py --global --targets claude

Default: **plan, workflow, review and audit**.
Use --profile all for all six, or --skills debug frontend to select skills.
Short and complete names work. Profiles and explicit skill lists are alternatives.

| Target | Project directory | Local user directory |
| --- | --- | --- |
| claude | .claude/skills/ | ~/.claude/skills/ |
| codex | .agents/skills/ | ~/.agents/skills/ |
| cursor | .cursor/skills/ | ~/.cursor/skills/ |
| windsurf | .windsurf/skills/ | ~/.codeium/windsurf/skills/ |
| standard (default) | Claude + Codex directories | Claude + Codex directories |
| all | All four native directories | All four native directories |

Some hosts also discover another host's directories, so standard or all may
create duplicate listings. Prefer one target and inspect global/project copies.
Do not rely on a universal precedence rule.

These are local installations. They do not automatically install personal skills
in a hosted ChatGPT account or transfer user folders to remote agents.
Use the remote host's installation flow or repository-scoped skills as supported.

[Claude Code](docs/install/claude-code.md) ·
[Codex](docs/install/openai-codex.md) ·
[Cursor](docs/install/cursor.md) ·
[Windsurf](docs/install/windsurf.md)

## Preview and update

    python install.py --project /path/to/project --targets codex --dry-run
    python install.py --project /path/to/project --targets codex --replace --dry-run
    python install.py --project /path/to/project --targets codex --replace

Identical skills are unchanged. Differing files cause an error before any planned
skill is written unless --replace is supplied. --yes selects global defaults for
an omitted scope; it does **not** grant replacement permission.

Each replacement is staged first. The old folder moves to a uniquely named
backup under the agent directory's better-coding-backups folder, outside skills.
The installer prints its path. If publishing a replacement fails, the installer
restores that skill's old folder. A disk failure can leave earlier skills in a
multi-skill run updated; inspect the printed results before retrying.
Unrelated skills are preserved.

Symlinked managed destination directories and skill targets are rejected;
the installer does not follow them to replace files elsewhere.

## Migrate from v2

    python install.py --project /path/to/project --targets codex --replace --migrate-retired --dry-run
    python install.py --project /path/to/project --targets codex --replace --migrate-retired

Explicit migration moves better-coding-start, better-coding-orient,
better-coding-verify and better-coding-help to backups, preserving custom content.
Run it for each location where you installed v2.

A core installation does not remove existing debug/frontend skills.
To update those too, add --profile all. To disable them, move their folders
outside all scanned directories. Review project instructions for old boot/reload
rules using the [migration guide](docs/migration-v3.md).
The installer does not rewrite CLAUDE.md or AGENTS.md.

## Platform wrappers

Bash forwards the same options:

    bash install.sh --project /path/to/project --targets codex --profile core

PowerShell preserves -Project/-Path and supports selection:

    .\install.ps1 -Project -Path "C:\work\app" -Targets codex -Profile core -DryRun
    .\install.ps1 -Project -Path "C:\work\app" -Targets codex -Replace -MigrateRetired
    .\install.ps1 -Global -Targets claude -Skills debug,frontend

Alternatively run python install.py directly on every platform.
No arguments prompts for scope in an interactive terminal; automation must
supply a scope or --yes (global). Python must already be installed.

## Manual installation, recovery and removal

Copy each selected **whole skill folder**, including references, to the chosen
directory. Use four core folders or all six; do not copy just SKILL.md.
Back up an existing version before replacing it.

To restore a backup, move the current skill outside discovery, then move the
printed backup's skill folder back to the same destination. Inspect its contents
first. Backup folders remain until you choose to remove them.

To uninstall, move only this collection's selected folders outside the host's
scanned directories. Do not delete the shared skills directory. Check project and
local user installations if old skills still appear.

## Confirm availability

Inspect your agent's skills list or mention $better-coding-plan in Codex,
/better-coding-plan in Claude Code. Check the loaded version is 3.1.0.
There is no activation banner. Refresh the picker or start a fresh session if
its listing is stale.

For coding work, invoke better-coding-workflow with the requested change or the
path to an existing plan. It performs implementation and resumes unfinished tasks;
the seven execution steps and their engineering guidance are in SKILL.md. Updating
this revision uses the same --replace procedure; no additional coding skill is needed.
