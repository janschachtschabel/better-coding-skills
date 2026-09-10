# Better Coding Skills

**Four everyday coding skills, two optional specialists.**
A practical, portable collection for planning, implementing, reviewing and auditing
software with AI agents. English instructions; respond in the user's language.

Version 3.1 restores the detailed engineering guidance from v2 and improves it
through a documented comparison with community skills. Instruction coverage and
useful additions drive the revision; shorter files are not the success criterion.

[Deutsch](README.de.md) · [Install](INSTALL.md) · [Workflow](WORKFLOW.md) ·
[Migration from v2](docs/migration-v3.md) · [Community synthesis](docs/research/community-synthesis-v3.1.md) · [Instruction coverage](docs/coverage-v3.1.md)

## Skills

| Skill | Job | Default install |
| --- | --- | --- |
| [better-coding-plan](skills/better-coding-plan/SKILL.md) | Turn uncertain work into an executable plan with acceptance criteria | Core |
| [better-coding-workflow](skills/better-coding-workflow/SKILL.md) | Carry out and resume coding work: implement tasks, connect callers, test, repair and finish the requested change | Core |
| [better-coding-review](skills/better-coding-review/SKILL.md) | Find actionable defects in a diff/PR or specified code, with evidence | Core |
| [better-coding-audit](skills/better-coding-audit/SKILL.md) | Assess risks, technical debt and repair priorities; reconcile repeat audits | Core |
| [better-coding-debug](skills/better-coding-debug/SKILL.md) | Diagnose uncertain failures and test explanations before patching | Optional |
| [better-coding-frontend](skills/better-coding-frontend/SKILL.md) | Build/review UI using explicit props, states and existing design tokens | Optional |

Each skill works independently. Orientation and verification live inside the work
that needs them. There is no session boot, compulsory chain, recurring activation
banner or requirement to reload every skill before every package.

**Workflow is the implementation skill.** Give it a coding request or an existing
plan. It inspects the current state, selects the next task, writes and integrates
code, runs checks, fixes failures and continues through completion. Its detailed
engineering guidance is arranged under those execution steps.

## Quick start

Clone this repository, check out the version you want, then run the installer.
Python 3.8+ is required; installation has no Python package dependencies.

    git clone https://github.com/janschachtschabel/better-coding-skills.git
    cd better-coding-skills
    git switch feat/practical-skills-v3
    python install.py --project /path/to/your-project --targets codex --dry-run
    python install.py --project /path/to/your-project --targets codex

This installs the four core skills. Choose --targets claude, cursor or windsurf
for another agent. Use --global for your local user instead of a project,
--profile all for all six, or --skills debug frontend for selected skills.
PowerShell users can pass a Windows path to the same Python command.

    python install.py --global --targets claude --profile all
    python install.py --project /path/to/your-project --targets codex --replace --migrate-retired

Updates require --replace when installed files differ and preserve a backup
outside skill discovery. --migrate-retired moves only the four retired v2 skills
out of discovery into backups. An ordinary core install does not remove optional
skills already installed. [Full options and recovery](INSTALL.md).

## Use it

In Codex, mention $better-coding-plan; in Claude Code, use /better-coding-plan.
Other hosts can select skills through their skill UI. Descriptions also support
automatic selection when the host implements it.

- **Plan only:** "Plan a CSV export using the existing permissions. No code yet."
- **Implement:** "Use the workflow skill to implement the plan and verify the download."
- **Review:** "Review this PR against its base. Report concrete regressions; don't edit."
- **Audit:** "Re-audit against the last report. Keep finding IDs and propose useful API improvements."
- **Debug:** "This test fails only in CI. Find the cause and fix it."
- **Frontend:** "Build SummaryCard using our existing Card. Title/date required, time nullable, location optional. Missing values: 'Not specified'. Reuse our tokens; no new motion."

Planning-only stays planning-only. A request to plan and implement continues
through authorized work. Review/audit keep implementation unchanged unless fixes
were also requested. Publishing, merging and deployment follow actual authorization.

## What v3.1 changes

- Detailed architecture, security, correctness, test-quality and audit checklists
  remain in the main skills; ten references add conditional examples and procedures.
- Workflow leads the actual implementation through seven working steps, including
  resuming partially completed plans and verifying the integrated result.
- Community ideas are mapped to concrete instructions, with adaptations explained.
- Audits include technical-debt categories, effort/risk/compound effect, quick wins
  and an ordered refactoring roadmap, plus stable IDs for repeat audits.
- The artificial 800-word validation limit is removed. Size is reported, not graded.
- Plans specify behavior, boundaries and checks without duplicating production code.
- Testing follows risk: regression evidence for bugs, useful behavior tests for
  logic, proportionate checks for simple edits.
- Reviews require reachable examples; uncertain leads and optional improvements
  stay separate. Reviews and audits share P0–P3 severity.
- Audits report coverage and reconcile earlier findings instead of inventing scores.
- API/MCP guidance covers schemas, bounded responses, provenance, authorization
  and retry safety. Frontend guidance starts from props and real states.
- Continuity uses a short task record when needed, without universal context limits.
- No framework, scanner, agent swarm, telemetry or external dependency is required
  to use the skill instructions. Add a specialist when the task warrants one.

Instruction size is measured separately from model performance. See the research
report for before/after counts and the evaluation report for what was exercised.
Smaller instructions do not prove an equivalent reduction in total tokens,
latency or defects.

## Maintain and verify

    python -m pip install -r requirements-dev.txt
    python scripts/validate_skills.py
    python -m unittest discover -s tests -v

The validator checks YAML, names, metadata, local links and discoverable references.
Word counts are informational. Tests exercise selection, preservation, migration
and rollback. CI runs these checks on Linux and Windows; it does not run paid
model evaluations.

[Behavior exercises](evals/README.md) cover the six skills and include negative
routing cases. [Recorded evaluation](docs/evaluation-v3.1.md) distinguishes checks
run from cases provided for later evaluation.

Required project gates belong in CI or host policy. Skills guide decisions;
they cannot guarantee correctness or enforce access controls.

## License and provenance

Apache-2.0, as declared by earlier versions; full text: [LICENSE](LICENSE).
v3.1 develops the original v2 instructions and adds independently phrased community
patterns. The [source comparison](docs/research/community-synthesis-v3.1.md) records
retained, adopted and adapted ideas. Upstream projects retain their own licenses.

Historical releases remain in Git and [CHANGELOG.md](CHANGELOG.md).
The committed ZIP was removed because it could diverge from source; use GitHub's
download for the selected branch or commit.
