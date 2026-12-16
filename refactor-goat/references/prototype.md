# Prototype

**Category:** Creational

**Intent:** Create a new object by copying a configured prototype without requiring clients to know its concrete class.

## Use when
- Clients must duplicate configured objects through a common contract.
- Concrete types are hidden or selected dynamically, and each type knows how to copy its own state.
- Rebuilding the configuration from scratch is materially more complex than copying it.

## Detect
- Repeated construction recreates the same configuration.
- A polymorphic `clone` or equivalent operation preserves the concrete type while producing a distinct instance.

## Do not use when
- Ordinary copying, serialization, a factory, or immutable data construction is simpler.
- The object owns resources that cannot safely be duplicated.
- The copy depth and identity semantics are not defined.

## Structure
- **Prototype contract:** declares the copy operation when polymorphic copying is required.
- **Concrete prototype:** implements the correct copy semantics for its own state.
- **Client or registry:** chooses a prototype and requests a copy.

## Trade-offs and checks
- Specify shallow versus deep copy, treatment of nested mutable values, cycles, shared references, identity fields, caches, handles, subscriptions, and external resources.
- A clone must not accidentally share mutable state that callers expect to be independent.
- A deep copy must not duplicate resources that should remain unique.
- In JavaScript and TypeScript, `structuredClone` is useful for supported data, but it does not preserve arbitrary class prototypes or methods. `Object.assign` is shallow. Neither is a universal clone implementation.

## Distinguish from
A **factory** constructs an object from inputs or policy. **Prototype** copies an already configured object. Serialization/deserialization may copy data, but does not necessarily preserve an object's runtime behavior.
