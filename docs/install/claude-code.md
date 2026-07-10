# Installing the better-coding skills — Claude Code

Applies to the Claude Code CLI, the desktop app, and the IDE extensions.

## Where skills live

| Scope | Path | Effect |
|-------|------|--------|
| Global | `~/.claude/skills/` | Available in **every** project and session |
| Project | `<repo>/.claude/skills/` | Only this repo; commit to share with the team |

On Windows, `~` is `C:\Users\<name>`.

## Option A — automated (recommended)

From the repo root:

```bash
# macOS / Linux / Git Bash
./install.sh              # global
./install.sh --project    # current project only
```

```powershell
# Windows PowerShell
.\install.ps1             # global
.\install.ps1 -Project    # current project only
```

Or, one file on any OS (Python 3.8+): `python install.py` (interactive) /
`python install.py --yes` (global, non-interactive).

The script also fills `.agents/skills/` so Codex, Cursor, and Windsurf are
covered by the same run.

## Option B — manual

```bash
# global
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
# project
mkdir -p .claude/skills && cp -r skills/* .claude/skills/
```

## Verify

1. Restart Claude Code (required the first time the skills folder is created).
2. Run `/help` — the `better-coding-*` commands should be listed.
3. Give a matching prompt ("plan a new feature") and look for the activation
   line: `▸ better-coding-plan active — …`

## First boot

Run `/better-coding-start` once in your project. It loads the workflow,
detects the host (writes `CLAUDE.md` here), asks before adding a durable
`## Coding workflow` block plus optional project info, and offers minimal
scaffolding in fresh folders.

## Update / uninstall

```bash
# update: re-run the installer, or
cp -r skills/* ~/.claude/skills/
# uninstall
rm -rf ~/.claude/skills/better-coding-*
```

## Troubleshooting

- **Commands missing in `/help`** — restart Claude Code; verify the folders
  contain a `SKILL.md` each (`ls ~/.claude/skills/better-coding-plan/`).
- **Skill doesn't trigger automatically** — invoke it explicitly once
  (`/better-coding-plan`); check that project instructions don't override it.
- **Project vs global conflict** — a project-level skill of the same name
  wins over the global one.
- **Hard re-invocation gate (optional)** — Claude Code hooks can enforce the
  "reload workflow before each package" rule deterministically; see
  [INSTALL.md](../../INSTALL.md).
