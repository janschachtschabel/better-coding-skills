---
name: better-coding-frontend
description: "Build or improve a UI component, page or interaction with explicit props, states and existing design tokens. Also use for focused UI/accessibility review; respect the requested build or read-only mode."
metadata:
  version: "3.1.0"
  license: Apache-2.0
---

# Better Coding Frontend

Build and review interfaces that fit the product, communicate clearly and work
with real content, missing data, keyboard input and different viewports. Preserve
accessibility, usability, design consistency, relevant localization, privacy and
performance as explicit engineering concerns. Do not equate rendering with completion.

For an existing product, follow its framework, components, screenshots and tokens.
For an open design brief, choose a coherent direction grounded in purpose and
audience. An available design specialist may help; this skill works on its own.

## Two modes

The same principles apply whether you are **building** new UI or **auditing**
existing UI — only the output differs.

* **Build mode** — the checklists below are a *quality floor* to hit as you
  write. Design for the states and the keyboard user from the start; retrofitting
  accessibility is far more expensive than building it in. Where tooling allows,
  screenshot the rendered result and self-critique against these checklists —
  a picture catches what reading the code misses.
* **Audit mode** — walk the checklists against existing UI and report findings
  read-only, in the format at the end. State which files/components you reviewed.
  Do not silently rewrite; report, then fix only if asked.

Infer build versus review from the request; ask only if the distinction remains
materially unclear. A review keeps implementation files unchanged unless fixes
are also requested. Preserve the user's actual brief throughout implementation.

## Component and data contract

Read the existing implementation, types, callers, tokens and tests. Before markup,
state the component's job and define the relevant props/schema, callbacks and
variants. Reuse existing types. Distinguish required fields, optional fields and
nullable values; specify what missing values render. Preserve valid zero/false
values rather than treating every falsy value as missing.

For data-driven components, define pending, success, empty, error and partial/stale
states that can actually occur. Keep fetching/retry state at the established
boundary; a display-only card does not need a new data layer. Specify consequential
submission, cancellation and duplicate-action behavior.

Read [references/component-contracts.md](references/component-contracts.md) when
creating or changing props and null/state behavior. Its SummaryCard example shows
a typed contract and a small rendering pattern. A brief should connect component,
props, existing primitives/tokens and expected fallback text; it need not invent
shadows, animations or an entire styling system.

---

## Stack-neutral by default

Use native HTML semantics, CSS and established component primitives. Inspect the
installed framework version and its documentation before relying on an API.

- **Angular/Material:** preserve existing focus, labels and theming behavior;
  verify overrides rather than assuming a library component guarantees accessibility.
- **React/Next.js:** use semantic controls and the supported focus/ref APIs for
  the installed version. Check client/server ownership, hydration and serializable
  props; never share mutable request/tenant state across users in server rendering.
- **Vue/Svelte:** preserve their actual binding/event contracts and lifecycle
  cleanup. Use supported reduced-motion handling without inventing store APIs.
- **Web Components:** check shadow-boundary names, labels, focus, keyboard behavior
  and form participation. A role or delegatesFocus option does not implement a widget.
- **Plain HTML/CSS:** favor platform behavior before custom interaction code.

Do not switch a project to React, Tailwind, shadcn/ui or another stack merely because
an example uses it. For chat/agent UI, inspect available components and APIs before
introducing AI Elements or another dependency.

---

## 1. Accessibility (WCAG 2.2 AA, pragmatic)

Use the project's accessibility target; when unspecified, use WCAG 2.2 AA as a
practical technical target and report actual checks. Legal obligations depend on
the product and jurisdiction and are not established by this skill. Preserve native
semantics and test interaction, not just the presence of ARIA attributes.

### Contrast (SC 1.4.3 / 1.4.11)

* **Normal text ≥ 4.5:1**, **large text ≥ 3:1** (large = 24px, or 18.66px bold).
* **UI components and meaningful graphics ≥ 3:1** — check the parts required to identify controls and states against adjacent colors,
  applying the criterion exceptions rather than requiring every border to contrast.
* Check hover/active/focus states too, not just the resting state. Disabled
  elements are exempt, but don't rely on faded colour alone to signal "disabled."
* Re-check in dark mode and over images/video — the ratio must hold on every
  frame/background.

### Colour is never the only signal (SC 1.4.1)

Errors, statuses, links, and required fields must carry a non-colour cue too:
text, an icon, an underline, a shape. A red border alone is insufficient; add a textual explanation and programmatic
association. An icon alone does not establish accessible error handling.

### Keyboard operability (SC 2.1.1 / 2.4.7)

* Everything actionable is reachable and operable by keyboard alone (Tab, Enter,
  Space, arrows, Esc). No keyboard traps.
* **Visible focus indicator** on every interactive element — never
  `outline: none` without a stronger replacement.
* Logical focus order following the visual order.
* Manage focus on route changes and when opening/closing dialogs (move focus in,
  restore it on close, contain focus while a modal is active).
* Skip-to-content link present on multi-section pages.
* Custom widgets implement expected keyboard patterns (ARIA Authoring Practices
  Guide is the reference): arrow keys for listboxes/tabs/menus, Enter/Space for
  buttons, Esc to close overlays.

### Semantics & structure (SC 1.3.1 / 4.1.2)

* Use the right element: `<button>` for actions, `<a href>` for navigation,
  `<label>` tied to every input, headings that represent the content hierarchy, lists as lists, `<table>` for tabular data.
* Reach for ARIA only when no native element fits; a wrong ARIA role is worse
  than none. Every custom control needs role + name + state.
* Every meaningful image has alt text; decorative images have empty `alt=""`.
* Inputs have programmatic labels (not placeholder-as-label).
* `aria-live` regions for dynamic content updates (toasts, notifications, async
  results). Use `polite` by default; `assertive` only for urgent updates.
* `aria-describedby` to link inputs to their help text and error messages.

### Motion & zoom (SC 2.3.3 / 1.4.4 / 1.4.10)

* Respect `prefers-reduced-motion`: gate non-essential animation behind it.
* Check text resizing to 200% and reflow at a 320 CSS-pixel equivalent width;
  these are distinct checks. Preserve content/actions and account for criterion
  exceptions such as genuinely two-dimensional tables.
* Avoid flashing content; assess any exception against the actual WCAG thresholds.
* Honor the product's supported color modes; verify contrast in each instead of
  adding a dark-mode system to every component edit.

### Target size (SC 2.5.8 — new in 2.2)

* For a WCAG 2.2 AA target, check 24×24 CSS-pixel targets or the applicable spacing
  and criterion exceptions; do not flag every inline link as a failure. Larger
  targets can improve touch usability when the layout supports them.
* Adequate spacing between targets so neighbours aren't mis-tapped.

### Accessibility verification

Read [references/accessibility.md](references/accessibility.md) for dialogs,
forms, custom widgets or an accessibility assessment; follow relevant APG patterns
and exact criterion exceptions. The core checks above still apply.

- Run the project's available automated accessibility checks; do not treat a scan
  as complete conformance or invent a universal percentage of issues it detects.
- Exercise keyboard order/activation, visible and unobscured focus, modal reopening,
  zoom/reflow, reduced motion and rendered contrast in consequential states.
- Use a real screen reader for critical journeys when available. Distinguish that
  result from a simulated keyboard event or accessibility-tree inspection.
- Record which checks ran and what remains unverified. Do not claim accessibility
  certification from screenshots, markup inspection or a passing axe run alone.

---

## 2. Usability & UX Patterns

Good UX is mostly about honestly handling the states beyond the happy path.

### Handle all states, not just the full one

Identify which states the component can actually enter and design those deliberately:

* **Loading** — skeleton or spinner with layout that doesn't jump when data
  arrives (reserve space; avoid layout shift). Show progress without disguising slow or stalled work.
* **Empty** — an empty screen is an invitation to act: say what would be here and
  how to add the first item, not a blank void.
* **Error** — explain what went wrong and how to recover, in the interface's
  voice; never a raw stack trace or a vague "Something went wrong." Offer a
  retry action where applicable.
* **Partial / stale** — loading more, optimistic updates, offline, cached data
  with a freshness indicator.

### Forms (where usability is won or lost)

* Label every field; mark required fields in text, not colour alone.
* Validate at the right time (on blur / on submit, not aggressively on every
  keystroke), and put the error message *next to the field*, tied via
  `aria-describedby`.
* Keep entered data on error — never clear the form.
* Use correct input types and `autocomplete` so mobile keyboards and password
  managers work. Use `inputmode` for numeric entry on mobile.
* The submit action names what it does ("Create account", not "Submit") and
  keeps that name through the flow (button "Publish" → toast "Published").
* Multi-step forms show progress and allow backward navigation without data loss.
* Inline validation for format errors (email, phone); submit validation for
  business rules (unique username).

### Feedback & affordance

* Give prompt, perceivable feedback for actions; expose pending state for work
  that takes time, without adding a toast to every minor interaction.
* Prevent consequential duplicate submission in the appropriate UI/server layer;
  keep the action label understandable and expose progress.
* Provide confirmation or undo for consequential destructive actions, proportionate
  to recoverability; do not add a confirmation modal to every reversible edit.
* Interactive elements look interactive (cursor, hover state) and non-interactive
  ones don't.
* Loading states are distinguishable from disabled states.

### Clarity

* Name things by what the user controls, not how the system is built
  ("notifications", not "webhook config").
* Sentence case, plain verbs, no filler. One job per element.
* Error messages tell the user what to do, not what went wrong technically.
  "Enter a date in DD.MM.YYYY format" not "Invalid date string."

---

## 3. Design Quality & Anti-Slop

Choose visual direction from the supplied brief, audience and product vocabulary.
An available frontend-design specialist can help on open design work. This section is the stack-neutral floor
that keeps an interface from reading as generic AI output — expressed as
principles, never fixed colour or font values.

**For an open design brief,** make the information hierarchy, typography, palette
and layout deliberate. Use real subject matter instead of generic filler. For an
existing design or precise screenshot/token brief, follow those choices exactly;
do not impose a differentiator, new palette or redesign on a component fix.

### Consistency through a system, not one-off values

* Derive spacing, colour, type, and radius from the project's **design tokens /
  theme** (Material 3 tokens, CSS custom properties, a Tailwind/theme config) —
  not hardcoded hex, px, or ad-hoc values scattered per component. One change to
  a token should propagate everywhere.
* Follow a consistent spacing scale rather than arbitrary margins/paddings; the
  specific scale is the project's choice, but *pick one and hold to it*.
* Reuse existing components and variants before inventing a new one-off; a fourth
  slightly-different button is a smell.
* Dark mode is a token variation, not a separate set of hardcoded values.

### Avoid the generic-AI defaults

Don't reach for the statistically-average look. Common tells to avoid *unless the
brief genuinely calls for them*:

* A wall of equal-weight cards in a uniform grid as the default layout for
  everything.
* Decorative gradients and glows that carry no meaning; purple-on-white "SaaS"
  defaults.
* Overused AI-default typefaces used without intent.
* Flat visual hierarchy where everything competes — no clear primary anchor per
  screen.
* Drop shadows on everything instead of using spacing and contrast for hierarchy.

Instead: establish one clear focal point per view, let hierarchy come from real
differences in size/weight/space (not decoration), and make structural devices
(dividers, numbering, labels) encode something true about the content rather than
ornament it.

### Motion serves meaning

* Animate to communicate — state changes, spatial relationships, where something
  came from or went. If a motion doesn't improve clarity or hierarchy, remove it;
  scattered decorative motion is itself an AI-slop tell.
* Keep it quick (150-300ms) and interruptible; and always gate non-essential
  motion behind `prefers-reduced-motion` (see §1).
* If transitions are requested, use supported project/platform capabilities and
  verify focus, interruption and reduced-motion behavior; do not add them by default.

### Restraint

For open visual work, choose a focal point appropriate to the brief. For constrained
work, reuse supplied tokens and avoid invented shadows, gradients or animation. When a screen feels busy,
the fix is usually removal, not addition — cut any element that doesn't earn its
place.

---

## 4. Responsive & Cross-Device

* **Mobile-first**: design the small screen, then enhance up. It's harder to
  retrofit down.
* Check target size/spacing under the applicable accessibility criteria and
  exceptions; verify neighboring controls are practical to hit.
* Fluid layouts (flex/grid, relative units) over fixed pixel widths; test at
  narrow widths, not just named breakpoints.
* Don't hide essential functionality on mobile; reflow it.
* Respect safe areas and avoid content under notches/system bars (`env(safe-area-inset-*)`).
* Test with real content lengths (long names, long translations — relevant for
  multilingual/i18n UIs) rather than tidy placeholder text.
* Test on real devices when available or required; emulation does not establish
  actual touch, browser chrome or virtual-keyboard behavior. State coverage honestly.
* `viewport` meta tag correct (`width=device-width, initial-scale=1`); no
  `user-scalable=no` (it violates WCAG 1.4.4).

---

## 5. Internationalization (i18n)

Preserve the project's localization choices and planned locales. Apply the checks
below where localization or the data contract requires them. For a single-language
edit without an i18n requirement, use consistent text and locale-correct formatting;
do not introduce a translation framework or language selector as incidental work.

* **Existing translation layer:** route new user-facing text through its i18n function
  (`t('key')`, `i18next.t()`, `ngx-translate`, `vue-i18n`, `svelte-i18n`).
  This includes button labels, error messages, aria-labels, and toast text.
* **String keys are semantic, not positional**: `user.profile.save_button` not
  `button.text1`.
* **Pluralization** — use the i18n library's plural rules, not string
  concatenation. "1 item" / "2 items" / "5 items" differs by language (some have
  3+ plural forms: Arabic, Russian, Polish).
* **RTL support** — for supported right-to-left languages (Arabic, Hebrew), verify layout and interaction direction.
  Use logical properties (`margin-inline-start`, `padding-inline-end`) not
  physical (`margin-left`). Use `dir="auto"` for user-generated content.
* **Text expansion** — test actual long translations, names and error messages.
  Layouts must survive text expansion without truncation or overlap. Don't use
  `text-overflow: ellipsis` on critical content.
* **Date/time/number formatting** — use `Intl.DateTimeFormat`, `Intl.NumberFormat`
  with the user's locale. Never format dates/numbers manually with string
  concatenation.
* **Currency** — display in the user's locale format; don't assume symbol
  placement ($1 vs 1€ vs 1 £).
* **Character encoding** — UTF-8 everywhere. Test with non-ASCII names
  (Müller, José, 王, الأحمدي).
* **Bi-di isolation** — use `<bdi>` or `dir="auto"` for user-generated content
  mixed into a page with a different base direction.

---

## 6. Privacy and external data flows

Map actual data flows rather than claiming compliance from a visual inspection.
For new UI work, reuse same-origin assets and established consent/privacy controls.

- Avoid introducing remote fonts, icon assets, analytics, embeds or CDN scripts
  as incidental styling. Where external services are required, identify transmitted
  data and follow the project's consent, disclosure and retention requirements.
- Keep non-essential tracking behind the applicable consent mechanism; preserve
  meaningful accept/reject choices. Do not assume a no-cookie embed sends no data.
- Do not put tokens or sensitive form data into URLs, diagnostic logs or unnecessary
  client persistence. Minimize stored data and define clearing/expiry behavior.
- Reuse pinned, reviewed dependencies and verify asset provenance/licensing when
  adding assets. Build-time installation and runtime requests have different effects.
- Treat user-generated markup and links as untrusted; use the framework's safe
  rendering and established sanitization policy. A preview must not execute content.
- Distinguish an observed unwanted data flow, a product-policy violation and an
  unverified legal question. Verify current authoritative requirements before
  making a jurisdiction-specific compliance assertion.

---

## 7. Frontend Performance (perceived)

Prioritize the user-visible bottleneck. Measure representative behavior before
optimizing and compare after the change. First inspect request waterfalls, large
bundles and server/client data boundaries; then investigate rendering and local work.

- Start independent reads concurrently where the actual APIs allow it; retain
  ordering for dependent reads and mutations. Do not parallelize side effects blindly.
- For React/Next.js, check request-scoped deduplication, minimal serialized props,
  safe server actions and absence of shared mutable per-user server state.
- Avoid effects for state that can be derived directly, unstable list identity,
  stale closures and leaked listeners/timers. Inspect installed framework/compiler
  behavior before adding memoization; a hook is not evidence of an optimization.

* No layout shift as content/fonts load (reserve space; `font-display: swap`
  with a matched fallback metric; `aspect-ratio` on images and containers).
* Lazy-load below-the-fold images and heavy/non-critical components; set explicit
  image `width`/`height` (or `aspect-ratio`) to prevent reflow.
* Don't ship a full library for one helper; import per-function / tree-shake.
* Investigate costly rerenders and growing lists. Virtualize when measurements
  and UX justify it; preserve keyboard, findability and assistive-technology behavior.
* Serve modern image formats (WebP/AVIF) at appropriate sizes; `srcset` for
  responsive images.
* Code-split routes and large dependencies (dynamic `import()`).
* Preload critical resources (fonts, hero images) with `rel="preload"`.
* Bundle analysis: check for duplicate dependencies, large polyfills, unused
  exports. Use the project's bundle budget and actual route payload; do not invent
  one universal byte limit.
* Inspect LCP, CLS and INP where relevant, against the project's performance
  targets and current primary guidance. Distinguish laboratory observations from
  representative field measurements; a single local run does not prove field health.

---

## 8. Frontend Testing Strategy

* **Unit tests** for pure logic (utilities, reducers, state transformations,
  formatters). Fast, isolated.
* **Component tests** for rendering, interaction, and accessibility
  (Testing Library, `@testing-library/angular`, `@vue/test-utils`,
  `@testing-library/svelte`). Test behavior, not implementation details.
  Query by role/label/text, not by CSS class or test-id when possible.
* **Accessibility tests** in CI: `jest-axe`, `@axe-core/playwright`, `pa11y`.
  Supplement automated checks with keyboard and screen-reader testing;
  record the actual coverage without claiming a universal detection percentage.
* **Visual regression tests** for critical components (Storybook + Chromatic,
  Playwright screenshots). Catch unintended visual changes.
* **E2E tests** for critical user journeys (Playwright, Cypress). Keep the
  number small — E2E is slow and flaky-prone. Cover the changed critical journeys and significant failure modes;
  use component/unit checks for permutations they can establish more efficiently.
* **Test the states** — not just the happy path. Test loading, empty, error,
  and partial states explicitly.
* **Test keyboard interaction** — Tab through, activate with Enter/Space,
  verify focus management in dialogs and route changes.

---

## Build-mode quality floor (checklist)

Before calling a piece of UI done:

```
[ ] Keyboard: full flow operable, visible focus, no traps, skip-link present
[ ] Contrast: text ≥ 4.5:1 (large ≥ 3:1), UI/icons ≥ 3:1, incl. states & dark mode
[ ] Colour is never the only signal
[ ] Semantics: elements, labels, hierarchy, alt text and relevant asynchronous announcements
[ ] Design system: values from tokens/theme, consistent spacing scale, no one-off hardcoded values
[ ] Hierarchy: one clear focal point per view; no generic-AI card-grid/gradient defaults
[ ] States: loading, empty, error, partial all handled
[ ] Forms: labelled, validated at the right time, data preserved on error, correct input types
[ ] Responsive: narrow/wide views, zoom/reflow and target criteria including exceptions
[ ] Motion: prefers-reduced-motion respected; quick and interruptible
[ ] i18n: existing patterns, applicable plural/locale/RTL rules and long content tested
[ ] Privacy: external requests/data storage reviewed; applicable consent behavior preserved
[ ] Performance: layout stability and critical content checked; optimizations have evidence
[ ] Testing: relevant component, browser and accessibility checks run; unavailable checks identified
```

---

## Verify the rendered flow

Read [references/browser-check.md](references/browser-check.md) for UI changes or
an interaction assessment. Use the project's runner or available browser capability,
inspect its instructions and exercise the actual view when available. Check narrow
and wide viewports, the main action, relevant null/loading/empty/error state and
keyboard path. Inspect screenshots for clipping, hierarchy, focus and feedback;
assert interactions and consequential state separately.

For design work, compare the rendered result with the brief, correct concrete
mismatches and verify the affected view again. A screenshot alone does not prove
submission, persistence or authorization. If a browser cannot run, complete available
source/type/component checks and state the visual/interaction coverage still missing.

## Review output and completion

In review mode, report concrete findings with component/file, triggering state,
affected user behavior, consequence and fix direction. Use P0–P3 for defects,
consistent with review/audit, and separate optional design suggestions or unverified
risks. State covered views and checks actually run; do not imply a complete
accessibility or legal audit from a sample.

Use consequence, reachability and the affected flow to set severity: P0 is immediate
severe harm in normal use; P1 is a demonstrated serious security, data-loss or
core-function failure; P2 is a concrete defect with bounded impact; P3 is a minor
actionable defect. Do not classify every accessibility or rendering error as P1.
Explain which users and essential actions are blocked before raising severity.

For a potential injection, trace where the content comes from and whether an
attacker can reach the unsafe sink. A plain-text contract violation can be confirmed
while exploitability remains unverified; report those conclusions separately.
Check callers, escaping and component-library behavior that could disprove a lead.
Source inspection and a mocked DOM do not establish actual browser execution.

In build mode, finish with the changed behavior, relevant checks/results and material
limitations. Preserve the requested stack and design. No mandatory companion skill,
redesign or external publication is implied by using this skill.
