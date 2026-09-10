# Contract before markup

Example brief:

"Build SummaryCard in the existing component system. Required: title and
displayDate. Time is nullable; location is optional and nullable. Missing time
or location renders 'Not specified'. Reuse current card, spacing, color and
radius tokens. No added shadows or motion."

The displayDate contract here is already-formatted text; the caller owns locale
and timezone handling. A real date domain may need a different explicit type.

```tsx
type SummaryCardProps = {
  title: string;
  displayDate: string;
  time: string | null;        // required field, nullable value
  location?: string | null;  // field may be omitted
};
```

Render missing values deliberately. This fragment uses standard HTML; surround
it with the existing Card and reuse existing icons if available. A React example
is a pattern, not a requirement to change the project's framework.

```tsx
function SummaryDetails({ displayDate, time, location }: SummaryCardProps) {
  return (
    <dl>
      <dt>Date</dt><dd>{displayDate}</dd>
      <dt>Time</dt><dd>{time ?? "Not specified"}</dd>
      <dt>Location</dt><dd>{location ?? "Not specified"}</dd>
    </dl>
  );
}
```

The nullish operator preserves empty strings. Decide separately whether an empty
string is valid or must be normalized at input; do not silently redefine it.
For numeric/boolean fields, avoid truthiness defaults that erase zero or false.
Use the project's translation layer when present.

For asynchronous content, model loading, failure, empty and success explicitly.
Keep fetch/error/retry state at the established boundary rather than making a
display-only card fetch data. Add variants or callbacks only when the brief
needs them. Test observable text and interaction, not the exact CSS classes.
