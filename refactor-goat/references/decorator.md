# Decorator

**Category:** Structural

**Intent:** Attach responsibilities to an individual object dynamically by wrapping it with another object that preserves the same contract.

## Use when
- Optional behaviors must be composed in different combinations at runtime.
- Subclassing would create a combinatorial set of subclasses.
- The wrapped and decorated objects must remain interchangeable to clients.

## Detect
- A wrapper implements the same component contract as the object it contains.
- The wrapper delegates to the wrapped component and adds behavior before, after, or around the delegated operation.
- Multiple wrappers can be nested.

## Do not use when
- A single conditional or function composition is simpler.
- Behavior is mandatory for every instance and belongs directly in the implementation.
- Wrapping obscures ordering, error propagation, identity, or resource ownership.

## Structure
- **Component:** shared contract.
- **Concrete component:** base behavior.
- **Decorator:** implements Component and holds another Component.
- **Concrete decorators:** add one focused responsibility while preserving the contract.
- **Client:** works through Component and can compose wrappers.

## Trade-offs and checks
- Preserve the wrapped contract, including errors, cancellation, disposal, streaming, and async behavior.
- Make wrapper order explicit when order changes results.
- Avoid decorators that silently change semantics or expose wrapper-specific methods to clients.

## Distinguish from
**Proxy** controls access to an object, often with the same interface. **Adapter** changes an interface. **Facade** simplifies access to a subsystem. Decorator's defining purpose is adding composable responsibilities while preserving the component contract.
