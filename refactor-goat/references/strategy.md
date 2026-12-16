# Strategy

**Category:** Behavioral

**Intent:** Define a family of interchangeable algorithms, encapsulate each one, and make them selectable independently of the client that uses them.

## Use when
- Several algorithms solve the same task under a common contract.
- The choice of algorithm varies by configuration, request, environment, or policy.
- Conditional algorithm selection is growing or clients should not depend on concrete implementations.

## Detect
- A context contains a switch selecting among algorithm implementations.
- Multiple implementations share an operation contract and can be substituted without changing the context.

## Do not use when
- A small conditional or map of functions is clearer.
- There is only one algorithm and no meaningful variation point.
- The strategies differ in incompatible ways that make a false common interface awkward.

## Structure
- **Strategy contract:** defines the algorithm operation.
- **Concrete strategies:** implement interchangeable algorithms.
- **Context/client:** receives or selects a strategy and delegates the algorithmic work.

## Trade-offs and checks
- Keep selection policy separate from algorithm implementation when that improves clarity.
- Ensure all strategies honor the same input/output and error contract.
- Avoid a class hierarchy when closures or function values are sufficient.

## Distinguish from
**State** varies behavior based on the context's current state and may control transitions. **Strategy** represents an interchangeable algorithm selected by a caller or policy. A function-valued option is often the simplest form of Strategy.
