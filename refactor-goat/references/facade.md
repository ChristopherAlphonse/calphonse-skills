# Facade

**Category:** Structural

**Intent:** Provide a smaller, cohesive interface to a complex subsystem so clients do not need to coordinate its internal components.

## Use when
- Client code knows too much about several subsystem classes or must call them in a fragile sequence.
- A stable use-case-oriented entry point can hide subsystem coordination.
- A layer or module needs a deliberately narrow public surface.

## Detect
- Multiple clients repeat the same sequence of subsystem calls.
- A wrapper offers a small set of higher-level operations and delegates to subsystem components.

## Do not use when
- It merely forwards every subsystem method one-for-one.
- A single direct call is already clear.
- The facade becomes a grab bag of unrelated operations or a new owner of unrelated business rules.

## Structure
- **Facade:** offers a cohesive higher-level API and coordinates the relevant subsystem operations.
- **Subsystem:** performs the underlying work and does not need to know about the facade.
- **Client:** uses the facade for the simplified use case; direct subsystem access may remain valid where appropriate.

## Trade-offs and checks
- Keep the facade cohesive and aligned to a real client use case.
- Do not assume it must construct or own every subsystem object; ownership should follow existing lifecycle boundaries.
- Avoid creating a god object or hiding important capabilities clients genuinely need.

## Distinguish from
**Adapter** translates one interface into another. **Proxy** controls access to one subject. **Abstract Factory** creates product families. **Mediator** coordinates peer components that communicate through it; a Facade primarily simplifies a subsystem for clients.
