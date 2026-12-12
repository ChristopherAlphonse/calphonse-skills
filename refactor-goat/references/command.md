# Command

Behavioral pattern: turn a request or operation into an object. The object can then be passed around, stored, queued, run later or remotely, or kept in a history. The invoker triggers a command without knowing its concrete class or the receiver behind it.

## Use when

- UI elements or other senders need to be configured with actions, as an alternative to callbacks.
- Operations must be queued, scheduled, logged, run remotely, or recorded for history (and undo).

## Detect

An invoker holds objects of a command interface and calls their `execute()`. Each command wraps a receiver (an object of a different type) and the data needed to call it, captured at creation. Command classes are usually limited to one specific action.

## Structure

- Command: interface with `execute()`.
- Simple command: does the work itself.
- Complex command: holds a receiver and context data, and delegates to the receiver's methods.
- Receiver: holds the business logic. Any class can be one.
- Invoker: holds one or more commands and runs them at the right time. Depends only on the Command interface.
- Client: builds commands, wires receivers into them, and gives them to the invoker.

## Example (TypeScript)

```ts
interface Command {
    execute(): void;
}

class Receiver {
    public doSomething(a: string): void {
        console.log(`Receiver: Working on (${a}.)`);
    }

    public doSomethingElse(b: string): void {
        console.log(`Receiver: Also working on (${b}.)`);
    }
}

class SimpleCommand implements Command {
    constructor(private payload: string) {}

    public execute(): void {
        console.log(`SimpleCommand: See, I can do simple things like printing (${this.payload})`);
    }
}

class ComplexCommand implements Command {
    constructor(
        private receiver: Receiver,
        private a: string,
        private b: string,
    ) {}

    public execute(): void {
        console.log('ComplexCommand: Complex stuff should be done by a receiver object.');
        this.receiver.doSomething(this.a);
        this.receiver.doSomethingElse(this.b);
    }
}

class Invoker {
    private onStart: Command | undefined;
    private onFinish: Command | undefined;

    public setOnStart(command: Command): void {
        this.onStart = command;
    }

    public setOnFinish(command: Command): void {
        this.onFinish = command;
    }

    public doSomethingImportant(): void {
        this.onStart?.execute();
        console.log('Invoker: ...doing something really important...');
        this.onFinish?.execute();
    }
}

const invoker = new Invoker();
invoker.setOnStart(new SimpleCommand('Say Hi!'));
invoker.setOnFinish(new ComplexCommand(new Receiver(), 'Send email', 'Save report'));
invoker.doSomethingImportant();
```
