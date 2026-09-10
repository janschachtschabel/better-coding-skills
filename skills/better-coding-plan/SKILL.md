---
name: better-coding-plan
description: "Plan a feature, refactor, or architecture change from repository evidence. Use for design decisions, implementation plans, or breaking down uncertain work; a scoped edit can go directly to implementation."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Plan

Turn an idea into a design and dependency-ordered implementation plan that a
fresh implementer can execute without rediscovering important requirements.
Keep architectural reasoning, failure behavior and acceptance evidence explicit.
Scale the artifact to the work; do not reduce its substance to satisfy a word target.
Use the user's language for discussion and the project's conventions for files.

## Core principle

Spec-Driven Development: the specification is the source of truth, not
scaffolding to discard. Requirements change → update the spec. Implementation
drifts → go back to the spec. The primary job in this phase is authoring
precise intent; translating it into code comes after.

---

## Scope assessment

Inspect project instructions, manifests, affected modules, actual callers and
existing checks before sizing the task. Follow existing architecture decisions
and locate earlier plans instead of inventing a parallel documentation system.

| Scope | Planning depth |
| --- | --- |
| Trivial, behavior unchanged | State the intended edit and relevant check; no formal plan |
| Small, boundaries known | Inline behavior, files/symbols, failure cases and verification |
| Medium, several interacting changes | Written design and ordered tasks with contracts and acceptance criteria |
| Large, architectural or data changes | Add data flow, trade-offs, migration/rollout, observability and recovery decisions |

Split independent products or subsystems into coherent plans when each can deliver
useful, testable behavior. Keep coupled API/schema/client changes coordinated.
If size is uncertain, inspect the missing boundary before choosing heavier process.

## The pipeline

Clarify → Explore approaches → Design → Break down tasks → Define
verification. Each phase's artifact constrains the next; do not skip phases
for medium/large tasks — skipping creates the ambiguity that leads to rework.

---

## Phase 1 — Clarify (Socratic, before any design)

Goal: eliminate ambiguity before it becomes architecture. A wrong assumption
acted on confidently is more expensive than a question.

### Understand the request

Restate the request in one sentence (if you can't, ask). Separate what is
explicitly requested vs. implied vs. assumed; mark each assumption as
"confirmed" or "needs user input."

### Ask clarifying questions

Ask questions that would change the implementation if answered differently:

- **Scope boundaries** — what is explicitly in and out of scope?
- **User stories** — who does what, and why? What is the user's goal?
- **Edge cases** — empty, malformed, or hostile input; failure behaviour?
- **Constraints** — performance, security, compatibility, timeline, budget?
- **Existing context** — does this extend or replace existing code? Read that
  code before asking about it.
- **Non-functional** — scale, availability, accessibility, observability?

Ask the few questions whose answers materially change behavior, compatibility,
security, scope or cost and cannot be answered from the repository. Group related
questions and offer concrete options when useful. Do not invent a question quota.
Record reasonable assumptions separately from confirmed requirements. Continue
independent work while an unresolved decision blocks only one part of the plan.

### Check the constitution

If the project has a constitution (a `CLAUDE.md`, `AGENTS.md`, architecture
decision records, or a `constitution.md`), read it before designing. The
constitution governs every downstream decision — technology choices, coding
standards, architectural patterns. If no constitution exists, infer the
project's principles from the existing codebase and state them explicitly.

Worth checking: stack and version constraints, architectural patterns in use
(MVC, DDD, hexagonal…), testing strategy, coding conventions, security
requirements, deployment constraints.

### Iron law

> Resolve decisions that would invalidate the design before committing to it.
> Mark an unknown as an explicit investigation task with a decision criterion;
> never turn a guessed requirement into a confirmed one.

---

## Phase 2 — Explore approaches (before settling)

Goal: prevent premature commitment to the first idea. An existing approach may be right; compare alternatives where a real trade-off exists.

### Generate 2-3 approaches

For consequential decisions with plausible alternatives, compare two or three approaches.
If the project already supplies one suitable pattern, explain why it fits and proceed:

```
Approach A: [name]
  How:     [2-3 sentences on the mechanism]
  Pros:    [what it does well]
  Cons:    [what it does poorly]
  Cost:    [rough effort estimate]
  Risk:    [what could go wrong]

Approach B: [name]
  (same fields)

Approach C: [name] (optional)
```

### What to compare

Complexity (least code, fewest moving parts), alignment with the existing
architecture and conventions, risk and rollback clarity, YAGNI (exactly what's
needed, no speculative infrastructure), and testability.

### Recommend

State a recommendation with reasoning ("Recommend B: reuses the existing X
pattern; A misses [edge case]; C is over-engineered") . Respect choices the user has already made. Ask for a decision only when the
remaining trade-off needs their priorities or authority.

---

## Phase 3 — Design (the architecture)

Goal: produce a design document precise enough that another engineer (or a fresh
AI agent with no context) could implement it correctly. For large designs, make decisions and unresolved trade-offs easy to inspect.
An explicit plan-only request stops after the plan; an already authorized
plan-and-build request continues when the plan is usable.

### Design document structure

```
# Design: [Feature Name]

## Goal
[One sentence describing what this builds and why]

## Context
[2-3 sentences: what exists today, what changes, and why now]

## Scope
In scope:
  - [what will be built]
Out of scope:
  - [what will NOT be built — be explicit]

## Approach
[Which approach was chosen and why, referencing the exploration]

## Global constraints
[Project-wide rules every task must respect: exact versions, dependency limits,
naming and conventions. Preserve exact values and link to their source.]

## Architecture
### Files
[Which files will be created or modified, and what each is responsible for]

### Data flow
[How data moves through the system — from input to output]

### Interfaces
[Public functions, types, API contracts, component props]

### Data model
[Schema changes, new tables, migrations, data structures]

### Dependencies
[New dependencies, with justification. Why this package? Why not stdlib?]

## Non-functional
- Performance: [expectations and constraints]
- Security: [threats and mitigations]
- Accessibility: [if UI — target criteria and keyboard/assistive-technology checks]
- i18n: [if user-facing text — locales, string externalization, RTL, formats]
- Privacy: [actual data flows, external assets, consent/retention requirements]
- Observability: [logging, metrics, tracing]

## Risks
[What could go wrong, and the mitigation for each]

## Open questions
[Unresolved decision, what evidence will settle it, and which task it blocks]
```

### Architecture sketch

Before defining any tasks, map the structure: files touched/created, the
responsibility of each unit, how data flows between them, the public
interfaces, and how correctness will be proven (the Architecture section of
the design doc above). Before adding code, ask:
- Does this belong in an existing module?
- Does this introduce a *new* responsibility (which may deserve its own home)?
- Is there a cleaner boundary?
- Is there already a suitable abstraction to extend?

Avoid: business logic in controllers/UI/API layers, fat services, utility
dumping grounds, and cross-layer leakage.

**Goal:** the plan should make the location and ownership of each behavior understandable.

### File structure mapping

Map every file that will be created or modified: one clear responsibility per
file, files that change together live together, split by responsibility not by
technical layer, follow established patterns in existing codebases.

Check the cost of the proposed interfaces: do they hide a coherent rule, or force
callers to coordinate the same details across many thin wrappers? Prefer a small
public contract that owns meaningful behavior and can be tested at that boundary.
Preserve established domain vocabulary and ADRs; explain evidence for reopening one.

### Dependency direction

Check the project's actual dependency direction and avoid new cycles. Keep core
rules separate from transport/presentation when that is the established boundary.
Do not impose a new architecture such as hexagonal design on an otherwise coherent
project. Explain any intentional exception and its testing/maintenance cost.

### Cross-cutting quality — decide at plan time

For each applicable concern, state the decision and how it will be checked:

- **Modularity:** existing/new modules, responsibilities, shared rules and public
  interfaces. Plan extraction for genuinely mixed responsibilities, not a line limit.
- **Failure and security:** trusted identity, per-resource authorization, input
  constraints, error shapes, secret sources, abuse limits and failure recovery.
- **Data:** schema/defaults, old and new readers, backfill, atomicity, rollout and
  rollback or forward recovery. Do not assume every migration is safely reversible.
- **UI:** component props and events, optional versus nullable values, loading,
  empty, error, partial and success states; keyboard, focus and responsive behavior.
- **i18n:** required locales, plural rules, locale/timezone formatting and RTL when
  applicable. Reuse the project's i18n layer; identify a real requirement before
  introducing a new framework for a single-language product.
- **Privacy:** what leaves the device/server, retention, external assets and embeds;
  document actual requirements instead of a blanket legal-compliance assertion.
- **Operations:** expected load/latency, timeouts, useful logs/metrics, configuration,
  health checks and how a failed release or background job is detected and recovered.

Do not omit an applicable concern because it is outside the happy path. Mark a
concern not applicable with a reason when it would otherwise create ambiguity.

---

## Phase 4 — Break down tasks (the plan)

Goal: produce a dependency-ordered task list where each task is small enough to
implement correctly in one sitting and verifiable on its own.

### Task granularity

Each task delivers behavior that can be tested and reviewed independently.
Bundle necessary setup, tests and documentation with that deliverable. Split
where failure of one deliverable need not block acceptance of its neighbor;
use dependency order rather than guessed minute counts.

### Task structure

Every task follows this template:

```
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `verified/path/to/existing.py` (relevant symbol)
- Test: `tests/exact/path/to/test.py`

**What:**
[One paragraph describing the change in plain language]

**Interfaces:**
[Consumes / produces — exact signatures, so the task survives a fresh context]

**Steps:**
- [ ] Specify/write the behavior test (include concrete cases; test code when clarifying)
- [ ] Run test to verify it fails (include the command and expected error)
- [ ] Implement the stated contract (include a focused sketch when needed to remove ambiguity)
- [ ] Run test to verify it passes (include the command and expected output)
- [ ] Inspect the diff; commit when requested or already authorized

**Verification:**
[How to know this task succeeded — the exact command and expected output]

**Rollback:**
[How to undo this task if something goes wrong]
```

### No placeholders

Every step must contain the actual content an engineer needs. These are **plan
failures** — never write them:

- "TBD" or "to be determined"
- "add validation" (what validation? for what input?)
- "handle edge cases" (which cases? how?)
- "implement the UI" (which components? what props?)
- "fill in the logic here"

Settle decisions needed for implementation; a genuine unknown needs an explicit
investigation step. Give actual inputs, expected results, constraints and symbols.
A short schema, test or pseudocode example may clarify the contract. Complete
production code is welcome when specifically requested, but is not required in
every plan: do not implement the entire feature twice.

### Dependency ordering

- Order tasks so each task's dependencies are satisfied by prior tasks.
- Mark tasks that can run in parallel (no dependencies on each other).
- Group tasks into phases if the feature has natural milestones.
- The first task should always be the smallest end-to-end vertical slice that
  produces a working, testable result. Build incrementally from there.

### Execution context

Each work package states the relevant requirements, consumed/produced interfaces,
dependencies and verification. Link to shared constraints instead of copying whole
files. Record progress in the plan so another session can resume. Read an applicable
workflow or specialist when needed; do not assume skills unload at a fixed boundary
or require every companion to be installed.

### TDD baked in

For testable new logic and bug fixes, plan a failing behavior test before the
implementation and a passing run afterward. Follow project-required TDD. For a
refactor, first establish existing behavior. For a change without an executable
test boundary, specify the actual inspection/check and its limitation; do not
invent meaningless tests or claim TDD was performed when it was not.

### Type consistency

Signatures, property names, and types must match across all tasks: if Task 1
defines `getUser(id: string): User`, Task 3 cannot call `getUser(userId:
number)`. Check this in self-review.

---

## Phase 5 — Verification plan

Goal: define how the result will be proven correct before implementation
begins. "We'll know it when we see it" is not a verification plan.

### Define acceptance criteria

For each requirement in the spec, define:
- **How to verify it** — the exact command, test, or manual check
- **What success looks like** — the expected output or behavior
- **What failure looks like** — the symptoms that indicate the criterion is not
  met

### Match verification to the claim

Use unit tests for business rules, integration tests for actual boundaries,
component tests for UI behavior, and CLI/API/browser checks for the changed user
flow. Type checks, lint and builds supplement these; compilation does not prove
an interaction or deployment works. Name the command from inspected project
configuration, expected result and unavailable prerequisites. Do not invent commands.

### Regression check

What existing functionality could this change break? List the tests that must
still pass. The verification plan includes running the existing suite, not just
the new tests.

---

## Output format

The plan produces two artifacts:

### 1. Design document

Save to `docs/plans/YYYY-MM-DD-<feature-name>.md` (or the project's convention).
This is the spec — the source of truth for what is being built and why.

### 2. Task list

Either embedded in the design doc or as a separate `tasks.md`. This is what
`better-coding-workflow` executes, task by task.

### Presentation and self-review

Use [references/plan-example.md](references/plan-example.md) for an adaptable
example. Present the chosen approach, important decisions, ordered deliverables,
verification strategy and material unknowns, with the plan's location if saved.

Before handoff, check:

- [ ] Each requirement maps to an implementation task and observable verification.
- [ ] Existing paths/symbols are real; new ones are labeled as proposed.
- [ ] Interfaces, property names, types and nullability agree across tasks.
- [ ] Architecture, data flow and applicable cross-cutting concerns are explicit.
- [ ] Important failure cases and regression risks have concrete checks.
- [ ] Tasks deliver coherent slices in dependency order, without hidden scope growth.
- [ ] New dependencies have a reason; migration and recovery decisions are credible.
- [ ] Remaining unknowns are visible with an owner/evidence step, not disguised as facts.

If asked only to plan, stop without changing application code. If implementation
is already authorized, continue against this plan. Reconfirm only a material new
decision that exceeds the existing request, not a routine phase transition.

---

## Handling changes mid-implementation

When new evidence changes requirements, update the affected decision, tasks and
acceptance criteria before implementing the new behavior. Record why it changed.
Pause only the dependent work while a blocking question is unresolved; keep other
authorized work moving. Preserve the user's latest correction in the durable plan.

## Handoff to other work

The workflow skill can execute this plan; review compares the implementation with
its requirements. Audit repair priorities can become plans here. For UI, database,
MCP or other specialist work, supply the necessary contract and verification in
this plan rather than relying on an unnamed companion to fill gaps.

---

## Note on process

This skill makes planning *consistent*, not *perfect*. Plans rarely survive
implementation unchanged — the value is a structured artifact to update when
reality diverges, so divergence stays visible instead of becoming silent drift.
