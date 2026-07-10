# Installing the better-coding skills — Cursor

Applies to the Cursor IDE's Agent mode.

## Where skills live

| Scope | Path | Effect |
|-------|------|--------|
| Global | `~/.cursor/skills/` | Every project on the machine |
| Global (cross-agent) | `~/.agents/skills/` | Also read natively by Cursor |
| Project | `<repo>/.cursor/skills/` | Only this repo; commit to share |
| Project (cross-agent) | `<repo>/.agents/skills/` | Also read natively |

For backwards compatibility Cursor also loads `.claude/skills/` and
`~/.claude/skills/`. On Windows, `~` is `C:\Users\<name>`.

## Option A — automated (recommended)

The repo's installer fills `.agents/skills/`, which Cursor reads natively —
no Cursor-specific copy needed:

```bash
./install.sh              # global (macOS / Linux / Git Bash)
```

```powershell
.\install.ps1             # global (Windows PowerShell)
```

Or, one file on any OS (Python 3.8+): `python install.py` (interactive) /
`python install.py --yes` (global, non-interactive).

## Option B — manual (Cursor-native locations)

```bash
# global
mkdir -p ~/.cursor/skills && cp -r skills/* ~/.cursor/skills/
# project
mkdir -p .cursor/skills && cp -r skills/* .cursor/skills/
```

## Verify

1. Restart Cursor or start a new Agent chat.
2. Type `/` in Agent chat and search for `better-coding` — the skills should
   appear.
3. Give a matching prompt ("plan a new feature") and look for the activation
   line: `▸ better-coding-plan active — …`

## First boot

Run `/better-coding-start` (via the `/` picker) once in your project. It loads
the workflow, detects the host (writes `AGENTS.md` here), asks before adding a
durable `## Coding workflow` block plus optional project info, and offers
minimal scaffolding in fresh folders.

## Update / uninstall

```bash
# update: re-run the installer, or replace the folders
# uninstall (remove whichever copies you created)
rm -rf ~/.cursor/skills/better-coding-* ~/.agents/skills/better-coding-*
```

## Troubleshooting

- **Skills not in the `/` picker** — restart Cursor; confirm each folder
  contains a `SKILL.md` (exact filename, case-sensitive).
- **Skills listed twice** — Cursor reads several locations at once
  (`.cursor/skills`, `.agents/skills`, `.claude/skills` and their global
  counterparts). Delete the duplicate copy in one location.
- **Automatic triggering** — agents surface skills when the task matches the
  description; if a skill fires too rarely, invoke it explicitly via `/`.
