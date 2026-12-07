# React + TypeScript Anti-Patterns

Each entry is wrong first, then right.

## useEffect

1. **Derived state.** Extra render, sync bugs. Detect: an effect that only calls `setState` with a value computed from its dependencies.
   ```tsx
   useEffect(() => setFullName(first + " " + last), [first, last]); // wrong
   const fullName = first + " " + last;                              // right
   ```
2. **Event logic.** Runs on mount and remount, not only on the user action (a notification shows on reload). Detect: an effect that shows a toast, modal or notification when state changes.
   ```tsx
   useEffect(() => { if (product.isInCart) notify("Added!"); }, [product]); // wrong
   function handleBuyClick() { addToCart(product); notify("Added!"); }      // right
   ```
3. **Resetting state on a prop change.** Use `key` instead.
   ```tsx
   useEffect(() => setComment(""), [userId]);          // wrong
   <Profile userId={userId} key={userId} />            // right
   ```
4. **Fetch without cleanup.** Race conditions, state set after unmount. Abort, or use TanStack Query.
   ```tsx
   useEffect(() => {
     const controller = new AbortController();
     fetch(`/api/user/${userId}`, { signal: controller.signal })
       .then((r) => r.json()).then(setUser)
       .catch((e) => { if (e.name !== "AbortError") setError(e); });
     return () => controller.abort();
   }, [userId]);
   ```
5. **Subscription without cleanup.** Handlers pile up. Return `() => window.removeEventListener("resize", handleResize)`.

## Dependency arrays

1. **Missing dependencies (stale closure).** `setCount(count + increment)` with `[]` uses a stale `count`. Use `setCount((c) => c + increment)` with `[increment]`.
2. **Object or array dependency.** A new object each render loops forever. Depend on primitives (`[userId]`), or `useMemo` the object.
3. **`eslint-disable react-hooks/exhaustive-deps`.** Almost always wrong, because the linter found a real bug. Fix the dependency. For "mount only", ask whether it belongs in a `useState` initializer or needs cleanup.

## State mutation

Mutating keeps the same reference, so React skips the update.

```tsx
items.push(item); setItems(items);   // wrong
setItems([...items, item]);          // right
user.name = name; setUser(user);     // wrong
setUser({ ...user, name });          // right
```

| Operation | Mutating | Immutable |
| --- | --- | --- |
| Add | `arr.push(x)` | `[...arr, x]` |
| Add at start | `arr.unshift(x)` | `[x, ...arr]` |
| Remove | `arr.splice(i, 1)` | `arr.filter((_, idx) => idx !== i)` |
| Update | `arr[i] = x` | `arr.map((v, idx) => idx === i ? x : v)` |
| Sort / reverse | `arr.sort()` / `arr.reverse()` | `[...arr].sort()` / `[...arr].reverse()` |

## Memoization

1. **`useMemo` on a cheap calculation.** Overhead exceeds the benefit. Use it only for work over about 1ms, or for referential equality with a `React.memo` child.
2. **`useCallback` without `React.memo`.** The child re-renders anyway. Wrap the child in `React.memo` too.
3. **Inline objects or functions passed to a memoized child.** `style={{ color: "red" }}` and `onClick={() => ...}` defeat the memo. Hoist the constant, or `useCallback`/`useMemo`.

## TypeScript

1. **`any`.** `const data: any = await res.json()` has no safety. Type it (`const data: ApiResponse`), ideally validated.
2. **`React.FC`.** Breaks generics and defaultProps, and used to add implicit `children`. Prefer `({ message }: AppProps) => ...`.
3. **Optional props that allow invalid states.** `value?` and `onChange?` can be set independently. Use a discriminated union:
   ```ts
   type Controlled = { value: string; onChange: (v: string) => void };
   type Uncontrolled = { value?: never; onChange?: never; defaultValue?: string };
   type InputProps = { label: string } & (Controlled | Uncontrolled);
   ```
4. **Unchecked index access.** `arr[10].toUpperCase()` throws. Enable `noUncheckedIndexedAccess` and check the item.

## Components

1. **Component defined inside a component.** New identity each render, so it remounts. Define it outside.
2. **`key={index}` in a dynamic list.** State corrupts on reorder. Use a stable id (`key={item.id}`).
3. **God component.** Over 300 lines, 10+ pieces of state, several unrelated concerns, hard to test alone. Split by concern and extract hooks.
4. **Prop drilling past 3 levels.** Use context (`<UserContext value={user}>`) or composition (pass `<GrandChild user={user} />` as children).

## State management

1. **Server state copied to local state.** `useQuery` plus `useState` plus an effect creates stale data. The query is the source of truth: `const { data: todos } = useQuery(...)`.
2. **Global state for a local concern.** Modal open/closed in a global store belongs in `useState`.
3. **Zustand: subscribing to the whole store.** `const { bears, fish } = useStore()` re-renders on any change. Select: `useStore((s) => s.bears)`.

## Barrel files in app code

`export *` from an `index.ts` makes `import { Button } from "@/components"` load everything. It breaks tree-shaking, risks circular dependencies and slows dev startup. Import directly: `@/components/Button`. Exception: a library's public API where you control the whole export surface.
