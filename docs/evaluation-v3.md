# v3 validation record

Historical record of the initial v3 draft at commit
58162e5aa370607b4f1665430eddf54534b75be6. Its instruction-size measurements and
validation results describe that draft, not the current corrected skills.
See the [v3.1 correction](evaluation-v3.1.md). The initial compression was not
a sufficient measure of preserved instruction coverage or improved quality.

Date: 2026-09-10. This is a scoped engineering validation, not a controlled
claim of improved model accuracy, speed or total token cost.

## Structural and installer checks

- Six entrypoints with valid YAML, folder/name agreement and v3 metadata.
- Local references resolve within their own skill; each reference is discoverable.
- Contributor validation enforces concise entrypoint and description budgets.
- Installer/validator tests cover core/all/explicit selection, idempotence,
  user-content preservation, preflight conflicts, backed-up replacement,
  retired-skill migration, source/destination overlap, symlink refusal,
  replacement rollback, dry-run and malformed metadata/references.
- Local Python test suite: 15 tests passed.
- GitHub Actions configuration adds Linux/Python 3.8 and Windows/Python 3.12 checks.
  Remote execution must be checked separately; configuration alone is not a pass.

## Independent core behavior exercises

Four fresh agent contexts received only the relevant skill and raw local fixture.
They were asked to perform the task, without the evaluator's expected answer.
No live systems, network writes or repository-source changes were involved.
Fixtures are reproducible via evals/create_fixtures.py.

| Skill | Observed result | Evidence checked |
| --- | --- | --- |
| workflow | Corrected export of zero/False while preserving None as empty | Regression reproduced first; resulting fixture has five passing tests; focused diff |
| plan | Proposed validate-all-before-delete bulk operation, with ownership checks and failure atomicity | Plan includes concrete tests; application source unchanged |
| review | Found the introduced cross-tenant deletion regression | Compared main/HEAD, reproduced the difference, kept pre-existing export issue out of changed-code findings; source unchanged |
| audit | Marked A-001 fixed and A-002 still present | Rechecked current behavior, retained IDs and supplied a coverage ledger; source unchanged |

These are four small, synthetic tasks, one run per skill in this environment.
They are useful smoke checks, not a large benchmark. The reviewer and auditor
reported execution limits rather than claiming inspection of an absent API layer.

## Metadata-only routing exercise

A fifth fresh agent received only names/descriptions and 14 user requests,
without the evaluator's accepted-route list. It matched 12 of the 14 initially
specified routes. Two results exposed ambiguity in the evaluator's expectations:

- A README typo was routed to no skill. That is reasonable: workflow's description
  targets code changes, and the collection aims to avoid overhead for trivial work.
- A German plan-and-implement request was routed to workflow rather than plan.
  Workflow includes proportionate planning, so either can be a valid primary route
  depending on how unresolved the design is.

The shipped routing rubric now accepts those alternatives. No second run or
post-hoc 100% success claim is made. These decisions do not establish whether a
host's real implicit-discovery mechanism will make the same choices.
[Recorded routes](../evals/routing-observed.json).

## What is not established

- No controlled v2-versus-v3 or no-skill A/B performance comparison was run.
- Total input/output tokens and latency were not captured for these behavior runs.
- Optional debug and frontend skills have structural/content review and reusable
  scenarios; their full end-to-end behavior was not exercised in this batch.
- A metadata-only routing pass is separate from execution and from native
  discovery in Codex, Claude Code, Cursor or Windsurf.
- Browser rendering, hosted account installation and production workloads are
  outside these fixture checks.

Instruction-size measurements are reproducible in
[the research report](research/community-skills-2026-09-10.md).
Repeat the [behavior exercises](../evals/README.md) on real tasks and record
variance before making broader effectiveness claims.
