---
name: better-coding-debug
description: "Diagnose a bug, failing test/build, CI failure or performance regression. Use when the cause is uncertain, behavior is intermittent, or earlier fixes failed; reproduce and test hypotheses before patching."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Debug

Turn a reported symptom into a tested explanation and a focused correction.
Respect a diagnosis-only request; if asked to fix, continue through verification.

## Establish the failure

Record expected versus actual behavior, the exact error and the input/environment
that triggers it. Read applicable project instructions and preserve user changes.
Reproduce with the smallest useful command, test or interaction. Distinguish a
product failure from a broken test fixture, missing dependency or unavailable
service before editing code.

Read the relevant stack trace and source. Trace values across the failing
boundary and compare a working path. Inspect installed versions, configuration
presence and recent changes. Never print credentials or full environment dumps.

If reproduction is unavailable, gather the smallest missing diagnostic or build
an isolated fixture. State a likely cause as a hypothesis, not a confirmed fact.
For CI-specific failures, load [references/ci.md](references/ci.md).

## Test an explanation

State: "If X causes this, observing or changing Y should produce Z."
Choose a discriminating check; change one relevant factor at a time. Keep a short
record of hypotheses, observations and eliminated causes when debugging persists.

After two unsuccessful fixes, stop stacking patches. Reassess the boundary and
add missing evidence. Continue with a materially different, testable hypothesis;
ask for input only when progress depends on unavailable evidence or access.
Do not turn a retry count into abandonment of an otherwise solvable task.

For performance, measure a representative baseline and locate the bottleneck
before optimizing. For intermittent behavior, control scheduling or inputs where
possible; one successful rerun does not establish that a flake is resolved.

## Correct and verify

Make the smallest fix consistent with the intended contract. A null guard is
correct when null is valid input; do not remove valid states to satisfy a blanket
"root cause" slogan. Do not hide failures by weakening assertions, swallowing
errors or inventing fallback data.

Capture the failure in a regression test when practical. Confirm the test fails
for the original reason and passes with the correction. Follow existing project
test practices. Remove temporary diagnostics, re-run the original reproduction
and relevant neighboring tests, and inspect the final diff.

For an incident, an authorized containment action or rollback can precede a
complete diagnosis. Label it as mitigation, preserve useful evidence and continue
the investigation. Do not perform a production mutation without authorization.

Report cause and evidence, the change, commands/results and what is still
uncertain. Note a recurring pattern or prevention measure when useful; do not
automatically expand a local fix into a repository-wide refactor or post-mortem.
