# Install

Each skill is a folder with a `SKILL.md`. Drop the folders into the directory
your agent scans. Per-project (committed, shared with the team) or global
(all coding sessions on the machine).

**Step-by-step guides per tool** (install → verify → first boot →
troubleshooting):
[Claude Code](docs/install/claude-code.md) ·
[OpenAI Codex](docs/install/openai-codex.md) ·
[Windsurf/Devin](docs/install/windsurf.md) ·
[Cursor](docs/install/cursor.md)

## Automated (covers Claude Code, Codex, Cursor, Windsurf)

**One file, any OS** (Linux/macOS/Windows, Python 3.8+) — interactive, or
non-interactive with flags:

```bash
python install.py                       # interactive (scope + targets)
python install.py --yes                 # global, standard targets
python install.py --project --yes       # current project
python install.py --targets all --yes   # also fill Windsurf/Cursor native dirs
```

No Python? Use the shell-native scripts instead:

```bash
./install.sh              # global          (macOS/Linux/Git Bash)
./install.sh --project    # current project
```

```powershell
.\install.ps1             # global          (Windows PowerShell)
.\install.ps1 -Project    # current project
```

All installers fill `.claude/skills` + `.agents/skills`; together those are
read by all four tools. Restart the tool afterwards.

## Claude Code

```bash
# per project
mkdir -p .claude/skills && cp -r skills/* .claude/skills/
# global
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
```

Auto-triggers on matching tasks; or invoke explicitly, e.g. `/better-coding-plan`.
First-time creation of the top-level skills dir needs a Claude Code restart.

## OpenAI Codex CLI (v0.76.0+)

```bash
# per project (highest priority)
mkdir -p .agents/skills && cp -r skills/* .agents/skills/
# global
mkdir -p ~/.agents/skills && cp -r skills/* ~/.agents/skills/
```

Codex invokes implicitly when a prompt matches the description.

## Cursor

```bash
# per project
mkdir -p .cursor/skills && cp -r skills/* .cursor/skills/
# global
mkdir -p ~/.cursor/skills && cp -r skills/* ~/.cursor/skills/
```

Cursor also natively reads `.agents/skills/`, `~/.agents/skills/`, and (for
backwards compatibility) `.claude/skills/` — if you used the install script,
no extra copy is needed. Invoke via `/` in Agent chat, or automatically.

## Windsurf (Cascade)

```bash
# per project
mkdir -p .windsurf/skills && cp -r skills/* .windsurf/skills/
# global
mkdir -p ~/.codeium/windsurf/skills && cp -r skills/* ~/.codeium/windsurf/skills/
```

Windsurf also natively reads `.agents/skills/` and `~/.agents/skills/` (and
`.claude/skills/` when Claude-config reading is enabled) — if you used the
install script, no extra copy is needed. Invoke via `@skill-name` mention, or
automatically. Slash commands are reserved for Windsurf Workflows, not skills.

## Other agents

The format is the open Agent Skills standard — consult the agent's docs for
its skills directory. `name` and `description` work everywhere; unrecognized
frontmatter fields are safely ignored.

## Verify a skill loads

- **Claude Code:** run `/help` and confirm the `better-coding-*` commands appear.
- **Codex:** run `/skills` or type `$` — the skills should be listed.
- **Cursor:** type `/` in Agent chat and search for `better-coding`.
- **Windsurf:** type `@better-coding` — the skills should be offered.
- **All tools:** give a matching prompt ("plan a new feature") and look for the
  activation line (the line starting with `▸` and the skill name).

## Update

`git pull` (if tracked as a repo) or replace the skill folders. Changes to
`SKILL.md` are picked up within the session on Claude Code.

## Priority

Your `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` override skills. Project-level
skills override global ones of the same name.

## Uninstall

Remove the skill folders from your agent's skills directory:

```bash
# Claude Code per project
rm -rf .claude/skills/better-coding-*
# Claude Code global
rm -rf ~/.claude/skills/better-coding-*
# Codex per project
rm -rf .agents/skills/better-coding-*
# Codex global
rm -rf ~/.agents/skills/better-coding-*
# Cursor
rm -rf .cursor/skills/better-coding-* ~/.cursor/skills/better-coding-*
# Windsurf
rm -rf .windsurf/skills/better-coding-* ~/.codeium/windsurf/skills/better-coding-*
```

## Optional: hard re-invocation gate (Claude Code only)

The set keeps the "re-invoke /better-coding-workflow before each coding
package" rule advisory (skill text + the constitution block that
/better-coding-start writes). If you want deterministic enforcement, Claude
Code hooks can provide it — e.g. a UserPromptSubmit hook that appends a
reminder when a prompt looks like implementation work. Hooks are
harness-specific and deliberately not part of the portable set; see the Claude
Code hooks documentation.

## Duplicate listings

Cursor and Windsurf read several skill directories at once. If a tool shows a
skill twice (e.g. from both `.claude/skills/` and `.agents/skills/`), delete
the copy in one of the two directories — the tools do not merge same-name
skills.
