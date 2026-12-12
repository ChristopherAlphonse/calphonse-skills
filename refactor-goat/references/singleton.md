# Singleton

Creational pattern: one instance of a class exists, and one static accessor returns it. It behaves like a global variable: convenient, but code that depends on it cannot be reused or unit-tested without carrying the singleton along. Many developers treat it as an anti-pattern, so prefer passing the instance in (dependency injection) unless a single shared instance is truly required.

## Use when

- Exactly one instance must exist and every caller must reach the same one (shared resource, configuration, connection pool).

## Detect

A private constructor and a static method or getter that returns the same cached object.

## Structure

- Private constructor: blocks `new` from outside the class.
- Static accessor: creates the instance on first call, then returns the cached one.
- Client: calls the accessor, never `new`.

## Example (TypeScript)

```ts
class Singleton {
    static #instance: Singleton | undefined;

    private constructor() {}

    public static get instance(): Singleton {
        Singleton.#instance ??= new Singleton();
        return Singleton.#instance;
    }

    public someBusinessLogic(): void {
        // ...
    }
}

const s1 = Singleton.instance;
const s2 = Singleton.instance;
console.log(s1 === s2); // true
```
