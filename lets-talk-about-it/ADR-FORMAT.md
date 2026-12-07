# ADR Format

`docs/adr/NNNN-slug.md`, numbered highest + 1:

```md
# {Decision title}

{1-3 sentences: context, decision, why.}
```

Add `Status` (proposed, accepted, deprecated, superseded), Considered Options or Consequences only when valuable.

Offer an ADR only when all hold: hard to reverse, surprising without context, and a real trade-off. Typical: architecture, integration style, lock-in (not libraries), data ownership, deliberate deviations, invisible constraints, non-obvious rejections.
