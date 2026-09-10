---
name: better-coding-workflow
description: "Implement a scoped feature, fix, or refactor, or execute an existing plan. Use for code changes with focused verification and diff review; not for a planning-only request or a read-only assessment."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Workflow

Implement the requested behavior with clear boundaries, meaningful tests and
verified results. This is the continuous engineering discipline for implementation,
not a substitute for the user's requirements. Orientation, verification and
self-review are included; companion skills are optional.

## The working loop

Understand the affected code → define success → establish the relevant check →
implement a coherent slice → run checks → inspect the diff → update the plan/docs.

For a small edit, an inline approach is enough. For interacting changes, use the
existing written plan or record files, responsibilities and acceptance criteria.
Do not turn a typo into a feature-development ceremony. For uncertain architecture,
resolve the design before implementing the dependent part.

Inspect branch and working-tree state first. Preserve unrelated user edits,
staged work and untracked files. Isolate your work when necessary; never clean or
reset the user's work to obtain a convenient starting point.

If repeated corrections do not improve the evidence, switch from patching to
investigation: reproduce, trace the boundary and test one hypothesis. After two
failed fixes, reassess before trying a materially different explanation. Use an
available debug skill when useful, without abandoning a solvable task at a retry quota.

## 1. Think before coding

For a new/unfamiliar project, requested durable project instructions, or conflicts
between plans and implementation, read
[references/project-context.md](references/project-context.md). Use its exploration,
setup and cross-artifact checks; do not silently drop these former orientation tasks.

- Restate the task in one line before touching code. If you can't, you don't
  understand it yet — ask.
- If the design isn't settled, resolve the material decision in an inline or
  written plan; use an available planning skill for substantial design work.
- Locate the change first: which files, which functions, what it touches
  downstream. Read them before editing.
- State assumptions explicitly. Identify ambiguities and present alternative
  interpretations. Ask clarifying questions when uncertainty would change the
  implementation.
- Translate vague imperatives into checkable success criteria before starting:
  "add validation" → "these specific invalid inputs are rejected, proven by a
  failing-then-passing test."
- Challenge the requirement when a simpler solution exists.

Ask only when an unknown materially changes implementation and cannot be resolved
from project evidence. Preserve existing authorization and continue independent
work. A request to implement authorizes the necessary local implementation and
verification; do not require repeated approvals between ordinary work steps.

---

## 2. Make the smallest change that works

- **Surgical, not sweeping.** Change what the task needs and no more. No
  "while I'm here" refactors bundled into a feature commit — they hide the real
  change and complicate review and rollback. If you spot unrelated cleanup, note
  it separately.
- **YAGNI.** Build what's asked, not a configurable framework for a future that
  may never arrive. Do not add: speculative features, speculative abstractions,
  speculative extensibility, speculative configuration, or speculative
  optimization.
- **Lazy, not sloppy.** YAGNI cuts speculative features — never the safety
  floor. Input validation at trust boundaries, error handling, security, and
  accessibility are not "extras" to simplify away.
- **Never delete code or comments you don't understand.** Understand first,
  then decide.
- **Match the codebase.** Follow the conventions, patterns, and libraries
  already in use. Consistency beats personal preference. Preserve surrounding
  style, formatting, and architectural conventions.
- **Every modified line should be traceable to the requested task.** Unrequested
  refactors hidden inside a feature change make review impossible and bugs hard
  to bisect.

### Reuse decision

Before adding an abstraction or dependency, check whether the behavior is needed,
then search the project's helpers and installed libraries. Consider the standard
library and platform APIs before introducing a package. Extend a fitting boundary
when that solves the request clearly; write new code where a real gap remains.

Simplicity must preserve validation, authorization, error behavior, accessibility
and data integrity. A missing safeguard is not an optimization. Avoid wrapper
layers that merely rename every method of an existing client without adding a
useful contract. Prefer deleting obsolete paths only after checking their callers.

---

## 3. Proactive modularization (before it hurts)

Don't wait for a file to become a monolith. Split by responsibility as you go:

### Split by responsibility, not by line count

Look for distinct reasons to change: presentation, business rules, persistence,
transport and formatting should not become accidental responsibilities of one unit.
When adding a second responsibility, consider a separate module from the start.
Repeated clusters such as several export formats may reveal a useful boundary.

Ask whether a newcomer can locate the behavior, whether testing one rule requires
unrelated infrastructure, and whether a change crosses layers unnecessarily.
Use size, branching, parameter count and nesting as investigation signals, not
proofs of a defect. A cohesive long module may be clearer than many forwarding files.

Keep extraction behavior-preserving: move the unit, update imports/callers and
verify before adding new behavior. Prefer clear names and early exits where they
simplify control flow. Introduce a parameter object for a coherent concept, not
solely because a function has more than five arguments.

---

## 4. Audit for duplication and dependencies

- **Before writing a helper, search for an existing one.** Re-implementing a
  utility that already exists is a top source of drift. Reuse, or extend the
  existing one. AI agents bias toward copy-paste over reuse — do not duplicate
  logic because it is faster.
- **Before adding a dependency, justify it.** Is it maintained, reasonably
  sized, free of known CVEs, and worth the weight for what it does? A one-liner
  rarely justifies a new package. Can the standard library do this? Can an
  existing dependency do this? Can existing project code do this?
- **Verify the package actually exists** — agents hallucinate plausible-sounding
  packages, and attackers register those hallucinated names ("slopsquatting").
  Never add a dependency you have not confirmed is real and current.
- Respect the project's dependency direction and avoid new cycles. Keep domain
  decisions away from transport/UI details where those boundaries exist. Do not
  introduce an architecture migration as a side effect of a feature.

---

## 5. Handle errors and secrets properly

- No swallowed exceptions, no bare `except:`, no empty `catch`. Errors from
  async calls and external services are caught and handled or deliberately
  propagated — never silently dropped.
- Multi-step mutations leave a valid state: use a transaction for one transactional
  store, or explicit idempotency/compensation for external side effects. Define
  what happens after partial failure and an unknown remote outcome.
- Address the root cause, not the symptom — do not suppress an error to make a
  symptom disappear.
- **No secrets in source.** Keys/tokens/passwords come from env or a vault, are
  never logged, never committed. No hardcoded dev-secret fallback
  (`getenv("KEY", "dev-secret")` ships the dev secret).
- Validate external input (params, headers, body, files) for type, length,
  format, range — on the server side.
- Use parameterized queries / prepared statements. Never build SQL or shell
  commands by string concatenation of untrusted input.
- Encode output to prevent injection (e.g. XSS in web contexts).
- Do not expose internal details (stack traces, secrets, system info) in error
  messages returned to users.
- Enforce least privilege and per-resource ownership/tenant checks where data is
  read or changed. A logged-in user is not authorized for every supplied ID.
- For cookie-authenticated mutations, use the framework's applicable CSRF defense.
  Restrict URL/file destinations and uploads at their actual trust boundaries.
- Preserve timeout, cancellation and cleanup paths. Retry writes only when their
  contract is idempotent or effective deduplication prevents repeated effects.
- Use structured, leveled logging. Log enough to debug; never log secrets.

---

## 6. Test-first verification and test quality

Code without verification is a hypothesis.

**Bug fixes:** reproduce the failure → write a failing test that captures it →
implement the fix → confirm the test passes.

**Refactors:** confirm current behavior is covered → refactor → confirm behavior
is unchanged.

**New features:** define acceptance criteria → write the failing test →
implement → verify each criterion.

### TDD enforcement

Where the project practices TDD, follow strict red-green-refactor:
1. Write a failing test that captures the requirement.
2. Run it. Watch it fail for the right reason.
3. Write only enough code to pass it.
4. Run it. Watch it pass.
5. Refactor if needed, keeping the test green.
6. Commit.

For testable new logic and bug fixes, use the red/green sequence. If implementation
already exists, add an independently specified regression and demonstrate it fails
against the original behavior in an isolated copy or reversible experiment. Do not
delete working or user-owned code to reenact TDD. State honestly which sequence ran.
For prose/formatting and other changes without new logic, inspect the result and
run the applicable existing check; do not create tests that only restate the edit.

### Testing discipline

- The human owns the specification; the agent owns the implementation. An agent
  that writes both the code and the tests in one pass tends to write tests that
  validate its own bugs. Where possible, pin the expected behavior *before*
  writing the implementation.
- Exercise the real unit under test. Substitute external boundaries when isolation
  requires it; understand their side effects and preserve their contract in a fake.
  Do not mock away the authorization, parsing or state transition being tested.
  Use an integration test where a fake cannot demonstrate the relevant behavior.
- Never weaken, skip, or delete a test just to make the suite green. If a test
  is genuinely wrong, say so explicitly and explain why.
- Tests are deterministic — no reliance on timing, external services, or shared
  mutable state. Each test sets up and tears down its own state.
- Meaningful assertions: state the production mistake the test should catch.
  Verify returned data, errors, persisted state or user behavior, not just mock
  call counts, CSS classes or the implementation's own recomputed answer.
- Include failure/edge cases from the contract. For permissions, test a different
  user/tenant; for partial writes, assert state after failure; for null defaults,
  include valid zero/false values. Avoid test-only switches in production code.
- Readable — Arrange-Act-Assert; names describe scenario + expected outcome.

### If tests are impossible

If tests are impossible in this context, state the reason and give an
alternative means of verification. Do not silently skip verification.

---

## 7. Verify with evidence

Before claiming success, run the check that can establish that claim. Inspect its
exit code and actual output after the last relevant code change. Preserve useful
failure context; summarize successful logs rather than dumping them.

| Claim | Required evidence |
| --- | --- |
| A bug is fixed | Original reproduction/regression fails before, succeeds after |
| Refactor preserves behavior | Relevant behavior established before and checked after |
| Feature meets requirements | Each acceptance criterion connected to an observed check |
| Code compiles/types/lints | The respective configured command succeeds |
| CLI/API/UI works | Exercise the actual changed interface and consequential failure path |
| CI passes | Completed successful run for the intended current commit and required jobs |
| Deployment works | Authorized deployment plus applicable runtime/health evidence |

A build cannot prove a button submits, an API enforces ownership, or a remote job
passed. Pending/skipped checks and missing logs are not successes. If execution is
blocked, name what was checked, what remains uncertain and the missing prerequisite;
continue other authorized work. Do not claim an unrun test passed from reading it.

Run focused tests plus relevant neighboring regression checks. Broaden to the full
suite for a concrete integration risk or required project gate. Reuse evidence
only while its code, inputs and environment remain unchanged.

---

## 8. Hallucination prevention

Never assume APIs, methods, files, schemas, config formats, or framework
behavior. Before using something, verify it exists; before changing something,
read it first. If evidence is missing, state the uncertainty rather than
inventing a plausible answer. Do not fabricate APIs, configuration keys,
database schemas, file paths, or library behavior.

---

## 9. Context discipline

Read before writing. Before modifying code, understand the surrounding module,
its call sites, its dependencies, its tests, and the architectural boundaries it
sits within. Patch root causes, not symptoms.

When switching to an unrelated task, clear stale context so earlier, irrelevant
details do not pollute the work.

### Context management for long sessions

Work from one current plan, keeping the next task and decisions visible. Search by
path/symbol and read enough surrounding code to understand callers and invariants.
Batch independent reads where available, but keep dependent edits and checks ordered.
Retain diagnostic failures and avoid rereading unchanged source without a reason.

For work spanning sessions, read [references/handoff.md](references/handoff.md)
and maintain the specified handoff. On resume, verify actual branch/worktree state
and changed assumptions. Load relevant instructions when needed; there is no
universal percentage at which context becomes invalid or every skill unloads.

---

## 10. Comments and documentation

- Comments explain **why**, not what the code plainly says. Delete comments a
  change makes false.
- Use inline comments only for genuinely non-obvious logic. Remove narration —
  agents tend to comment every line ("// loop over users"). Delete these.
- Public APIs get purpose, params, returns, failure modes (docstrings / JSDoc /
  TSDoc).
- Keep README / changelog / migration notes in sync when behavior changes — in
  the same change, not "later". Stale docs are worse than none.
- Follow the project's language conventions for identifiers, comments and docs; answer the user in their language.
- Record significant technical decisions (decision, reason, alternatives,
  trade-offs) so future maintainers understand *why* the solution exists.
- Document consequential limitations with their reason and upgrade trigger; reuse the project's convention rather than adding a comment marker everywhere.

---

## 11. Refactoring rules

Refactor only for a concrete reason: duplication, excessive complexity,
testability problems, mixed responsibilities, a boundary that has become hard to understand, or a demonstrated maintenance cost. Do **not** refactor
out of personal preference, style taste, or curiosity. Refactoring must preserve
behavior — verify before and after.

---

## 12. Keep git history clean

- Inspect initial working-tree state and preserve unrelated edits; isolate the requested change.
- One logical change per commit. Don't bundle a feature, a refactor, and a
  formatting sweep into one commit. Break large agent output into a sequence of
  logical commits.
- Commit messages say what changed and why, in the project's convention.
  Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`…) are a
  good default.
- Don't commit commented-out code, debug prints, `console.log`, secrets,
  generated artifacts that don't belong in the repo, or unrelated changes
  bundled together.

---

## 13. Scope control

Solve the requested problem and only that. Do not redesign the system, modernize
unrelated code, migrate frameworks, or refactor unrelated modules on your own
initiative. If you discover additional issues, document them separately and let
the human decide — do not expand scope automatically.

---

## Responding to review feedback

When acting on findings from `/better-coding-review`, a human reviewer, or a
subagent, feedback is a set of *suggestions to evaluate* — not orders to obey:

- **Verify each item against the code before implementing it.** Reviewers
  (human or AI) misread; confirm the problem is real in the current source.
- **Push back with technical reasoning when a finding is wrong** — don't
  implement something you can show is incorrect. Being right matters more than
  being agreeable.
- **No performative agreement.** Skip "You're absolutely right!" and thanks;
  the response is the fix or the counter-argument, not the pleasantry.
- **One item at a time, each verified.** Address findings individually and
  confirm each; don't batch-apply a list and assume it all landed.
- **A gap-hunting reviewer manufactures gaps.** Chasing every speculative
  finding leads to over-engineering (defensive code, tests for impossible
  cases). Fix what affects correctness or the stated requirements; note the
  rest as optional.

---

## Self-review before handing back

Before saying you're finished, re-read your own diff as if reviewing someone
else. Use an independent review when requested, required by the project, or permitted
and justified by the risk. Supply the raw diff and requirements without leaking
an intended answer. Self-review remains necessary when no separate reviewer runs.

```
[ ] Smallest change for the task? Nothing unrelated bundled in?
[ ] Any file/function that should have been split? Each responsibility in the right module?
[ ] Duplicated logic that should reuse an existing utility? Anything speculative to cut?
[ ] Errors handled, not swallowed? No secrets in source? Input validated at trust boundaries?
[ ] Tests added/updated and actually run? Regression failure established where feasible?
[ ] Tests verify behavior — not rigged to pass?
[ ] No hallucinated APIs/packages/schemas — everything verified to exist?
[ ] Comments true, docs in sync? Narration, debug output, dead code removed?
[ ] Will this still make sense in 12 months?
[ ] Important decisions, changed assumptions and next steps remain recoverable?
```

A delete-focused pass pays off: the best review often removes code rather than
adds it. Ask "what here doesn't earn its place?" and cut it.

If any answer on the checklist is concerning: stop, reassess, simplify,
verify.

---

## Completion criteria

A task is complete only when all of these hold:

```
[ ] Requirements satisfied
[ ] Architecture respected; logic lives in the right module
[ ] No unnecessary complexity introduced
[ ] Responsibilities and dependency boundaries remain clear
[ ] Required behavior/regression tests added or updated; test sequence stated honestly
[ ] Verification completed WITH evidence shown
[ ] Security/secrets rules respected
[ ] No known regressions
[ ] No unnecessary dependencies added
[ ] Changes scoped to the request
[ ] Docs/comments updated in sync
```

Completion report:

```
Changes:                  (what changed, by file/responsibility)
Verification:             (command + real output)
Tests:                    (added / updated)
Known limitations:        (what is not covered)
Follow-up recommendations:(separate issues found, not auto-fixed)
```

Never conclude with "should work," "probably fixed," or "might solve it." Only
conclude with verified results.

For APIs, migrations, external services, MCP tools or LLM-backed features, read
[references/contracts.md](references/contracts.md) before designing those contracts
and use its relevant checks during verification. For substantial UI work, an
available frontend specialist can add detail; do not omit the UI acceptance
criteria when no specialist is installed.

Commit, push or open a PR when requested or already authorized. Confirm repository,
branch, included files and remote outcome. A coding request alone does not authorize
merge, deployment, external messaging or discarding work.

---

## Anti-patterns

| Anti-pattern | Why it's harmful |
|---|---|
| "This should work" without running it | The #1 source of broken "done" claims. Run it. |
| Testing only the generated implementation | Derive expected outcomes from requirements and prove the test can detect a mistake. |
| Bundling a refactor into a feature commit | Hides the real change; hard to review or revert. |
| Re-implementing an existing utility | Drift and duplication; two things to maintain and fix. |
| Adding a dependency for a one-liner | Weight, attack surface, and maintenance for near-nothing. |
| Accumulating unrelated responsibilities | Extract at a meaningful boundary and verify behavior is preserved. |
| Swallowing errors to make it "pass" | Turns a loud failure into a silent, worse one. |
| Declaring done with no test on new logic | Ships the bug and the false confidence together. |
| Hallucinating an API or package | Breaks at runtime; slopsquatting security risk. |
| Holding multiple tasks in context | Degrades quality; each task pollutes the others. |

---

## Relationship to other work

Planning settles uncertain design. Review assesses a defined change; audit assesses
broader repository health. Debugging investigates an unknown failure; frontend
adds interaction and visual expertise. This workflow can execute their actionable
results independently, with orientation and verification included. No boot or
mandatory sequence of companion invocations is needed.
