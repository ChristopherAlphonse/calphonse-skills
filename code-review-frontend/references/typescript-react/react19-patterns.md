# React 19 Patterns

## useActionState (forms)

Replaces manual `isLoading`/`error`/`data` state for form actions.

```tsx
async function createPost(prev: FormState, formData: FormData): Promise<FormState> {
  const title = formData.get("title") as string;
  if (!title) return { error: "Title required", success: false };
  await fetch("/api/posts", { method: "POST", body: JSON.stringify({ title }) });
  return { error: null, success: true };
}

const [state, formAction, isPending] = useActionState(createPost, { error: null, success: false });
// <form action={formAction}> ... <button disabled={isPending}> ... {state.error && <p>{state.error}</p>}
```

Review: the action returns one consistent shape, returns new state instead of mutating, and handles every failure.

## useFormStatus

Call it in a child component of `<form>`, never in the component that renders the `<form>`: `pending` is always false there.

```tsx
function SubmitButton({ children }: { children: React.ReactNode }) {
  const { pending } = useFormStatus(); // from "react-dom"
  return <button type="submit" disabled={pending}>{pending ? "Submitting..." : children}</button>;
}
// <form action={submitAction}><input name="email" /><SubmitButton>Send</SubmitButton></form>
```

## useOptimistic

Instant UI before the server confirms. Reverts automatically on error.

```tsx
const [optimistic, addOptimistic] = useOptimistic(messages, (current, text: string) => [
  { id: crypto.randomUUID(), text, sending: true },
  ...current,
]);

async function send(formData: FormData) {
  const text = formData.get("message") as string;
  addOptimistic(text);
  startTransition(async () => { await deliverMessage(text); });
}
```

Review: optimistic items look different (opacity, spinner), the error revert is acceptable, and the async work is in `startTransition`.

## use()

Unlike other hooks, `use()` may be called conditionally.

```tsx
// Promise from a parent, created once, inside <Suspense>
function Comments({ commentsPromise }: { commentsPromise: Promise<Comment[]> }) {
  const comments = use(commentsPromise);
  return <ul>{comments.map((c) => <li key={c.id}>{c.text}</li>)}</ul>;
}

// WRONG: new promise every render, infinite loop
const data = use(fetch("/api").then((r) => r.json()));

// use(Context) works inside a condition, useContext does not
if (show) { const theme = use(ThemeContext); }
```

Review: `use(promise)` sits under `<Suspense>`, and the promise comes from props, state or outside the component.

## Server vs Client Components

| Server | Client |
| --- | --- |
| No directive | Starts with `'use client'` |
| DB and filesystem access | `useState`, `useEffect` |
| Zero client JS | Ships JS |
| No hooks | Interactive |

Push `'use client'` as low in the tree as possible. Make only the interactive leaf (`AddToCartButton`) a Client Component. Marking a whole page `'use client'` ships its static content as JS.

Props from Server to Client must be serializable. Not allowed: functions (except Server Actions), classes, symbols, DOM nodes.

```tsx
// WRONG: function prop from a Server Component
<ClientChild onClick={() => console.log("clicked")} />

// RIGHT: Server Action
async function handleSubmit(formData: FormData) { "use server"; /* ... */ }
<ClientChild onSubmit={handleSubmit} />
```

## Smaller changes

- `ref` is a plain prop. `forwardRef` is no longer needed: `function Input({ ref, ...props }) { return <input ref={ref} {...props} />; }`
- `<ThemeContext value={theme}>` replaces `<ThemeContext.Provider>`.
- `<title>` and `<meta>` can render anywhere in the tree and are hoisted to `<head>`.
