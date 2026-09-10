# Audit coverage and report

## Coverage ledger

Use a table with area, inspected paths/flows, coverage status and evidence.
Status is reviewed, sampled, not reviewed or not applicable. Explain sampling
and distinguish source inspection from executed checks.

| Area | Useful evidence |
| --- | --- |
| Architecture | Actual responsibilities, coupling and change boundaries |
| Security | Reachable input-to-operation paths, tenant checks, secrets handling |
| Correctness | State transitions, null/boundary values, error propagation |
| Data | Query scope, constraints, migrations, consistency and recovery |
| Performance | Input bounds, repeated I/O and representative measurements |
| Interfaces | Contracts, caller compatibility, errors, pagination, retry safety |
| UI | Real states, keyboard paths, semantics, overflow and rendering evidence |
| Tests | Critical behavior asserted, integration boundaries, flaky fixtures |
| Maintainability | Concrete causes of repeated mistakes or costly changes |
| Dependencies | Manifest/lockfile, deployed versions and verified advisories |
| Documentation | Run/install examples, API/configuration instructions against code |
| Operations | Startup/config, CI, health signals and applicable recovery paths |

A missing database or frontend is not a defect. Deployment assumptions must be
stated; repository files alone do not reveal a live service's controls.

## Finding record

Use stable IDs such as A-001. For each confirmed defect, record:
severity (P0–P3), location/symbol, triggering conditions, evidence, consequence,
fix direction and how to verify the fix. Group duplicate symptoms by root cause.
Use IDs when ranking fixes instead of repeating the finding text.

For a suspected issue without sufficient evidence, state what observation would
confirm or disprove it. Keep these risks separate from defects.

## Repeat audits

Start a status table: prior ID, previous claim, current status, evidence at the
new revision. Use fixed / still present / partially fixed / not verified.
Keep prior severity visible; explain changes based on changed impact.
After reconciling old findings, inspect new code for regressions and report
new findings with new IDs.

## Functional improvements

When useful or requested, add a short separate table:
proposal, user benefit, smallest useful version, effort (small/medium/large),
dependencies and validation. Favor improvements to real user flows, such as a
batch API replacing repetitive caller code. Explain proposals as choices, not
undelivered requirements or vulnerabilities.

## Readiness

Tie the conclusion to the reviewed scope and outstanding conditions. Prefer
"these blockers prevent release" or "no blocker found in the sampled paths"
to a numeric health score. If the user requests a score, state the rubric and
unknown coverage, and list critical blockers independently of the score.
