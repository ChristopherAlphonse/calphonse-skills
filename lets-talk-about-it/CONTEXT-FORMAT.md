# CONTEXT.md Format

```md
# {Context Name}

{1-2 sentences: what it is and why it exists.}

## Language

**Invoice**: A request for payment sent to a customer after delivery.
_Avoid_: Bill, payment request

## Relationships

- An **Order** produces one or more **Invoices**

## Flagged ambiguities

- "account" meant both **Customer** and **User**: resolved as distinct.
```

- Pick one word per concept and list the others as _Avoid_. One-sentence definitions: what it IS.
- Project-specific terms only, no general programming concepts.
- Bold term names and show cardinality.
- One context: a root `CONTEXT.md`, created when the first term resolves. Several: a root `CONTEXT-MAP.md` listing each context's path, purpose and relationships. Ask if unclear which applies.
