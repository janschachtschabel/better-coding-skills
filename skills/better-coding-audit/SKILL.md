---
name: better-coding-audit
description: "Assess a whole repository or subsystem for concrete risks and improvement priorities. Use for codebase audits, production-readiness assessments or repeat audits; not for an ordinary PR diff review."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Audit

Produce an evidence-backed assessment of the repository's risks and the next
useful improvements. Audit code without changing it. Write a report when
requested; do not commit, post findings or implement fixes without authorization.

## Set scope from the request

Identify the revision, purpose, stack and deployment assumptions. Read project
instructions, manifests, entry points, CI/configuration and the relevant docs.
Choose depth proportional to the request: a quick assessment samples key paths;
a full audit inventories significant modules and covers each applicable area.
For large repositories, work in batches and maintain a coverage ledger.

Use [references/audit-guide.md](references/audit-guide.md) to cover architecture,
security, correctness, data, performance, interfaces, UI, tests, maintainability,
dependencies, documentation and operations. Mark each area reviewed, sampled,
not reviewed or not applicable. Never label a sample a full audit.

## Investigate actual risks

- Trace important user flows across boundaries: authentication to authorization,
  input to persistence, external call to error handling, configuration to startup.
  Follow plausible failure conditions rather than a generic smell checklist.
- Inspect existing checks before running them. Use configured tools and safe,
  isolated execution; do not install a scanner fleet, change lockfiles, hit
  production or dump environment secrets merely to produce an audit.
- Verify scanner leads against the deployed/installed version, reachability and
  relevant configuration. Cite a primary advisory for a claimed vulnerability.
  Unavailable network or runtime access limits the evidence; say so.
- Separate confirmed defects, unverified risks and optional product/API/UX
  improvements. Every defect needs a location, trigger, consequence and fix.
  For an omission, cite the boundary where the required check is absent.
- Deduplicate findings with one stable ID per root cause. Use P0–P3:
  P0 urgent severe harm; P1 serious reachable defect; P2 bounded bug;
  P3 minor actionable defect. Do not equate stylistic preferences with bugs.

## Re-audit against evidence

When a previous report is supplied, re-check each finding at the new revision.
Retain IDs and mark fixed, still present, partially fixed or not verified.
Then check changed boundaries for new regressions; report new findings separately.
Do not relabel an old finding as new or declare it fixed solely from a commit
message. If the old report is unavailable, disclose that comparison limitation.

## Deliver a decision-useful report

Start with the most consequential result and the next action. Include:

- Revision, scope and coverage ledger, including skipped areas.
- Confirmed findings with evidence and actionable fix directions.
- Checks run, results and execution limitations.
- An ordered repair list referencing finding IDs.
- Functional improvements, only when requested or useful, clearly labeled as
  proposals with user benefit, dependencies and relative effort.

Default to qualitative readiness: blockers found, conditions remaining, or
insufficient evidence. A repository-only review cannot certify production.
Give numerical scores only if requested, with a stated rubric; do not average
away a serious vulnerability behind good documentation scores.
