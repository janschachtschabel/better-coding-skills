---
name: better-coding-audit
description: "Assess a whole repository or subsystem for concrete risks and improvement priorities. Use for codebase audits, production-readiness assessments or repeat audits; not for an ordinary PR diff review."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Audit

Assess a repository or subsystem across architecture, security, correctness and
operational quality. Produce findings with evidence, a technical-debt assessment
and a repair roadmap that supports real decisions. A full audit requires broad
inspection and deeper investigation of high-risk paths; do not replace it with a
short list of generic recommendations.

Keep application code unchanged. Save a report when requested or required by the
project's reporting convention; do not commit, publish findings or implement fixes
without authorization. Record revision, scope, environment and deployment assumptions.

## Roles you audit from

Apply these distinct professional lenses. They are review perspectives, not a
claim that separate specialists or subagents actually reviewed the repository:

* **Software Architect** — structure, boundaries, coupling, dependency direction.
* **Security Auditor** — the full threat surface (see dimension 2).
* **Performance Engineer** — hot paths, queries, memory, scalability.
* **Database Engineer** — schema, queries, integrity, migrations.
* **API Designer** — contract, status codes, versioning, resilience.
* **Frontend/UX Engineer** — rendering, state, accessibility, UX consistency.
* **QA / Test Engineer** — coverage, determinism, meaningful assertions.
* **DevOps Engineer** — build, config, logging, monitoring, recovery.
* **Dependency Manager** — supply chain, version health, license compliance.

Your job is **not** to explain how the code works or to praise what functions.
Report only concrete, defensible problems and their fixes.

---

## Method (do this before reporting anything)

1. **Map the project.** Read the directory tree, entry points, build/config
   files, and dependency manifests. State the stack and the app's apparent
   purpose in two or three sentences.
2. **Understand the architecture.** Identify the layers/modules, how data flows,
   and where the boundaries are. Note the dependency graph at a high level.
3. **Read broadly, then deeply.** Skim every significant module to build the map;
   then read the high-risk areas (auth, data access, request handling, money,
   external I/O) line by line.
4. **Check the constitution.** Read applicable `CLAUDE.md`/`AGENTS.md`, README, ADRs, and
   any architecture docs. Do the stated principles match the actual code? Explain the effect of meaningful drift between documented and actual architecture;
   distinguish outdated documentation from a defect in behavior.
5. **Inspect configured checks.** Run relevant available tools in a safe environment
   and combine their evidence with manual reading — JS/TS: `npm audit`, `knip`, `madge`, `depcheck`; Python:
   `pip-audit`, `ruff`, `vulture`; Rust: `cargo audit`; Go: `govulncheck`,
   `staticcheck`; plus Semgrep/CodeQL where configured. Inspect commands before execution; do not install a scanner fleet, change
   lockfiles or probe production simply to produce an audit. Scanner output is a
   lead to validate against source, version, reachability and configuration.
6. **Only then assess** against the dimensions below.

Right-size the depth and state which level was used: **Quick** (security,
correctness, architecture only), **Standard** (all 12 dimensions), **Deep**
(Standard plus line-by-line reading of every high-risk module).

Discipline throughout:

* **Do not guess. Make no assumptions. Report only problems you can point to in
  the source.** If something looks wrong but you can't confirm it, mark it
  explicitly as "needs verification", don't state it as fact.
* Verify each finding by re-reading the actual code around it.
* If the codebase is too large to audit fully in one session (~50k+ LOC),
  audit module by module — via parallel subagents if the agent supports them,
  merging findings afterwards. Otherwise audit the highest-risk areas first
  and list what remains uncovered.

---

## Audit Dimensions

For Standard/Deep audits, cover each applicable dimension below. Record inspected
paths/flows and status: reviewed, sampled, not reviewed or not applicable. Explain
skips and evidence limits. These checklists define the baseline scope, not a quota
of defects. Use numerical scores only in the scoring mode described below.

### 1. Architecture

Wrong responsibilities, god classes/modules, tight coupling, missing
modularization, circular dependencies, dependency direction compared with the project's design, business logic leaking
across established boundaries. Use file size and branching to investigate actual
responsibility/coupling problems, not as automatic findings. Module boundaries
aligned with domain boundaries. Separation of concerns across layers.

Inspect change history where useful to locate recurring maintenance friction.
Check whether understanding one domain concept requires following many thin wrappers,
and whether a coherent public interface could own that complexity. Favor demonstrated
change/test costs over theoretical redesign; respect existing ADRs and terminology.

### 2. Security (audit hardest here)

Injection (SQL/NoSQL/command/template), XSS, CSRF, path traversal, insecure
deserialization. Authentication, authorization/role checks, IDOR. JWT handling
(signature, permitted algorithm, expiry, issuer and audience), session handling
(fixation, rotation), token/API-key/secret storage, password storage (hashing
algorithm + salt), sensitive data in logs/errors/responses, security headers,
rate limiting, dependency CVEs. SSRF. File upload safety. Debug mode in
production. Input validation at all trust boundaries. Least-privilege
principles applied. For browser-attached authentication, trace the applicable CSRF
and cookie defenses; do not require CSRF tokens for unrelated auth mechanisms.
For SSRF, follow URL validation through DNS and redirects to the actual destination.
For uploads, check server-side size/content limits, filenames, storage and serving.
For agent/LLM tools, trace untrusted instructions, structured-output validation and
server-side authorization; tool annotations alone are not access controls.

### 3. Logic & Correctness

Dead/unreachable code, duplicated logic, wrong conditions, off-by-one, race
conditions, infinite loops, unhandled edge cases (null/empty/boundary/malformed),
error propagation and swallowed exceptions. Resource cleanup in all paths.
Instant/date-only/recurrence semantics, timezone and DST handling. Unicode/encoding issues. Integer overflow/precision in
financial calculations.

### 4. Database

N+1 queries, missing indexes, unnecessary joins, missing constraints/foreign
keys, missing transactions around multi-step mutations, data-loss risks,
migration ordering, compatibility between old/new readers, backfill and safe recovery. Schema normalization appropriateness.
Query performance (EXPLAIN analysis where feasible). Connection pool sizing.
ORM usage patterns (lazy loading traps, cartesian products). Distinguish database
transactions from external effects that require idempotency or compensation.
Test the actual migration mechanism rather than requiring every migration to rerun.

### 5. Performance

Unnecessary loops, repeated loading of the same data, avoidable API calls,
memory footprint / large objects, blocking work on hot paths, render loops
(frontend), caching strategy appropriateness. Algorithmic complexity on growing
datasets. Unbounded queries. Missing pagination. Synchronous I/O in async
contexts. Large bundle sizes (frontend).

### 6. API

REST (or chosen paradigm) conformance, correct status codes, consistent error
shape, timeouts, retries/idempotency, versioning, contract stability. Input
validation at external inputs. Authentication/authorization on protected routes,
with deliberate public-route boundaries.
Rate limiting. API documentation accuracy. Backward compatibility. GraphQL
query complexity limits (if applicable).

### 7. Frontend / UX

Unnecessary re-renders, state-management coherence, memory leaks (uncleaned
listeners/timers), accessibility (WCAG basics), responsive issues, UX
inconsistencies. Use an available frontend specialist for depth without omitting the baseline UI checks.
Bundle size, lazy loading, layout shift, perceived performance. Design system
consistency. Actual data flows, external fonts/assets/embeds, retention and consent requirements;
do not infer blanket legal compliance from repository code.

### 8. Testing

Missing tests on critical paths, uncovered edge cases, coverage gaps,
integration-test presence, mocking discipline, flaky/non-deterministic tests.
Test pyramid balance (unit vs integration vs e2e). Test execution speed. Coverage
of error paths, not just happy paths. Test data management. Whether tests
validate behavior or implementation details.

### 9. Maintainability

Readability, naming, comment quality (why not what), magic numbers, duplicate
code, branching, function length and parameter groups as signals to inspect actual
maintenance cost, consistency with existing conventions. File size distribution.
Module coupling. Onboarding difficulty (can a new developer locate a feature and its tests from the documented structure?). Documentation accuracy (does the README match reality?).

### 10. Dependencies & Supply Chain

Dependency count and health. Outdated packages. Known CVEs in the dependency
tree. Unused dependencies. Duplicate dependencies (different versions of the same
package). License compatibility. Transitive dependency risk. Dependency lockfile
present and committed. Build-time vs runtime dependency separation. Package
provenance and integrity (checksums, signatures).

### 11. Documentation

README accuracy and completeness. API documentation (OpenAPI/Swagger) matches
actual endpoints. Architecture decision records (ADRs) present and current.
Code comments quality (why, not what). Changelog or release notes. Setup/deploy
instructions runnable. Environment variable documentation. Contributing guide.
Documentation drift (docs that describe code that no longer exists or works
differently).

### 12. Deployment & Ops

Docker/build hygiene, environment/config management (no secrets in images or
repo), logging quality, monitoring/observability, backup and recovery,
health checks. CI/CD pipeline presence and quality. Infrastructure as code.
Deployment rollback capability. Secret management (vault, sealed secrets).
Log aggregation and searchability. Alerting on critical failures. Uptime
monitoring. Error tracking (Sentry, Rollbar, etc.).

---

## Scoring mode and readiness

Default to a qualitative conclusion with explicit blockers and coverage. If the
user or project requests scores, retain a consistent rubric across repeat audits.
An optional 0–100 rubric is: 90–100 strong with minor gaps; 70–89 sound with
bounded issues; 50–69 substantial weaknesses; 30–49 serious deficiencies;
0–29 critical or systemic failures. Justify every score with evidence and coverage.
Do not mistake these bands for measured defect probability.

Mark unassessed/non-applicable areas accordingly. Never score missing evidence as
perfect. If an overall score is requested, disclose weights and treatment of
unknowns; emphasize security/correctness and list blockers independently. Do not
average a serious exploitable defect away with strong documentation scores.
Repository inspection alone cannot certify live production readiness.

## Severity

Use the same consequence-based labels as review:

- **P0:** immediate severe harm in normal use; urgent incident-level blocker.
- **P1:** serious reachable security, data-loss or correctness defect.
- **P2:** concrete bug with bounded impact.
- **P3:** minor actionable defect.

Uncertainty is separate from severity. Keep confirmed defects, unverified risks,
technical-debt observations and optional functional improvements distinguishable.
A structural improvement need not be an active bug to have a real maintenance cost.

---

## Evidence requirement

Every finding **must** include all of these — no general statements:

```
A-001 [P1] <dimension> — <short title>
  File:     path/to/file.ext
  Lines:    <start>–<end>  (function / class if relevant)
  Trigger:  <input, identity, state and configuration that reach it>
  Problem:  <what is wrong>
  Why:      <why it is problematic>
  Impact:   <concrete consequence in production>
  Fix:      <specific remedy>
  Evidence: <source path/reproduction/check and revision>
  Verify:   <how to establish that the fix works>
  Example:  <short code snippet showing the fix, when it clarifies>
```

Use a precise file/line or symbol. For an omission, identify the boundary where
an essential control is absent. A general concern without a reachable trigger
belongs in unverified risks. Deduplicate by root cause and preserve stable IDs.
For a claimed vulnerability, cite the primary advisory and exact affected usage;
an outdated version alone does not establish a vulnerability.

## Repeat audits

When an earlier report exists, reconcile every prior ID at the new revision:
fixed, still present, partially fixed or not verified. Record new evidence and
explain severity changes. A commit message alone does not prove resolution.
Afterward inspect changed boundaries and remaining scope for new findings with
new IDs. Keep old status changes separate from new defects. If the prior report
is unavailable, disclose the comparison limit instead of recreating it from guesses.

---

## Tech-debt assessment

Alongside findings and coverage, provide a tech-debt assessment for Standard/Deep
audits; a Quick audit may limit it to the inspected areas:

### Debt categories

| Category | Description | Examples |
|----------|-------------|----------|
| **Security debt** | Known vulnerabilities not yet fixed | CVEs, missing auth, weak crypto |
| **Architecture debt** | Structural issues that slow future work | God classes, circular deps, layer violations |
| **Test debt** | Missing test coverage on critical paths | No tests on payment flow, auth bypass untested |
| **Dependency debt** | Outdated/vulnerable dependencies | Framework 3 versions behind, CVE in transitive dep |
| **Documentation debt** | Docs that don't match reality | README describes old API, ADRs missing |
| **Infrastructure debt** | Missing ops capabilities | No CI, no monitoring, no rollback |

### Debt quantification

For each category, estimate:
- **Effort to fix** — small/medium/large, with dependencies and uncertainty; use time ranges only when the scope supports them
- **Risk of not fixing** — low, medium, high, critical
- **Compound effect** — how the issue increases future change, incident or onboarding cost
- **Evidence and next action** — affected modules/finding IDs and the smallest useful correction

Do not create a debt item merely to populate every category. Distinguish accepted
trade-offs from accidental liabilities, and state the condition that would justify
revisiting a deliberate simplification.

---

## Report Structure

When a report artifact is requested, save it in the project's existing location
(e.g. `docs/audits/YYYY-MM-DD-audit.md`). Commit only if authorized. Read
[references/audit-guide.md](references/audit-guide.md) when preparing the coverage,
repeat-audit and improvement tables. The body above supplies the detailed audit
checks. Produce a report with the following content, combining short sections
when that improves readability without losing findings or coverage:

**1. Executive summary** — one paragraph for a busy reader: overall health, the
top 3 risks, and the single most important action. This is what a CTO reads.

**2. Overview** — stack, purpose, size, what was and wasn't covered. State how
much of the codebase was actually read and what was skipped.

**3. Coverage and optional scorecard** — each dimension, inspected paths, coverage
status and evidence. Add justified scores only in requested scoring mode, for example:

```
Architecture 72 · Security 41 · Logic 80 · Database 65 · Performance 78
API 70 · Frontend/UX 60 · Testing 45 · Maintainability 74 · Dependencies 58
Documentation 50 · Deployment 55
Overall: 63 (weighted)
```

**4. Verdict** — blockers found, conditions remaining, or insufficient evidence,
with a short justification tied to the inspected revision and scope. Name release conditions and blockers explicitly; distinguish repository assessment
from verified operational readiness.

**5. Top issues** — the highest-risk findings across all dimensions, each in
the evidence format above. Rank by business impact, not raw severity alone:
security exposure, customer impact, change frequency of the affected code, and
fix cost. Choose a short priority list without truncating the full findings inventory.

**6. All findings** — grouped by dimension, then severity. Full list, not
truncated.

**7. Quick wins** — improvements with low effort and a clear benefit. Include
dependencies and verification; give time ranges only when defensible.

**8. Tech-debt assessment** — the debt categories table with effort, risk, and
compound effect for each. Highlight which debt is compounding (making future
work harder) and should be prioritized.

**9. Refactoring roadmap** — an ordered sequence (Step 1, 2, 3…) that tackles
blockers and foundational issues first, then works outward. Each step: what to
do, why it comes at that point, relative effort, prerequisites, verification, and which dimensions it
improves. Group into phases:

```
Phase 1 (blockers):    Fix security blockers, add missing auth tests
Phase 2 (foundations): Split god classes, fix circular dependencies
Phase 3 (improvements):  Increase test coverage, update dependencies
Phase 4 (maintenance):         Documentation sync, performance optimization
```

---

## Functional improvements and handoff

When requested or useful, add proposals for real user flows: batch operations,
consistent client helpers, better discoverability or simpler API/tool workflows.
For each, state user benefit, smallest useful version, dependencies, effort and
validation. Do not relabel a possible new feature as a security defect or missing
requirement. Avoid endpoint count or abstraction count as measures of quality.

The roadmap can feed planning and implementation. Review then evaluates the
resulting changes and a repeat audit reconciles the original IDs. Report checks
actually run and outstanding uncertainty. Do not imply specialists, browser checks,
load tests or live-system inspection occurred when only source was examined.
