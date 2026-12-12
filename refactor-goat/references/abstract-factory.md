# Abstract Factory

Creational pattern: create whole families of related products without naming their concrete classes. One factory interface declares a creation method per product. Each concrete factory builds one variant of the family, so everything it returns is compatible. The client uses only the abstract factory and product types, so adding a variant means adding a factory class and passing it in.

## Use when

- Code must work with several product families (for example, UI widgets per operating system) and must not depend on concrete classes.
- Products from one variant must be used together and never mixed with another variant.

## Detect

A method that returns a factory object, which is then used to create the specific sub-components.

## Structure

- Abstract factory: interface with one creation method per product type.
- Concrete factory: implements it for one variant. Method signatures return abstract products, the body instantiates concrete ones.
- Abstract product: interface for each distinct product in the family.
- Concrete product: one class per product per variant.
- Client: receives a factory and works only through abstract types.

## Example (TypeScript)

```ts
interface AbstractProductA {
    usefulFunctionA(): string;
}

interface AbstractProductB {
    usefulFunctionB(): string;
    anotherUsefulFunctionB(collaborator: AbstractProductA): string;
}

interface AbstractFactory {
    createProductA(): AbstractProductA;
    createProductB(): AbstractProductB;
}

class ConcreteProductA1 implements AbstractProductA {
    public usefulFunctionA(): string {
        return 'The result of the product A1.';
    }
}

class ConcreteProductA2 implements AbstractProductA {
    public usefulFunctionA(): string {
        return 'The result of the product A2.';
    }
}

class ConcreteProductB1 implements AbstractProductB {
    public usefulFunctionB(): string {
        return 'The result of the product B1.';
    }

    public anotherUsefulFunctionB(collaborator: AbstractProductA): string {
        return `The result of the B1 collaborating with the (${collaborator.usefulFunctionA()})`;
    }
}

class ConcreteProductB2 implements AbstractProductB {
    public usefulFunctionB(): string {
        return 'The result of the product B2.';
    }

    public anotherUsefulFunctionB(collaborator: AbstractProductA): string {
        return `The result of the B2 collaborating with the (${collaborator.usefulFunctionA()})`;
    }
}

class ConcreteFactory1 implements AbstractFactory {
    public createProductA(): AbstractProductA {
        return new ConcreteProductA1();
    }

    public createProductB(): AbstractProductB {
        return new ConcreteProductB1();
    }
}

class ConcreteFactory2 implements AbstractFactory {
    public createProductA(): AbstractProductA {
        return new ConcreteProductA2();
    }

    public createProductB(): AbstractProductB {
        return new ConcreteProductB2();
    }
}

function clientCode(factory: AbstractFactory): void {
    const productA = factory.createProductA();
    const productB = factory.createProductB();

    console.log(productB.usefulFunctionB());
    console.log(productB.anotherUsefulFunctionB(productA));
}

clientCode(new ConcreteFactory1());
clientCode(new ConcreteFactory2());
```

## Pitfall

Product B's `anotherUsefulFunctionB` accepts any `AbstractProductA`, so the type system does not stop a B1 from receiving an A2. Compatibility holds only because the factory builds matching variants. Always take both products from the same factory.
