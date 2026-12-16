# Bridge

**Category:** Structural

**Intent:** Separate an abstraction from its implementation so both can vary independently.

## Use when
- Two independent dimensions of variation are producing a subclass for each combination.
- High-level behavior and platform/provider-specific implementation must evolve separately.
- The abstraction can delegate primitive work to a replaceable implementation contract.

## Detect
- A class hierarchy is organized around combinations of two axes, such as document type × renderer.
- One high-level abstraction holds a reference to a separate implementation hierarchy and delegates platform-specific work to it.

## Do not use when
- There is only one meaningful variation axis or one implementation.
- A parameter, strategy function, or straightforward conditional is sufficient.
- The proposed "implementation" interface merely duplicates the abstraction's interface without decoupling real variation.

## Structure
- **Abstraction:** high-level API that holds an Implementation and delegates work.
- **Refined abstractions:** extend high-level behavior without depending on concrete implementations.
- **Implementation:** contract for low-level operations; it need not mirror the abstraction API.
- **Concrete implementations:** provide platform- or variant-specific behavior.

## Trade-offs and checks
- The two hierarchies should be independently useful and independently extensible.
- Avoid adding a second hierarchy solely to make a dependency injectable.
- Keep the abstraction responsible for policy and the implementation responsible for the delegated mechanism.

## Distinguish from
**Strategy** swaps an algorithm behind a context. **Bridge** deliberately separates two independently varying hierarchies. A single interface with multiple implementations is not automatically Bridge.
