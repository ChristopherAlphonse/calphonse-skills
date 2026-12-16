# Iterator

**Category:** Behavioral

**Intent:** Provide a way to traverse elements of an aggregate sequentially without exposing its underlying representation.

## Use when
- Clients need a stable traversal interface over different collection representations.
- Traversal state or traversal order should be independent of the collection's internal structure.
- Multiple traversal modes are genuinely useful.

## Detect
- A traversal object or protocol exposes operations such as next/current/has-next, or a language-native iterator protocol.
- Client traversal no longer depends on the collection's storage details.

## Do not use when
- The language's built-in iteration protocol already solves the problem.
- A simple loop over an existing collection is clearer.
- The iterator duplicates collection operations without hiding meaningful representation details.

## Structure
- **Iterator:** traversal contract and state.
- **Concrete iterator:** tracks position and traverses a collection.
- **Aggregate:** creates or exposes an iterator without exposing representation details.
- **Client:** consumes elements through the iterator contract.

## Trade-offs and checks
- Define behavior under mutation during iteration, exhaustion, invalidation, ordering, and concurrent access.
- Ensure separate iterators have independent traversal state when expected.
- Avoid unnecessary allocation or abstraction when native iterators are adequate.

## Distinguish from
An **Enumerator** or native iterable may already provide this capability without a custom GoF implementation. Iterator abstracts traversal; it does not decide what operations to perform on each element.
