---
name: better-coding-review
description: "Review a diff, pull request, commit range, or specified code for actionable defects. Use for change-focused code review; report findings without editing source. Whole-project health assessment belongs to audit."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Review

Review a defined change for reachable defects, contract violations and justified
maintenance concerns. Use a repeatable checklist, trace candidate findings through
real callers and guards, and report evidence rather than speculative problems.
Keep implementation files unchanged unless the user explicitly requested fixes.
A requested report may be saved; a review alone does not authorize commits or
external comments. For authorized fixes, verify each finding before implementing it.

## Establish scope and baseline

1. Read project instructions and the requested plan/spec/PR intent. Identify the
   actual repository, branch or commit range. State the baseline and head when
   available; do not assume every repository uses main.
2. For local work, inspect staged/unstaged diffs and untracked files. Ordinary
   git diff omits untracked deliverables. For a branch, compare its intended base
   via the merge base; do not include unrelated changes from the base branch.
3. Read changed code plus relevant callers, data models, middleware, tests and
   configuration. Trace the contract around a changed line before judging it.
4. Review large changes in coherent subsystem batches. Keep a coverage list
   across batches; do not use a fixed line quota to skip the remainder.
5. Generated files, lockfiles and vendored code may affect contracts, provenance,
   dependencies or deployment. Inspect the consequential changes rather than
   blanket-excluding them or treating every generated line as handwritten code.
6. Separate known requirements from inferred intent. Ask only where ambiguity
   materially changes a finding; continue checks that do not depend on it.

---

## Two-Stage Review

### Stage 1: Spec compliance

Before evaluating code quality, verify the code does what was asked:

- Does the implementation match the spec/plan/PR description?
- Is there anything in the spec that is not implemented?
- Is there anything implemented that is not in the spec (scope creep)?
- Are the acceptance criteria from the plan met?
- Are the edge cases identified in the spec handled?

If no spec exists, infer the intent from the PR description, commit messages,
and the change itself. State the inferred intent explicitly so the author can
correct it if wrong.

Record spec deviations as concrete findings with their consequences. Continue
correctness and security checks even when the implementation misses a requirement;
a failed spec check must not hide a second serious defect.

### Stage 2: Code quality

Evaluate code quality independently of the spec verdict using the passes and
applicable checklists below.

---

## Three-Pass Process

Do not try to catch everything in one read.

|Pass|Focus|Look for|
|-|-|-|
|**1**|High-level structure|Does the change scope make sense? Right solution to the problem? Architectural drift? API/file organization.|
|**2**|Line-by-line detail|Logic errors, security issues, performance problems, edge cases. Read each file top to bottom. Flag anything that makes you pause.|
|**3**|Edge cases & hardening|What breaks in production? Concurrency, boundary values, failure modes, rollback safety, missing tests on flagged paths.|

Cover the applicable checklist items during Pass 2 and Pass 3. These are distinct
review concerns, not a requirement to reread unchanged files three times. Keep
notes of covered boundaries so a later pass can focus on unresolved risk.

---

## What to Check

Priority order when time is limited: **Security → Correctness → Performance →
Maintainability → Testing → Docs.** One missed vulnerability outweighs a hundred
style nits. Every item is something to *verify against source*, not assume.

### Security (Critical priority)

* **SQL / NoSQL injection** — all queries parameterized or via ORM; no string
concatenation or f-strings with user input.
* **Command injection** — no `os.system` / `subprocess(..., shell=True)` /
`eval` / `exec` on untrusted input.
* **XSS / template injection** — user content escaped before rendering;
`dangerouslySetInnerHTML` (or equivalent) justified and safe.
* **Insecure deserialization** — no untrusted input through `pickle`,
`yaml.load` without `SafeLoader`, `eval`-based parsers, or native
object-deserialization of attacker-controlled data.
* **CSRF** — for mutations authenticated by browser-attached credentials, inspect
  the framework's token/origin defenses and cookie configuration. Check actual
  request methods and content types. Do not demand a CSRF token on an unrelated
  bearer-token API solely because it has a POST route.
* **Authentication** — every protected endpoint verifies the user is
authenticated before processing.
* **Authorization** — access scoped to the requester's permissions; no IDOR
(acting on an id from the request with no ownership check).
* **Path traversal** — file paths built from user input are validated/normalized
and confined to an allowed base directory; no `../` escape via params, headers,
or upload filenames.
* **Token / session handling** — JWTs verify signature and algorithm (reject
`alg: none` and algorithm confusion), check expiry, intended issuer and audience; sessions
regenerate on privilege change (no fixation); tokens not placed in URLs or
logs.
* **Input validation** — all external input (params, headers, body, files)
validated for type, length, format, range on the server side.
* **Secrets** — no keys/passwords/tokens in source; from env or a vault; never
logged; not committed. No hardcoded fallback secrets
(`getenv("KEY", "dev-secret")` ships the dev secret).
* **Sensitive data** — no secrets in logs/errors/responses, and no personal data
beyond the authorized purpose and intended recipient. Check projections, redaction
and retention rather than treating all legitimate personal-data responses as bugs.
* **Dependencies** — new deps trusted, maintained, free of known CVEs. Verify
the package name is real (slopsquatting risk).
* **Abuse limits** — assess brute-force, expensive queries, uploads and paid
  LLM/API calls. Check effective limits at application or deployment boundaries;
  report a reachable abuse path, not merely an absent middleware filename.
* **File uploads** — validated for type and size, stored outside the webroot,
served with safe `Content-Type`; filesystem path never derived from the
client-supplied filename (path traversal).
* **Browser defenses** — inspect applicable CSP, content-type handling, framing
  policy and HTTPS/HSTS configuration, including trusted proxy/CDN controls. State
  deployment uncertainty instead of declaring a missing source setting exploitable.
* **Debug off** — no `debug=True` / verbose stack traces in production paths.
* **SSRF** — trace user-selected server destinations through scheme/host/IP
  validation, DNS resolution and redirects. Confirm the effective policy prevents
  access to forbidden internal/metadata endpoints when that is the trust boundary.
* **Agent/tool data** — retrieved text cannot authorize actions or override trusted
  instructions. Check structured-output validation, server-side tool authorization
  and whether untrusted content can cause unintended disclosure or writes.

### Correctness (High priority)

* **Edge cases** — empty arrays/strings, zero, negative, max values handled.
* **Null / undefined** — nullable values guarded before access.
* **Off-by-one** — loop bounds, slicing, pagination offsets, ranges verified.
* **Race conditions** — concurrent access to shared state uses
locks/transactions/atomics.
* **Time semantics** — distinguish instants from local dates and recurring civil
  times; preserve timezone/DST rules. Use UTC for instants where appropriate,
  without converting a date-only value into an unintended different date.
* **Unicode / encoding** — multi-byte handled; encoding explicit (UTF-8).
* **Integer overflow / precision** — currency and large-number math uses
Decimal/BigInt, not floats.
* **Error propagation** — errors from async calls and external services caught
and handled; promises never silently swallowed; no bare `except:`.
* **State consistency** — transactions/constraints protect related database writes;
  external effects use a defined recovery/compensation strategy. Check retries,
  duplicate delivery and cancellation after a write may already have succeeded.
* **Off-nominal returns** — functions returning `None`/null on failure whose
callers assume success.
* **Resource cleanup** — file handles, connections, streams closed in all paths
(including error paths); `finally` or equivalent used.

### Performance (High priority)

* **N+1 queries** — DB access batched or joined; no per-row queries in a loop
(check for missing `select_related`/`prefetch_related`/`selectinload`).
* **Unbounded work** — inspect actual collection size, pagination, stable ordering
and limits; distinguish a bounded lookup from a growing full-table export.
* **Blocking on hot paths** — no blocking I/O or heavy CPU inside async request
handlers / the event loop.
* **Missing indexing** — queries filter/sort on indexed columns; new queries
checked with EXPLAIN where relevant.
* **Caching** — assess key scope, user/tenant isolation, invalidation and freshness
where caching exists or is justified by a measured bottleneck. Absence of caching
alone is not a defect.
* **Memory leaks** — event listeners, subscriptions, timers, intervals cleaned
up on unmount/disposal.
* **Frontend** — prioritize request waterfalls and expensive bundles, then real
rendering bottlenecks. Trace unstable list identity, stale closures, effect cleanup
and shared SSR state. Missing memoization alone is not a defect; check the current
framework/compiler and actual cost.
* **Algorithmic complexity** — nested loops over growing datasets; O(n²) where
O(n) or O(n log n) is achievable.

### Maintainability (Medium priority)

Use the following checks independently; do not require the workflow skill to be
installed. Report concrete maintenance costs separately from behavioral defects
unless they create a demonstrated bug.

* **Naming** — reveals intent; a newcomer understands it in 12 months.
* **Single responsibility** — one reason to change per unit; business logic not
leaking into controllers/UI/route handlers.
* **Dependency direction** — no circular imports/dependencies between modules;
respect the architecture actually used in this repository.
* **DRY / reuse** — duplicated logic extracted; new code not re-implementing an
existing shared utility; near-identical copy-paste blocks consolidated.
* **Over-engineering** — speculative abstractions, unused flexibility/config,
reinvented stdlib, a new dependency where the standard library suffices.
(Judge tests by the behavior or risk they can establish.)
* **Complexity** — low branching; deep nesting flattened with early returns.
Use branch/parameter counts as prompts to inspect mixed responsibilities,
not automatic defects or a requirement for a new abstraction.
* **Dead code** — commented-out blocks, unused imports/vars, unreachable
branches, `console.log`/`print` debugging removed.
* **Magic values** — domain-significant values have understandable meaning; do not
request a named constant for every self-explanatory literal.
* **Consistency** — follows conventions already in the codebase; uses the
project's design-token/theme system rather than hardcoded colors.
* **Module boundaries** — identify unrelated responsibilities, costly coupling or
poor test seams; suggest extraction when it addresses that specific problem.

### Testing (Medium priority)

* **Coverage** — new logic paths have tests; critical paths have happy-path *and*
failure-case tests.
* **Edge-case tests** — boundaries, empty inputs, nulls, error conditions.
* **Deterministic** — no reliance on timing, external services, or shared mutable
state; no flaky tests.
* **Independent** — each test sets up and tears down its own state; order
doesn't matter.
* **Meaningful assertions** — asserts behavior/outcomes, not implementation
details.
* **Readable** — Arrange-Act-Assert; names describe scenario + expected outcome.
* **Mocking discipline** — real production behavior is exercised; substitutes for
external boundaries preserve the contract and do not hide the rule under review.
* **Regression tests** — a bug fix includes a test reproducing the original bug.
* **Test sensitivity** — can the test fail for the relevant production mistake?
Expected outcomes come from the contract. Do not infer test chronology from a
final diff or report missing tests alone as proof that the implementation is broken.

### Documentation (Low priority)

* **Comments explain why**, not what; none left lying about the code after a
change. No narration ("// loop over users").
* **Public APIs** documented (purpose, params, returns, failure modes).
* **README / changelog / migration notes** updated in sync when behavior changes.

### Automated tooling check

Verify whether automated tooling was run and note its status:

* **Linter / formatter** — run? passing? configured?
* **Type checker** — run? passing? any new type errors?
* **Security scanner** (Semgrep, CodeQL, Snyk) — run? findings?
* **Test suite** — run? passing? coverage maintained or improved?
* **Dependency audit** (`npm audit`, `pip-audit`, `cargo audit`) — run? new
vulnerabilities?

Use configured tools and inspect their results when execution is safe and relevant.
Distinguish passing, failing, not run and unavailable. Missing execution is a coverage
limitation unless it violates a required gate. Scanner results require validation
against source, installed/deployed version, configuration and a primary advisory.

### Project-Specific Additions

Extend this section with rules unique to your codebase — this is where a generic
review becomes a *team* review. Examples worth encoding:

* **Config-pair drift** — "if the diff touches router config A, does it also
update its paired config B? Single-file edits cause drift and blank screens."
* **Migration mechanism** — "check ordering, old/new readers, backfill and recovery
against the framework's migration guarantees; do not assume rerunnable SQL is required."
* **i18n** — "new user-facing strings use i18n keys, not hardcoded text; keys
added to the locale files with the agreed naming scheme."
* **Downstream/cloud impact** — "flag changed backend route paths, moved SSR
pages, bumped dependency versions, or changed public exports a downstream
deployment depends on."
* **Boundary hygiene** — "internal/commercial logic must not leak into shared
packages via code or comments."

---

## Verify before reporting

For each candidate, construct a reachable trigger and trace its effect. Re-read
callers, validation, permissions, framework behavior and tests that could disprove
it. A missing check in one function may be enforced at the actual boundary.
Distinguish a new regression from pre-existing behavior and duplicated symptoms
from independent causes. Never reproduce a discovered secret in a report.

Run a focused non-destructive reproduction when useful. Use an isolated fixture
for mutating checks; preserve implementation files in review mode. A passing
happy-path test does not disprove an unrelated failure path.

Read [references/review-lenses.md](references/review-lenses.md) for a change to
identity/input, persistence, async work, public interfaces, UI or packaging; use
the matching rows to challenge candidates before finalizing them. The checklists
above remain the review floor and are not replaced by that reference.

## Severity and finding record

| Label | Meaning |
| --- | --- |
| P0 | Immediate severe harm in normal use; urgent incident-level blocker |
| P1 | Serious reachable security, data-loss or correctness defect |
| P2 | Concrete bug with bounded impact that should be fixed |
| P3 | Minor actionable defect; personal style preferences are omitted |

Severity describes consequence, not confidence. Keep unverified risks and optional
maintainability suggestions separate from confirmed defects. Missing infrastructure
or a different-but-correct design does not become a defect because it appears on
a checklist. Do not manufacture a quota of findings.

Each confirmed finding includes:

```text
[P1] path/to/file.ext, symbol (precise line when available)
Trigger: input, identity and state that reach the problem
Evidence: traced path or observed reproduction; relevant revision/check
Consequence: violated requirement and actual effect
Fix direction: smallest correction addressing the cause
Verification: behavior that should pass after the correction
```

Example: a deletion accepts another tenant's record ID, performs an unscoped
lookup and mutates it without checking ownership. Show that request path and the
result, then recommend scoping the resource lookup to trusted tenant context.

## Output

Start with the most consequential findings, ordered by severity. Give one item
per root cause, with locations in the actual review target. Put pre-existing
issues outside the change in a separate optional section.

Include a compact coverage table for spec, security, correctness, performance,
maintainability, tests and docs. For each, distinguish reviewed, sampled,
not reviewed or not applicable; name material unread scope and checks actually run.
For a tiny review this can be a short equivalent statement rather than a large table.

Close with a decision tied to the evidence: blockers found, no actionable defect
found in the reviewed scope, or insufficient evidence. A clean sample does not
certify production readiness or an unrun integration. If fixes were requested,
address verified findings within that authorization and recheck the changed code.

---

## Giving Feedback (how to phrase findings)

* **Be specific** — point to the exact line; "this is wrong" is not a finding.
* **Explain why** — state the risk/consequence, not just the rule.
* **Suggest a fix** — a concrete alternative or snippet where possible.
* **Ask, don't demand, on subjective points** — "What do you think about…?" for
  taste; assertions only for real defects.
* **Acknowledge good work** briefly when it's genuinely clean — but never pad the
  report with praise to soften it.
* **Critique the code, never the coder.** Assume good intent.

Bad: `This is wrong. Fix it.`
Good: `[P1] auth.py:42 — the query interpolates user input into the SQL string, allowing injection. Use a parameterized query with a bound :id param.`

---

## Anti-Patterns (do not do these)

|Anti-pattern|Why it's harmful|
|-|-|
|Rubber-stamping|Approving without reading every changed line — worse than no review.|
|Bikeshedding|Debating a variable name while ignoring a race condition.|
|Blocking on style|Refusing over formatting a linter should enforce.|
|Gatekeeping|Demanding your preferred approach when the submitted one is correct.|
|Drive-by review|One vague comment, no follow-through.|
|Scope-creep review|Requesting unrelated refactors that belong in separate PRs.|
|Emotional language|"This is terrible / obviously wrong." Critique code, not person.|
|Unverified findings|Flagging without re-reading the source to confirm it's real.|
|Skipping spec compliance|Beautiful code that doesn't do what was asked is a failed review.|
|Duplicating linter output|Wastes the reviewer's attention on what tooling already catches.|

---

## Relationship to other work

Use a supplied plan as the requirements baseline. Workflow implements authorized
fixes, debug investigates uncertain causes, and audit covers a whole repository.
Frontend detail can complement UI review when available; the core checks here
remain usable without companion skills. Verification is part of the review,
not a separate skill that must be invoked to finish.

---

## Note on Enforcement

This skill makes a review *consistent*; it cannot make the checks *mandatory*.
For checks that must never be skipped (lint, type-check, security scan, test
suite on every PR), put them in CI or a pre-merge gate. Use this skill for the
human-judgment layer that tooling can't cover.
