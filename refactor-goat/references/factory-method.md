# Factory Method

Creational pattern: a creator class declares a method that returns a product, and subclasses override it to choose the concrete product class. The creator's other code calls this method instead of `new`, so it works with any product that follows the Product interface. The creator's main job is business logic that uses the product, not creating it.

## Use when

- The exact classes of the objects to create are not known in advance, or should be chosen by subclasses or configuration.
- Library or framework users must be able to swap the product class by subclassing.

## Detect

A creation method whose declared return type is an abstract class or interface, while its body constructs a concrete class.

## Structure

- Product: interface common to everything the factory method returns.
- Concrete product: implements Product.
- Creator: declares the factory method (abstract, or with a default implementation) and holds logic that calls it.
- Concrete creator: overrides the factory method to return a specific concrete product. Its signature still returns the abstract Product.
- Client: works with a creator through the base class.

## Example (TypeScript)

```ts
interface Product {
    operation(): string;
}

class ConcreteProduct1 implements Product {
    public operation(): string {
        return '{Result of the ConcreteProduct1}';
    }
}

class ConcreteProduct2 implements Product {
    public operation(): string {
        return '{Result of the ConcreteProduct2}';
    }
}

abstract class Creator {
    public abstract factoryMethod(): Product;

    public someOperation(): string {
        const product = this.factoryMethod();
        return `Creator: The same creator's code has just worked with ${product.operation()}`;
    }
}

class ConcreteCreator1 extends Creator {
    public factoryMethod(): Product {
        return new ConcreteProduct1();
    }
}

class ConcreteCreator2 extends Creator {
    public factoryMethod(): Product {
        return new ConcreteProduct2();
    }
}

function clientCode(creator: Creator): void {
    console.log(creator.someOperation());
}

clientCode(new ConcreteCreator1());
clientCode(new ConcreteCreator2());
```
