# Comparison spikes

Read when two or more approaches answer the same question (002a, 002b, ...).

- Same input, questions and story points for each approach, or it's unfair. Build back to back or in parallel (`building.md`), each with its own README and verdict.
- Put the head-to-head at the end of the last README, or in `spikes/NNN-comparison.md`.

```markdown
## Head-to-head: pdfjs vs camelot

| Dimension | pdfjs (002a) | camelot (002b) |
| --- | --- | --- |
| Extraction quality | structured text | tables only |
| Setup | `npm install` | pip + ghostscript |
| 100-page PDF | 3s | 18s |
| Rotated text | no | yes |

**Winner:** pdfjs for our case. Revisit camelot if table-first extraction becomes a requirement.
```

The numbers only show the format. Pick dimensions that matter for this decision (correctness, speed, setup, maintenance, license, code written, failure behavior).

- Every cell comes from a run in this comparison: a measured number or yes/no, never a score out of 10.
- Unknown is "not tested". From docs, write "docs say X, not tested".
- Name the winner and the condition under which the other would win. If neither wins, say what would decide it.
