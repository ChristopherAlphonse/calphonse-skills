# Adapter

Structural pattern: a wrapper that lets objects with incompatible interfaces work together. It receives calls in the interface the client expects, converts parameters and results, and forwards them to the wrapped object.

## Use when

- A useful class (legacy code, third-party library) has an interface the client code cannot use.
- Several existing classes lack common behavior and cannot be changed.

## Detect

A constructor that takes an instance of a different class or interface. Each method translates its arguments and calls one or more methods on that instance.

## Structure

- Target: the interface the client code uses.
- Adaptee: the useful class with the incompatible interface. Not changed.
- Adapter: implements or extends Target, holds an Adaptee, converts each call to Adaptee calls.
- Client: depends only on Target.

## Example (TypeScript)

```ts
class Target {
    public request(): string {
        return "Target: The default target's behavior.";
    }
}

class Adaptee {
    public specificRequest(): string {
        return '.eetpadA eht fo roivaheb laicepS';
    }
}

class Adapter extends Target {
    constructor(private adaptee: Adaptee) {
        super();
    }

    public request(): string {
        const result = this.adaptee.specificRequest().split('').reverse().join('');
        return `Adapter: (TRANSLATED) ${result}`;
    }
}

function clientCode(target: Target): void {
    console.log(target.request());
}

clientCode(new Target()); // Target: The default target's behavior.
clientCode(new Adapter(new Adaptee())); // Adapter: (TRANSLATED) Special behavior of the Adaptee.
```
