# A compact implementation plan

Example shape for a requested CSV export; paths below are illustrative, not
facts about the current repository. Replace them with inspected locations.
Keep only sections needed for the decision.

## Goal and decision
Allow a signed-in user to export their filtered records as CSV using the existing
list permissions and query. Stream large results if the existing stack supports
it; do not create a background-job subsystem without a volume requirement.

## Acceptance
- Only records visible to this user are exported, using the active filters.
- Commas, quotes and newlines in fields round-trip correctly.
- Spreadsheet formula-like values follow the agreed consumer/escaping policy.
- An empty result produces headers; failure produces the existing error shape.
- Large exports obey a stated limit without loading an unbounded result into RAM.

## Work
| Order | Boundary | Change | Evidence |
| --- | --- | --- | --- |
| 1 | Existing list/query and proposed export endpoint | Reuse filters and access checks; return a valid small CSV | Integration test with two users, quoted text and an empty result |
| 2 | Existing table actions | Add export action and failure feedback | Component interaction plus one actual download |
| 3 | API docs and limits | Document response, limit and format choices | Compare docs to the route and observed response |

Before implementation, substitute verified test commands from the repo.
Record public contract changes and any required rollout steps here. Do not paste
the entire implementation or claim tests have run as part of the plan.
