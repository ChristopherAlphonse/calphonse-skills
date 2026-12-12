# Flyweight

Structural pattern: save memory by sharing the parts of object state that repeat across many objects. The shared part (intrinsic state) lives in one cached flyweight. The part that differs per object (extrinsic state) is stored or computed by the client and passed in through method parameters.

## Use when

- The program creates a huge number of similar objects and runs short of RAM.
- Those objects hold duplicated state that can be pulled out and shared.

Skip it if memory is not a measured problem. It adds a factory and splits state across two places.

## Detect

A creation method returns cached objects instead of always creating new ones. Many objects carry identical fields (brand, model, color, texture, glyph data) next to a few unique ones.

## Structure

- Flyweight: immutable, holds the intrinsic state. Methods take the extrinsic state as parameters.
- Flyweight factory: keeps a pool keyed by intrinsic state. Returns an existing flyweight or creates one.
- Context: holds the extrinsic state plus a reference to a flyweight (optional, the client can do this).
- Client: asks the factory for flyweights and supplies extrinsic state per call.

## Example (TypeScript)

```ts
class Flyweight {
    constructor(private readonly shared: readonly string[]) {}

    public operation(unique: readonly string[]): void {
        console.log(`Shared (${this.shared}) and unique (${unique}) state.`);
    }
}

class FlyweightFactory {
    private pool = new Map<string, Flyweight>();

    public get(shared: readonly string[]): Flyweight {
        const key = shared.join('_');
        let flyweight = this.pool.get(key);
        if (!flyweight) {
            flyweight = new Flyweight(shared);
            this.pool.set(key, flyweight);
        }
        return flyweight;
    }

    public count(): number {
        return this.pool.size;
    }
}

const factory = new FlyweightFactory();
factory.get(['BMW', 'M5', 'red']).operation(['CL234IR', 'James Doe']);
factory.get(['BMW', 'M5', 'red']).operation(['XY999ZZ', 'Jane Roe']); // reuses the first flyweight
console.log(factory.count()); // 1
```
