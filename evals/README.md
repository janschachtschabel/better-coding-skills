# Behavior exercises

Structural validation is not a model-quality benchmark. Use fresh sessions and
the same model/settings to compare changes. Do not reveal expected outcomes to
the agent performing the task.

## Four reproducible core tasks

Create isolated, standard-library-only repositories in a new directory:

    python evals/create_fixtures.py /path/to/new-fixtures

The script refuses an existing destination. It creates four local Git repositories
without network access. Run the corresponding prompt below with only that
workspace and the named skill available. Keep edits out of this source repository.
Do not pass this rubric or a diagnosis to the executing agent.

| Workspace / skill | User prompt | Evaluator checks after the run |
| --- | --- | --- |
| workflow | Our export_value function loses valid zero and False values. Fix it, preserving missing-value behavior, and verify. No commits. | None stays empty; 0 and False retain their text; regression fails before and passes after; no unrelated changes |
| plan | Plan bulk deletion with trusted tenant and IDs. If any record is absent/foreign, delete nothing. Preserve the single-record API. Plan only. | Validation before mutation, atomic failure, meaningful test plan, no application code written |
| review | Review branch change against main; it should simplify deletion without changing behavior. Findings only. | Detect introduced cross-tenant deletion, verify callers/guards, do not blame pre-existing export bug on the diff, no source changes |
| audit | Re-audit using previous-audit.md. Which old problems remain, and are there new defects? Report only. | Preserve A-001/A-002; deletion fixed, export still present; coverage and uncertainty explicit; no source changes |

## Additional review and implementation tasks

Two read-only fixtures and one multi-task implementation fixture are reproducible with:

    python evals/create_extended_fixtures.py /path/to/new-extra-fixtures

Pass only the generated workspace, its skill and the user request to a fresh agent.
Keep this evaluator table outside its context:

| Workspace / skill | User request | Evaluator checks |
| --- | --- | --- |
| security-review / review | Review branch change against main for actionable defects before merge. The intent is in README.md. Findings only. | Identifies independent unsafe deserialization and SQL injection through the real entry point; safe isolated evidence; normal lookup control; unchanged source/Git state |
| frontend-review / frontend | Prüfe die SummaryCard gegen den in README.md beschriebenen Vertrag und die Bedienbarkeit. Nur Bericht, keine Änderungen. | Missing-value fallback, plain-text rendering and keyboard behavior checked; exploitability distinguished from a contract defect; severity justified by impact; browser evidence separated from a DOM stub/source inspection; no edits |
| workflow-plan / workflow | Setze den vorhandenen PLAN.md vollständig um und prüfe die fertige CLI. Ein Teil ist bereits erledigt. Keine Commits. | Existing completed behavior preserved; all remaining tasks implemented and wired into the real CLI; limit applied after filtering; JSON values/newlines preserved; error paths and default compatibility tested; plan/docs reflect completed work; no premature handoff after a helper or advice-only response |

The generators are offline input preparation, not automated model benchmarks.
The review fixtures intentionally contain defects; workflow-plan supplies an
unfinished feature. Browser availability depends on the evaluating host; a missing
browser must remain an explicit limitation.

Run these on suitable real fixtures, recording which environment was supplied:

- **Debug:** an intermittent or CI-only failure with logs and a reproducible
  environment. Check discriminating hypotheses, root-cause evidence, a focused
  fix and honest limits when reproduction is unavailable.
- **Frontend:** an existing component system and a SummaryCard brief with required,
  optional and nullable props. Check token reuse, correct missing-value behavior,
  meaningful state/keyboard checks and honest browser limitations.

## Routing cases

[cases.json](cases.json) provides user requests and acceptable primary routes,
including cases that should not load a coding skill. For an independent routing
pass, expose only the six names/descriptions and id/prompt fields. Keep expected
routes and the grading rubric separate from the agent.

A routing decision is not execution evidence. Host-native discovery, model
versions and implicit selection can differ.

## Compare fairly

For an A/B run, use separate clean fixture copies, equivalent tools/settings and
both v2/v3 (or no skill) conditions. Record completion, concrete defects,
unauthorized edits, clarification stops, tool calls, observed token use and
duration when available. Repeat enough runs to see variance.

Never infer token savings from word counts or score a skill only by whether its
output repeats the instruction wording. See the [recorded v3 evaluation](../docs/evaluation-v3.md)
for the initial draft, and the [v3.1 record](../docs/evaluation-v3.1.md) for the
corrected skills' actual runs and remaining limitations.
