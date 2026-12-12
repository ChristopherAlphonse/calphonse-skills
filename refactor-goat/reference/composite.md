# Composite

Structural pattern: arrange objects in a tree and treat a single object and a group of objects through the same interface. A method called on a group runs recursively over its children and combines the results.

## Use when

- The data is a tree (UI components, graphs, file systems) and client code should not check whether a node is a leaf or a branch.
- An operation must run over the whole tree and sum up the results.

## Detect

All nodes share one base class or interface. Branch methods delegate to their children through that base type.

## Structure

- Component: base class or interface with the operations common to leaves and composites. Optionally holds the parent and declares `add`/`remove` (empty on leaves) so clients need no concrete types.
- Leaf: end node with no children. Does the real work.
- Composite: holds child components, delegates to them, combines their results. Sets itself as the parent on `add` and clears it on `remove`.
- Client: uses only the Component type.

## Example (TypeScript)

```ts
abstract class Component {
    protected parent: Component | null = null;

    public setParent(parent: Component | null): void {
        this.parent = parent;
    }

    public getParent(): Component | null {
        return this.parent;
    }

    public add(component: Component): void {}

    public remove(component: Component): void {}

    public isComposite(): boolean {
        return false;
    }

    public abstract operation(): string;
}

class Leaf extends Component {
    public operation(): string {
        return 'Leaf';
    }
}

class Composite extends Component {
    protected children: Component[] = [];

    public add(component: Component): void {
        this.children.push(component);
        component.setParent(this);
    }

    public remove(component: Component): void {
        const index = this.children.indexOf(component);
        if (index === -1) {
            return;
        }
        this.children.splice(index, 1);
        component.setParent(null);
    }

    public isComposite(): boolean {
        return true;
    }

    public operation(): string {
        return `Branch(${this.children.map((child) => child.operation()).join('+')})`;
    }
}

const tree = new Composite();
const branch1 = new Composite();
branch1.add(new Leaf());
branch1.add(new Leaf());
const branch2 = new Composite();
branch2.add(new Leaf());
tree.add(branch1);
tree.add(branch2);

console.log(new Leaf().operation()); // Leaf
console.log(tree.operation()); // Branch(Branch(Leaf+Leaf)+Branch(Leaf))

// Client adds to any component without knowing its concrete class.
if (tree.isComposite()) {
    tree.add(new Leaf());
}
console.log(tree.operation()); // Branch(Branch(Leaf+Leaf)+Branch(Leaf)+Leaf)
```
