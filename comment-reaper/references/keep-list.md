# Keep list and judgment rules

## The five survivors

1. **Legal or license header.**
2. **Foreign behavior we cannot reshape.** A dependency, platform, vendor, or protocol forces a non-obvious behavior, and it is true today on a live path. Our own code's surprises do not qualify: kill the comment, flag the symbol `MUST KILL`.
3. **Formatter directive** (`prettier-ignore`, `fmt: off`, `clang-format off`). A lint suppression survives only when its rule is faulty, pedantic, or style-only.
4. **Public API contract doc**: what the field or function is and what callers must know. Trim it to that contract.
5. **Issue or RFC link** explaining a constraint code cannot express.

Doubt after investigation means the comment dies.

## Suppressions

Covers `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`, `#pragma warning disable`, `@SuppressWarnings`, `//nolint`, and kin.

1. Look up the rule it silences.
2. Catches real bugs, correctness, or safety (unused-promise, null deref, injection, unsafe cast): kill the suppression, flag the guilty symbol `MUST KILL`.
3. Style-only or provably faulty rule: it may survive, trimmed to the directive.

## Investigating a scent comment

Order: nearby code, then the named symbol's callers, then tests, then `git log -S`/`git blame` on the line. A claim survives only if all of these hold: foreign cause, proven true now, on a live path. A comment whose subject code is dead, or whose claim a test contradicts, dies.

## Partial keeps

When a comment holds one surviving sentence plus narration (changelog line, "see other file", ticket number), keep the sentence, delete the rest. Never rewrite the survivor.

## Flag format

`MUST KILL  path:line  symbolName  one line: what reshaping removes the need for the prose`
