# Community research and v3 design decisions

Historical record of the initial v3 draft at commit
58162e5aa370607b4f1665430eddf54534b75be6. Its instruction-size measurements and
validation results describe that draft, not the current corrected skills.
See the [v3.1 correction](community-synthesis-v3.1.md). The initial compression was not
a sufficient measure of preserved instruction coverage or improved quality.

Checked on **2026-09-10**. Repository baseline:
ec5fa46bd3632c8e040b8160b1059f7acf47be31.

The recommendation is four everyday skills plus two optional specialists.
Selection follows the maintainer's actual usage: plan, workflow, review and audit.
Debug and frontend add different capabilities; boot, routing and proof of work
do not each need a separate discoverable skill.

## Popular projects in the researched selection

These are repository stars from GitHub's repository API at retrieval time.
They are not individual-skill installations, active users, quality scores or
a complete ranking of every coding skill. Collections and individual projects
are labeled separately. [Machine-readable snapshot](github-snapshot.json).

| Project | Stars | What it provides |
| --- | ---: | --- |
| [Superpowers](https://github.com/obra/superpowers) | 284,395 | Development workflow framework and composable skills |
| [Matt Pocock's skills](https://github.com/mattpocock/skills) | 258,383 | Engineering skills, planning, review and handoffs |
| [Anthropic skills](https://github.com/anthropics/skills) | 175,551 | Official collection including design, creation and MCP skills |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | 134,208 | Simplification-oriented coding, review and audit |
| [Vercel agent-skills](https://github.com/vercel-labs/agent-skills) | 31,027 | React performance, composition and UI review guidance |
| [OpenAI skills](https://github.com/openai/skills) | 26,824 | Codex task skills and supporting tools |
| [Trail of Bits skills](https://github.com/trailofbits/skills) | 7,030 | Specialized security analysis |
| [Playwright skill](https://github.com/lackeyjb/playwright-skill) | 3,113 | Browser automation with executable helpers |
| [AI Elements](https://github.com/vercel/ai-elements) | 2,425 | Component library/registry for AI interfaces; a different category from a workflow framework |

The [skills.sh all-time directory](https://www.skills.sh/) separately displayed
frontend-design at 872.5K, vercel-react-best-practices at 702.5K and
web-design-guidelines at 622.3K. These are directory-reported install counts,
not GitHub stars. Grouped/duplicate entries and moving counts make a universal
"most popular" claim misleading.

## Primary sources and what changed

| Source inspected | Useful idea | Decision in this collection |
| --- | --- | --- |
| [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Test realistic tasks and distinguish selection from execution | Add behavioral fixtures and routing cases; avoid claiming a benchmark from structural checks |
| [Anthropic frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | Make visual decisions fit the actual brief | Preserve existing tokens and user direction; deliberate styling only for open design briefs |
| [Anthropic mcp-builder](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) | Explicit schemas, useful tool descriptions, bounded results and realistic tool flows | Add conditional API/MCP contract reference; no extra MCP skill for every project |
| [Superpowers systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | Investigate before speculative patches | Keep reproduction and hypothesis testing; avoid rigid gates that block valid mitigation |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Remove unnecessary implementation and process | Remove speculative abstractions and line-count mandates; keep checks needed by actual risks |
| [Vercel React practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | Prioritize expensive I/O and loading patterns over minor render tuning | Check sequencing and dependencies before memoization; keep the core stack-neutral |
| [Vercel Web Design Guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | Concrete, located UI findings | Add focused accessibility and browser references; avoid a mandatory network fetch for each edit |
| [OpenAI gh-fix-ci](https://github.com/openai/skills/blob/main/skills/.curated/gh-fix-ci/SKILL.md) | Resolve the exact failed run and extract actionable logs | Add CI diagnosis reference; preserve authorization already provided by the user |
| [Playwright skill](https://github.com/lackeyjb/playwright-skill/blob/main/skills/playwright-skill/SKILL.md) | Actual browser execution, correct server URL, temporary automation | Prefer existing runner, verify real interaction and avoid duplicate harness installation |

Reviewed source blob SHAs for reproducibility:

- Anthropic skill-creator: 65b3a402dbd09b8e83f9d637c6b553875189085c.
- Anthropic mcp-builder: 8a1a77a47d141967b246adb4da4f91037578ff7d.
- Superpowers systematic-debugging: 095d194ac041502905f15b01d22d294fb94db8b2.
- Vercel web-design-guidelines: ceae92ab319216a68274168fba9b63b998b65997.
- OpenAI gh-fix-ci: 76bdeb6a7bff93cbe924c0652f1fd7a3c3ffc46c.
- Playwright skill: 8e002881ae65ebfa13f61a99d50678622c0ae5bf.

The supplied [Firecrawl overview](https://www.firecrawl.dev/blog/best-claude-code-skills)
was used as a discovery source. Technical decisions above were checked against
primary repositories. Its popularity/performance claims are not treated as
controlled evidence of this collection's quality.

## Corrections to the supplied overview

- Anthropic frontend-design provides visual guidance; the inspected skill is not
  a catalog of "50 styles" and does not require a fixed UI stack.
- AI Elements is a component library/registry, so its component count and
  repository popularity are not directly comparable with a workflow skill.
- A marketplace list is not a measured quality ranking. Directory install counts
  and repository stars must remain separate.
- Strong mandatory phrasing and many process stages do not establish better
  coding results. Their value must be tested on actual tasks.

## What v2 made expensive

The baseline had 3,527 lines in ten entrypoints. The four frequently used skills
alone had 1,799 lines. Rules and checklists repeated across planning, workflow,
review, audit and verify.

Specific problems removed:
- Full implementation code in plans, followed by writing it again during coding.
- Reload instructions based on an assumed context-unloading marker.
- Default expansion into all phases and extra confirmations.
- TDD and i18n as blanket rules even for unrelated low-impact edits.
- Automatic decomposition based on file size and arbitrary complexity thresholds.
- Audit score arithmetic without a measurable underlying rubric.
- Inconsistent review/audit severity, broad claims of compliance and inaccurate
  assumptions that global/project precedence is the same in every host.

## Measured instruction size

Counts include frontmatter. Words use whitespace splitting, not a model tokenizer.
All text uses normalized newlines. [Raw counts](instruction-size-v3.json).

| Scope | v2 words | v3 words | Reduction |
| --- | ---: | ---: | ---: |
| Four core entrypoints | 11,527 | 2,157 | 81.3% |
| All entrypoints (10 → 6) | 23,617 | 3,109 | 86.8% |
| Entire skill Markdown, including every new reference | 23,617 | 5,524 | 76.6% |

There are 413 lines in the six v3 entrypoints and 298 in conditional references.
References are not intended to load together.

Reproduce from a Git checkout with the baseline commit available:

    python scripts/skill_metrics.py --baseline ec5fa46bd3632c8e040b8160b1059f7acf47be31

This measures instruction size only. It does not demonstrate equivalent total
token savings, lower latency, better model accuracy or fewer production bugs.
Those require controlled task-level comparisons.

## Compatibility, accessibility and provenance

Installation paths were checked against
[OpenAI](https://learn.chatgpt.com/docs/build-skills),
[Claude Code](https://code.claude.com/docs/en/skills),
[Cursor](https://cursor.com/docs/skills) and
[Cascade](https://docs.devin.ai/desktop/cascade/skills).
Local paths do not imply automatic account/cloud installation.

Accessibility references use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and
[WAI-ARIA APG](https://www.w3.org/WAI/ARIA/apg/patterns/).
Engineering observations are not blanket legal or accessibility certification.

The v3 prose/examples are independently written; upstream implementations and
license files are not copied into skills. The collection retains its previously
declared Apache-2.0 license. Each external project keeps its own licensing terms,
including per-skill terms where applicable. Historical v2 material remains in Git.
