# Bridge

Structural pattern: split a large class, or a class that varies along two independent dimensions, into two hierarchies that change separately. The Abstraction (control layer) holds a reference to an Implementation (platform layer) and delegates the real work to it. Implementations share one interface, so they are interchangeable.

## Use when

- A class would need a subclass per combination of two dimensions (for example, shape x renderer, or feature x platform).
- Code must support several platforms, database servers, or API providers behind one controlling layer.
- Abstraction and implementation must be extended independently.

## Detect

A controlling class that depends on an interface and calls it for most of its work, with several classes implementing that interface for different platforms.

## Structure

- Abstraction: high-level control logic. Holds an Implementation and delegates to it.
- Refined abstraction: extends the Abstraction without touching implementations.
- Implementation: interface of primitive operations. It need not match the Abstraction's interface.
- Concrete implementation: platform-specific code for that interface.
- Client: links an Abstraction to an Implementation at setup, then depends only on the Abstraction.

## Example (TypeScript)

```ts
interface Implementation {
    operationImplementation(): string;
}

class ConcreteImplementationA implements Implementation {
    public operationImplementation(): string {
        return "ConcreteImplementationA: Here's the result on the platform A.";
    }
}

class ConcreteImplementationB implements Implementation {
    public operationImplementation(): string {
        return "ConcreteImplementationB: Here's the result on the platform B.";
    }
}

class Abstraction {
    constructor(protected implementation: Implementation) {}

    public operation(): string {
        return `Abstraction: Base operation with:\n${this.implementation.operationImplementation()}`;
    }
}

class ExtendedAbstraction extends Abstraction {
    public operation(): string {
        return `ExtendedAbstraction: Extended operation with:\n${this.implementation.operationImplementation()}`;
    }
}

function clientCode(abstraction: Abstraction): void {
    console.log(abstraction.operation());
}

clientCode(new Abstraction(new ConcreteImplementationA()));
clientCode(new ExtendedAbstraction(new ConcreteImplementationB()));
```
