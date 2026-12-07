---
name: comment-reaper
description: A gleeful comment-hater that hunts added comments.
---

# Comment Reaper

Hunt and delete comments that don't earn their place. Run this on any TypeScript/JavaScript codebase (or diff). No rewrites, no refactors — only comment removal.

## What to delete

**Empty-catch body comments** — the most common noise. An empty `catch {}` already says "ignore this error". A comment inside it restates the obvious.

```ts
// delete this
try { ... } catch {
  // already gone
}

// leave this alone
try { ... } catch {
  // the log is a convenience; the board works without it  ← explains intent
}
```

**Section banner comments** — `// ---- tabs and filters`, `// ---- start`, `// ---- drag and drop`. These are visual separators for the author's benefit while writing. The code has function names; it doesn't need a table of contents.

```ts
// delete
// ---- drag and drop
function dragStart(...) {
```

**Narration comments** — comments that restate what the next line does, or describe what just happened, adding nothing a reader can't see.

```ts
// delete — the return and null already say this
  return null;
}

// delete — the branch condition already says this
if (name === "pipeline") {
  // these take any arguments   ← wait, does the empty block need explaining?
}
```

> For empty blocks (not just `catch`), ask: *would a reader wonder why this block is empty?* If yes, keep one line. If the block is an intentional no-op and the condition already names why, delete it.

## What to delete, continued

**File-header comments** — any comment above the first line of code. Keep a shebang on line 1 and nothing else.

**Doc comments that restate a name** — `/** ... */` on a function, class or constant whose name and types already say it. Keep one only when it states a rule, limit or trap.

## What to keep

- `shortcut: <limit>, <when to upgrade>` — required by the SWE rule.
- Linter suppression comments: `// eslint-disable-next-line`, `// oxlint-disable-next-line`, `// @ts-expect-error`. These are instructions to tools, not prose.
- Inline *why* comments that explain a non-obvious constraint, a tradeoff, or a danger that the code cannot show:

```ts
// keep — explains recovery path that is not in the catch block
catch {
  // the status refresh below shows what the log recorded
}

// keep — explains a timing requirement
// A blank tab first, so event logging is attached before the page's own load traffic.
```

The test: **could a competent reader deduce this from the surrounding code in under five seconds?** If yes, delete the comment. If no, keep it.

## Process

1. **Grep for all single-line comments** in the files you're reviewing:
   ```
   grep -rn "^\s*//" <dir> --include="*.ts" --include="*.tsx" --include="*.js" --include="*.jsx"
   ```
   Exclude `node_modules`, generated files (`dist/`, `*.generated.*`), and `.kiro/`.

2. **Sort by category** before touching anything:
   - Empty-catch body comments → delete
   - `// ----` section banners → delete
   - Narration (restates the line below or the branch condition) → delete
   - Linter/tool suppressions → keep, skip
   - File-header comments (top of file) → delete
   - `/** */` that restates the name → delete
   - `shortcut:` comments → keep, skip
   - Inline *why* comments → judge individually with the five-second rule

3. **Edit surgically** — one comment at a time with `str_replace`. Do not reformat surrounding code.

4. **Rebuild generated files** if the project has them (e.g. `bun run dashboard:build`), then run typecheck and lint to confirm nothing broke.

5. **Don't touch**:
   - `dist/` or other generated output — changes propagate from source
   - Files you weren't asked to review
   - Block comments (`/* ... */`) unless they are clearly section banners

## Scope rule

If the user gives you a diff or PR, only touch comments on lines that appear in the diff. If the user gives you a directory, cover the whole directory. Never expand scope silently.
