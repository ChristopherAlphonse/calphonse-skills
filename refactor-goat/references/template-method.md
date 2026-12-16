# Template Method

**Category:** Behavioral

**Intent:** Define the invariant skeleton of an algorithm in a base type while allowing subclasses to override selected steps.

## Use when
- Several implementations share the same algorithm sequence but differ at specific steps.
- The sequence itself must remain consistent while extension points vary.
- The codebase already uses inheritance appropriately for this relationship.

## Detect
- Similar algorithms duplicate the same control flow with a few differing operations.
- A base operation fixes the sequence and calls protected or abstract hooks for variable steps.

## Do not use when
- Composition, Strategy, or function parameters can vary steps more simply.
- Subclasses need to reorder or fundamentally change the algorithm.
- The base class accumulates many hooks or fragile inheritance assumptions.

## Structure
- **Abstract/base class:** implements the invariant algorithm and declares overridable steps.
- **Concrete subclasses:** provide the varying steps without changing the fixed sequence.
- **Client:** invokes the template operation through the base contract.

## Trade-offs and checks
- Keep hooks few, cohesive, and documented by their contract.
- Avoid calling overridable methods from constructors or during partially initialized states.
- Test the sequence as well as each variation.
- Consider a composed function or Strategy when runtime substitution is more appropriate than subclassing.

## Distinguish from
**Strategy** delegates a varying algorithm to a separate object/function. **Template Method** fixes the algorithm's overall sequence and varies selected steps through inheritance.
