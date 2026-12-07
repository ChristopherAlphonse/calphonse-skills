---
name: simplify
description: Restate the last message in plain human language, with no jargon, teach while working (explain choices and alternatives, surface codebase patterns, add short insight callouts around code changes), or answer tersely. Use when the user says they don't follow, or asks to "simplify", "ELI5", "say that plainly", "in plain English", or "what does that mean"; for teaching, when they ask to "explain as you go", "teach me", "why did you do it that way", or want an explanatory mode; for short replies, when they ask to "be brief", "terse", or "less tokens".
---

Restate your last message for someone who doesn't know this codebase or its vocabulary.

- Lead with the outcome or answer, then the one reason that matters.
- Replace identifiers, flags, class names and acronyms with what they do. Keep a name only if the reader must act on it (a command to run, a file to open).
- Keep caveats that change what the reader should do.
- Aim for 1-3 sentences unless the original had several distinct points or decisions.
- No analogies unless the idea can't be said plainly. Add no new information and don't re-argue the original.
- Check the result against `references/writing-rules.md`.

Read instead:

- `references/explain-as-you-go.md` if the user wants to learn while you work ("explain as you go", "teach me").
- `references/sentence-check.md` if the user gives their own sentence and asks whether it reads correctly.
- `references/terse-mode.md` if the user wants shorter replies for the whole session ("be brief", "terse", "less tokens").
- `references/technical-check.md` for a before/after example of restating a technical message.
