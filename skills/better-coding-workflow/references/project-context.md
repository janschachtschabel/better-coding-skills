# Project orientation, setup and artifact consistency

Use this guide for unfamiliar code, a new project, requested persistent instructions,
or a conflict between requirements and implementation. These are the useful duties
of the former start/orient skills, integrated into implementation.

## Explore enough to make the change

1. Inspect applicable project instructions, working-tree state, top-level structure,
   manifests, runtime versions and configured build/test commands.
2. Locate the entry point for the requested flow. Follow its callers, domain rules,
   data access, external integrations and test boundary. Read a neighboring example
   before inventing a convention. For a new area, sketch the relevant dependency
   and data flow; do not inventory unrelated modules for a scoped edit.
3. Distinguish production source, generated output, fixtures and deployment config.
   Check what actually runs in CI and how configuration reaches the runtime.
4. Record a short map when useful: responsibility, file/symbol, important caller,
   invariant and verification command. Stop exploring when the change boundary,
   contract and meaningful check are known; list unresolved material questions.

Route by the requested work: implementation uses the workflow, unresolved design
uses a plan, an unknown failure uses debugging, a change assessment uses review,
and repository health uses audit. Add UI expertise for actual interface work.
A trivial edit does not require every phase. Security-sensitive changes still need
appropriate permission and failure tests even when the diff is small.

## New project or requested instruction setup

Follow an explicitly selected stack and inspect any existing scaffold first.
For a genuinely empty project, choose a minimal supported scaffold appropriate to
the requested product, state material assumptions, and establish a runnable slice,
test/build commands and configuration examples. Do not add a database, framework,
agent orchestration system or deployment provider without a product requirement.

If the user requests persistent project instructions, or the project's workflow
requires them, update the actual host/project instruction file. Confirm its supported
location from existing configuration or current primary documentation. Do not create
copies for every possible agent or claim that a local file installs a hosted skill.

Preserve unrelated instructions. Merge only the relevant section, avoid duplicates
on repeated setup, and make the result reviewable. Record:

- Project purpose, domain vocabulary and required stack/version constraints.
- Verified install, run, lint/type/test commands and required configuration names.
- Module boundaries, source/generated paths and existing conventions.
- Required quality gates and meaningful exceptions, with their scope.
- Repository language conventions and user communication preferences when specified.
- Available skill roles if useful, without a mandatory boot/reload chain.

Do not store credentials, copied logs or large source files in instructions.
Derive rules from observed conventions and explicit requirements; mark proposals
as proposals. A skill's presence does not authorize deployment, external messages
or overwriting user work. No instruction file is required for explicit invocation.

## Cross-artifact consistency

When plans, tasks, API schemas, implementation and tests coexist, compare the parts
affected by this request before editing and again at handoff:

| Check | What to establish |
| --- | --- |
| Requirement coverage | Every applicable requirement has implementation and verification |
| Contract agreement | Names, types, nullability, errors and versions agree across consumers |
| Data and rollout | Schema/defaults, migration order and old/new readers remain compatible |
| Task state | Completed work exists; pending work is not silently declared finished |
| Documentation | Setup/API/config examples match real commands and behavior |
| Constraints | Implementation respects the user's latest decision and project rules |

Resolve routine drift within the requested work and update the existing plan/docs.
Do not overwrite the specification to make a bug appear compliant. If a conflict
requires a consequential user decision, state both sources and the affected task;
continue independent work and ask only about that decision. Keep deliberate changes
to requirements explicit rather than manufacturing a second source of truth.

For work spanning sessions, use the handoff reference linked from SKILL.md. The map
and current plan should support resumption without rereading the whole repository.
