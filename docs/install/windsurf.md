# Installing the better-coding skills — Windsurf (Cascade / Devin Desktop)

Applies to the Windsurf editor's Cascade agent. Windsurf docs now live under
docs.devin.ai (Cognition); skills work the same way.

## Where skills live

| Scope | Path | Effect |
|-------|------|--------|
| Global | `~/.codeium/windsurf/skills/` | Every workspace on the machine |
| Global (cross-agent) | `~/.agents/skills/` | Also read natively by Windsurf |
| Project | `<repo>/.windsurf/skills/` | Only this repo; commit to share |
| Project (cross-agent) | `<repo>/.agents/skills/` | Also read natively |

Windsurf additionally reads `.claude/skills/` when "Claude Code config
reading" is enabled. On Windows, `~` is `C:\Users\<name>`.

## Option A — automated (recommended)

The repo's installer fills `.agents/skills/`, which Windsurf reads natively —
no Windsurf-specific copy needed:

```bash
./install.sh              # global (macOS / Linux / Git Bash)
```

```powershell
.\install.ps1             # global (Windows PowerShell)
```

Or, one file on any OS (Python 3.8+): `python install.py` (interactive) /
`python install.py --yes` (global, non-interactive).

## Option B — manual (Windsurf-native locations)

```bash
# global
mkdir -p ~/.codeium/windsurf/skills && cp -r skills/* ~/.codeium/windsurf/skills/
# project
mkdir -p .windsurf/skills && cp -r skills/* .windsurf/skills/
```

## Verify

1. Restart Windsurf or start a new Cascade session.
2. Type `@better-coding` in Cascade — the skills should be offered as
   mentions. (Skills do **not** use slash commands in Windsurf; `/` is
   reserved for Workflows.)
3. Give a matching prompt ("plan a new feature") and look for the activation
   line: `▸ better-coding-plan active — …`

## First boot

Mention `@better-coding-start` once in your project. It loads the workflow,
detects the host (writes `AGENTS.md` here), asks before adding a durable
`## Coding workflow` block plus optional project info, and offers minimal
scaffolding in fresh folders.

## Update / uninstall

```bash
# update: re-run the installer, or replace the folders
# uninstall (remove whichever copies you created)
rm -rf ~/.codeium/windsurf/skills/better-coding-* ~/.agents/skills/better-coding-*
```

## Troubleshooting

- **Skills not offered on `@`** — restart Windsurf; confirm the folder layout
  (`<dir>/better-coding-plan/SKILL.md`, exact filename).
- **Skills listed twice** — Windsurf reads several locations at once
  (`~/.codeium/windsurf/skills`, `~/.agents/skills`, optionally
  `~/.claude/skills`). Delete the duplicate copy in one location; the tools do
  not merge same-name skills.
- **Older Windsurf versions** — if `.agents/skills` isn't picked up, use the
  Windsurf-native paths from Option B.
