# Better Coding Skills — a generic skill set for AI coding agents

> **Docs language:** English is the primary documentation language; a German
> README is provided as a convenience: 🇩🇪 [README.de.md](README.de.md)

A set of 10 composable `SKILL.md` files that give a coding agent (Claude Code,
OpenAI Codex, Cursor, Windsurf, and any agent reading the open
[Agent Skills](https://agentskills.io) format) a disciplined, repeatable
process for the everyday work of software development.

The goal is **better output with less token waste**: each skill loads only when
its task comes up (progressive disclosure), and each encodes a *prescriptive*
process — Iron Laws, hard gates, rationalization prevention tables, and explicit
anti-patterns — rather than loose advice the agent can rationalize its way past.

---

## The optimal AI coding workflow

Every serious framework — GitHub Spec Kit, AWS Kiro, obra/superpowers, gotalab/
cc-sdd, BMAD Method, GSD — converges on the same backbone:

```
Steering → Specify → Plan → Tasks → Implement (TDD) → Review (two-stage)
→ Verify → Finish
```

Each phase produces a written artifact that constrains the next. Each phase has
explicit guardrails and a human checkpoint at its boundary. Scale rigor to task
size: lightweight for small/reversible work, full ceremony for complex/
multi-maintainer work.

### How the skills map to the workflow

```
                    ┌──────────────────────┐
  any task →        │ /better-coding-orient │  route + steering
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
         trivial           small           medium/large
              │                │                │
              ▼                ▼                ▼
  /better-coding-workflow  quick spec   /better-coding-plan
              │                │         (specify + plan + tasks)
              │                │                │
              │                └─────┬──────────┘
              │                      │
              │                      ▼
              │           /better-coding-workflow  ←─ /better-coding-frontend (if UI)
              │                      │
              │                      ▼
              │           /better-coding-review  ←─ /better-coding-audit (if security)
              │                      │
              │                      ▼
              └─────────► /better-coding-verify
                                 │
                                 ▼
                            merge / PR / keep / discard

  when something breaks:  /better-coding-debug  →  back to workflow or plan
```

---

## The 10 skills

### Group A — Orchestration & Continuity

| Skill | Phase | What it does | Modifies code? |
|-------|-------|--------------|----------------|
| `/better-coding-start` | Session boot | Run once per engagement. Loads the whole workflow into working memory, establishes the re-invocation discipline (skills unload in long sessions — re-invoke before each work package), and installs a durable `## Coding workflow` block into `CLAUDE.md`/`AGENTS.md` after confirmation. Hands off to orient. | No (writes constitution after confirm) |
| `/better-coding-orient` | Phase 0 — Routing + Steering | Entry point for every task. Assesses task size (trivial/small/medium/large), routes to the right process level, bootstraps a project constitution on first run, and runs cross-artifact analysis when spec/plan/tasks exist. | No (writes constitution only) |
| `/better-coding-verify` | Phase 6 — Verify + Finish | The evidence gate. Enforces "no completion claim without fresh verification evidence" — run the command, read the output, then claim. Also handles branch finishing: merge, PR, keep, or discard. | No (runs commands, finishes branch) |
| `/better-coding-help` | Meta — any time | The map of the set, for the human. Explains the workflow, the skills, their chains, and manual invocation per agent. Informational only; hands off to `/better-coding-orient` for real work. | No |

### Group B — SDD Core Cycle

| Skill | Phase | What it does | Modifies code? |
|-------|-------|--------------|----------------|
| `/better-coding-plan` | Phase 1-3 — Specify + Plan + Tasks | Turns a rough request into an approved design + executable task plan. Scope check → Socratic clarification → approach exploration → architecture design → bite-sized task breakdown with TDD steps → verification plan. | No (writes design/plan docs) |
| `/better-coding-workflow` | Phase 4 — Implement | The engineering discipline for writing/changing code: smallest change, modularize early, no duplication, TDD with evidence, context management, clean git history. | Yes |

### Group C — Quality Gates

| Skill | Phase | What it does | Modifies code? |
|-------|-------|--------------|----------------|
| `/better-coding-review` | Phase 5 — Review | Read-only, two-stage (spec compliance + code quality), three-pass, severity-tagged review of a single change. `file:line + problem + why + fix`. | No |
| `/better-coding-audit` | Phase 5.5 — Security Audit | Whole-codebase, multi-role assessment with 0-100 scores, evidence-backed findings, tech-debt assessment, and a refactoring roadmap. 12 dimensions. | No |
| `/better-coding-debug` | When broken | Four-phase root-cause process that blocks guess-and-check patching. Iron Law: no fix before root-cause investigation. Includes post-mortem. | Yes (the fix) |
| `/better-coding-frontend` | Any UI work | Accessibility (WCAG 2.2 AA), UX states, anti-slop design, responsive, i18n, frontend testing, and GDPR/privacy hygiene. Build or audit mode. | Build mode only |

---

## Design principles

These come from what the community learned the hard way, and from Anthropic's
[Agent Skills best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices):

1. **Prescriptive, not descriptive.** Each skill uses Iron Laws, hard gates,
   rationalization prevention tables, and named anti-pattern tables so the agent
   cannot quietly drift past a step. "NO COMPLETION CLAIMS WITHOUT FRESH
   VERIFICATION EVIDENCE" beats "please verify your work."

2. **Pushy, front-loaded descriptions.** The `description` field is the only
   text the agent sees when deciding whether to load a skill — and Codex may
   truncate it in its initial skills list. Each description therefore front-
   loads its what + when trigger words in the first sentence, keeps the pushy
   "MUST be used… even if the user does not explicitly say…" clause (Anthropic's
   `skill-creator` advises making descriptions "a little bit pushy"), and stays
   lean: cross-references live in the bodies, not the always-preloaded
   descriptions. One boundary hint remains only where mis-triggering is likely
   (review ↔ audit).

3. **Progressive disclosure.** Only `name` + `description` (~100 tokens each)
   preload; the SKILL.md body loads only when triggered. Install all 8, pay for
   one at a time. Each body stays under ~500 lines per the official guidance.

4. **Evidence over assertion.** "It should work" is banned. Verification means a
   command that ran and produced the expected output. This applies across all
   skills: `workflow` verifies by running, `review` verifies findings against
   source, `audit` requires evidence-backed findings, `debug` proves the root
   cause with a failing test, `verify` enforces the Gate Function.

5. **Read-only where it should be.** `review`, `audit`, `orient`, and `verify`
   report; they never edit code. Separating assessment from modification keeps
   both honest. `plan` produces documents but does not write production code.

6. **Spec as source of truth.** The spec from `/better-coding-plan` is the
   contract that `workflow` executes, `review` checks against, `verify` validates
   against, and `debug` returns to when reality diverges.

7. **Cross-references with slash commands.** Every skill references the others
   using the `/better-coding-*` slash-command format, so the agent knows which
   skill to invoke next at each terminal state.

8. **Context is a managed resource.** AI output quality degrades as the context
   window fills. `workflow` includes explicit context-management guidance
   (compact at ~50%, work from a plan, fresh context for stuck debugging).
   `orient` bootstraps a lean constitution (Codex truncates at 32 KiB).

9. **Portable.** Only the two required frontmatter fields (`name`,
   `description`) plus optional `metadata` are used. The same files run on
   Claude Code, Codex CLI, Cursor, Gemini CLI, and Copilot without edits.

---

## What's new in v2.0

### New skills

- **`/better-coding-orient`** — the router + steering skill. Assesses task size,
  routes to the right process level, bootstraps a project constitution, and runs
  cross-artifact analysis. Based on cc-sdd's `/kiro-discovery` pattern and
  SpecKit's constitution concept.

- **`/better-coding-verify`** — the evidence gate + branch finishing. Enforces
  the Gate Function (identify → run → read → verify → claim with evidence) and
  presents merge/PR/keep/discard options. Based on superpowers'
  `verification-before-completion` and `finishing-a-development-branch` skills.

### Key improvements to existing skills

| Area | v1 | v2 |
|------|----|----|
| **Routing** | Not included | `orient` routes by task size (trivial/small/medium/large) |
| **Verification** | "Verify with evidence" section in workflow | Dedicated `verify` skill with Iron Law + Gate Function |
| **Descriptions** | Descriptive | Pushy ("MUST be used... even if the user does not explicitly say...") |
| **Cross-refs** | `better-coding-*` names | `/better-coding-*` slash-command format with terminal-state transitions |
| **TDD** | Mentioned as best practice | Enforced as hard gate in `workflow`; test-first in `plan` tasks |
| **Review** | Three-pass, single stage | Two-stage: spec compliance first, then code quality |
| **Audit** | 10 dimensions | 12 dimensions (added Dependencies, Documentation), tech-debt assessment |
| **Frontend** | 6 sections, no i18n | 8 sections: added i18n, frontend testing, Core Web Vitals |
| **Debug** | 4 phases, basic | 4 phases + post-mortem, bug-type-specific guidance, fresh-context protocol |
| **Context management** | Not covered | Explicit guidance in `workflow` and `debug` |
| **Constitution** | Not covered | `orient` bootstraps and checks constitution before design |

### Community patterns adopted

- **Iron Law** (superpowers) — hard gates stated as non-negotiable laws, not
  suggestions. "NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE."
- **Rationalization Prevention Tables** (superpowers) — Excuse → Reality tables
  that preempt the specific rationalizations agents use to skip steps.
- **Red Flags / STOP** (superpowers) — explicit lists of signals that mean
  "stop and return to the process."
- **Terminal State Transitions** (superpowers) — each skill ends by invoking the
  next skill in the chain, not by stopping.
- **Pushy Descriptions** (Anthropic skill-creator) — "MUST be used... even if
  the user does not explicitly say..." to combat under-triggering.
- **Bite-sized Tasks** (superpowers) — 2-10 min tasks with exact file paths,
  complete code, no placeholders.
- **Two-Stage Review** (superpowers) — spec compliance before code quality.
- **Constitution Check** (SpecKit/BMAD) — read project rules before designing.
- **Context Management** (GSD) — compact at ~50%, fresh context for stuck
  debugging, work from a plan that survives context resets.

---

## Installation

Each skill is a folder containing a `SKILL.md`. Install by placing the folders
in the directory your agent scans. **Global** = available in every coding
session on the machine. **Project** = only in that repo (committed, shared
with the team). See [INSTALL.md](INSTALL.md) for the condensed reference, or
the step-by-step guides per tool:
[Claude Code](docs/install/claude-code.md) ·
[OpenAI Codex](docs/install/openai-codex.md) ·
[Windsurf/Devin](docs/install/windsurf.md) ·
[Cursor](docs/install/cursor.md)

### Quick start (automated, covers all four tools)

One cross-platform installer (Linux/macOS/Windows, Python 3.8+):

```bash
python install.py               # interactive: scope + targets
python install.py --yes         # global (all sessions), standard targets
```

Or the shell-native scripts (no Python needed):

```bash
./install.sh                    # macOS / Linux / Git Bash  (--project for repo-only)
```

```powershell
.\install.ps1                   # Windows PowerShell        (-Project for repo-only)
```

All installers fill `.claude/skills` **and** `.agents/skills` — together those
two locations are read by all four tools. Restart the tool (or start a new
session) afterwards.

### Directory matrix (manual install)

| Tool | Project | Global (all sessions) |
|------|---------|------------------------|
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` |
| **OpenAI Codex** (CLI v0.76+) | `.agents/skills/` | `~/.agents/skills/` |
| **Cursor** | `.cursor/skills/` or `.agents/skills/` | `~/.cursor/skills/` or `~/.agents/skills/` |
| **Windsurf (Cascade)** | `.windsurf/skills/` or `.agents/skills/` | `~/.codeium/windsurf/skills/` or `~/.agents/skills/` |

**The two-directory shortcut:** `.claude/skills/` + `.agents/skills/` cover
all four tools — Claude Code reads the former; Codex, Cursor, and Windsurf
natively read the latter. Cursor and Windsurf additionally read
`.claude/skills/` (Windsurf: only with Claude-config reading enabled); if a
tool lists skills twice because of that, delete the copy in one of the two
directories.

Invocation per tool: Claude Code `/better-coding-plan` (slash command) ·
Codex `$better-coding-plan` or `/skills` · Cursor `/` in Agent chat ·
Windsurf `@better-coding-plan` (mention) — plus automatic triggering on
matching tasks everywhere.

### Verify a skill loads

- **Claude Code:** run `/help` and confirm the `better-coding-*` commands appear.
- **Codex:** run `/skills` or type `$` — the skills should be listed.
- **Cursor:** type `/` in Agent chat and search for `better-coding`.
- **Windsurf:** type `@better-coding` — the skills should be offered.
- **All tools:** give a matching prompt ("plan a new feature") and look for the
  activation line (`▸ better-coding-plan active — …`).

### Priority

Your `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` **override skills**. Project-level
skills override global ones of the same name. Skills override default model
behaviour, not your explicit configuration.

---

## Usage

### Let them trigger themselves

The descriptions are written so the agent reaches for the right skill on "build
X", "review this", "audit the repo", "it's broken", "plan a feature", "is this
done?" — even without explicit slash commands.

### Chain deliberately for big work

For a real feature:
```
/better-coding-orient → /better-coding-plan → (approve) → /better-coding-workflow
→ /better-coding-review → /better-coding-verify
```

For a bug:
```
/better-coding-debug → /better-coding-workflow (for the fix) → /better-coding-review
→ /better-coding-verify
```

For a periodic health check:
```
/better-coding-audit → /better-coding-plan (for roadmap items) → /better-coding-workflow
→ /better-coding-review → /better-coding-verify
```

For a trivial fix:
```
/better-coding-orient → "skipping planning — trivial change" → /better-coding-workflow
```

### Compact context around 50%

These skills reduce waste, but long sessions still degrade. `/compact` or start
fresh at ~50% context use for best results. This is a measured phenomenon, not
a vague feeling (see GSD's context engineering research).

### CI owns the mandatory gates

A skill makes a check *consistent*, not *unskippable*. Put lint, type-check,
security scan, and the test suite in CI; use these skills for the human-judgment
layer tooling cannot cover.

---

## Comparison to community frameworks

| Framework | Stars | Overlap | What this set adds |
|-----------|-------|---------|-------------------|
| **Superpowers** (obra) | 238k+ | TDD, planning, review, debugging, verification | Stack-neutral frontend skill, whole-repo audit, i18n, GDPR, routing/steering |
| **BMAD Method** | — | Multi-role audit, constitution, architecture | Simpler (8 skills vs 21 agents), no framework lock-in |
| **SpecKit** (GitHub) | — | Plan pipeline (clarify → explore → design → tasks → verify) | No CLI tool required, works with any agent, includes review/audit/debug/frontend |
| **GSD** | 58k+ | Context management | No orchestration framework needed; context guidance baked into skills |
| **cc-sdd** (gotalab) | — | Discovery router, SDD pipeline | Simpler, fewer skills, no harness-specific code |

The mature community setup is BMAD + SpecKit for planning, GSD + Superpowers
for execution discipline. This set covers the same ground in a single, portable,
dependency-free package — 10 `SKILL.md` files that work with any agent supporting
the open skills format.

---

## Repository layout

```
better-coding-skills/
├── README.md                 (this file)
├── INSTALL.md                (condensed install reference)
├── CHANGELOG.md              (version history)
├── WORKFLOW.md               (full workflow reference — all phases, steps, guardrails)
├── README.de.md             (German version)
├── install.sh / install.ps1 (automated installers)
└── skills/
    ├── better-coding-start/
    │   └── SKILL.md
    ├── better-coding-orient/
    │   └── SKILL.md
    ├── better-coding-plan/
    │   └── SKILL.md
    ├── better-coding-workflow/
    │   └── SKILL.md
    ├── better-coding-review/
    │   └── SKILL.md
    ├── better-coding-audit/
    │   └── SKILL.md
    ├── better-coding-debug/
    │   └── SKILL.md
    ├── better-coding-frontend/
    │   └── SKILL.md
    ├── better-coding-verify/
    │   └── SKILL.md
    └── better-coding-help/
        └── SKILL.md
```

---

## Versioning & license

Each skill carries `metadata.version` (semver) and `metadata.license` in its
frontmatter. Version the whole set alongside your code with Git. Licensed
Apache-2.0.

See [CHANGELOG.md](CHANGELOG.md) for version history and
[WORKFLOW.md](WORKFLOW.md) for the full workflow reference.

---

## A note on trust

Skills inject instructions into your agent's context, which is a prompt-injection
surface. These skills contain no scripts and make no network calls — they are
plain instructions you can read in full. Snyk's ToxicSkills research (Feb 2026)
found 36.82% of scanned community skills have at least one security flaw. Before
installing *any* community skill, read its `SKILL.md` and audit every bundled
script. That applies here too: read them, then decide.
