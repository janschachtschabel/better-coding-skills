---
name: better-coding-debug
description: "Diagnose a bug, failing test/build, CI failure or performance regression. Use when the cause is uncertain, behavior is intermittent, or earlier fixes failed; reproduce and test hypotheses before patching."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Debug

Turn a reported failure into a tested explanation and focused correction.
Distinguish observations, hypotheses and confirmed causes. Preserve user work and
respect diagnosis-only requests; when asked to fix, continue through verification.
Do not hide a failure by swallowing errors, weakening assertions or inventing data.

## Evidence before a corrective patch

Record expected versus actual behavior, input, environment and exact error. Read
project instructions and the affected code/callers before changing it. A diagnostic
experiment may change one variable to test a hypothesis; it is not yet a proven fix.
Keep diagnostic changes temporary and attributable.

For an incident, an authorized containment action or rollback may precede full
root-cause analysis. Label it mitigation, preserve evidence and continue diagnosis.
Do not mutate production or disclose incident details externally without authorization.

Avoid speculative patch sequences. If a proposed correction lacks evidence, gather
the observation that would distinguish it from competing explanations first.

## Investigation, hypothesis, correction and verification

```
Phase 1: Root-cause investigation → Phase 2: Pattern analysis
→ Phase 3: Hypothesis + single fix → Phase 4: Verify it holds
→ Prevention review when useful or required
```

### Phase 1 — Root-cause investigation (the gate)

Goal: locate the failing boundary and gather evidence for a testable explanation.

- **Read the error completely.** Full message, full stack trace, line numbers,
  file paths. The answer is often already in it. Don't skim past it.
- **Reproduce it.** Find the smallest reliable reproduction. A bug you can't
  reproduce, you can't confirm you've fixed. If reproduction is unavailable, say what evidence is missing and use an isolated
  fixture where possible. For intermittent failures, identify concurrency, timing,
  load and data conditions; one successful rerun does not establish resolution.
- **Trace the data flow.** For each component boundary the data crosses, observe
  what goes in and what comes out (add temporary logging if needed). Find *where*
  the actual diverges from the expected — that's the failing boundary.
- **Trace backward if the error is deep.** If the error surfaces far from its
  cause (e.g. a write to the wrong path), follow the call chain backward until you
  reach the original trigger, not just where it blew up.
- **Check assumptions about external systems.** Is the database actually returning
  what you think? Is the API response shape what the code expects? Is the
  required configuration present? Check presence/version without printing secrets
  or dumping all environment variables.
- **Binary search for the change.** If the bug appeared after a specific commit
  range, use `git bisect` in an isolated checkout with a reliable reproduction.
  Preserve the user's active branch, uncommitted work and environment.
- End investigation with a localized failure and one or more falsifiable hypotheses.
  Confirm the cause through a discriminating check; do not require certainty
  before the hypothesis-testing phase that can establish it.

**Phase 1 output:**

```
Observed failure: <expected versus actual>
Evidence: <reproduction, input and environment>
Boundary: <file/symbol where values first diverge>
Hypothesis: <candidate cause and observation that could disprove it>
```

### Phase 2 — Pattern analysis

- Does a working example exist elsewhere in the codebase? Read the relevant working path and its contracts. List plausible differences in
  inputs, configuration, dependencies and ordering; do not dismiss a small
  difference without checking whether it can explain the failure.
- Is this an instance of a class of bug (every unguarded null, every unbatched
  query)? Note whether the same root cause lurks in sibling code, so the fix can
  cover it rather than leaving landmines.
- Is there a known pitfall in the framework/library being used? Check issue
  trackers, changelogs, and migration guides for known issues matching the
  symptom.
- Is the bug a symptom of a deeper design issue? If the same type of bug keeps
  recurring in the same area, the architecture may be the root cause, not the
  specific line.

### Phase 3 — Hypothesis and a single fix

- State the hypothesis: "The cause is X; changing Y at the root will fix it
  because Z."
- Test minimally: change **one variable** at a time. If the hypothesis is
  disproven, form a new one — never stack a second fix on top of a failed one.
  If something is not understood, say "I don't understand X" instead of
  papering over it.
- **Write a regression test** when feasible and run it against the original
  behavior. It must fail for the reported cause, not a broken fixture or import.
  This skill can implement the test without a mandatory handoff.
- **Apply one fix, at the root cause.** No "while I'm here" refactoring, no
  bundling unrelated improvements. One change, so you can attribute the result to
  it.
- Fix the violated contract at the boundary responsible for it. A null guard is
  correct when null is a valid input; investigate why a value is null when the
  contract forbids it. Do not eliminate valid states to satisfy a root-cause slogan.
- Check sibling callers that share the cause. Prefer one coherent correction to
  multiple surface patches, without expanding into unrelated repository cleanup.
- If the fix touches multiple files, explain why the change must span them. Multiple files may be necessary to preserve API, schema and caller compatibility;
  file count alone does not identify a symptom patch.

### Phase 4 — Verify it holds

- The new test passes.
- Relevant regression checks still pass; state which neighboring behavior remains
  unverified instead of claiming that passing tests prove every path is safe.
- Inspect command exit status and actual output; report command and concise result.
- Remove temporary diagnostics; review the final diff and any untracked deliverables.
- **Verify in the original reproduction.** Run the exact reproduction from
  Phase 1 and confirm the symptom is gone.
- **Check for new symptoms.** Did the fix introduce any new behaviour? Test the
  paths around the fix, not just the fix itself.

```
Verification:
- Reproduction: <command> → symptom gone ✓
- New test:     <command> → PASS ✓
- Full suite:   <command> → <N passed, 0 failed> ✓
- No regressions: <what was checked>
```

### Post-mortem (prevent recurrence)

After verification, consider prevention proportionate to the impact and recurrence:

- **Could a test have caught this earlier?** What test, at what level? Add it or
  note it as a follow-up.
- **Is there a linter rule or type check that would catch this class of bug?**
  Enable it when within scope and compatible with existing policy; otherwise
  propose it with its benefit and cost.
- **Was the root cause a design issue?** If so, flag it for `better-coding-plan`
  or `better-coding-audit` to address the structural problem.
- **Was the root cause a documentation gap?** If the API was used wrong because
  the docs were unclear, fix the docs.

```
Post-mortem:
  Root cause type:    <null guard | race condition | API misuse | ...>
  Prevention:         <test added | linter rule | doc fix | design follow-up>
  Sibling code at risk: <yes/no — where>
```

---

## When attempts fail

After two unsuccessful corrective attempts, stop stacking patches. Record the
hypotheses tried, observed results and still-unknown boundary. Recheck the
reproduction, compare a working path, and choose a materially different experiment.
Do not abandon progress at a fixed attempt count or repeat the same unexplained tweak.

If context is no longer useful, retain error/reproduction, relevant code pointers,
verified facts and eliminated hypotheses in a short handoff. Resume from actual
source and environment state. Ask only when progress depends on unavailable input,
access or a consequential user decision.

---

## Debugging by bug type

### Test failures

- Read the assertion that failed and the expected vs. actual values.
- Is the test wrong or the code wrong? Don't assume the code is at fault — a
  test that was written to validate a bug is a valid failure.
- Is it a flaky test (timing, shared state, order dependence)? A flaky failure may come from the test, product or environment.
  Localize it before changing expectations. Replace
  arbitrary timeouts/sleeps with condition-based waiting (poll for the
  condition, fail on a generous deadline).
- Is it an environment issue (missing dependency, wrong version, port conflict)?
  Verify the environment before debugging the code.

### Build failures

- Read the full error output, not just the last line.
- Is it a missing dependency, a version conflict, or a syntax error?
- Did a recent change introduce it? `git bisect` the build.
- Is the build environment different from the dev environment? Check for
  environment-specific config.

### Performance regressions

- **Profile before optimizing.** Use a profiler (Chrome DevTools, py-spy,
  `pprof`, `perf`) to find the actual bottleneck, not the imagined one.
- Is the regression correlated with a specific change? Check git history and
  the commit that introduced it.
- Is it a data-size issue (works with 100 records, slow with 100K)? Test with
  realistic data volumes.
- Is it a memory leak (gets slower over time)? Monitor memory usage over a
  sustained run.
- Is it a query regression (new query plan, missing index after schema change)?
  Compare `EXPLAIN` output before and after.

### Production-only bugs

- **Prefer isolated reproduction.** Use representative, sanitized data and
  relevant production configuration without copying credentials or personal data. If you can't reproduce, gather diagnostics from production
  (logs, metrics, traces) and build a local simulation.
- **Check what's different:** environment variables, feature flags, data volume,
  network latency, timezone, locale, concurrent users.
- **Use observability:** structured logs, distributed tracing, metrics dashboards.
  If the system lacks observability, that's a finding for the post-mortem.
- **Rollback if needed.** If the bug was introduced by a recent deployment,
  an authorized rollback or containment action may reduce impact. Check data/schema
  compatibility first; preserve evidence and continue diagnosis afterward.

### Concurrency bugs

- **Control ordering where possible.** A race can occur at ordinary load. Use
  barriers, controlled schedulers, stress tests or safe fault injection to expose
  the ordering; inspect retries and distributed duplicate delivery too.
- **Identify the shared mutable state.** Every race condition involves shared
  state. Find it, then decide: eliminate the sharing (immutable copies),
  protect it (locks, atomics), or avoid the mutation (pure functions).
- **Check the memory model.** Different languages have different guarantees
  (happens-before, memory barriers, volatile). Don't assume sequential
  consistency.
- **Check for deadlocks.** If using locks, verify the lock ordering is consistent
  across all code paths. A lock-order inversion is a deadlock waiting to happen.

### Security bugs

- **Fix the root cause, not the specific exploit.** Patching the one input that
  triggered the vulnerability leaves the hole open for other inputs.
- **Check for variants.** Inspect sibling paths sharing the vulnerable helper or
  trust boundary. Track broader exposure as audit scope instead of assuming one
  local patch proves the whole class absent.
- **Add a regression test** that demonstrates the vulnerability is fixed.
- **Assess impact.** Was the vulnerability exploitable? What data was exposed?
  Record evidence and uncertainty; external disclosure or notification requires
  its own authorization.

---

## Anti-patterns

| Anti-pattern | Why it fails |
|---|---|
| Proposing a fix before tracing data flow | You're guessing; the first "fix" sets a wrong pattern for the rest. |
| Changing several things at once | Can't tell what worked; often introduces a second bug. |
| Hiding the failure with fabricated defaults or weakened tests | The broken contract remains concealed. |
| Skipping reproduction | Can't prove the bug existed or that it's gone. |
| Declaring fixed without running the suite | The fix may have broken three other things. |
| Repeating an unexplained patch | Reassess the boundary and test a different hypothesis. |
| Uncontrolled production experiments | Use isolated reproduction and authorized incident procedures. |
| Optimizing without profiling | You'll optimize the wrong thing; the bottleneck is rarely where you guess. |
| Ignoring flaky tests | A flaky test is a bug. Ignoring it teaches the team to ignore all test failures. |
| Ignoring a recurring or serious failure pattern | Record the prevention action and remaining exposure. |

---

## CI failures and handoff

For a failing build or hosted check, read [references/ci.md](references/ci.md).
Resolve the exact branch/commit/run, compare local and remote environments, and
confirm the completed replacement run covers the corrected commit. Local success,
a retry request or a skipped job is not proof that CI is repaired.

Close with confirmed cause and evidence, corrective change, reproduction and
regression results, and remaining uncertainty. A diagnosis-only request ends with
the explanation and fix direction. A fix request includes implementation and checks.
For recurring structural or security issues, document impact, related paths and
prevention; a written post-mortem alone does not prove all variants are fixed.
