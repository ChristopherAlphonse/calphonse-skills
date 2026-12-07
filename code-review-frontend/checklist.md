# Pre-Landing Review Checklist

Review `git diff origin/<base>` for the issues below. Cite `file:line`. Report only real problems and skip what is fine. Be terse: one line for the problem, one for what to check. No preamble or "looks good overall." If nothing is found, say `No issues found.`

Pass 1 (CRITICAL): SQL & Data Safety, Race Conditions, LLM Output Trust Boundary, Enum Completeness. Run these first.
Pass 2 (INFORMATIONAL): everything else.

## Pass 1: CRITICAL

### SQL & Data Safety

- String interpolation in SQL, even of cast values. Use parameterized queries.
- TOCTOU: check-then-set that should be one atomic `WHERE` + update.
- Direct DB writes that bypass model validations (Rails `update_column`, Django `QuerySet.update()`, Prisma raw queries).
- N+1 queries: missing eager loading (Rails `.includes()`, SQLAlchemy `joinedload()`, Prisma `include`) for associations used in loops or views.

### Race Conditions & Concurrency

- Read-check-write with no uniqueness constraint, or no retry on duplicate-key error.
- find-or-create without a unique DB index: concurrent calls create duplicates.
- Status transitions not done as atomic `WHERE old_status = ?` + `SET new_status`: concurrent updates skip or double-apply.
- Unsafe HTML on user-controlled data (XSS): `dangerouslySetInnerHTML`, `v-html`, `.html_safe`/`raw()`, `|safe`/`mark_safe`.

### LLM Output Trust Boundary

- LLM-generated values (emails, URLs, names) written to the DB or mailers without format validation (regex, `URI.parse`, `.strip`).
- Structured tool output (arrays, hashes) written to the DB without type or shape checks.

### Enum & Value Completeness

When the diff adds an enum value, status string, tier name or type constant, read every consumer, including files outside the diff. Grep the sibling values to find them.

- Does each consumer that switches on, filters by or displays the value handle the new one? Common miss: the frontend dropdown has it but the backend does not persist it.
- Do allowlists and filter arrays that hold the sibling values include it?
- Does a `case` or `if/else` chain send it to a wrong default?

## Pass 2: INFORMATIONAL

### Conditional Side Effects

- A branch that skips a side effect the other branch applies (promoted to verified, but the URL attached on only one path).
- Logs that claim an action happened when it was conditionally skipped.

### Magic Numbers & String Coupling

- Bare numeric literals reused across files: make named constants.
- Error message strings used elsewhere as query filters.

### Dead Code & Consistency

- Variables assigned but never read.
- PR title and VERSION/CHANGELOG disagree, or a CHANGELOG entry describes the change wrongly.
- Comments or docstrings describing old behavior.

### LLM Prompt Issues

- 0-indexed lists in prompts (LLMs return 1-indexed).
- Prompt lists tools that are not wired into the `tools` array.
- Word or token limits stated in several places that can drift.

### Test Gaps

- Negative-path tests that assert status but not side effects (URL attached, field set, callback fired).
- String assertions that skip format checks (title present, URL format unchecked).
- Missing `.never` expectation where a path must not call an external service.
- Security enforcement (blocking, rate limits, auth) without an end-to-end test of the enforcement path.

### Completeness Gaps

- Shortcuts where the full version is cheap: partial enum handling, incomplete error paths, easy edge cases.
- Missing negative-path or edge-case tests that mirror existing happy-path tests.
- Features at 80-90% when 100% needs modest extra code.

### Crypto & Entropy

- Truncating data instead of hashing it.
- `rand()` / `Random.rand` for security values: use `SecureRandom` or the platform CSPRNG.
- `==` on secrets or tokens: use constant-time comparison.

### Time Window Safety

- Date-key lookups that assume "today" covers 24h (a report at 8am sees only midnight to 8am).
- Related features using different windows (hourly buckets vs daily keys) for the same data.

### Type Coercion at Boundaries

- Values crossing Ruby, JSON and JS where the type can change (numeric vs string).
- Hash or digest inputs not normalized (`.to_s`) first: `{ cores: 8 }` and `{ cores: "8" }` hash differently.

### View/Frontend

- Inline `<style>` blocks in partials (re-parsed every render).
- O(n*m) lookups in views (`find` in a loop instead of an index hash).
- App-side `.select{}` over DB results that a `WHERE` could do (unless avoiding a leading-wildcard `LIKE`).

## Do NOT flag

- Harmless redundancy that aids readability.
- "Add a comment explaining this threshold or constant": thresholds get tuned and comments rot.
- "This assertion could be tighter" when it already covers the behavior.
- Consistency-only changes (guarding a value to match another constant).
- "Regex misses edge case X" when the input is constrained and X never occurs.
- A test exercising several guards at once.
- Eval threshold changes (`max_actionable`, min scores): tuned empirically.
- Harmless no-ops (`.reject` on an element never in the array).
- Anything the diff already addresses. Read the full diff first.
