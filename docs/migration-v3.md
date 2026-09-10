# Migration to v3.1

v3.1 corrects the over-compressed first v3 draft. The six substantive skills were
rebuilt from v2 with detailed checklists and documented community additions.
Existing v3 users update the same installed skills with --replace; use --profile all
to update debug/frontend as well. There is no instruction-word budget.
See [coverage](coverage-v3.1.md) and [community synthesis](research/community-synthesis-v3.1.md).

The six-skill organization remains. A new workflow reference preserves unfamiliar
project exploration, requested project-instruction setup and cross-artifact checks.
Core security/test/audit requirements are in the main bodies, not hidden behind
optional references. The v2-to-v3 structure changes below still apply.

The workflow follow-up within v3.1 makes implementation its explicit organizing
principle: seven working steps replace the top-level rule list. Detailed guidance
is retained under the relevant step, with concrete plan resumption, task execution,
caller integration, failure repair and continuation through the requested scope.
Update the same better-coding-workflow folder; this does not add another skill.

v3 simplifies the collection. Core command names stay the same.
The default installer profile changes from ten skills to four.

| v2 skill | v3 destination |
| --- | --- |
| better-coding-plan | Retained; proportionate plan, no full production code |
| better-coding-workflow | Retained; orientation, evidence and self-review included |
| better-coding-review | Retained; change-focused findings, P0–P3 severity |
| better-coding-audit | Retained; coverage and repeat-audit reconciliation |
| better-coding-debug | Optional specialist for uncertain/repeated failures |
| better-coding-frontend | Optional specialist with component contracts |
| better-coding-orient | Scoped exploration inside plan/workflow/audit |
| better-coding-verify | Evidence inside the skill doing the work |
| better-coding-start | No boot required; optional instruction below |
| better-coding-help | README, WORKFLOW and installation docs |

Run the [migration command](../INSTALL.md) with --replace --migrate-retired.
Add --profile all to update debug/frontend too. Retired folders are backed up
outside discovery. Inspect every previous global/project destination.

--targets cursor and --targets windsurf now select only that native directory.
Previously they also installed standard targets. Standard still means Claude +
Codex; all includes all four. The separate v2 ZIP is no longer maintained.
Use the selected branch/commit; old contents remain in Git history.

## Existing project instructions

The installer preserves CLAUDE.md and AGENTS.md. Review old Coding workflow
sections so they do not require retired skills, markers, boot or repeated reloads.
Replace only the obsolete section; preserve other project instructions.

Optional replacement:

> Use better-coding-plan for unresolved design, better-coding-workflow for
> implementation, better-coding-review for changes and better-coding-audit for
> repository assessments when available. Load debug/frontend for their specific
> tasks. Scale planning and verification to the change. Preserve user scope and
> authorization; report executed checks and remaining uncertainty.

No instruction block is required for explicit invocation.

## Behavior differences

- Plan-only stops; plan-and-build continues without redundant approvals.
- Simple edits no longer trigger a full plan/review/audit/verify chain.
- Evidence stays usable until relevant code, inputs or environment changes.
- Review continues correctness/security analysis even after a spec mismatch.
- Review/audit use P0–P3; uncertainty is separate from severity.
- Scores require a requested rubric; audit coverage is explicit.
- Existing tokens, stack and i18n choices take precedence over generic UI tastes.
- No blanket rule splits code by length or introduces an i18n framework.
