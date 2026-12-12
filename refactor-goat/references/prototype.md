# Prototype

Creational pattern: create new objects by copying an existing one through a `clone` method, so the client does not depend on the object's concrete class. The object copies itself, so it can read its own private fields. JavaScript has `Object.assign` and `structuredClone` for simple cases; use a `clone` method when fields need special handling.

## Use when

- Code must copy objects whose concrete classes are unknown or hidden behind an interface.
- Building an object from scratch is costlier than copying a configured one.
- Many subclasses differ only in their initial configuration.

## Detect

`clone` or `copy` methods.

## Structure

- Prototype: interface with `clone()`.
- Concrete prototype: implements `clone()`. Copies primitive fields by value, clones nested objects, and re-points back references at the clone.
- Client: calls `clone()` on any prototype.

## Pitfalls

- Shallow copy shares nested objects with the original. Clone each nested object.
- Circular references: after cloning, point the nested object's back reference at the clone, not the original.
- `Object.create(this)` makes the original the clone's prototype, so the clone inherits fields instead of owning them. `Object.create(date)` also yields an object whose `Date` methods throw. Copy own fields instead.

## Example (TypeScript)

```ts
class ComponentWithBackReference {
    constructor(public prototype: Prototype) {}
}

class Prototype {
    public primitive = 0;
    public component = new Date();
    public circularReference = new ComponentWithBackReference(this);

    public clone(): Prototype {
        const clone = Object.assign(Object.create(Object.getPrototypeOf(this)), this) as Prototype;
        clone.component = new Date(this.component);
        clone.circularReference = new ComponentWithBackReference(clone);
        return clone;
    }
}

const p1 = new Prototype();
p1.primitive = 245;
const p2 = p1.clone();

console.log(p1.primitive === p2.primitive); // true: primitive copied
console.log(p1.component !== p2.component); // true: nested object cloned
console.log(p1.circularReference !== p2.circularReference); // true: back-reference holder cloned
console.log(p2.circularReference.prototype === p2); // true: back reference points at the clone
```
