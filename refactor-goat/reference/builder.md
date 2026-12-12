# Builder

Creational pattern: construct a complex object step by step. The same construction steps can produce different products, and products need not share an interface. An optional Director runs the steps in a fixed order to make preset variants.

## Use when

- An object has many optional parts or configuration options, so a constructor would take a long argument list.
- The same construction process must produce different representations.

## Detect

A class with several configuration methods (often chainable, like `b.setA(1).setB(2)`) and one method that returns the finished object.

## Structure

- Builder: interface of the build steps.
- Concrete builder: implements the steps on a product it holds. Has its own `getProduct()`, because products of different builders may be unrelated, so the getter cannot live on the Builder interface. Resets itself after returning the product.
- Product: the object being built.
- Director (optional): calls build steps in a set order for named variants. The client can also call the builder directly.
- Client: creates a builder, hands it to the director (or drives it), then reads the product from the builder.

## Example (TypeScript)

```ts
interface Builder {
    producePartA(): void;
    producePartB(): void;
    producePartC(): void;
}

class Product1 {
    public parts: string[] = [];

    public listParts(): void {
        console.log(`Product parts: ${this.parts.join(', ')}`);
    }
}

class ConcreteBuilder1 implements Builder {
    private product = new Product1();

    public producePartA(): void {
        this.product.parts.push('PartA1');
    }

    public producePartB(): void {
        this.product.parts.push('PartB1');
    }

    public producePartC(): void {
        this.product.parts.push('PartC1');
    }

    public getProduct(): Product1 {
        const result = this.product;
        this.product = new Product1();
        return result;
    }
}

class Director {
    constructor(private builder: Builder) {}

    public buildMinimalViableProduct(): void {
        this.builder.producePartA();
    }

    public buildFullFeaturedProduct(): void {
        this.builder.producePartA();
        this.builder.producePartB();
        this.builder.producePartC();
    }
}

const builder = new ConcreteBuilder1();
const director = new Director(builder);

director.buildMinimalViableProduct();
builder.getProduct().listParts(); // Product parts: PartA1

director.buildFullFeaturedProduct();
builder.getProduct().listParts(); // Product parts: PartA1, PartB1, PartC1

// No director: drive the builder directly.
builder.producePartA();
builder.producePartC();
builder.getProduct().listParts(); // Product parts: PartA1, PartC1
```
