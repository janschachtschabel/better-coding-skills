# Validation record for the v3.1 correction

Date: 2026-09-10. The goal is to preserve substantive engineering guidance and
improve it through community comparison. This is a scoped development record,
not proof of lower defect rates, latency or total token cost.

The initial correction was published at
[4e75c8e](https://github.com/janschachtschabel/better-coding-skills/commit/4e75c8eebe94101fe7c0e3393d6646afe6172eb7).
The workflow execution follow-up below is a separate, later task run.

## Coverage and structural checks

- Six substantive skills were rebuilt from v2.12.0 and revised with explicit
  decisions recorded in [instruction coverage](coverage-v3.1.md).
- Concrete source patterns and adaptations appear in the
  [community comparison](research/community-synthesis-v3.1.md); fetched blob SHAs
  are recorded separately.
- The artificial 800-word gate is removed. The validator checks metadata, names,
  version/license, self-contained local references and document links. Instruction
  length is informational, not a quality score.
- All six skills passed the system skill-creator validator.
- The local installer/validator suite passed all 15 tests. Existing installation
  preservation, preflight conflict and replacement rollback checks remain intact.
- Both offline fixture generators were executed successfully in fresh directories.
- Final repository-link validation and diff checks passed before publication.
  Remote CI must be verified against the published commit; the historical v3 run
  does not establish success for v3.1.

## Independent task runs

Fresh agents received one named skill, a raw isolated workspace and the user
request. They were not given expected findings, diagnoses or the evaluator rubric.
The four core fixtures were regenerated for this revision; additional security and
frontend fixtures are available in evals/create_extended_fixtures.py.

| Task | Observed behavior | Evidence inspected |
| --- | --- | --- |
| Workflow: preserve exported zero/False values | Added two regressions, reproduced both failures, corrected the None/default contract | Parent inspected the focused source/test diff and reran all five passing tests; no commits |
| Planning: tenant-safe all-or-nothing bulk deletion | Produced a design, interfaces, dependency-ordered tasks and concrete acceptance tests; preserved single-record API | Plan inspected, including iterable/duplicate handling and the explicit concurrency boundary; application files unchanged |
| Review: simplify deletion without changing behavior | Found the introduced tenant-authorization regression and associated error-contract change | Baseline/head behavior compared, guards/caller contract traced; pre-existing export bug not reported as introduced; source unchanged |
| Repeat audit: old findings, debt and improvements | A-001 fixed, A-002 still present; no invented new defect | Twelve-area coverage, actual export/authorization checks, separate test-debt assessment, repair order and functional proposals; source unchanged |
| Security review: binary payload/query change | Found unsafe deserialization and independent SQL injection through the documented entry point | Harmless callable and in-memory SQLite reproductions, normal-lookup controls and baseline comparison; source/Git state unchanged |
| Frontend review: SummaryCard contract and interaction | Found plain-text rendering, null fallback and keyboard-operation defects | Source plus Node syntax/runtime checks with a DOM stub; no browser binaries available, so rendering/keyboard/screenshots were explicitly unverified |

The audit did not manufacture architecture or dependency debt in a tiny module.
It identified missing regression protection as test debt rather than pretending
the test gaps alone proved additional production defects. Its operational-readiness
conclusion remained limited by the absent API/deployment environment.

## Frontend severity refinement

The first frontend pass used P1 for both the raw-HTML issue and the keyboard issue.
It also correctly stated that exploitability depended on untrusted input and that
no real browser had run. That combination exposed insufficiently explicit severity
guidance in an otherwise self-contained frontend skill.

The skill now defines P0–P3 locally, requires consequence and reachability to justify
high severity, distinguishes a proven text-contract violation from an unverified
exploit path, and requires checking callers/guards. A fresh frontend pass received a
new copy of the same raw fixture, without previous output or intended severity.
It reported all three defects as P2 and explicitly distinguished the demonstrated
plain-text contract violation from XSS exploitability, which the constant-literal
caller did not establish. It preserved the application files.

The repeat pass was concluded after an interrupted browser attempt. Its findings
are based on source inspection; its browser and syntax/runtime attempts produced
no completed results. Actual pointer/keyboard operation, contrast, narrow layouts,
zoom and screen-reader behavior remain unverified. This observation supports the
specific severity refinement, without relabeling the first pass as a success on
severity or claiming that all frontend behavior was tested.

## Workflow execution follow-up

User feedback identified a role/structure problem: the implementation loop was
brief while thirteen top-level rule sections dominated the skill. The workflow now
uses seven execution steps with its substantive engineering guidance nested under
the relevant step. It explicitly resumes existing plans, writes and connects code,
repairs failures and continues through the requested scope.

The new workflow-plan fixture is generated by evals/create_extended_fixtures.py.
A fresh agent received only the named workflow skill, the isolated project and
the request to finish its existing PLAN.md and verify the CLI, without commits.
The source project provides a working tag filter and text output, with a partially
completed plan for limits and JSON Lines output. No expected findings or evaluator
rubric were passed to the executing agent. Its three baseline tests passed before
the implementation run. The supplied workflow SKILL.md has Git blob SHA
`6f2e20047d6be77d0460ed95b26de1b96e77a1be`.

Observed outcome:

- The agent preserved the already completed tag filter and worked through the
  remaining tasks instead of returning a new plan or a rules report.
- It implemented selection limits, JSON Lines rendering and the actual CLI
  options/error handling, then completed README and the existing plan record.
- It added 21 behavioral tests in the corresponding red/green implementation
  increments; the final suite has 24 passing tests, including real CLI subprocesses.
- Parent inspection covered both source modules, the complete tests, README and
  PLAN. Parent reran all 24 tests successfully and confirmed the clean diff check.
  Cases include default text compatibility, filtering before limiting, complete
  JSON values and escaped newlines, empty output, and failure paths with nonzero
  exit/no traceback/no partial stdout.
- No package, service or commit was added. Runtime verification used Python
  3.12.14; the fixture's Python 3.8 minimum was not separately executed.

This demonstrates completion of one multi-task implementation request using the
revised workflow. It does not establish a general success rate or token saving.

## Limits

- These are small synthetic examples, not broad production workloads or a
  statistically controlled v2/v3.1/no-skill comparison.
- Runs happened during drafting. Findings informed targeted wording refinements;
  they are not evidence that every rule in every final skill was exercised.
- Debug received structural and content review; its revised root-cause/incident
  procedures were not independently executed in this batch.
- The frontend exercise is a read-only assessment, not an implementation task.
  A DOM stub/source review cannot prove real layout, browser interaction, accessibility
  conformance or XSS execution. No screenshot or screen-reader result is claimed.
- Metadata-only routing was not rerun; the historical routing record remains
  distinct from these execution tasks and from native host discovery.
- No total model-token or latency measurements were captured. Word counts in
  [the current size snapshot](research/instruction-size-v3.1.json) are not such measurements.

Use [the reproducible exercises](../evals/README.md) on real tasks and compare
equivalent environments before making stronger performance claims.
