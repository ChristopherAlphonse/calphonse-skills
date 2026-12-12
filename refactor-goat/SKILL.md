---
name: refactor-goat
description: "Pick and apply a GoF design pattern when refactoring: detect the smell, choose the pattern, restructure with a worked example. Use for refactoring code toward Factory, Builder, Adapter, Decorator, Facade, Command and similar patterns."
---

# Refactor GOAT

Refactor toward a design pattern only when the code shows the problem the pattern solves. Keep behavior the same. Change structure.

## Steps

1. Read the code and name the concrete pain (duplicated construction, a growing `switch` on type, a client coupled to a library, a class varying on two axes). No pain, no pattern.
2. Pick from the table. Open that file in `references/` and check its "Use when" and "Detect" sections against the code. If they do not fit, say so and stop.
3. Add or run a test that pins current behavior before you edit. If none can run, say so.
4. Restructure in small steps, running the tests after each. Use the codebase's own naming and layering. Do not copy the example's class names.
5. Reread the diff. Remove roles the code does not need (no interface for a single implementation, no factory for one product).

## Pick a pattern

| Smell | Pattern | Reference |
| --- | --- | --- |
| Creation code branches on type, callers name concrete classes | Factory Method | [factory-method](references/factory-method.md) |
| Several related products must be created together and stay consistent | Abstract Factory | [abstract-factory](references/abstract-factory.md) |
| Constructor with many optional parameters, or stepwise assembly | Builder | [builder](references/builder.md) |
| New objects are copies of configured existing ones | Prototype | [prototype](references/prototype.md) |
| Global mutable access point; usually a smell to remove, not add | Singleton | [singleton](references/singleton.md) |
| Client needs an interface that a class or library does not offer | Adapter | [adapter](references/adapter.md) |
| One class varies on two independent dimensions | Bridge | [bridge](references/bridge.md) |
| Tree where leaves and groups are used alike | Composite | [composite](references/composite.md) |
| Optional behaviors stack up and subclasses multiply | Decorator | [decorator](references/decorator.md) |
| Callers depend on many classes of a subsystem | Facade | [facade](references/facade.md) |
| Many objects repeat the same state and memory is measured to be short | Flyweight | [flyweight](references/flyweight.md) |
| Requests must be queued, logged, undone, or decoupled from the sender | Command | [command](references/command.md) |
| A request passes through ordered handlers, any of which may stop it | Chain of Responsibility | [chain-of-responsibility](references/chain-of-responsibility.md) |

## Rules

- Prefer the plain function or a language feature (closure, map of functions, default arguments) when it removes the smell with less code.
- Singleton: when refactoring existing code, prefer injecting the instance over adding a new one.
- Report the pattern chosen, the pattern rejected and why, and what was not tested.
