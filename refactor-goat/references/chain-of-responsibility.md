# Chain of Responsibility

Behavioral pattern: pass a request along a chain of handlers. Each handler either handles it or passes it to the next one. The sender does not know which handler acts, and the chain can be built or reordered at runtime from any handlers that share one interface.

## Use when

- Several objects may handle a request and the handler is not known in advance.
- Handlers must run in a set order (filters, middleware, event bubbling).
- The set or order of handlers must change at runtime.

## Detect

Objects of one interface whose methods call the same method on another object of that interface.

## Structure

- Handler: interface with `setNext(handler)` and `handle(request)`.
- Base handler: stores the next handler and forwards to it by default. `setNext` returns the handler passed in, so calls chain: `a.setNext(b).setNext(c)`.
- Concrete handler: handles the request or calls `super.handle(request)` to pass it on.
- Client: sends the request to any handler in the chain, not only the first.

## Pitfalls

- A request can reach the end of the chain unhandled. Define the result for that case (here `null`) and have the client check it.
- Order matters: the first handler that accepts the request wins.

## Example (TypeScript)

```ts
interface Handler {
    setNext(handler: Handler): Handler;
    handle(request: string): string | null;
}

abstract class AbstractHandler implements Handler {
    private nextHandler: Handler | undefined;

    public setNext(handler: Handler): Handler {
        this.nextHandler = handler;
        return handler;
    }

    public handle(request: string): string | null {
        return this.nextHandler?.handle(request) ?? null;
    }
}

class MonkeyHandler extends AbstractHandler {
    public handle(request: string): string | null {
        return request === 'Banana' ? `Monkey: I'll eat the ${request}.` : super.handle(request);
    }
}

class SquirrelHandler extends AbstractHandler {
    public handle(request: string): string | null {
        return request === 'Nut' ? `Squirrel: I'll eat the ${request}.` : super.handle(request);
    }
}

class DogHandler extends AbstractHandler {
    public handle(request: string): string | null {
        return request === 'MeatBall' ? `Dog: I'll eat the ${request}.` : super.handle(request);
    }
}

function clientCode(handler: Handler): void {
    for (const food of ['Nut', 'Banana', 'Cup of coffee']) {
        const result = handler.handle(food);
        console.log(result ?? `${food} was left untouched.`);
    }
}

const monkey = new MonkeyHandler();
const squirrel = new SquirrelHandler();
const dog = new DogHandler();
monkey.setNext(squirrel).setNext(dog);

clientCode(monkey); // Monkey > Squirrel > Dog
clientCode(squirrel); // Squirrel > Dog
```
