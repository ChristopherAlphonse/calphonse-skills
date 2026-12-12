# Facade

Structural pattern: one class gives a simple, limited interface to a complex subsystem (classes, library, framework). Client code stops depending on the subsystem's classes.

## Use when

- Client needs only a small part of a complex subsystem. Example: an app needs `encode(filename, format)` from a video library with dozens of classes.
- A subsystem should be split into layers. Give each layer one facade and make layers talk only through facades.

## Detect

A class with a small public surface that delegates most work to other classes and manages their lifecycle (creates them, calls them in the right order).

## Structure

- Facade: knows which subsystem objects handle a request, creates them, calls them in order.
- Additional facade: split off unrelated features so the first facade stays small. Clients and other facades can use it.
- Subsystem classes: do not know the facade exists. They can still be used directly.
- Client: calls the facade, not the subsystem.

## Implement

1. Find an interface simpler than the subsystem's that removes client dependence on many subsystem classes.
2. Put it in a new facade class. It forwards calls to subsystem objects and owns their initialization and lifecycle, unless the client already does.
3. Move all client code to use only the facade. Subsystem upgrades then change only the facade.
4. If the facade grows too big, extract a second facade.

## Example (TypeScript)

```ts
class Facade {
    constructor(
        protected subsystem1: Subsystem1 = new Subsystem1(),
        protected subsystem2: Subsystem2 = new Subsystem2(),
    ) {}

    public operation(): string {
        let result = 'Facade initializes subsystems:\n';
        result += this.subsystem1.operation1();
        result += this.subsystem2.operation1();
        result += 'Facade orders subsystems to perform the action:\n';
        result += this.subsystem1.operationN();
        result += this.subsystem2.operationZ();
        return result;
    }
}

class Subsystem1 {
    public operation1(): string { return 'Subsystem1: Ready!\n'; }
    public operationN(): string { return 'Subsystem1: Go!\n'; }
}

class Subsystem2 {
    public operation1(): string { return 'Subsystem2: Get ready!\n'; }
    public operationZ(): string { return 'Subsystem2: Fire!'; }
}

// Client: pass existing subsystem objects, or omit them and the facade creates its own.
console.log(new Facade(new Subsystem1(), new Subsystem2()).operation());
```

## Trade-offs

- Pro: isolates client code from subsystem complexity.
- Con: can grow into a god object coupled to every class in the app.

## Versus other patterns

- Adapter: makes one existing interface usable. Facade defines a new interface over a whole subsystem.
- Abstract Factory: use instead when you only need to hide how subsystem objects are created.
- Flyweight: many small shared objects. Facade: one object for a whole subsystem.
- Mediator: components talk only through it. Facade: adds no behavior, and subsystem objects still talk directly.
- Singleton: a facade can often be one, since one instance is enough.
- Proxy: same interface as its service, so interchangeable. Facade has its own interface.
