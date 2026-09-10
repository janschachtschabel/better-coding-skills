# Changelog

## 3.1.0 — 2026-09-10

- Structure workflow around seven actual implementation steps; retain engineering
  guidance within them and make plan resumption, code/caller integration, failure
  repair and completion of all requested tasks explicit.
- Correct the initial v3 interpretation: restore detailed v2 engineering guidance
  and improve it through an explicit community comparison, without a shortening target.
- Restore architecture/nonfunctional planning, security/correctness/performance review,
  deterministic behavior tests and mocking discipline in core skill bodies.
- Restore twelve audit dimensions, technical-debt assessment, quick wins and a
  dependency-aware repair roadmap; retain repeat-audit IDs and evidence checks.
- Refine debug hypotheses, valid null guards, intermittent failures and incident handling.
- Extend frontend contracts, accessibility/interaction checks and performance prioritization.
- Preserve former orientation/setup duties in a conditional project-context reference.
- Remove the 800-word quality gate; validate descriptions against the format limit.
- Document retained/revised guidance, source-level community synthesis and scoped evaluations.

All notable changes to this skill set are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/), and this project adheres to
[Semantic Versioning](https://semver.org/).

## [3.0.0] — 2026-09-10

### Changed
- Rebuild around four independently usable core skills; debug/frontend optional.
- Keep conditional detail in nine references.
- Integrate orientation, evidence and self-review into actual work.
- Replace complete code in plans, line-count rules, blanket TDD/i18n, repeated
  reloads and default audit scores with task-specific decisions.
- Share P0–P3 severity across review/audit; reconcile prior audit findings.
- Default installer profile is core; native targets select only that agent.
- Unify shell/PowerShell wrappers around a dependency-free Python installer.

### Added
- UI component contracts, API/MCP boundaries and continuity guidance.
- Selective install, dry-run, backed-up replacement and retired-skill migration.
- YAML/reference validation, installer tests, CI and behavior exercises.
- Dated research, migration notes and recorded validation limits.
- Full Apache-2.0 license text matching the previously declared license.

### Removed
- Separate start, orient, verify and help skills; useful behavior is integrated.
- Stale committed ZIP; the selected branch/commit is the distribution source.

## [2.12.1] — 2026-07-11

Tooling/docs-only release (no skill changes).

### Added

- **`install.py` — one installer file for Linux, macOS, and Windows**
  (Python 3.8+, stdlib only). Interactive by default (asks scope
  global/project and target tools), non-interactive via flags
  (`--yes`, `--project [DIR]`, `--targets standard|windsurf|cursor|all`).
  `standard` fills `.claude/skills` + `.agents/skills` (covers all four
  tools); `all` additionally fills the Windsurf-native
  (`~/.codeium/windsurf/skills` global / `.windsurf/skills` project) and
  Cursor-native (`.cursor/skills`) directories. Both modes tested (10 skills
  in every target directory). `install.sh` / `install.ps1` remain as
  dependency-free alternatives; README (EN/DE), INSTALL.md, and all four
  per-tool guides now present the Python installer as the universal option.

---

## [2.12.0] — 2026-07-11

### Added

- **Per-tool installation guides** under `docs/install/` (English, the
  primary docs language): [claude-code.md](docs/install/claude-code.md),
  [openai-codex.md](docs/install/openai-codex.md),
  [windsurf.md](docs/install/windsurf.md) (Cascade/Devin),
  [cursor.md](docs/install/cursor.md). Each covers paths (global vs project,
  Windows note), automated + manual install, verify steps, first boot via
  /better-coding-start, update/uninstall, and tool-specific troubleshooting
  (duplicate listings, Codex config.toml disable, Windsurf @-mentions vs
  slash, Cursor backwards-compat directories). Linked from README (EN + DE)
  and INSTALL.md.

- **`start`: Step 2.5 — interaction language.** The boot now asks once which
  language the user prefers for the conversation (defaulting to the language
  they already write in) and honors it for explanations and reports. Two fixed
  boundaries: code/identifiers/comments/commit messages/docs stay English (the
  plan skill's language convention) unless the constitution says otherwise,
  and the set's fixed markers (activation lines, severity labels, checklists)
  are never translated. Durable on request via one constitution line:
  "Interaction language: X (code, comments, and docs remain English)."

### Changed

- **Docs language policy made explicit:** English is the primary documentation
  language throughout (README, INSTALL, guides, WORKFLOW, all skills); the
  German README is a convenience addition and now says so, linking the English
  per-tool guides.

---

## [2.11.0] — 2026-07-11

Re-invocation hardening: a systematic audit of every measure that keeps the
skills loaded found the discipline lived in start/plan/help but was silent
exactly where the package loop happens — workflow and verify themselves — and
lacked a concrete unloaded-detection test. All layers now covered.

### Changed

- **`workflow`: self-referential reload reminder.** The completion section now
  ends with "More packages left in the plan? Re-invoke /better-coding-workflow
  before starting the next one" — the skill reminds about its own reload at
  exactly the moment the next package begins.
- **`verify`: terminal state for mid-plan packages.** New terminal state: if
  more packages remain, the next one starts with step 0 (re-invoke workflow,
  + frontend for UI) before any code.
- **Self-check heuristic (the concrete unloaded-test):** "about to write code
  with no recent '▸ better-coding-workflow active' line in context → the skill
  has unloaded; reload first." Added to start Step 2 **and** to the durable
  constitution block (so it survives context loss); this repo's CLAUDE.md
  updated to match.
- **`plan`: step 0 shown literally.** The skill-refresh section now includes a
  concrete tasks.md example (phase header with "Step 0: invoke
  /better-coding-workflow"), so plans copy the line verbatim instead of
  paraphrasing it away. Compensating trims keep plan under 500 lines
  (pipeline prose, recommend section, 2 anti-pattern rows covered elsewhere).
- **INSTALL.md: optional hard gate documented** — Claude Code hooks can enforce
  the reload deterministically; noted as harness-specific and deliberately
  outside the portable set.

Coverage after this release: description-level (workflow's "MUST be used
whenever code is written"), chain-level (orient routes name each skill),
plan-level (step 0 per package, literal), skill-level (workflow + verify
remind at package boundaries), durable level (constitution block with
re-invocation rule + self-check), and human level (help). 

---

## [2.10.0] — 2026-07-03

### Changed

- **`start`: host-agent detection for the target file.** New Step 3a detects
  which agent is running the skill — self-identity in the system prompt,
  injected-instruction fingerprints ("AGENTS.md instructions for…" = Codex-
  style host; injected project CLAUDE.md = Claude Code), directory traces
  (`.claude/` / `.codex/` / `.agents/` / `.cursor/` / `.windsurf/`) — and picks
  the file that host actually re-injects: Claude Code → `CLAUDE.md`;
  Codex/Cursor/Windsurf → `AGENTS.md`. If still unsure it asks one direct
  question instead of guessing. Mixed-tool teams: offers to mirror the block
  into the other file so every tool sees the same workflow.

- **`start`: offers additional project info (Step 3c).** After the workflow
  block, asks whether to also add Tech stack / Commands / Conventions /
  Architecture sections — detected from manifests, gaps filled via one
  multiple-choice batch, filtered by the earn-its-place test. Template
  ownership stays with `/better-coding-orient` Part 2 (invoked when the host
  supports it); orient notes the delegation.

- **`start`: fresh-project scaffolding (Step 3d).** When booted in an empty or
  barely-started folder, offers (never silently) a minimal setup: `git init` +
  stack-appropriate `.gitignore`, README stub, `docs/plans/` for the plan
  skill, and the instruction file. Explicitly does NOT scaffold framework/app
  code — that remains routed implementation work.

---

## [2.9.0] — 2026-07-03

Consistency pass after a second, adversarial review of the merge/split
decision. The 10-skill macro-structure was re-confirmed (every candidate merge
was re-examined and rejected for cause); three genuine micro-inconsistencies
between skills were found and fixed.

### Changed

- **`frontend`: severity labels unified with the rest of the set.** Audit-mode
  findings previously used a third scheme (BLOCKING/IMPORTANT/NIT alongside
  review's CRITICAL/MAJOR/MINOR/NIT and audit's Critical/High/Medium/Low). Now
  uses review's four labels with a11y-adapted definitions (CRITICAL = locks
  people out / legal violation). One severity language across review, audit,
  and frontend.

- **`workflow` ↔ `debug`: strike rules turned into one escalation ladder.**
  workflow said "stop after two failed correction attempts" while debug said
  "three failed fixes"; the two numbers now compose instead of conflicting —
  two failed corrections while building = you are debugging, switch to
  `/better-coding-debug`; debug's three-strike rule then governs fix attempts
  before the architecture is questioned.

- **`workflow`: the two ~70%-overlapping final checklists merged into one.**
  "Self-review before handing back" and "Anti-agent safeguard checklist"
  duplicated each other (smallest change, splitting, reuse, tests, secrets,
  hallucination, docs). One merged checklist now carries the union (adds:
  right-module placement, speculative-code cut, trust-boundary validation,
  non-rigged tests, 12-month sense check); ~15 lines saved and no ambiguity
  about which list to run.

### Structure review (documented, unchanged)

Re-examined merges: start→orient (rejected: session vs per-task cadence —
would reintroduce the over-trigger fixed in 2.3.0), audit→review (rejected:
different scope, output, trigger), debug→workflow (rejected: distinct iron
law and trigger space), verify→workflow (rejected: the gate must fire on
"done" claims even when workflow has unloaded), help removal (kept: the only
safe read-only responder for human how-to questions). Known accepted cost:
the ten-skill map exists in four places (help, start, README EN/DE) — the
price of self-contained skills; noted for maintenance.

---

## [2.8.1] — 2026-07-03

Gap-analysis pass over a further batch of skill sources (getsentry/skills,
affaan-m/everything-claude-code codebase-onboarding, openai/codex AGENTS.md,
anthropics/defending-code-reference-harness, and the awesome-* discovery
lists). Result: the sources largely **validate** the existing set; one concrete
enhancement was adopted, and a structure review concluded the 10-skill layout
is correct (see below).

### Changed

- **`orient`: sharper codebase exploration** (from codebase-onboarding) — an
  ordered "read in this order" recon list (manifest → framework config → entry
  point → 2-level dir tree → `.env.example`/CI), a "trust code over config /
  flag unknowns rather than invent" heuristic, and a rule to **enhance an
  existing constitution rather than replace it** (preserve the team's rules,
  mark additions).

### Reviewed, not changed

- **Structure (10 skills) confirmed.** The 7 working skills (plan, workflow,
  review, audit, debug, verify, frontend) each have a distinct trigger, moment,
  and output and match industry consensus; the 3 meta-skills (start, orient,
  help) each own a distinct cadence/audience (session-boot / per-task / human
  Q&A). Consolidating was considered and rejected: merging start→orient would
  overload orient's per-task trigger with a once-per-session action (the
  over-trigger regression fixed in 2.3.0), and merging audit→review conflates
  two different scopes and outputs. `help` is the only optional one; kept
  because it is the safe read-only responder to human "how do I use these"
  questions.

### Confirmed already covered

- Autonomous-vuln-harness methodology (execution-verified findings, fix only
  valid when the repro no longer triggers and no variant bypasses) → `debug`
  security section + `verify`. Real AGENTS.md structure (imperative Do/Don't,
  module-size limits) → `orient` constitution template. code-simplifier →
  `workflow` YAGNI/delete-pass + `review` over-engineering pass. Production
  observability → `debug` production-only section.

---

## [2.8.0] — 2026-07-03

### Changed

- **`better-coding-start`: the durable constitution block is now complete.**
  Previously it wrote only the pipeline + a short re-invoke list. Now Step 3:
  - **Creates the instruction file project-specifically if missing** — new
    Step 3a picks `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex/others) and
    creates it when the project has neither, rather than assuming one exists.
  - **The written block now names all ten skills with their function** (one
    line each), states the pipeline/chains, and carries the full re-invocation
    rule — including, explicitly, that `/better-coding-workflow` must be
    re-loaded **before each new implementation package or coding section**
    (plus `/better-coding-frontend` for UI). This is the durable, always-
    re-injected copy of the operating procedure, so the agent stays aware of
    the whole set and the reload discipline even after skill bodies scroll out.
  - Kept lean by design (one line per skill; a note forbids expanding it into
    paragraphs — Codex still truncates instruction files at 32 KiB).
- This repo's own `CLAUDE.md` refreshed to the new fuller block as the
  reference example.

---

## [2.7.0] — 2026-07-03

Knowledge integration from four external sources — Anthropic's official Claude
Code best-practices doc, anthropics/skills, Vercel Labs agent-skills, and the
VoltAgent awesome-agent-skills list — plus the pending `receiving-code-review`
gap from the superpowers pass. Only portable, stack-neutral, non-duplicating
items were adopted.

### Changed

- **`workflow`: new "Responding to review feedback" section** — closes the one
  genuine gap found across the superpowers and best-practices passes. The set
  taught how to *give* a review but nothing owned how to *act on* feedback:
  verify each item against the source before implementing, push back with
  technical reasoning when a finding is wrong, no performative agreement
  ("You're absolutely right!"), one item at a time each verified, and don't
  chase gap-hunting findings into over-engineering. `review` cross-references
  it (keeps review read-only; acting on findings is implementation work).

- **`orient`: constitution quality heuristic** (from the official CLAUDE.md
  guidance) — the "would removing this line cause a mistake?" earn-its-place
  test, a lean include/exclude rule (include what the agent can't infer;
  exclude idioms and file-by-file descriptions), and emphasis/pruning guidance
  (IMPORTANT/YOU MUST sparingly; if a present rule keeps being violated the
  file is too long — prune, don't add).

- **`verify`: end-to-end / run-the-app verification** (from webapp-testing +
  "verify UI visually") — new evidence row "Feature works end-to-end" (ran the
  actual app: CLI output / driven UI / browser screenshot) and an explicit note
  that passing unit tests are not proof a user-facing feature works; verify by
  running the real application and showing the observed behaviour.

### Deliberately not adopted

- Framework-specific skills (Vercel/React/Next/Angular/Expo, TestMu framework
  test generators) — the set is stack-neutral by principle.
- Harness-specific Claude Code config (permission modes, `/clear`, hooks,
  checkpoints/rewind, non-interactive `-p`, fan-out loops) — not portable to
  Codex/Cursor/Windsurf; the portable kernels (context discipline, fresh-context
  review, scoped subagent investigation, CLI tools like `gh`) were already in.
- Document/design/art skills (docx, pptx, xlsx, pdf, canvas, brand, theme) and
  MCP/artifact builders — out of scope for a coding-discipline set.
- Already covered: explore→plan→code (orient/plan/workflow), the verify gate,
  self-contained specs with interfaces + out-of-scope (plan), interview-the-user
  clarification (plan), scoped subagent investigation (orient/audit).

---

## [2.6.0] — 2026-07-03

### Added

- **New skill: `better-coding-start`** — the session boot skill. Addresses the
  core weakness that skills only help if the agent actually follows the whole
  process: a capable agent uses one skill, then drifts back to ad-hoc behaviour
  as skill bodies scroll out of the context window. `start` runs once per
  engagement and (1) loads the full phase-by-phase operating procedure and the
  ten-skill map, (2) establishes the **re-invocation discipline** as a named
  rule — skills unload in long sessions, so re-invoke the owning skill before
  each work package (generalizing plan's per-package "step 0"), and (3) —
  the durability mechanism — installs a compact `## Coding workflow` block into
  `CLAUDE.md`/`AGENTS.md` **after showing it and asking for confirmation**,
  because the instruction file is the only layer the harness re-injects after a
  skill body has scrolled away. Hands off to `/better-coding-orient` for the
  first task.

- **Meta-skill separation of concerns** made explicit across the three:
  `help` is human-facing (Q&A), `start` is agent-facing session setup (writes
  the durable workflow block), `orient` is per-task routing (writes the
  stack/commands block). `orient` and `help` updated to reference `start` and
  to note that the two constitution blocks coexist as separate sections.

### Skill count: 9 → 10

- README (EN + DE), install matrix, and the `help` skill's map updated to ten
  skills with `start` as the session-boot entry point.

### Note on limits

`start` reinforces the workflow via the constitution but does not *enforce* it —
text can still be ignored under long-context drift. The durable guarantee, if
wanted, is a Claude Code hook that re-loads the relevant skill before certain
actions; that is harness-specific and intentionally left out of the portable
set. Documented as an optional escalation.

---

## [2.5.1] — 2026-07-03

Documentation-only release (no skill changes).

### Added

- **German README** ([README.de.md](README.de.md)) with the full installation
  guide in German; language switchers in both READMEs.
- **Install scripts** `install.sh` / `install.ps1` — automated global or
  per-project installation into `.claude/skills` + `.agents/skills`, which
  together are read by all four supported tools.
- **Windsurf (Cascade) and Cursor install paths, verified against the official
  docs** (cursor.com/docs/skills; docs.windsurf.com → docs.devin.ai): Cursor
  reads `.cursor/skills`+`.agents/skills` (project) and
  `~/.cursor/skills`+`~/.agents/skills` (global), invoked via `/` in Agent
  chat; Windsurf reads `.windsurf/skills`+`.agents/skills` (project) and
  `~/.codeium/windsurf/skills`+`~/.agents/skills` (global), invoked via
  `@skill-name` mention. Directory matrix + duplicate-listing note added to
  README/INSTALL; speculative Gemini/Copilot sections replaced by a generic
  "Other agents" note.

---

## [2.5.0] — 2026-07-03

Community-knowledge integration release: gap analysis against curated notes on
leading open-source skills (obra/superpowers, DietrichGebert/ponytail,
mattpocock/skills, anthropics/skills frontend-design, Karpathy's rhythm,
tech-debt/code-auditor skills). Already-covered patterns were left untouched;
only genuine gaps were added.

### Changed

- **`orient`: new Part 1.5 — Codebase Exploration.** The set previously had no
  owner for "understand unfamiliar code before changing it": explore first /
  write nothing, follow-the-pattern (read one similar implementation fully),
  read CONTEXT.md/ADRs/glossary, use git history, identify entry points and
  dependency hotspots, blast radius before change, tightly scoped exploration
  (subagents where supported). Description now also triggers on new/unfamiliar
  codebases.

- **`workflow`:** "Lazy, not sloppy" guardrail (YAGNI never cuts validation,
  error handling, security, a11y); never delete code/comments you don't
  understand; translate vague imperatives into checkable success criteria;
  decision ladder is "a reflex, not a research project" with
  platform-native example; `simplify:` comment convention for deliberate
  simplifications (limitation + upgrade path).

- **`debug`:** Phase 2 sharpened (read the working reference completely, list
  every difference, never dismiss one); Phase 3 one-variable rule + new
  hypothesis instead of stacking fixes + explicit "I don't understand X"
  honesty; flaky tests get condition-based waiting instead of arbitrary
  timeouts.

- **`audit`:** per-stack scanner list (npm audit/knip/madge, pip-audit/ruff/
  vulture, cargo audit, govulncheck/staticcheck) as leads-not-findings;
  thoroughness levels Quick/Standard/Deep; module-wise parallel audits via
  subagents for ~50k+ LOC; report saved as citable repo artifact; top issues
  ranked by business impact (exposure, customer impact, change frequency, fix
  cost); severity mapping note to review's labels.

- **`review`:** skip rules (generated code, lockfiles, vendored deps);
  over-engineering check under Maintainability (speculative abstractions,
  dead flexibility, reinvented stdlib — a smoke test is never "bloat").

- **`plan`:** multiple-choice preference for clarifying questions; section-wise
  design validation for large designs; "Global constraints" block in the
  design-doc template (copied verbatim, survives fresh contexts);
  "Interfaces: consumes/produces with exact signatures" per task.

- **`verify`:** three new evidence rows — performance (benchmark before/after),
  security scan (0 new findings), docs-in-sync (diff in the same change).

- **`frontend`:** deliberate aesthetic direction as fallback when no design
  skill is available (purpose, audience, tone, one differentiator);
  screenshot self-critique in build mode ("a picture catches what reading the
  code misses").

- **`help`:** when-unsure rule (load the skill if there is even a small chance
  it applies).

### Deliberately not adopted

- One-question-at-a-time brainstorming (batch + multiple-choice is cheaper);
  "delete code written before the test" (stop-and-write-test is enough);
  WCAG 2.1 (set already targets 2.2); SEO/meta-tag scope in frontend;
  Jira/Linear/PLANS.md/Plan-Mode harness specifics (portability principle);
  lite/full/ultra intensity modes (audit's Quick/Standard/Deep covers the
  real need).

---

## [2.4.0] — 2026-07-03

### Added

- **New skill: `better-coding-help`** — the map of the set. Explains the
  recommended workflow, the nine skills and their chains, manual invocation
  (Claude Code slash commands, Codex $-mentions), install/update paths, and
  the two core usage tips (compact at ~50%, CI owns hard gates). Rationale:
  README/INSTALL live only in the source repo — installed projects had no
  in-agent way to get the overview. Deliberately minimal (~110 lines, narrow
  description) and informational only: it explains, then hands off to
  `/better-coding-orient`. Preload cost ≈ 120 tokens; the body loads only on
  demand.

### Skill count: 8 → 9

---

## [2.3.0] — 2026-07-03

Trigger-precision fix plus plan-time quality carry-over.

### Changed

- **`orient`: fast path for already-scoped tasks.** The description no longer
  claims *every* coding prompt ("any coding work starts" → "new or
  not-yet-scoped task"); a clearly scoped prompt (named one-line fix, concrete
  failing test) now routes directly to `workflow`/`debug` without the router
  ceremony. Body gains a matching "Fast path" rule. Fixes the over-trigger
  cases found in the trigger simulation.

- **`plan`: cross-cutting quality is now decided at plan time.** New Phase 3
  section "Cross-cutting quality — decide at plan time": modular design
  (single-responsibility file mapping, planned splits at the ~300-line
  threshold), language convention (English identifiers/comments/docs/README),
  i18n from the first task (semantic keys, plurals, locale formats — even for
  single-language launches), UI quality floor (loading/empty/error/partial
  states, keyboard, WCAG 2.2 AA as acceptance criteria and explicit tasks),
  privacy/GDPR (self-hosted assets, consent, no PII in URLs/logs), and errors
  & secrets named in the design. The design-doc template's Non-functional
  block gains i18n and Privacy fields.

- **`plan`: skill refresh per work package.** Every phase/work package in the
  task list now begins with an explicit step 0 — invoke
  `/better-coding-workflow` (plus `/better-coding-frontend` for UI packages) —
  so the implementation discipline is re-loaded into context before each
  package, not only once at the start. Reflected in the presentation example
  and the self-review checklist (2 new items).

- **`plan` kept under the 500-line standard** despite the additions, by
  compressing prose that carried no unique rules (core principle, approach
  template, file-structure mapping, constitution principles, mid-implementation
  change steps, note on process; 2 redundant anti-pattern rows removed).

- **Version bumped to 2.3.0** across the set.

---

## [2.2.0] — 2026-07-02

Token- and trigger-focused release, applying the current vendor guidance from
Anthropic (Agent Skills authoring best practices) and OpenAI (Codex Agent
Skills documentation).

### Changed

- **All 8 descriptions rewritten with front-loaded trigger words.** Codex may
  truncate descriptions in its initial skills list, so the what + when trigger
  phrases now come first; the "Better Coding X —" branding prefix is gone.
  Third-person throughout, per the Agent Skills standard.

- **Descriptions cut by ~30% (~6.9k → ~4.8k chars across the set).**
  The name + description of every installed skill is preloaded into context on
  every session; the long cross-reference tails ("For X use /better-coding-y;
  for Z use…") were permanent token overhead. Cross-references now live only in
  the SKILL.md bodies (loaded on demand). Each description keeps at most one
  boundary hint where confusion is likely (review ↔ audit, frontend ↔ design).

- **Deduplicated shared content across bodies** — each concept now has one
  owning skill; others point to it:
  - Task-size routing table: owned by `orient`; `plan` keeps a 6-line summary.
  - Verification hierarchy + evidence gate: owned by `verify`; `workflow` §7
    and `plan` Phase 5 keep the inline essentials plus a pointer.
  - `plan` architecture-sketch block folded into the design-doc template it
    duplicated.

- **`plan` body brought under the 500-line standard** (~514 → ~490 lines);
  Relationship section compressed to one line per skill.

- **All skills validated** against the Agent Skills standard (validate_skill.py:
  0 errors, 0 warnings across all 8).

- **Version bumped to 2.2.0** in all skill frontmatter.

### Unchanged by design

- Skill names keep the `better-coding-` prefix (not renamed to gerund form) —
  the slash-command cross-references and user muscle memory depend on them.
- Activation lines, Iron Laws, rationalization-prevention tables, and the
  8-skill structure are unchanged.

---

## [2.1.0] — 2026-07-01

### Added

- **New skill: `better-coding-orient`** — the router + steering skill. Entry
  point for every task. Assesses task size (trivial/small/medium/large), routes
  to the right process level, bootstraps a project constitution on first run,
  and runs cross-artifact analysis. Based on cc-sdd's `/kiro-discovery` pattern
  and SpecKit's constitution concept. Includes rationalization prevention table
  and red flags section.

- **New skill: `better-coding-verify`** — the evidence gate + branch finishing.
  Enforces the Gate Function (identify → run → read → verify → claim with
  evidence) and presents merge/PR/keep/discard options. Based on superpowers'
  `verification-before-completion` and `finishing-a-development-branch` skills.
  Includes Iron Law, rationalization prevention table, red flags section, and
  evidence requirements per claim type.

- **Iron Law pattern** adopted across all process skills — hard gates stated as
  non-negotiable laws, not suggestions. "NO COMPLETION CLAIMS WITHOUT FRESH
  VERIFICATION EVIDENCE."

- **Rationalization Prevention Tables** — Excuse → Reality tables in `orient`,
  `verify`, `debug`, and `workflow` that preempt the specific rationalizations
  agents use to skip steps.

- **Red Flags / STOP sections** — explicit lists of signals that mean "stop and
  return to the process" in `orient`, `verify`, and `debug`.

- **Terminal State Transitions** — every skill now ends by invoking the next
  skill in the chain via `/better-coding-*` slash-command format, not by
  stopping.

- **Pushy descriptions** — all 8 skill descriptions now start with "MUST be
  used" and include "even if the user does not explicitly say..." to combat
  under-triggering, per Anthropic's `skill-creator` guidance.

- **Cross-references with slash commands** — all skills now reference each other
  using the `/better-coding-*` slash-command format in their Relationship
  sections, making the pipeline chain explicit.

- **WORKFLOW.md** — comprehensive workflow reference document covering all
  phases, steps, guardrails, artifacts, human gates, cross-cutting best
  practices, the three rigor levels, staged build order, and thresholds.

### Changed

- **All skill descriptions updated** — now use "MUST be used" language and
  include trigger-word-rich, pushy descriptions with cross-references to all
  related skills.

- **All Relationship sections updated** — now use `/better-coding-*` slash-
  command format and include references to `orient` and `verify`.

- **README.md completely rewritten** — now documents the optimal AI coding
  workflow, how the 8 skills map to it, the workflow diagram, design principles
  with community references, v1-to-v2 improvement table, comparison to community
  frameworks, and the 8-skill repository layout.

### Skill count: 6 → 8

The set now includes 8 skills in 3 groups:
- Group A (Orchestration): `orient`, `verify`
- Group B (SDD Core): `plan`, `workflow`
- Group C (Quality Gates): `review`, `audit`, `debug`, `frontend`

---

## [2.0.0] — 2026-07-01

### Added

- **New skill: `better-coding-plan`** — a full Spec-Driven Development planning
  pipeline: scope assessment → Socratic clarification → approach exploration
  (2-3 alternatives) → architecture design → bite-sized task breakdown with TDD
  steps → verification plan. Produces a design document and a dependency-ordered
  task list. Includes constitution check, living-document feedback loop, and
  self-review checklist. ~500 lines.

- **`better-coding-audit`: 2 new dimensions** — Dependencies & Supply Chain
  (CVEs, outdated packages, license compliance, transitive risk) and
  Documentation (README accuracy, API docs, ADRs, documentation drift). Now 12
  dimensions total.

- **`better-coding-audit`: tech-debt assessment** — categorizes debt
  (security, architecture, test, dependency, documentation, infrastructure)
  with effort-to-fix, risk-of-not-fixing, and compound-effect estimates.

- **`better-coding-audit`: executive summary** — one-paragraph summary for busy
  readers, plus weighted overall score (security and correctness weighted
  higher).

- **`better-coding-audit`: constitution check** — reads `CLAUDE.md`, `AGENTS.md`,
  ADRs, and architecture docs; flags drift between documented and actual
  architecture.

- **`better-coding-review`: two-stage review** — Stage 1: spec compliance
  (does the code do what was asked?), Stage 2: code quality. Spec compliance is
  a gate — beautiful code that doesn't match the spec is a failed review.

- **`better-coding-review`: automated tooling check** — verifies whether linter,
  type checker, security scanner, test suite, and dependency audit were run;
  notes process gaps without duplicating linter output.

- **`better-coding-review`: SSRF check** — added to the security checklist.

- **`better-coding-frontend`: internationalization (i18n) section** — no
  hardcoded strings, pluralization rules, RTL support with logical CSS
  properties, text expansion tolerance, locale-aware date/number/currency
  formatting, bi-di isolation.

- **`better-coding-frontend`: frontend testing strategy section** — unit,
  component, accessibility, visual regression, and E2E testing guidance with
  specific tools per stack.

- **`better-coding-frontend`: Web Components and Svelte** — added to the
  stack-neutral guidance with specific a11y notes (shadow DOM, delegatesFocus,
  prefersReducedMotion store).

- **`better-coding-frontend`: Core Web Vitals targets** — LCP <2.5s, CLS <0.1,
  INP <200ms as measurable targets, plus JS bundle budget guidance.

- **`better-coding-frontend`: target size (SC 2.5.8)** — WCAG 2.2 touch target
  minimums explicitly called out.

- **`better-coding-frontend`: aria-live and aria-describedby** — explicit
  guidance for dynamic content updates and form error linking.

- **`better-coding-debug`: post-mortem phase** — after the fix is verified,
  assess prevention (test, linter rule, doc fix, design follow-up) and identify
  sibling code at risk.

- **`better-coding-debug`: bug-type-specific guidance** — separate sections for
  test failures, build failures, performance regressions, production-only bugs,
  concurrency bugs, and security bugs.

- **`better-coding-debug`: fresh-context protocol** — explicit guidance to start
  a new session with just the error, relevant code, and reproduction when stuck.

- **`better-coding-debug`: `git bisect`** — added as a Phase 1 technique for
  finding the introducing commit.

- **`better-coding-workflow`: context management section** — compact at ~50%,
  work from a plan, one task at a time, fresh context for fresh problems. Based
  on GSD's context engineering research.

- **`better-coding-workflow`: TDD enforcement** — test-first is now a hard gate,
  not a recommendation. Code written before a failing test is a failure.

- **`better-coding-workflow`: hallucination prevention** — explicit section on
  verifying APIs/packages/schemas exist before using them; slopsquatting risk.

- **`better-coding-workflow`: decision ladder** — 7-rung ladder from "does this
  need to exist?" to "write new code", preferring reuse at every step.

### Changed

- **All skills: version bumped to 2.0.0** — reflects the significant expansion
  and the new planning skill.

- **`better-coding-workflow`: merged v1 and v2** — the detailed v1 (20 sections,
  496 lines) and the concise v2 (8 sections, 185 lines) are now synthesized into
  a single skill that has the depth of v1 with the clarity of v2. ~500 lines.

- **`better-coding-review`: description updated** — now mentions two-stage
  (spec compliance + code quality) and spec-compliant.

- **`better-coding-audit`: description updated** — now mentions 12 dimensions,
  tech-debt assessment, and dependencies.

- **`better-coding-frontend`: description updated** — now mentions i18n,
  frontend testing, Svelte, and Web Components.

- **`better-coding-debug`: description updated** — now mentions post-mortem and
  prevention of recurrence.

- **README.md: completely rewritten** — includes comparison to community
  frameworks (Superpowers, BMAD, SpecKit, GSD), v1-to-v2 improvement table,
  updated composition diagram, and design principles referencing community
  research.

- **INSTALL.md: expanded** — added Cursor, Gemini CLI, Copilot, uninstall, and
  quick-install-for-all-agents sections.

### Removed

- **`trigger` field from frontmatter** — the `trigger` field was never part of
  the official Agent Skills spec. The trigger hint lives in the `description`
  text as `Trigger: /name`, which is the portable approach that works across all
  agents.

## [1.0.0] — initial release

- Five skills: `better-coding-workflow`, `better-coding-review`,
  `better-coding-audit`, `better-coding-frontend`, `better-coding-debug`.
- No planning skill.
- Basic README and INSTALL.
