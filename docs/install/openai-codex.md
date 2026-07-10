# Installing the better-coding skills — OpenAI Codex

Applies to the Codex CLI (v0.76.0+), the IDE extension, and the Codex app.

## Where skills live

Codex scans `.agents/skills` in every directory from the working directory up
to the repo root, plus the user level:

| Scope | Path | Effect |
|-------|------|--------|
| Global | `~/.agents/skills/` | Available in every project |
| Project | `<repo>/.agents/skills/` | Only this repo; highest priority; commit to share |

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

## Option B — manual

```bash
# global
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
# project
mkdir -p .agents/skills && cp -r skills/* .agents/skills/
```

## Verify

1. Start a new Codex session (Codex picks up skill changes automatically;
   restart if an update doesn't appear).
2. Run `/skills` or type `$` — the `better-coding-*` skills should be listed.
3. Give a matching prompt ("plan a new feature") and look for the activation
   line: `▸ better-coding-plan active — …`

## First boot

Mention `$better-coding-start` once in your project. It loads the workflow,
detects the host (writes `AGENTS.md` here), asks before adding a durable
`## Coding workflow` block plus optional project info, and offers minimal
scaffolding in fresh folders.

## Update / uninstall

```bash
# update: re-run the installer, or
cp -r skills/* ~/.agents/skills/
# uninstall
rm -rf ~/.agents/skills/better-coding-*
```

To disable a single skill without deleting it, add to `~/.codex/config.toml`:

```toml
[[skills.config]]
path = "/home/you/.agents/skills/better-coding-audit/SKILL.md"
enabled = false
```

## Troubleshooting

- **Skills not listed** — restart Codex; confirm each folder contains a
  `SKILL.md` (exact name, case-sensitive).
- **Same skill appears twice** — Codex does not merge same-name skills from
  different scan roots; keep one copy (usually the global one).
- **Instruction budget** — Codex truncates instruction files at 32 KiB; the
  `## Coding workflow` block written by better-coding-start is deliberately
  compact. Keep your own AGENTS.md additions lean too.
