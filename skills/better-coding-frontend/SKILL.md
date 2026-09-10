---
name: better-coding-frontend
description: "Build or improve a UI component, page or interaction with explicit props, states and existing design tokens. Also use for focused UI/accessibility review; respect the requested build or read-only mode."
metadata:
  version: "3.0.0"
  license: Apache-2.0
---

# Better Coding Frontend

Translate the brief into an interface that fits its product and works in real
states. This skill is stack-neutral and includes focused verification.

## Establish the component contract

Read applicable project instructions, the existing components, styles, framework
version and tests. Reuse the project's primitives and tokens; preserve the chosen
stack. Do not assume React, shadcn/ui, Tailwind or any particular icon package.

In one or two sentences, state the component's job and the intended change.
Define the meaningful props/schema: required, optional and nullable fields;
callbacks; variants; pending, empty and failure states when data is asynchronous.
Reuse an existing type instead of duplicating it. Define what missing data
renders; do not confuse zero, false, empty string and null.

For a concrete typed example and a short implementation pattern, load
[references/component-contracts.md](references/component-contracts.md).

## Build within the brief

- Follow supplied screenshots, tokens and visual constraints. Do not invent
  shadows, animations, gradients or new token systems unless the brief calls
  for them. For an open visual brief, choose a coherent direction appropriate
  to the audience; an available design skill may help.
- Reuse semantic controls, labels and established focus behavior. Make actions
  keyboard-operable and preserve visible focus. Retain entered values on errors
  and provide useful recovery. Avoid duplicate submissions where consequential.
- Fit real content at narrow and wide widths; check long labels, missing data
  and overflow. Use the project's locale/i18n patterns. Do not add a translation
  framework or language selector to a single-language edit without a requirement.
- Render untrusted content safely. Preserve privacy choices; do not introduce
  analytics, remote fonts, embeds or external asset calls as incidental styling.
  Identify actual data flows instead of asserting blanket legal compliance.
- Investigate real rendering/data bottlenecks before adding memoization or
  virtualization. Check request sequencing and expensive dependencies first.
  Lazy-load non-critical assets without delaying the critical initial content.

For dialogs, forms, keyboard behavior or accessibility review, load
[references/accessibility.md](references/accessibility.md).
For chat/agent interfaces, inspect available project components and their APIs
before introducing a library such as AI Elements.

## Verify the user experience

Run the relevant existing component/type/build checks. When a browser is
available, render the actual changed view, exercise its main interaction and
inspect at least a narrow and a wide viewport. Include the relevant null/empty,
loading or error state and keyboard path. A screenshot checks appearance;
interaction assertions check behavior.

Use [references/browser-check.md](references/browser-check.md) for browser
verification. If unavailable, report the checks actually completed and the visual
or interaction checks still outstanding. Do not fabricate a screenshot result.

In review mode, leave implementation files untouched and report only concrete
issues with location, affected user behavior and fix direction. In build mode,
finish with changed behavior, checks and material limitations. Avoid a mandatory
redesign, exhaustive accessibility claim or repeated design narration.
