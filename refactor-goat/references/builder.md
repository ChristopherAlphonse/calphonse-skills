# Builder

**Category:** Creational

**Intent:** Separate a meaningful multi-step construction process from the final representation, allowing construction to be controlled or varied.

## Use when
- Construction has distinct steps, ordering, validation, or conditional parts that deserve their own process.
- The same construction process must produce different representations.
- A complex object is assembled incrementally and must not be exposed in a partially valid state.

## Detect
- Callers repeat the same multi-step assembly sequence.
- Construction logic is mixed into callers or spread across many optional arguments and intermediate mutations.
- A builder owns construction state and exposes a finalization operation that produces a valid product.

## Do not use when
- A constructor, named-parameter/options object, object literal, or immutable update is clearer.
- The only issue is a long constructor that can be made clear with named fields.
- The builder has one trivial step or simply mirrors every product field.

## Structure
- **Builder contract (optional):** declares common construction steps when multiple builders genuinely share a process.
- **Concrete builder:** owns the in-progress construction and produces a valid product.
- **Product:** the completed object; it need not share a base type with products from other builders.
- **Director (optional):** defines reusable, ordered recipes. Omit it when callers should control the steps directly.

## Trade-offs and checks
- Define whether a builder is reusable or single-use, and whether `build` resets it. Do not leave this ambiguous.
- Validate required fields and invariants at a clear boundary, usually when building or when a step is applied.
- Avoid exposing mutable partially built products.
- Ensure each supported step is meaningful; do not create a builder solely to avoid a readable options object.

## Distinguish from
**Factory Method** chooses which product to instantiate. **Abstract Factory** creates a family. **Builder** controls how one product is assembled. An options object is often the simpler choice when construction is one operation.
