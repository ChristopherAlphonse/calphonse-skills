# TypeScript + React Review Checklist

## Critical (block merge)

**Hooks**
- [ ] No `useEffect` that only computes derived state.
- [ ] Cleanup for subscriptions, timers and fetches.
- [ ] No conditional hook calls.
- [ ] Dependency arrays complete. No `eslint-disable react-hooks/exhaustive-deps` without strong justification.

**State**
- [ ] No direct mutation (`.push()`, `.splice()`, `arr[i] = x`).
- [ ] No server data copied into local state (TanStack Query to `useState`).
- [ ] State colocated with its use.

**React 19**
- [ ] `useFormStatus` is in a child of the `<form>`.
- [ ] Promises given to `use()` are not created in render.
- [ ] Server Actions have `'use server'`.
- [ ] `'use client'` sits as low in the tree as possible.

**Keys**
- [ ] No index keys in lists that reorder, filter or change length. Keys are stable and unique among siblings.

**TypeScript**
- [ ] No `any` without a justification comment.
- [ ] Array access handles `undefined` (or `noUncheckedIndexedAccess` is on).
- [ ] Mutually exclusive props use discriminated unions.

## High

**Structure**
- [ ] No component defined inside a component.
- [ ] Components under 300 lines with one responsibility.

**Props and state**
- [ ] Controlled inputs start as `""`, not `undefined`.
- [ ] Props typed explicitly, no `React.FC` with generics.
- [ ] No prop drilling past 2-3 levels.

**Performance**
- [ ] `useMemo`/`useCallback` justified by measurement or a `React.memo` child.
- [ ] No inline object or function passed to a memoized child.
- [ ] Large lists virtualized (react-window, react-virtual).

**Errors**
- [ ] Error boundaries at a sensible granularity.
- [ ] Async operations handle errors.
- [ ] Form validation messages are clear.

## Architecture

- [ ] Hooks start with `use` plus a capital. They are reusable or clearly improve readability. Non-hook logic is in plain utilities.
- [ ] Server state uses TanStack Query or similar. Client state: `useState`/`useReducer` locally, Zustand globally, Jotai for global derived. Form state uses `useActionState` where it fits.
- [ ] Larger apps use feature folders (`features/<name>/`), shared components in `components/`. No barrel files in app code.

## TypeScript quality

- [ ] `strict` and `noUncheckedIndexedAccess` on.
- [ ] Generic components keep type inference. Event handlers typed (`React.MouseEvent<HTMLButtonElement>`).
- [ ] Discriminated unions for variant props. `as const` for literals. Explicit return types on exports.
- [ ] No `as` assertion without a comment saying why.
- [ ] A context with a `null` default has a hook that checks for null. An object provider value is memoized.

```tsx
const MyContext = createContext<ContextType | null>(null);
function useMyContext() {
  const ctx = useContext(MyContext);
  if (!ctx) throw new Error("useMyContext must be within MyProvider");
  return ctx;
}
```

## Performance

- [ ] `React.memo` on expensive pure components. Callbacks (`useCallback`) and object props (`useMemo`) given to them are stable.
- [ ] Zustand selectors pick minimal state.
- [ ] Route-level `React.lazy` splitting, heavy libraries imported dynamically, no unused dependencies, no `import * as`.
- [ ] Lists of 100+ items virtualized. Expensive filtered or sorted lists memoized.

## Accessibility

- [ ] Interactive elements are `<button>`, `<a>`, `<input>`, not `<div onClick>`. Headings in order. Lists use `<ul>`/`<ol>`.
- [ ] Every input has a `<label>`. Required fields shown visually and via `aria-required`. Errors linked with `aria-describedby`.
- [ ] Everything interactive is focusable, focus outlines are kept, `tabIndex` is 0 or -1.
- [ ] Images have meaningful `alt` (`alt=""` if decorative). Icons have `aria-label` or `aria-hidden="true"`. Dynamic updates use `aria-live`.
- [ ] `target="_blank"` links have `rel="noopener noreferrer"`. Link text is descriptive.

## Tests

Query order: `getByRole`, `getByLabelText`, `getByPlaceholderText`, `getByText`, `getByTestId` (last resort).

- [ ] Tests check behavior, not implementation. `userEvent`, not `fireEvent`. Async uses `waitFor` or `findBy`.
- [ ] Error, empty and loading states covered.
- [ ] Arrange-Act-Assert, descriptive names, no interdependent tests.

## Symptom to cause

| Symptom | Likely cause |
| --- | --- |
| Infinite re-renders | Object or array in a dependency array |
| Stale state in a callback | Missing dependency |
| State doesn't update | Direct mutation |
| Controlled input warning | `undefined` initial value |
| Hook error | Hook inside `if` or a loop |
| Memory leak warning | Subscription or timer without cleanup |
| Type error on array access | Missing `undefined` check |
| Child re-renders needlessly | Inline object or function to a memo child |
| Form status always false | `useFormStatus` in the form's own component |
