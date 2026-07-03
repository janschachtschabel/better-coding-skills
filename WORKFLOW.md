# The Optimal AI Coding Workflow — Process, Skills, and Guardrails

A consolidated reference for coding agents (Claude Code, OpenAI Codex, and any
agent reading the open `SKILL.md` format). Synthesizes findings from GitHub
Spec Kit, AWS Kiro, obra/superpowers, gotalab/cc-sdd, BMAD Method, GSD, the
arXiv SDD paper (Piskala 2026), Anthropic's Agent Skills best practices, Trail
of Bits security skills, and practitioner guidance (Willison, Fowler,
Böckeler).

---

## TL;DR

The optimal AI coding workflow is a **spec-driven, gated pipeline** where each
phase produces a written artifact that constrains the next, and every phase has
explicit guardrails and hard gates. This is what separates reliable agentic
coding from "vibe coding."

The pipeline backbone — identical across all serious frameworks:

```
Steering/Constitution → Specify → Plan → Task Breakdown → Implement (TDD)
→ Review (two-stage) → Verify → Finish
```

Each phase produces an artifact. Each artifact is the input to the next phase.
Each phase has a human checkpoint at its boundary. Scale rigor to task size:
lightweight for small/reversible work, full ceremony for complex/multi-maintainer
work.

---

## The 10 Skills (3 groups)

### Group A — Orchestration & Continuity (2 skills)

| # | Skill | Purpose | Modifies code? |
|---|-------|---------|----------------|
| 1 | `orient` | Router + steering setup. Decides: trivial (skip to implement), single feature (full cycle), multiple features (decompose into separate specs). Bootstraps constitution on first run. | No (writes constitution/steering docs) |
| 2 | `session-log` | Artifact chain + evidence gate. Writes structured state after each phase, enables resume after context loss, enforces "no completion claim without fresh test output." | No (writes session state) |

### Group B — SDD Core Cycle (4 skills)

| # | Skill | Purpose | Modifies code? |
|---|-------|---------|----------------|
| 3 | `specify` | What & why. Exploration → scope check → clarifying questions → 2-3 approaches → spec with user stories, EARS acceptance criteria, NFRs, out-of-scope → self-review → human gate. | No (writes spec.md) |
| 4 | `plan` | How. Constitution check → targeted research → architecture/data model/contracts → phased plan → human gate. | No (writes plan.md) |
| 5 | `taskify` | Plan → ordered, traceable, bite-sized tasks (2-5 min each) with exact file paths, complete code, no placeholders, dependency marking, traceability IDs. | No (writes tasks.md) |
| 6 | `implement` | TDD loop (RED → GREEN → REFACTOR) per task, isolated branch, commit per task, self-review. | Yes |

### Group C — Quality Gates (3 skills + 1 optional)

| # | Skill | Purpose | Modifies code? |
|---|-------|---------|----------------|
| 7 | `review` | Two-stage: spec compliance (must pass first) → code quality → severity-categorized findings (Critical/Important/Minor) → verdict. Fresh reviewer (subagent with clean context). | No |
| 8 | `audit` | Security & compliance. Context building (data flow, First Principles + 5 Whys) → static analysis (Semgrep/CodeQL) or manual fallback → findings → fix verification with blast radius. | No |
| 9 | `debug` | Systematic root-cause-first. Iron Law: no fix before root-cause investigation. Reproduce → read errors fully → check recent changes → single hypothesis → fix + regression test → verify → post-mortem. | Yes (the fix) |
| 10 | `frontend` (optional) | Break generic "AI look." Design system before coding, accessibility (WCAG 2.2 AA), UX states, responsive, i18n, GDPR/privacy hygiene. Build or audit mode. | Build mode only |

---

## Why this structure (not a flat 1-skill-per-phase list)

Two axes matter, and mixing them fails:

- **Lifecycle axis** (which phase) — Groups B + C cover this.
- **Resolution axis** (product → service → component → repo) — the same skill
  runs at different levels.

Group A makes two things explicit that single skills otherwise fail at:

1. **Rigor scaling** — not every task needs the full cycle. `orient` decides
   whether to run the heavy pipeline or skip to `implement`. Without a router,
   the agent applies full ceremony to a one-line fix (overhead) or skips it on
   a new subsystem (danger).

2. **Continuity** — `session-log` writes structured state after each phase so
   the agent can resume after context loss, and enforces the evidence gate
   ("no completion claim without fresh test output"). This attacks the two most
   common failure modes: context drift on long runs, and false completion claims.

---

## The Pipeline — All Phases, Steps, Guardrails, Artifacts

### Phase 0 — Steering / Constitution (project-level, run once)

**Purpose:** Establish durable, non-negotiable project rules the agent
references in every later phase.

**Skill:** `orient` (steering setup portion)

**Steps:**
1. Detect or ask for: languages, frameworks, test runner, build/lint commands,
   directory conventions, dependency policy.
2. Write persistent rule files: `constitution.md` (Spec Kit), `product.md` +
   `tech.md` + `structure.md` (Kiro), or portably `AGENTS.md` (Codex) /
   `CLAUDE.md` (Claude Code).
3. Express rules as declarative, testable statements (EARS syntax: Ubiquitous /
   Event-driven / State-driven / Unwanted-behavior / Optional).
4. Version the file in git; treat changes as reviewable.

**Guardrails:**
- Keep instruction files lean. Codex truncates at 32 KiB (`project_doc_max_bytes`);
  a 5,000-line CLAUDE.md degrades results. Push detail into skills, not the
  constitution.
- Rules must be verifiable and accessible to the agent. "Never converge across
  generations" is impossible — the model can't see other sessions.
- Prefer specific, enforceable rules over blanket statements.

**Artifact:** `constitution.md` / steering files / `AGENTS.md` + `CLAUDE.md`

**Human gate:** No (bootstrap only; review on change)

---

### Phase 0.5 — Routing / Scope Assessment (every task)

**Purpose:** Decide how much process this task needs.

**Skill:** `orient` (router portion)

**Steps:**
1. Assess the request: trivial, small, medium, or large?
2. Route accordingly:
   - **Trivial** (typo, one-line fix) → skip to `implement`. State "skipping
     planning — trivial change."
   - **Small** (add a field, extend similar logic) → lightweight: quick spec
     sketch → `implement` → `review`.
   - **Medium** (new feature in existing module) → full cycle: `specify` →
     `plan` → `taskify` → `implement` → `review`.
   - **Large** (new subsystem, cross-cutting feature) → full cycle +
     constitution check + architecture review + `audit`.
3. If the request spans multiple independent subsystems, stop and propose
   decomposition into separate specs.

**Guardrails:**
- Don't apply heavy ceremony to trivial tasks (overhead error).
- Don't skip ceremony on complex tasks (danger error).
- When unsure, default to one level heavier.

**Artifact:** Routing decision (stated in response, logged to session state)

**Human gate:** No (unless decomposition is proposed)

---

### Phase 1 — Specify (the "what")

**Purpose:** Turn a vague request into a reviewed, testable specification before
any code.

**Skill:** `specify`

**Steps:**
1. **Explore project context first** — read files, docs, recent commits — before
   asking anything. Don't ask about code you haven't read.
2. **Assess scope** — if the request spans multiple independent subsystems, stop
   and propose decomposition.
3. **Ask clarifying questions** — one at a time, preferring multiple-choice. Cap
   at 5 targeted questions; write each answer back into the spec under a
   `## Clarifications` section.
4. **Propose 2-3 approaches with trade-offs** and recommend one.
5. **Write the spec** with:
   - Problem statement
   - User stories ("As a… I want… so that…")
   - Acceptance criteria in Given/When/Then or EARS notation
   - Functional requirements (testable, numbered)
   - Non-functional requirements (performance, security, accessibility)
   - Success metrics
   - Explicit **Out of Scope**
6. **Self-review the spec** for placeholders, contradictions, ambiguity, scope.
7. **Present to human and get explicit approval** before proceeding.

**Guardrails:**
- **Hard gate: do not write code until a design is presented and approved.**
- Don't treat the AI's first attempt as final — clarify and iterate.
- **No implementation detail in the spec.** Keep it technology-agnostic ("don't
  specify React or MySQL"); the what, not the how.
- Avoid over-specification: "If there's only one reasonable interpretation, don't
  over-specify — excessive detail constrains implementation unnecessarily."
  Kiro can turn a one-line bug into 16 acceptance criteria — sledgehammer to
  crack a nut.
- Avoid under-specification: vague requirements force the AI to guess; controlled
  studies show human-refined specs cut errors substantially.

**Artifact:** `spec.md` (+ requirements checklist)

**Human gate:** Yes — spec must be approved before planning begins

---

### Phase 2 — Plan (the "how")

**Purpose:** Produce a technical plan that encodes constraints for implementation.

**Skill:** `plan`

**Steps:**
1. Read the spec and the constitution/steering. Run a **Constitution Check**
   gate — verify the planned approach violates no MUST principles.
2. Resolve unknowns (Spec Kit "Phase 0 research": for each NEEDS-CLARIFICATION,
   research best practices and document decisions in `research.md`).
3. Produce:
   - Architecture (component boundaries, data flow, dependency direction)
   - Data model (`data-model.md`: entities, fields, relationships, validation,
     state transitions)
   - API/interface contracts (`contracts/` in OpenAPI/GraphQL or CLI command
     schemas)
   - Library choices with rationale
   - Migration strategy if touching existing code
4. Organize into phases with deliverables.
5. Present to human for approval.

**Guardrails:**
- No untargeted research (Spec Kit warns Claude may "research .NET Aspire in
  general" — too broad; force specific, parallel research tasks).
- No unrequested scope: "the agent might add components you did not ask for —
  ask it to clarify the rationale and source of the change."
- Plans that contradict organizational standards → constitution wasn't
  consulted. Always check first.

**Artifact:** `plan.md`, `research.md`, `data-model.md`, `contracts/`

**Human gate:** Yes — plan must be approved before task breakdown

---

### Phase 3 — Task Breakdown

**Purpose:** Convert the plan into small, ordered, independently verifiable tasks.

**Skill:** `taskify`

**Steps:**
1. Decompose into tasks that each deliver a testable slice. Each task: **2-5
   minutes** with exact file paths, complete code, and verification steps.
2. Preserve traceability: task IDs (T001…) and user-story markers ([US1]) that
   map back to requirements.
3. Mark dependencies and parallelizable tasks ([P]).
4. Include tests-first ordering per task:
   - Step 1: Write the failing test (include the test code)
   - Step 2: Run it to make sure it fails (include command + expected error)
   - Step 3: Write minimal implementation (include complete code — no
     placeholders)
   - Step 4: Run tests, make sure they pass (include command + expected output)
   - Step 5: Commit (include git command + message)

**Guardrails:**
- **No placeholders.** These are plan failures — never write them:
  - "TBD" or "to be determined"
  - "add appropriate error handling" (what validation? for what input?)
  - "handle edge cases" (which cases? how?)
  - "Write tests for the above" (without actual test code)
  - "Similar to Task N" (repeat the code — the engineer may read tasks out of
    order)
- **No type/name drift between tasks.** A function `clearLayers()` in Task 3 vs
  `clearFullLayers()` in Task 7 is a bug — run a consistency self-check.
- **Full requirement coverage.** Every requirement has at least one task; no
  orphaned tasks without a requirement (Spec Kit `/analyze` catches these).

**Artifact:** `tasks.md`

**Human gate:** No (task list is derived from approved plan; review if complex)

---

### Phase 3.5 — Analyze / Checklist (optional quality gate)

**Purpose:** Cross-artifact consistency before writing code.

**Skill:** `orient` (analysis portion) or standalone analysis step

**Steps:**
1. Run a read-only analysis across spec/plan/tasks detecting:
   - Duplications
   - Ambiguities
   - Underspecification
   - Constitution violations (auto-flagged Critical)
   - Coverage gaps (requirements without tasks, orphaned tasks)
2. Generate a severity-rated report (Critical → Low).
3. Generate a requirements checklist ("unit tests for requirements" — checking
   whether requirements are complete, clear, consistent, measurable).

**Guardrails:**
- Run analyze *before* implement so gaps are cheap to fix.
- Constitution violations are always Critical.
- Fix all Critical findings before proceeding to implementation.

**Artifact:** Analysis report, requirements checklist

**Human gate:** No (unless Critical findings require plan/spec revision)

---

### Phase 4 — Implement (TDD, incremental)

**Purpose:** Write code that realizes the spec per the plan, in validated
increments.

**Skill:** `implement`

**Steps (per task):**
1. Work in an isolated branch/worktree (never on main/master without explicit
   consent).
2. **RED:** Write a failing test that encodes the requirement. Run it and
   confirm it fails for the right reason.
3. **GREEN:** Write the minimal code to pass. Run and confirm pass.
4. **REFACTOR** while keeping tests green.
5. Commit with a descriptive message.
6. Self-review before handoff.
7. Log progress to session state (for resume after context loss).

**Guardrails:**
- **Hard gate: no code before a failing test.** Code written before a failing
  test is a failure. If you catch yourself writing implementation first, stop,
  write the test, verify it fails.
- **End-to-end verification required.** Anthropic found Claude "tended to make
  code changes… but would fail to recognize that the feature didn't work
  end-to-end"; explicitly require browser/CLI verification, not just "tests
  pass."
- **Reuse existing code.** Search for existing helpers before writing new ones.
  Re-implementing a utility that already exists is a top source of drift.
- **YAGNI.** Build what's asked, not a configurable framework for a future that
  may never arrive.
- **No hallucinated APIs.** Verify APIs/packages/schemas exist before using
  them. Slopsquatting is a real security risk.
- **No scope creep.** Don't redesign the system, modernize unrelated code, or
  refactor unrelated modules on your own initiative.
- **Context recovery.** Commit progress to git and keep a progress file so a
  fresh context window can resume. Compact context around 50%.
- **Three-strike rule.** After 3 failed fix attempts on the same problem, stop
  patching. Re-read the code, restate the problem, or question the architecture.

**Artifact:** Code, tests, commits, updated `tasks.md` checkboxes, session state

**Human gate:** No (per task); Yes (at phase boundary before review)

---

### Phase 5 — Review (two-stage + adversarial)

**Purpose:** Verify the work meets requirements and is well-built, using a fresh
reviewer (ideally a subagent with clean context).

**Skill:** `review`

**Steps:**
1. **Stage 1 — Spec-compliance review:** Does the code match the spec? No
   over-building? No under-building? This MUST pass before Stage 2. ("Start code
   quality review before spec compliance is passed" is listed as a Never.)
2. **Stage 2 — Code-quality review** against a checklist:
   - Clean separation of concerns
   - Proper error handling (no swallowed exceptions)
   - Type safety
   - DRY (no duplicated logic)
   - Edge cases handled
   - Architecture (sound design, scalability, performance, security)
   - Testing ("Tests actually test logic, not mocks?", edge cases, integration
     tests, all passing?)
   - Requirements ("No scope creep?", breaking changes documented?)
   - Production readiness (migration strategy, backward compatibility, docs)
3. **Categorize findings by severity:**
   - **Critical (Must Fix)** — bugs, security issues, data-loss risks, broken
     functionality
   - **Important (Should Fix)** — architecture problems, missing features, poor
     error handling, test gaps
   - **Minor (Nice to Have)** — style, optimization, docs
   - Each finding: `file:line`, what's wrong, why it matters, how to fix.
4. **Give a clear verdict:** "Ready to merge? Yes / No / With fixes."
5. **Act on feedback:** Fix Critical immediately, Important before proceeding,
   note Minor. Push back with technical reasoning if the reviewer is wrong.
6. After all tasks, run a final whole-branch review before finishing.

**Guardrails:**
- **No skipping review because "it's simple."**
- **No nitpick inflation.** Categorize by actual severity, not everything is
  Critical. Be specific (`file:line`, not vague). Explain WHY issues matter.
- **No performative agreement.** ForbIDDEN: "You're absolutely right!", "Great
  point!", and any gratitude expression. The mandated response pattern is:
  READ → UNDERSTAND → VERIFY (against codebase reality) → EVALUATE → RESPOND →
  IMPLEMENT, one item at a time. "IF any item is unclear: STOP — do not
  implement anything yet. ASK."
- **Self-review does not replace independent review.** Both are needed. The
  author is the worst reviewer of their own work.
- **Fresh context for the reviewer.** Run review as a subagent with clean
  context — an independent agent finds more than the author-agent in the same
  context.

**Artifact:** Review report with severity ratings, strengths, recommendations,
verdict

**Human gate:** Yes — review verdict determines whether to proceed

---

### Phase 5.5 — Security Audit (optional, for high-risk code)

**Purpose:** Structured security review beyond what code review catches.

**Skill:** `audit`

**Steps:**
1. **Build context** — line-by-line read, cross-function data flow, First
   Principles + 5 Whys before hunting bugs.
2. **Run available static analysis** (Semgrep, CodeQL, Snyk) or fall back to
   manual review.
3. **Categorize findings** by severity with blast radius.
4. **Verify fixes** — confirm the fix closes the vulnerability class, not just
   the specific instance. Check for variants.

**Guardrails:**
- **Zero findings does not equal clean code.** A missed variant doesn't prove
  absence.
- **Fix the root cause, not the specific exploit.** Patching one input leaves
  the hole open for others.
- **Check for variants.** If there's one SQL injection, check every query. If
  there's one path traversal, check every file access.
- **SonarQube analyses found >70% blocker vulnerabilities in LLM-generated
  code** — this is why security audit is a standalone gate, not part of review.
- Run for any code touching `auth/`, `payments/`, `user-data/`, or when an audit
  is requested.

**Artifact:** Findings report (SARIF where applicable)

**Human gate:** Yes — Critical security findings block merge

---

### Phase 6 — Verify / Finish

**Purpose:** Prove completion with fresh evidence, then integrate.

**Skill:** `session-log` (evidence gate portion)

**Steps (the "Gate Function"):**
1. **IDENTIFY:** What command proves this claim?
2. **RUN:** Execute the FULL command (fresh, complete).
3. **READ:** Full output, check exit code, count failures.
4. **VERIFY:** Does output confirm the claim? If no, state actual status with
   evidence.
5. **Only THEN make the claim** — with evidence attached.
6. Finish the branch: decide merge / PR / stop. Write the PR description from
   the spec.

**Evidence requirements per claim type:**

| Claim | Required evidence |
|-------|-------------------|
| "Tests pass" | Test-command output showing 0 failures (not "should pass") |
| "Build succeeds" | Build command exit 0 (not "logs look good") |
| "Bug fixed" | Test of original symptom passes |
| "Agent completed" | VCS diff shows changes (not the agent's "success" report) |
| "Requirements met" | Line-by-line checklist mapping to spec |
| "Regression test works" | Red-green cycle: write → pass → revert fix → MUST fail → restore → pass |

**Guardrails:**
- **No hedging language:** "should", "probably", "seems to", "I think".
- **No premature satisfaction:** "Great!", "Perfect!", "Done!" before
  verification.
- **Don't trust a subagent's "success" report** without checking the VCS diff.
- **Regression tests must be red-green-verified.** A test that passes without
  first failing (and failing again when the fix is reverted) proves nothing.

**Artifact:** Verification evidence (test/build output), PR, merged branch

**Human gate:** Yes — merge/PR decision

---

## Cross-Cutting Best Practices (for skills agents actually follow)

### 1. Make the description do the routing

The `description` field in YAML frontmatter is the most important text you write.
Claude/Codex decide whether to load a skill based *only* on this field.

- **Third-person, specific, with trigger words and boundaries.** "This skill
  should be used when the user wants to plan a feature, design an architecture,
  break down a complex task, or create a spec — even if they don't explicitly
  ask for 'planning'."
- **Be slightly pushy** to fix under-triggering. Anthropic's `skill-creator`
  advises: "Claude has a tendency to 'undertrigger' skills. To combat this,
  please make the skill descriptions a little bit 'pushy'."
- **Target 90% trigger accuracy** on an eval set of 10-20 should-trigger /
  should-not-trigger test queries.

### 2. Right altitude of specificity

Match degrees of freedom to fragility:

- **High freedom** (text heuristics) when multiple approaches are valid — let
  the model use judgment.
- **Low freedom** (exact scripts, "do not modify the command") when operations
  are fragile and consistency is critical.
- Don't micromanage where the model is already competent ("Claude is already
  very smart" — only add what it doesn't know).
- Don't leave fragile steps vague.

### 3. Progressive disclosure & token efficiency

- Only `name` + `description` (~100 tokens each) preload; the `SKILL.md` body
  loads only when triggered; `references/` and `scripts/` load only when needed.
- Keep `SKILL.md` body under 500 lines. Split rarely-co-used content into
  `references/` loaded on demand.
- Put deterministic/repetitive logic in `scripts/` the agent runs rather than
  reads.
- Every loaded token competes with conversation context — conciseness is key.

### 4. Hard gates + evidence requirements

The single highest-leverage design principle. The best skills don't just
describe good process — they *forbid* the agent from proceeding without proof.

- State an Iron Law ("NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE").
- Forbid the specific workarounds and rationalizations. Exemption clauses don't
  scope — restructure so the rule can't be dodged.
- Require fresh proof: "show the test output; exit code; count failures."
- Where possible, pair skills with hooks/CI that physically block bad behavior,
  since text instructions can be ignored under long-context drift.

### 5. Human checkpoints at phase boundaries

- **Cheap gates rot; expensive gates stay sharp.** Gates belong at: spec
  approval, plan approval, code review, merge — not at every step.
- **Escalation limits:** surface to a human after 5 review loops or 3 failed
  fixes. Bake this limit into the skill.
- **Human instructions override skills, which override default behavior.**
  `CLAUDE.md` / `AGENTS.md` takes precedence.

### 6. Scale process to task size

| Task size | Process | Gates |
|-----------|---------|-------|
| Trivial | Skip to implement | None |
| Small | Quick spec sketch → implement → review | Review only |
| Medium | Full cycle: specify → plan → taskify → implement → review | Spec, review |
| Large | Full cycle + constitution check + architecture review + audit | Spec, plan, review, audit |

Encode this scaling *into the skills themselves* — `orient` offers a "quick
spec" for trivial tasks and a full spec for complex ones, and decides whether
work needs one spec, many specs, or none.

### 7. Session state & artifact chain

Each phase writes a structured artifact to a known location:

```
.session/<task>/
├── state.json          (current phase, task progress, context summary)
├── spec.md             (from specify)
├── plan.md             (from plan)
├── research.md         (from plan)
├── data-model.md       (from plan)
├── contracts/          (from plan)
├── tasks.md            (from taskify)
├── review-report.md    (from review)
├── audit-report.md     (from audit)
└── verification.md     (from session-log)
```

This enables:
- **Resume after context loss** — a fresh agent reads `state.json` and picks up
  where the previous session left off.
- **Cross-artifact analysis** — `orient` can check consistency across spec,
  plan, and tasks.
- **Auditability** — the artifact chain is the evidence trail.

### 8. Fresh context for adversarial review

`review` and `audit` should run as separate subagent calls with clean context,
not in the same context as `implement`. This is the adversarial verifier
pattern — a second agent that independently hunts for bugs finds more than the
author-agent in the same context. Anthropic reports up to 90% speedup with
parallel subagents; the quality benefit is separate and equally important.

In `SKILL.md`, encode this as: "Run this review in a fresh subagent session
with clean context. Do not review your own implementation in the same session."

### 9. Avoid the classic pitfalls (explicitly in skill text)

- **Duplicate generation / ignoring existing code** — instruct to search and
  reuse before writing.
- **Hallucinated APIs** — verify existence before use.
- **Over-engineering** — enforce YAGNI/DRY.
- **Scope creep** — out-of-scope section + spec reviewer that rejects
  over-building.
- **False confidence** — "a passing spec test only guarantees the code matches
  the spec — if the spec is wrong, the code faithfully implements the wrong
  thing."

### 10. Portability

- Write process, not harness-specifics.
- Use the shared `SKILL.md` format (name + description frontmatter + markdown
  body).
- Keep language- and goal-agnostic; put project specifics in `constitution.md` /
  `AGENTS.md`, not the skills.
- The same file works across Claude Code, Codex, Cursor, Gemini CLI, Copilot.
- For Codex: keep SKILL.md bodies lean (32 KiB instruction file cap); test
  trigger descriptions separately (Claude and Codex under-trigger differently).

### 11. Author skills test-first

- Write should-trigger / should-not-trigger eval queries.
- Watch the agent fail without the skill.
- Write the skill.
- Watch it pass.
- Refactor to close loopholes.
- "If you didn't watch an agent fail without the skill, you don't know if the
  skill teaches the right thing."
- Test across the models you'll use (Haiku needs more guidance; Opus needs
  less explaining).

### 12. Security-vet community skills

Snyk's ToxicSkills research (Feb 2026) scanned 3,984 skills and found **36.82%
have at least one security flaw**, 13.4% contain critical-level issues, and 76
skills had confirmed malicious payloads. Before installing any community skill:

- Check `allowed-tools` in frontmatter.
- Read the full `SKILL.md` and all bundled scripts.
- Prefer reputable sources (anthropics/, obra/, trailofbits/).

---

## The Three Rigor Levels (when to use SDD vs. plain prompting)

| Level | Description | Best for | Maintenance |
|-------|-------------|----------|-------------|
| **Spec-first** | Write spec, build, spec may drift/be discarded | AI-assisted initial development, prototypes, one-off features | Lowest |
| **Spec-anchored** | Spec is living documentation, updated with code, alignment enforced by tests (BDD, contract tests) | Most production systems, long-lived code with multiple maintainers | Medium |
| **Spec-as-source** | Humans only edit spec; code is generated, never hand-edited; drift eliminated by construction | Codegen-heavy domains (OpenAPI stubs, Simulink→certified C, Tessl) | High (requires mature tooling) |

**Decision filter:** Use the full ceremony when complexity exceeds working
memory — large multi-file refactors, unfamiliar libraries, complex requirements,
multiple maintainers, integration-heavy systems. Skip or lighten it for small,
reversible, well-understood changes.

---

## Staged Build Order

1. **Start with the backbone 4 skills** — `specify`, `plan`, `implement`,
   `review` — plus a minimal `orient`. This gives the full Spec Kit/Kiro loop
   and covers the majority of value.
   - **Benchmark:** can the agent take a one-line feature request to a merged,
     tested PR with only phase-boundary approvals?

2. **Add the two enforcement skills next** — `session-log` (verify-and-finish)
   and `debug`. These are the highest-ROI guardrails because they attack the two
   failure modes research most consistently flags: false completion claims and
   guess-and-check debugging.
   - **Benchmark:** the agent never claims "done" without pasted fresh test
     output, and never patches a symptom before a written root cause.

3. **Add domain skills as needed** — `frontend` (if you build UI), `audit` (if
   you touch auth/payments/user data). Defer `taskify` as a separate skill until
   you observe it's genuinely distinct from `plan` in your workflow (it may
   start as a section within `plan` and graduate when the plan files get too
   large).

4. **Add `orient` routing last** — once the other skills exist and you can
   observe how the agent misroutes (over-applying ceremony to trivial tasks, or
   under-applying it to complex ones), tune the router to fix those specific
   failures.

---

## Thresholds That Change the Plan

| Signal | Action |
|--------|--------|
| Skills under-trigger (<90% on eval set) | Rewrite descriptions before touching bodies |
| Agent still skips gates | Move the gate into a hook/CI check that runs deterministically |
| Review/verification loops exceed 5 iterations | Escalate to human (bake this limit into the skill) |
| Fixes fail 3× | Question the architecture; escalate to human |
| Token cost/latency climbs | Audit for a bloated skill doing too much; split it |
| Codex truncates instructions | Keep SKILL.md under 32 KiB; push detail to `references/` |

---

## Caveats

- **Fast-moving ecosystem.** superpowers and cc-sdd are actively evolving.
  Verify exact file/skill names against the current repo before copying.
- **Some figures are from vendor/community sources, not controlled studies.**
  Star counts and compliance figures are directional, not verified. The 90%
  trigger-accuracy figure is a target from Anthropic's guide, not a measured
  population statistic. The arXiv SDD paper's "up to 50% error reduction" is
  based on "nascent" empirical studies.
- **Skills are instructions, not enforcement.** Even well-written skills can be
  ignored under long-context drift. The durable fix is pairing them with
  hooks/sandbox/execpolicy for truly dangerous operations. Skills don't remove
  the need for a final human review, especially for frontend nuance and security
  findings.
- **Security risk in community skills is real** (Snyk ToxicSkills: 36.82% have
  at least one flaw). Vet before installing.

---

## Reference Implementations

| Framework | Stars | Key contribution | Skills count |
|-----------|-------|------------------|--------------|
| [obra/superpowers](https://github.com/obra/superpowers) | 238k+ | Hard-gated process skills (TDD, verification, debugging, two-stage review). Model for Iron Law pattern. | 14 |
| [github/spec-kit](https://github.com/github/spec-kit) | — | Reference SDD command set (constitution → specify → clarify → plan → tasks → analyze → implement). | 9 commands |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | — | 21+ specialized agent personas, structured handoffs, constitution-first. | 21+ agents |
| [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | 58k+ | Context engineering, fresh-instance-per-task, wave-based parallel execution. | Framework |
| [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | — | Kiro-style SDD as 17 portable skills across 8 harnesses. Discovery router, fresh TDD implementer per task, auto-debug subagent. | 17 |
| [anthropics/skills](https://github.com/anthropics/skills) | 141k+ | Canonical skill format. `frontend-design` and `simplify` are strong examples. | — |
| Trail of Bits skills | — | Gold standard for security: context building, differential review, sharp edges, static analysis. | — |

---

## Mapping: This Workflow → Existing Better-Coding Skills

| Workflow phase | Existing skill | Status |
|----------------|---------------|--------|
| Phase 0 — Steering | (not yet a skill) | Needs `orient` |
| Phase 0.5 — Routing | (not yet a skill) | Needs `orient` |
| Phase 1 — Specify | `better-coding-plan` (partially) | Currently combines specify + plan + taskify; could split |
| Phase 2 — Plan | `better-coding-plan` (partially) | See above |
| Phase 3 — Task Breakdown | `better-coding-plan` (partially) | See above |
| Phase 3.5 — Analyze | (not yet a skill) | Needs `orient` or standalone |
| Phase 4 — Implement | `better-coding-workflow` | Exists, covers TDD + discipline |
| Phase 5 — Review | `better-coding-review` | Exists, two-stage + severity |
| Phase 5.5 — Security Audit | `better-coding-audit` (partially) | Currently whole-repo; could add security-focused mode |
| Phase 6 — Verify / Finish | (not yet a skill) | Needs `session-log` |
| Debug | `better-coding-debug` | Exists, four-phase + post-mortem |
| Frontend | `better-coding-frontend` | Exists, a11y + UX + i18n + privacy |

### Restructuring options

**Option A — Keep current 6 skills, add 2 new ones:**
- Add `orient` (router + steering + analysis)
- Add `session-log` (artifact chain + evidence gate)
- Keep `better-coding-plan` as-is (combines specify + plan + taskify — works for
  single-agent use where the split would add overhead)
- Rename for clarity: `better-coding-workflow` → `better-coding-implement`

**Option B — Split into 10 skills per the research:**
- Split `better-coding-plan` into `specify`, `plan`, `taskify`
- Add `orient`, `session-log`
- Rename `better-coding-workflow` → `implement`
- Keep `review`, `audit`, `debug`, `frontend`
- Total: 10 skills (matches the research recommendation exactly)

**Recommendation:** Start with Option A (8 skills) for pragmatic use; graduate
to Option B (10 skills) if `better-coding-plan` proves too large or if the
specify/plan/taskify phases need to be invoked independently.
