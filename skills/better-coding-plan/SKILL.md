---
name: better-coding-plan
description: "Plan a feature, refactor, or architecture change from repository evidence. Use for design decisions, implementation plans, or breaking down uncertain work; a scoped edit can go directly to implementation."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Plan

Produce the smallest plan that makes the requested outcome implementable and
verifiable. Preserve the user's constraints and existing authorization.

## Ground the decision

- Read applicable project instructions, relevant manifests, the affected
  implementation and one nearby example. Find actual callers and test commands.
  Stop exploring when you can identify the change boundary and a useful check.
- Separate requirements, reasonable assumptions and unresolved decisions.
  Ask only about an answer that would materially change behavior, compatibility,
  security or cost and cannot be found in the repo. Continue independent work.
- For a small change, give a short inline plan. For a multi-step change, use one
  plan in the project's existing location; include design and tasks together.
  Do not create a constitution, extra specs or a new tracking system by default.
- Compare alternatives only for a real trade-off. Recommend the simplest option
  that meets the requirements and fits existing code. Do not manufacture three
  architectures when one existing pattern already solves the problem.

## Make work executable

State the goal, affected boundaries and observable acceptance criteria. Order
tasks by dependency, starting with a useful end-to-end slice. For each task give:

- The behavior to add or change and the files or symbols confirmed in the repo.
  Label proposed new paths as new.
- Relevant inputs, outputs and failure cases. Specify nullability, authorization,
  persistence or compatibility when the task depends on them.
- The smallest meaningful verification: command plus expected behavior. Say when
  a command or environment is not yet known.
- Dependencies on other tasks; migration and rollback considerations when data
  or a public contract changes.

Describe contracts and decisions, not the entire implementation twice.
Include a short type/schema example only when it removes ambiguity. Do not
pre-write all production code or invent exact test counts, line numbers or
minute-by-minute estimates.

For a substantial plan, use [references/plan-example.md](references/plan-example.md)
as a compact shape, adapting it to the task.

## Check and hand off

Check that every requirement has a task and a verification method, names and
types agree, and tasks do not add unrelated features. Keep material unknowns
visible instead of filling them with guesses.

If the user asked only for a plan, deliver the plan and stop without changing
application code. If the user already asked to plan and implement, continue
implementation once the plan is usable; do not request the same approval again.
Revisit only decisions affected by new evidence or changed requirements.

Close with the chosen approach, the ordered work and any unresolved decision.
Use the user's language. Skip activation banners and repeated process narration.
