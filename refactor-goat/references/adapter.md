# Adapter

**Category:** Structural

**Intent:** Convert one interface into another interface that a client expects, allowing otherwise incompatible components to collaborate.

## Use when
- A useful existing type or third-party library exposes the wrong interface for the client.
- A boundary needs to translate method calls, data shapes, errors, or conventions.
- The adaptee should remain unchanged.

## Detect
- Client code repeatedly translates between two interfaces.
- A wrapper accepts an adaptee and implements the target contract by translating calls to it.

## Do not use when
- The client and dependency already have a suitable shared contract.
- A direct function or small mapping at one boundary is enough.
- The wrapper only renames methods without solving a real compatibility issue.

## Structure
- **Target:** interface expected by the client.
- **Adaptee:** existing component with an incompatible interface.
- **Adapter:** implements Target, holds or invokes the Adaptee, and translates between them.
- **Client:** depends on Target.

## Trade-offs and checks
- Keep translation at the boundary; do not leak adaptee-specific types through the target contract.
- Preserve important semantics such as units, time zones, nullability, error meaning, cancellation, and resource ownership.
- Prefer composition over inheritance unless inheritance is required by the target environment.

## Distinguish from
**Facade** gives a simpler interface to a subsystem. **Proxy** preserves the same interface while controlling access. **Decorator** preserves the interface while adding responsibilities. **Adapter** changes the interface for compatibility.
