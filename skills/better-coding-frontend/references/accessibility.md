# Focused accessibility checks

Inspect the actual interaction and state; static markup and automated scans
cannot establish complete accessibility compliance.

- Use native buttons, links, labels, headings and lists where they fit.
  Decorative icons should not repeat an accessible name.
- Keep every action reachable by keyboard with visible focus. For composite
  widgets, follow the corresponding WAI-ARIA Authoring Practices pattern.
  Do not add a generic role and assume it supplies keyboard behavior.
- For a modal, move focus in, keep it within the active modal, support expected
  dismissal and restore focus sensibly. Test repeated opening and closing.
- Connect field errors/help to inputs; preserve entered data after failure.
  Announce relevant asynchronous status without announcing every streamed token.
- Check readable contrast in the rendered states, not just token names. For a
  WCAG 2.2 AA target, normal text generally needs 4.5:1 and large text 3:1;
  applicable non-text UI contrast is 3:1. Check criterion exceptions.
- Test zoom and narrow reflow, long content, target spacing and reduced motion.
  WCAG 2.2 target size has exceptions; do not report every small inline link as
  a violation merely because it is below 24 CSS pixels.
- Record which keyboard, automated and screen-reader checks were actually done.
  A simulated keypress or an axe pass is not a screen-reader test.

For exact criterion wording or a conformance claim, check the current
[WCAG recommendation](https://www.w3.org/TR/WCAG22/) and the relevant
[APG pattern](https://www.w3.org/WAI/ARIA/apg/patterns/).
Distinguish observed usability defects from unverified legal requirements.
