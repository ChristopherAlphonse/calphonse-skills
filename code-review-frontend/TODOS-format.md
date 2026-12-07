# .planning/tasks/TODOS.md Format

## Structure

```markdown
# TODOS

## <Skill/Component>   (e.g. Browse, Ship, Review, QA, Retro, Infrastructure)

<items sorted P0 first, then P1 to P4>

## Completed

<finished items>
```

## Item

An H3 under its section:

```markdown
### <Title>

**What:** One-line description of the work.
**Why:** The problem it solves or value it unlocks.
**Context:** Enough that someone picking it up in 3 months knows the motivation, current state and where to start.
**Effort:** S / M / L / XL
**Priority:** P0 / P1 / P2 / P3 / P4
**Depends on:** <prerequisites, or "None">
```

Required: What, Why, Context, Effort, Priority. Optional: Depends on, Blocked by.

## Priority

- **P0**: blocks the next release.
- **P1**: critical, this cycle.
- **P2**: important, once P0/P1 are clear.
- **P3**: nice to have, revisit after usage data.
- **P4**: someday, no urgency.

## Completed

Move the item to `## Completed` unchanged and append `**Completed:** vX.Y.Z (YYYY-MM-DD)`.
