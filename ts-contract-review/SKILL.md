---
name: ts-contract-review
description: "Audit and fix weak TypeScript function contracts: misleading return types, message-string outcomes, ambiguous booleans, swallowed errors. Traces callers, uses discriminated unions where they help, tests every outcome."
---

# TypeScript API Contract Review

## Objective

Audit the codebase for weak, misleading, or unnecessarily fragile function contracts. Identify and fix patterns where function return types, error handling, and responsibilities make code harder to reason about, maintain, test, or reuse.

Think like a senior/principal TypeScript engineer designing reliable internal APIs.

**Do not refactor for the sake of refactoring. Every change must improve correctness, clarity, or maintainability.**

## 1. What to look for

### Return type correctness

- no magic values, string, boolean, numbers
- Functions returning human-readable strings when callers need machine-readable outcomes.
- Functions returning `any`, overly broad types, or unnecessarily vague types.
- Functions whose declared return type does not accurately describe their behavior.
- Functions with inconsistent return types across execution paths.
- Functions that return meaningless values just to satisfy a return type.
- Missing explicit return types on exported functions where inference obscures the API contract.
- Functions that should return `void` but return unnecessary values.
- Functions that should return `never` because they always throw or never complete normally.
- Async functions with unnecessarily complicated or misleading `Promise<T>` contracts.

### Fragile API contracts

- Callers parsing strings to determine what happened.
- Callers checking message text instead of structured status values.
- Boolean returns that hide important distinctions between outcomes.
- Functions that return `null`, `undefined`, or empty values ambiguously.
- Functions where success, failure, and exceptional conditions are not clearly distinguishable.
- Functions that expose implementation details instead of meaningful outcomes.
- Functions whose callers must know undocumented implementation details to use them safely.

### Error handling

- Errors swallowed and converted into success-looking return values.
- Errors thrown inconsistently across similar functions.
- Functions mixing expected operational outcomes with unexpected failures.
- Missing error context that makes failures difficult to diagnose.
- Redundant try/catch blocks that add no useful handling.
- Functions that report success before the operation has actually succeeded.

### Responsibility boundaries

- Functions combining execution, status reporting, formatting, and presentation.
- Business logic returning terminal/UI-specific messages.
- Functions that perform an operation but leave callers unable to determine its outcome.
- Functions requiring callers to reconstruct information the function already knows.

## 2. Preferred design principles

Apply these principles where appropriate:

**Use explicit contracts.**

- `Promise<void>` for asynchronous operations that do not produce a meaningful result.
- `Promise<T>` when an operation produces a meaningful value.
- Discriminated unions when callers need to distinguish multiple expected outcomes.
- `never` for functions that cannot complete normally.
- Explicit `null` or `undefined` semantics when absence is a legitimate outcome.

**Prefer structured outcomes over message parsing.**

For example, avoid:

```ts
async function stopBridge(): Promise<string> {
  // ...
  return "bridge stopped";
}
```

Prefer:

```ts
type StopBridgeResult =
  | { status: "already-stopped" }
  | { status: "not-responding"; pid: number }
  | { status: "stopped"; pid: number };
```

Human-readable messages should generally be generated at the presentation boundary, not used as an internal API contract.

**Keep expected outcomes separate from exceptional failures.**

Do not automatically convert every exception into a result object. Throw unexpected failures when that is the established error-handling contract. Use structured results for expected operational outcomes when callers need to handle them explicitly.

## 3. Required review process

1. Inspect the repository's TypeScript configuration, lint rules, existing conventions, and architecture.
2. Identify exported functions and important internal functions that form boundaries between modules.
3. Trace callers before changing a function signature.
4. Determine whether callers actually need a value, a status, or simply successful completion.
5. Identify fragile string comparisons, ambiguous booleans, and inconsistent error handling.
6. Check whether existing shared types or result patterns should be reused.
7. Prioritize meaningful problems over stylistic preferences.

Do not assess a function in isolation. Its callers are part of its API contract.

## 4. Refactoring requirements

When a problem is confirmed:

- Correct the function's return type and behavior.
- Update all affected callers.
- Introduce discriminated unions when they materially improve outcome handling.
- Keep error handling consistent with the surrounding architecture.
- Remove obsolete message parsing and redundant conversions.
- Preserve existing behavior unless the existing behavior is demonstrably incorrect.
- Avoid unnecessary abstractions, generic result frameworks, and excessive type machinery.
- Do not introduce a shared abstraction for a pattern used only once without a compelling reason.

Do not:

- Replace every string return with an object.
- Force every function to have an explicit return type.
- Introduce `Result<T, E>` everywhere.
- Convert every thrown exception into a returned error.
- Add comments explaining code that should be self-explanatory.
- Change public API contracts without checking compatibility requirements.

## 5. Testing requirements

For every meaningful contract change:

- Test every expected outcome.
- Test exceptional failure paths.
- Verify callers handle each discriminated union variant.
- Test that unexpected errors are not silently swallowed.
- Add regression tests for previously fragile behavior.
- Preserve deterministic tests and avoid unnecessary mocks.

Run the relevant unit tests, integration tests, TypeScript checks, and repository linters.

Do not claim a refactoring is complete if the affected checks have not passed.

## 6. Prioritization

Classify findings:

- **Critical:** Incorrect contracts causing incorrect behavior, swallowed failures, or serious reliability issues.
- **Major:** Fragile APIs, ambiguous outcomes, or callers dependent on message parsing.
- **Minor:** Unnecessarily broad types, unclear return semantics, or inconsistent conventions.
- **Nit:** Purely stylistic preferences with no meaningful engineering benefit.

Fix confirmed Critical and Major issues first. Address Minor issues when they are closely related to the same refactoring. Do not spend time on Nits.

## 7. Definition of done

A successful review should leave the codebase with:

- Clear and intentional function contracts.
- Return types that accurately represent actual behavior.
- Structured outcomes where callers need to distinguish expected states.
- Consistent and intentional error-handling semantics.
- No unnecessary string parsing to determine operational outcomes.
- Updated callers and meaningful regression coverage.
- Passing repository checks.

## 8. Final report

Keep the report concise and human-readable.

Include:

1. What was wrong.
2. Which functions and callers were affected.
3. What changed and why.
4. Any issues deliberately left unchanged, with reasoning.
5. Tests and checks executed, including their actual results.

**Engineering standard:** Optimize for correctness, explicit contracts, and understandable code. Do not optimize for the number of refactorings performed.
