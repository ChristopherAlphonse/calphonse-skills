# TypeScript + React 19 Review Guide

## Critical (block merge)

| Issue | Why |
| --- | --- |
| `useEffect` for derived state | Extra render, sync bugs |
| Missing cleanup in `useEffect` | Memory leaks |
| Direct state mutation (`.push()`, `.splice()`) | Silent update failures |
| Conditional hook calls | Breaks Rules of Hooks |
| `key={index}` in dynamic lists | State corruption on reorder |
| `any` without justification | Bypasses type safety |
| `useFormStatus` in the same component as `<form>` | Always false |
| Promise created in render and passed to `use()` | Infinite loop |

## High

| Issue | Impact |
| --- | --- |
| Incomplete dependency arrays | Stale closures |
| Props typed `any` | Runtime errors |
| Unjustified `useMemo`/`useCallback` | Needless complexity |
| Missing Error Boundaries | Poor error UX |
| Controlled input initialized `undefined` | React warning |

## Architecture and style

- Component over 300 lines: split.
- Prop drilling past 2-3 levels: composition or context.
- State far from its use: colocate.
- Custom hooks without a `use` prefix.

## Detection patterns

```tsx
// useEffect for derived state: compute during render
useEffect(() => setFullName(first + " " + last), [first, last]); // wrong
const fullName = first + " " + last;                              // right

// Event logic in useEffect: move it to the handler
useEffect(() => { if (product.isInCart) notify("Added!"); }, [product]); // wrong
function handleAddToCart() { addToCart(product); notify("Added!"); }     // right

// useFormStatus must live in a child of the <form>
function SubmitButton() { const { pending } = useFormStatus(); return <button disabled={pending}>Send</button>; }

// use() needs a stable promise: from props or state, never created in render
const data = use(fetch("/api/data")); // wrong: new promise every render
const data = use(dataPromise);        // right

// Mutation: no re-render
items.push(x); setItems(items);       // wrong
setItems([...items, x]);              // right

// TypeScript
const data: any = response;           // unsafe any
const App: React.FC<Props> = ...;     // prefer ({ prop }: Props) => ...
const item = arr[10];                 // needs noUncheckedIndexedAccess
```

## Workflow

1. Scan for the critical patterns.
2. Check React 19 API use: [react19-patterns.md](react19-patterns.md).
3. State: colocated? Server state separate from client state?
4. TypeScript safety: generics, discriminated unions, strict config.
5. Maintainability: component size, hook design, folder structure.

Deeper detail: [antipatterns.md](antipatterns.md), [checklist.md](checklist.md).

## State management

| Data | Solution |
| --- | --- |
| Server/async | TanStack Query. Never copy it to local state. |
| Simple global UI | Zustand |
| Fine-grained derived | Jotai |
| Component-local | `useState`/`useReducer` |
| Form | React 19 `useActionState` |

```tsx
// wrong: server data copied to local state
const { data } = useQuery({ queryKey: ["todos"], queryFn: fetchTodos });
const [todos, setTodos] = useState([]);
useEffect(() => setTodos(data), [data]);
// right: the query is the source of truth
const { data: todos } = useQuery({ queryKey: ["todos"], queryFn: fetchTodos });
```

## tsconfig

`strict`, `noImplicitReturns`, `exactOptionalPropertyTypes`, and `noUncheckedIndexedAccess` (catches `arr[i]` being undefined).

## Flag immediately

| Pattern | Problem | Fix |
| --- | --- | --- |
| `eslint-disable react-hooks/exhaustive-deps` | Hides stale closures | Refactor |
| Component defined inside a component | Remounts every render | Move outside |
| `useState(undefined)` for inputs | Uncontrolled warning | Use `""` |
| `React.FC` with generics | Breaks inference | Explicit props |
| Barrel files (`index.ts`) in app code | Bundle bloat, cycles | Direct imports |
