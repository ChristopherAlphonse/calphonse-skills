# Abstract Factory

**Category:** Creational

**Intent:** Create families of related products through one factory contract, keeping products from incompatible variants from being mixed.

## Use when
- A client needs several related product types that must be compatible as a family.
- The application supports multiple variants, platforms, providers, or environments, and each variant supplies a coordinated set of products.
- The client should depend on product and factory contracts rather than concrete variants.

## Detect
- Multiple product abstractions form a family.
- Each concrete factory creates one compatible implementation of every product type in that family.
- A client obtains related products from the same factory.

## Do not use when
- There is only one product type or one stable implementation.
- Products do not need family-level compatibility.
- A configuration object or a few constructor functions would be clearer.

## Structure
- **Abstract factory:** declares creation operations for each product type.
- **Concrete factories:** implement those operations for one family or variant.
- **Abstract products:** define the contracts for each product role.
- **Concrete products:** implement the contracts for a particular family.
- **Client:** works through the factory and product abstractions.

## Trade-offs and checks
- Adding a new family is usually straightforward; adding a new product type requires changing every factory.
- Ensure products obtained from one factory are compatible. The type system may not enforce cross-product compatibility automatically.
- Keep factory selection at a meaningful composition boundary; do not scatter variant selection through clients.

## Distinguish from
**Factory Method** selects one product through a creator method, commonly via subclassing. **Builder** assembles one complex product through steps. A simple dependency-injection registration is not automatically Abstract Factory.
