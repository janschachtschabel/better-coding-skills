# Review the boundary the diff changes

These are investigation prompts, not mandatory findings or a completeness claim.

| Boundary | Trace | Evidence that may disprove a concern |
| --- | --- | --- |
| Authentication/authorization | Who can reach the operation; ownership/tenant checks; session validation | Upstream middleware plus resource-scoped query |
| External input/output | Parser, schema, parameterized query, escaping, allowed file/URL scope | Runtime validation at the real trust boundary |
| Persistent state | Atomicity, constraints, migration order, old/new readers | Transaction/constraint or documented compatibility window |
| Async work | Cancellation, timeouts, cleanup, retry and duplicate-write behavior | Idempotency/deduplication and cleanup on failure |
| Public API/types | Changed callers, missing versus null, default/error semantics | All consumers updated or compatibility adapter |
| Performance | Growing input, request waterfalls, repeated I/O, blocking calls | Bounded input, batching or a representative measurement |
| UI | Loading/error/null states, labels, focus, keyboard and overflow | Actual component contracts and interaction checks |
| Packaging/config | Install/start paths, lockfile, generated outputs, environment assumptions | Reproducible build/install and deployed configuration |

Do not assume all applications need the same architecture, cache, rate limiter,
i18n library or service abstraction. Explain the concrete failure before asking
for new infrastructure. A patch's changed code can be reviewed first, but its
callers and guards determine whether a bug is reachable.

For a claimed CVE, verify the exact dependency/version, advisory and affected
usage. Outdated does not automatically mean vulnerable. Never reproduce secrets
from a diff in the report.

A defect report answers: which input/condition, which path, what happens, why
that violates the contract, and what minimal correction addresses the cause.
