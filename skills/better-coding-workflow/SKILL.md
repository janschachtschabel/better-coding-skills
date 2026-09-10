---
name: better-coding-workflow
description: "Implement a scoped feature, fix, or refactor, or execute an existing plan. Use for code changes with focused verification and diff review; not for a planning-only request or a read-only assessment."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Workflow

Deliver the requested behavior with a small, understandable change and evidence
from the resulting code. This skill includes orientation, verification and a
self-review; it works without any companion skill.

## Locate and size the change

Read applicable project instructions, inspect working-tree state, and locate
the relevant code, callers and tests before editing. Preserve unrelated user
changes; use an isolated checkout when necessary, never clean or reset them away.

Define success in one or two sentences. Reuse an existing plan when present.
A small edit needs only an inline approach; unresolved architecture needs a
short plan. Ask about material unknowns only after checking available evidence.
A request to implement authorizes the necessary local work: continue through
implementation and verification without artificial phase approvals.

Search narrowly by path or symbol, then read enough surrounding code to
understand the contract. Prefer an existing project helper or dependency before
creating another. Inspect installed versions and primary documentation for an
uncertain API. Do not guess package names, flags or configuration keys.

## Implement in useful slices

- Change only what supports the request. Preserve public behavior during a
  refactor; explicitly handle changed callers, schemas and docs for a feature.
- Keep responsibilities clear. Extract a unit when it makes an actual boundary
  clearer or isolates repeated behavior, not because a file crossed a line count.
  Avoid speculative frameworks, options, dependencies and premature optimization.
- Validate input at trust boundaries. Enforce authorization where data is used;
  use safe query/process APIs, deliberate error propagation and resource cleanup.
  Do not expose credentials in code, logs or diagnostics.
- For a bug, reproduce the failure and capture it in a regression test when
  feasible. Check that it fails for the relevant reason, then passes with the fix.
  For changed logic, test observable behavior and important failure cases.
  Follow required project TDD; do not delete working code just to reenact it.
- For text, formatting or similarly low-impact changes, inspect the result and
  run the relevant existing check; do not invent a test suite for ceremony.
- If repeated patches do not improve the evidence, stop speculative edits.
  Trace the failing boundary, compare a working path and test one hypothesis.
  Escalate only when the needed input or access is actually unavailable.

For APIs, migrations, external services or MCP tools, load
[references/contracts.md](references/contracts.md).
For a long task spanning sessions, load
[references/handoff.md](references/handoff.md).
For substantial UI work, use an available frontend skill if helpful; do not load
all companions or references just because a new work package starts.

## Verify, inspect, finish

Run the relevant tests or checks after the last code change. Check exit status
and the actual result. Preserve useful logs; report a short result instead of
dumping successful output. Reuse evidence while its code, inputs and environment
remain unchanged. Widen testing for a concrete regression risk or a required gate.

For an integrated feature, exercise the actual changed interface when available
(CLI, API or browser). A build proves compilation, not user-visible behavior.
If blocked, identify exactly what was verified and what remains unverified;
continue other authorized work.

Read the final diff, including untracked deliverables. Check requirements,
callers, failure paths, accidental changes and documentation drift. Investigate
review feedback before applying it. Remove unnecessary additions.

Report the outcome, checks with results and material limitations. Commit, push
or open a PR when requested or already authorized; verify the target and remote
result. Do not infer permission to merge, deploy or discard work from a coding
request, and do not offer a mandatory menu when the user already chose the action.
