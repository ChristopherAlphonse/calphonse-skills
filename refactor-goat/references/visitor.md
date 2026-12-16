# Visitor

**Category:** Behavioral

**Intent:** Represent an operation separately from the object structure it operates on, allowing new operations to be added without changing each element type.

## Use when
- The element/object types are relatively stable.
- Many distinct operations must traverse or process those element types.
- The operation needs type-specific behavior and the language supports a sound dispatch mechanism.

## Detect
- Similar type-specific switches are repeated across multiple operations over the same stable set of element types.
- Elements expose an accept operation that dispatches to the appropriate visitor method, or an equivalent exhaustive dispatch mechanism is used.

## Do not use when
- Element types change frequently; every visitor may need updating.
- There are only one or two simple operations.
- A discriminated union with an exhaustive switch, pattern matching, or ordinary methods is clearer.
- The language's type system makes double dispatch awkward or unsafe.

## Structure
- **Visitor contract:** declares one visit operation per concrete element type.
- **Concrete visitors:** implement a particular operation across the element family.
- **Element contract:** accepts a visitor or supports equivalent type-specific dispatch.
- **Concrete elements:** dispatch themselves to the matching visitor operation.
- **Object structure:** supplies elements to the visitor, often through traversal.

## Trade-offs and checks
- Adding an element type requires updating the visitor contract and concrete visitors.
- Keep traversal ownership clear; Visitor does not itself define the object structure.
- Preserve exhaustiveness and avoid unsafe casts or string-based type dispatch.

## Distinguish from
**Iterator** abstracts traversal. **Visitor** abstracts operations performed on element types. **Interpreter** evaluates grammar expressions. Do not introduce Visitor merely to replace one readable switch statement.
