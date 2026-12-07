# Style Rules

Check every draft against the [simplify](../../simplify/SKILL.md) skill. These rules add to it.

- **No em dashes (—).** Use periods, commas or colons, including in text already in a file you edit. Before finishing, search the file for the character and replace each one.
- **Active voice** where possible. No parenthetical asides: use a separate sentence or commas.
- **Spell out abbreviations on first use:** TTL (time to live), p95 (95th percentile).
- **Short column headers**, at most 4 words.

## Vary the rhythm

A doc can follow every rule and still read machine-written.

- Mix lengths. Short sentences land a point, longer ones carry a fact with its condition. Split a sentence with two thoughts.
- Have a view where the mode allows (explanation weighs trade-offs). Reference stays dry.
- Be specific: not "schema changes can cause issues" but "a column rename fails the build".
- Cut words that do no work. Use the short word ("use", not "utilize").
- Write the real symbol, file, flag or command name.

## Example

Before:

> Configuration of the proto import ratchet budget script parameters is performed via budget.json. Note that it's important to remember that running with --write, which updates the committed budget to reflect the current count, should only be done when lowering it. If exceeded, CI fails.

After:

> `budget.mjs` reads the committed budget from `budget.json` and counts the files that import protos. If the count exceeds the budget, CI fails. Run `budget.mjs --write` only to lower the budget.
