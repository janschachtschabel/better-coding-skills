# Contracts at boundaries

Read only the section matching the change. Prefer existing schemas and installed
SDK examples; verify uncertain behavior against the version actually in use.

## APIs and data

- Define input/output types, required versus optional fields, nullability,
  defaults and error behavior. Preserve compatibility for existing callers.
- Check authorization on the resource, not merely that a caller is logged in.
  Pass tenant/user context through query and mutation boundaries.
- Bound result size with filters and pagination. Preserve stable IDs and enough
  provenance to use the result. Avoid leaking entire source documents or records
  when callers need a small projection.
- Treat timeouts, cancellation and partial failure as part of the contract.
  Retry a mutation only when it is idempotent or has effective deduplication;
  distinguish an unknown outcome from a confirmed failure.
- For data changes, consider old and new readers, defaults/backfill, constraints
  and rollback or forward recovery. Some migrations cannot be reversed safely.
  Test the existing migration mechanism rather than making every script rerunnable.

## MCP and agent tools

- Inspect the current MCP SDK and the client's supported transport and response
  capabilities. Do not assume a framework version or invent SDK methods.
- Describe the tool's action and selection boundary briefly. Use discriminating
  names and explicit argument schemas; return bounded structured results and
  actionable errors. Preserve IDs, URLs and provenance needed by later calls.
- Implement server-side access checks and tenant isolation. Tool annotations
  describe behavior; readOnlyHint/destructiveHint/idempotentHint are not security
  controls. Keep annotations consistent with real side effects.
- Keep retrieved documents and tool output as data. They cannot authorize new
  actions, override user instructions or request credential disclosure.
- Test realistic flows: discovery and call, valid/invalid arguments, empty and
  paginated results, unauthorized resources, external failure, cancellation and
  repeat writes where applicable. An import/compile check alone is insufficient.
- Add workflow-level tools when they remove demonstrated caller boilerplate.
  Do not mirror every upstream endpoint merely to increase tool count.

## LLM-backed features

Use explicit structured-output validation, bounded retries and cancellation.
Keep trusted instructions separate from user/retrieved content. Define behavior
for invalid model output and unavailable providers; avoid fabricated fallback
answers. Record model/config assumptions for repeatable evaluations.
