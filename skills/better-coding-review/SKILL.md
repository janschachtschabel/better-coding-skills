---
name: better-coding-review
description: "Review a diff, pull request, commit range, or specified code for actionable defects. Use for change-focused code review; report findings without editing source. Whole-project health assessment belongs to audit."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Review

Find defects a maintainer would act on. Keep implementation files unchanged
unless the user also explicitly requested fixes. A report file may be written
when requested; a review alone does not authorize commits or external comments.

## Establish the target

Identify the requested diff, commit range or files and the requirement behind
the change. Report the baseline and head when available. Do not assume the base
branch is main or silently review a different target.

For local work, inspect staged and unstaged diffs and list untracked files;
ordinary git diff omits new untracked files. For a branch/PR, use the intended
base and merge-base comparison to isolate its changes. Read relevant callers,
guards and tests around the diff, not just added lines.

Chunk a large review by subsystem while preserving a coverage list. Generated
and dependency files may need contract, provenance or version checks; do not
exclude lockfile changes from supply-chain reasoning. State any unread scope.

## Trace behavior, then challenge findings

1. Compare the change with the requested behavior, public contracts and existing
   conventions. Keep reviewing correctness and security even if a requirement
   is missing; a spec mismatch should not hide a second serious defect.
2. Trace relevant success and failure paths: access control, nullable/empty
   input, state transitions, resource lifetime, retries, concurrency, persistence
   and changed call sites. Focus on paths the actual change can affect.
3. For each candidate, construct a reachable example. Re-read guards, framework
   behavior and callers that could disprove it. Distinguish an introduced
   regression from a pre-existing issue. Scanner output is a lead to validate.
4. Run focused, non-destructive checks where useful. If execution requires
   mutations or unavailable services, use an isolated fixture or state the
   limitation. Never claim a test ran from reading its source.

Use [references/review-lenses.md](references/review-lenses.md) only for the
relevant technical boundary. Avoid mandatory scans and repeated whole-file
passes that do not resolve uncertainty.

## Report signal

Use one item per root cause, ordered by consequence:

- **P0:** immediate severe harm under normal use; urgent incident-level blocker.
- **P1:** serious, reachable security, data-loss or correctness defect.
- **P2:** concrete bug with bounded impact; should be fixed.
- **P3:** minor actionable defect. Omit personal style preferences.

Each finding needs a precise file/line or symbol, the triggering condition,
observed evidence, consequence and a specific fix direction. Cite the location
in the review target; follow the host's link format. Show a reproduction when it
clarifies the issue. Missing tests alone are not proof that code is defective.

Example: "[P1] api/items.py, delete_item: the lookup accepts another tenant's
item ID and deletes it without an ownership check. A tenant A request can delete
tenant B's record. Scope the lookup to the authenticated tenant."

Keep uncertain leads and optional improvements separate from confirmed defects.
Do not fill a quota, infer a bug from file length, claim universal security
compliance, or treat different-but-correct code as broken.

Finish with scope covered, checks actually run and remaining uncertainty.
If no actionable defect is found, say so plainly. A clean sampled review is not
proof that every path is safe or that an unrun integration works.
