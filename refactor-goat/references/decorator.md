# Decorator

Structural pattern: add behavior to an object at runtime by wrapping it in a decorator that has the same interface as the wrapped object. Decorators can wrap other decorators, so behaviors stack.

## Use when

- Behavior must be added or combined at runtime without changing the wrapped object's class.
- Subclassing would need one subclass per combination of behaviors.

## Detect

A class whose constructor or factory accepts an object of the same interface the class itself implements, and delegates to it. Common in stream code.

## Structure

- Component: interface for operations decorators can alter.
- Concrete component: default implementation.
- Base decorator: implements Component, holds a wrapped Component, delegates all work to it.
- Concrete decorator: calls the wrapped object (usually via `super`) and changes the result, before or after the call.
- Client: depends only on Component, so it works with plain and decorated objects alike.

## Example (TypeScript)

```ts
interface Component {
    operation(): string;
}

class ConcreteComponent implements Component {
    public operation(): string {
        return 'ConcreteComponent';
    }
}

class Decorator implements Component {
    constructor(protected component: Component) {}

    public operation(): string {
        return this.component.operation();
    }
}

class ConcreteDecoratorA extends Decorator {
    public operation(): string {
        return `ConcreteDecoratorA(${super.operation()})`;
    }
}

class ConcreteDecoratorB extends Decorator {
    public operation(): string {
        return `ConcreteDecoratorB(${super.operation()})`;
    }
}

function clientCode(component: Component) {
    console.log(`RESULT: ${component.operation()}`);
}

const simple = new ConcreteComponent();
clientCode(simple); // RESULT: ConcreteComponent

const decorated = new ConcreteDecoratorB(new ConcreteDecoratorA(simple));
clientCode(decorated); // RESULT: ConcreteDecoratorB(ConcreteDecoratorA(ConcreteComponent))
```
