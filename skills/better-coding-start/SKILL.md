---
name: better-coding-start
description: "Boot the better-coding workflow for a coding session — load the whole process into working memory and make it durable. Use once at the start of a coding engagement, when adopting these skills in a project, or when the user says start/boot/set up the coding workflow, use the better-coding skills, or follow the process — even if not phrased that way. Loads the phase-by-phase operating procedure, establishes the re-invocation discipline (skills unload in long sessions — re-invoke before each work package), and installs a durable Coding-workflow block into CLAUDE.md/AGENTS.md after confirmation. Agent-facing session setup; hands off to /better-coding-orient for the first task. Not per-task routing (that is orient) and not a user Q&A (that is help). Trigger: /better-coding-start"
metadata:
  version: "2.6.0"
  license: Apache-2.0
---

# Better Coding Start

The boot sequence for the better-coding skill set. A capable agent will use one
skill, then drift back to ad-hoc behaviour three tasks later — because skill
bodies scroll out of context as a session grows. This skill loads the whole
workflow into working memory once, and — crucially — writes a compact version
into the project's constitution so it survives context loss.

**Primary objective:** the agent operates the full pipeline deliberately for the
rest of the session, and re-invokes the right skill before each unit of work
instead of relying on a skill still being in context.

---

## Activation

Begin the first response after loading with exactly this line:
▸ better-coding-start active — boot the coding workflow

Emit it once, then run the steps below.

---

## When to run

Run **once per coding engagement**, not per task:
- The first substantial coding work in a project, OR
- When adopting these skills in a repo, OR
- When the user asks to "start", "boot", or "set up the coding workflow", or to
  "use the better-coding skills" / "follow the process".

If a `## Coding workflow` block already exists in the constitution and this is
mid-session, you do not need to run again — the block is doing its job.

This skill is **agent-facing session setup**. For a human asking "how does this
work?" use `/better-coding-help`; for routing a single task use
`/better-coding-orient`.

---

## Step 1 — Load the operating procedure

State the pipeline the session will follow:

```
orient (route + explore) → plan (design + tasks) → workflow (implement)
→ review → verify        [+ frontend for UI, + audit for whole-repo/security]
when something breaks at any point: debug
```

The ten skills and when each is used:

| Skill | Use it when |
|-------|-------------|
| `/better-coding-start` | Booting the workflow for the session (this skill) |
| `/better-coding-orient` | A new/unscoped task arrives, or unfamiliar code must be understood |
| `/better-coding-plan` | Designing/speccing a non-trivial feature before code |
| `/better-coding-workflow` | Writing or changing any code |
| `/better-coding-frontend` | Building or auditing UI |
| `/better-coding-review` | Checking a diff/PR before merge |
| `/better-coding-audit` | Whole-repo health/security check |
| `/better-coding-debug` | Anything broken — bug, failing test, build break |
| `/better-coding-verify` | Before claiming done/fixed/passing |
| `/better-coding-help` | A human asks how the set works |

Standard chains:
- **Feature:** orient → plan → workflow [+frontend] → review → verify
- **Bug:** debug → workflow → review → verify
- **Health check:** audit → plan → workflow → review → verify

---

## Step 2 — Establish the re-invocation discipline

State this rule explicitly and follow it for the rest of the session:

> **Skills unload. Re-invoke before each unit of work.**
> A skill's rules leave the context window as the session grows. Before each
> new phase or work package, re-invoke the skill that owns it — do not assume
> it is still in context because it loaded earlier.

Concretely:
- Before **each implementation package** (e.g. each phase from a plan): invoke
  `/better-coding-workflow` (and `/better-coding-frontend` if the package
  touches UI). This is the "step 0" that `/better-coding-plan` already writes
  into every task package.
- Before **reviewing**: invoke `/better-coding-review`.
- Before **claiming completion**: invoke `/better-coding-verify`.
- When **stuck or something breaks**: invoke `/better-coding-debug`.

The cost of re-invoking a skill that was still fresh is a few tokens. The cost
of *not* re-invoking one that had unloaded is silent drift back to ad-hoc
coding — the exact failure this set exists to prevent.

---

## Step 3 — Install the durable workflow block (confirm first)

The steps above scroll out of context too. The layer that survives is the
project's instruction file — `CLAUDE.md` (Claude Code) / `AGENTS.md` (Codex),
which the harness re-injects. Persist a compact block there.

1. Check whether a `## Coding workflow` block already exists. If it does and is
   current, skip to Step 4.
2. **Show the user the exact block you propose to add** and ask for
   confirmation before writing — do not edit the constitution silently.
3. On confirmation, insert or update this block (idempotent — replace an
   existing `## Coding workflow` section rather than appending a duplicate):

```markdown
## Coding workflow (better-coding skills)

Standard process: orient (route) → plan (design) → workflow (implement)
→ review → verify. Bug: debug → workflow → review → verify. Whole-repo
health/security: audit. UI: pair frontend with workflow.

Skills unload in long sessions — re-invoke before each unit of work:
- Before each implementation package: /better-coding-workflow (+ /better-coding-frontend for UI)
- Before reviewing a diff: /better-coding-review
- Before claiming done/fixed/passing: /better-coding-verify
- When something breaks: /better-coding-debug
Do not assume a skill is still in context because it loaded earlier.
```

Keep it lean — the constitution is re-injected on every turn and Codex truncates
instruction files at 32 KiB. Do not expand this block with detail that belongs
in the skill bodies. If `/better-coding-orient` also writes a stack/commands
block, the two coexist as separate sections; do not merge or duplicate.

---

## Step 4 — Hand off

Boot is complete. Route the first actual task:

- If a task is already in hand → invoke `/better-coding-orient` to size and
  route it.
- If no task yet → state that the workflow is loaded and wait for the task,
  which will then go through `/better-coding-orient`.

Do not start implementing from this skill — it sets up the process; it does not
execute it.

---

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "I already know the workflow, no need to boot" | Knowing it and following it under long-context drift are different. The constitution block is what keeps it followed. |
| "The workflow skill loaded earlier, it's fine" | It has likely scrolled out. Re-invoke before the package. |
| "Writing to CLAUDE.md is overkill" | The block is the only layer that survives compaction. The skill body does not. |
| "I'll just route straight to plan" | Fine for one task — but then the session-wide re-invocation habit is never established. |

---

## Relationship to the other skills

- `/better-coding-help` — explains the set to a **human**; this skill sets it
  up for the **agent**. Different audiences.
- `/better-coding-orient` — the per-**task** router this skill hands off to.
  Start runs once per session; orient runs per task.
- `/better-coding-plan` — its per-package "step 0: invoke workflow" is the
  re-invocation discipline this skill generalizes to all work.
- `/better-coding-workflow`, `/better-coding-review`, `/better-coding-verify`,
  `/better-coding-debug`, `/better-coding-audit`, `/better-coding-frontend` —
  the skills this boot sequence names and schedules for re-invocation.
