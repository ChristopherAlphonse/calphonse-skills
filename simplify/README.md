# Simplify Skill

Restates the last message in plain language for someone who doesn't know the codebase or its vocabulary: the answer first, then the one reason that matters. After an answer you can't follow, say `simplify`. For a before/after example, see `references/technical-check.md`.

## Checking a sentence

Hand it your own sentence to check or reword:

```
/simplify can you clean this up before I send it: yo bro after PR merges does it need to be tested in staging; my PR for a config changed just got merged not sure if it needs to be tested in staging
```

The reply is only the reworded text, with no grammar lesson.

## Explaining as you go

Say "explain as you go" or "teach me". The agent does the task as usual, explains why it chose one approach over the alternatives, points out code patterns, and adds a short `★ You should know` callout before and after each code change. Explanations stay in chat, not in the code.

Say "be brief" or "terse" for short replies for the whole session, with every fact kept.

`SKILL.md` has the rules. `references/` has `writing-rules.md`, `technical-check.md`, `sentence-check.md`, `explain-as-you-go.md` and `terse-mode.md`.
