# Demo Script Skill

Writes a short script you can say out loud: what was built, a look at it, and why it matters to the business.

## Use

```
write a demo script for the saved-search feature
sprint demo script for the export feature, audience is product managers
explain this PR to stakeholders
```

## What happens

1. Reads the docs, repo, PR, ticket and notes. Merged code wins over the ticket.
2. Asks up to four short questions, only for what the documents can't say: audience, links to show, who you consulted and why, where it stands and the next demo, and any out-of-date number.
3. Picks the one or two business outcomes that are true for this change.
4. Writes one spoken script, with a bracketed stage direction and link where you show it.
5. Reads it back and cuts what adds nothing.

## Rules

- No invented numbers, audience or "before". It asks instead.
- Spoken style: short sentences, plain words, no em dashes, no stock presentation phrases.

## Output

One Markdown file: an Audience line, a Read line (minutes) and the script, with no headings. The chat reply notes anything it couldn't check.

## Files

`SKILL.md` (guardrails, steps), `references/discovery.md`, `references/rules.md` (structure, style, checks), `references/example.md` (fictional script).
