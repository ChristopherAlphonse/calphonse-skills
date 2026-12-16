# Factory Method

**Category:** Creational

**Intent:** Let a creator's subclasses decide which product implementation the creator uses, while keeping the creator's product-using workflow independent of concrete product classes.

## Use when
- A base creator contains a meaningful workflow that uses a product, but the concrete product must vary by creator subtype.
- Subclassing is already a suitable extension mechanism for selecting that product.
- The creator should remain independent of concrete product construction.

## Detect
- A creator defines a factory method returning a product abstraction.
- The creator's business operation calls that method rather than constructing a concrete product directly.
- Concrete creators override the method to select compatible products.

## Do not use when
- A standalone function, constructor parameter, registry, or simple factory is enough.
- There is no creator workflow to reuse, or no meaningful subclass variation.
- The only goal is to hide one `new` expression.

## Structure
- **Product:** contract consumed by the creator.
- **Concrete products:** implementations of that contract.
- **Creator:** owns the workflow and declares a factory method.
- **Concrete creators:** override the factory method to choose a product.
- **Client:** uses the creator abstraction when polymorphic creator behavior is useful.

## Trade-offs and checks
- Adds inheritance and another extension point.
- Confirm that subclasses vary product selection, not unrelated workflow behavior.
- Ensure the returned product contract is sufficient for the creator.

## Distinguish from
A **simple factory** centralizes construction but is not necessarily the GoF Factory Method pattern. **Abstract Factory** creates compatible families of multiple product types. **Strategy** varies an algorithm rather than the product used by a creator.
