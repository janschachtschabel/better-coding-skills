# Practical coding workflow

Choose the skill whose job matches the request. These are useful paths, not a
mandatory pipeline:

| Request | Useful path | Completion evidence |
| --- | --- | --- |
| Small scoped edit | workflow | Changed behavior or appropriate existing check |
| Uncertain feature | plan, then workflow if implementation is authorized | Acceptance checks and actual changed interface |
| Broken behavior | debug, or workflow for an already-understood fix | Original reproduction and relevant regression checks |
| PR/diff assessment | review | Reachable findings, reviewed range and checks |
| Repository assessment | audit | Coverage ledger, verified findings and priorities |
| UI implementation/review | frontend | Real states, interaction and rendered evidence when available |

## Instruction depth

Each core skill contains its engineering checklists. Apply the relevant checks and
record coverage/limitations instead of treating short instructions as the goal.
References provide examples and specialist procedures; the skill says when they
must be read. Requested full audits include technical debt and repair roadmaps.
For unfamiliar/new projects or plan/code drift, workflow includes project-context
exploration, durable instruction setup when requested, and cross-artifact checks.

## Planning without double implementation

Settle behavior, boundaries, significant decisions and how to check them.
Use inline steps for a small change, one persistent plan for larger work.
Include public type/schema examples where ambiguity matters; do not write the
complete feature twice. Plan-only stops after the plan. Plan-and-build continues
when the plan is usable. Ask about consequential unresolved decisions, not
routine choices already settled by the repository or user.

## Implementation and evidence

Use better-coding-workflow to carry out the implementation from a coding request,
an existing plan or requested fixes. Its main sequence is:

1. Take up the task, inspect actual source and reconcile any existing plan state.
2. Select the next coherent implementation step and its dependencies.
3. Establish the required behavior and a meaningful check.
4. Write the code and connect its real callers and affected layers.
5. Run checks, diagnose failures and repair the change.
6. Review the increment, update task state and continue the remaining work.
7. Verify the complete requested flow, update docs and finish as authorized.

The detailed engineering guidance lives inside these steps. A small edit can run
through them directly; a larger task uses its existing plan. Completed helpers,
unit tests or status reports do not finish a feature with missing integration.
Follow actual project gates; avoid tests that only restate generated code.

Exercise the changed CLI/API/UI when possible. Record command, result and what it
establishes. A build is not a behavioral test; local success is not remote CI
success. Reuse evidence until relevant code, inputs or environment changes.

## Review and audit

Review focuses on a defined change; audit assesses a broader scope and records
coverage. Both separate confirmed defects, uncertain risks and optional
improvements using P0–P3 severity. A repeat audit reconciles existing finding IDs
before adding new findings. A clean sample is not security certification.

## Context and continuity

Load only relevant references. Search narrowly and report concise results, while
retaining failure details needed for diagnosis. Across sessions, retain a current
record of intent, decisions, state, evidence and next action. Reload guidance
when needed, not at an invented fixed context threshold.

## Working alongside other skills

Use one primary implementation workflow. Add a design, framework, browser or
security specialist when it provides useful information. Multiple global
workflows do not automatically combine correctly; avoid redundant orchestration.

Optional sources are in the [research report](docs/research/community-skills-2026-09-10.md).
This collection does not automatically install them.

## Hard gates

Required tests, lint, typing, security checks and release rules belong in CI and
host permissions. A skill's claim of strictness grants no execution authority.
