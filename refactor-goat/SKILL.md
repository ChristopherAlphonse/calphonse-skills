---
name: refactor-goat
description: "Diagnose a concrete design smell, choose the smallest fitting GoF pattern when it genuinely helps, and refactor while preserving behavior. Use for targeted design-pattern refactoring, not general architecture audits or pattern-for-pattern's-sake rewrites."
---

# Refactor GOAT

Refactor toward a GoF design pattern only when the code demonstrates the problem that pattern solves. The goal is simpler, more adaptable code, not more patterns, classes, interfaces, or files.

**No demonstrated problem, no pattern. No clear improvement, no refactor.** Keeping the existing design is a valid result.

## Scope

This skill handles the 23 Gang of Four (GoF) patterns in `references/` and the decision to use, reject, or remove them.

Do not turn this into a general architecture audit. Repository, Provider, Dependency Injection, Unit of Work, CQRS, and similar patterns are outside the GoF catalog. Do not introduce them merely because a GoF pattern is absent. Framework conventions, service lifetimes, localization, security reviews, performance tuning, and documentation audits are also out of scope unless directly required to preserve the behavior of the refactor.

Use the language, framework, conventions, and architectural boundaries already present in the codebase. Do not assume a particular language or framework.

## Decision workflow

1. **Inspect the relevant code.** Read the target implementation, its callers, neighboring abstractions, and relevant tests. Trace the behavior far enough to understand ownership, data flow, error handling, and lifecycle.
2. **Name the concrete design pressure.** Describe what is difficult or fragile today, and point to the code that demonstrates it. Examples include duplicated construction logic, a type-selection branch that changes frequently, incompatible third-party interfaces, a growing set of conditional behaviors, or tightly coupled peer objects. Do not use vague claims such as "violates SOLID" as the problem statement.
3. **Choose at most two plausible candidates.** Use the table below to find candidates, then read the corresponding reference file's `Use when`, `Detect`, and `Do not use when` sections. A matching keyword is not sufficient; the stated intent must fit the actual code.
4. **Compare with the simplest alternative.** Consider a plain function, closure, conditional, map of functions, data structure, language feature, or a small local extraction. Prefer the alternative when it solves the problem with less indirection and no meaningful loss of flexibility.
5. **Pin current behavior before editing.** Run the narrowest relevant tests. Add or update characterization tests when needed. Include observable edge cases such as ordering, error behavior, defaults, null/empty inputs, side effects, and resource ownership where relevant. Record any baseline failure; do not silently attribute it to the refactor.
6. **Refactor in small steps.** Keep each change focused. Run relevant tests after each meaningful step. Preserve public contracts and runtime behavior unless the task explicitly authorizes a behavior change.
7. **Review the result against the pattern's intent.** Confirm that the final structure actually implements the pattern, not just its class names. Remove abstractions, interfaces, layers, and indirection that do not earn their cost.
8. **Verify and report.** Run the relevant tests and existing project checks that apply. Inspect the complete diff for unrelated changes, accidental behavior changes, dead code, and unnecessary complexity. Report what ran and what did not.

### If verification is blocked

If a relevant test command cannot run, identify the exact blocker. Add a focused test when the test infrastructure permits it. Do not claim behavior is preserved without evidence. If behavior cannot be pinned well enough to refactor safely, stop before making the structural change and explain what is needed. Do not invent successful test results or substitute unrelated checks.

## Pattern selection

| Concrete design pressure | Candidate | Reference |
| --- | --- | --- |
| A creator's workflow needs subclasses to choose the product it uses | Factory Method | [factory-method](references/factory-method.md) |
| Related product types must be created as a compatible family | Abstract Factory | [abstract-factory](references/abstract-factory.md) |
| Construction has meaningful steps or multiple representations | Builder | [builder](references/builder.md) |
| New instances should copy configured prototypes without knowing their concrete types | Prototype | [prototype](references/prototype.md) |
| Exactly one shared instance is an actual invariant | Singleton | [singleton](references/singleton.md) |
| An existing type's interface does not match what a client needs | Adapter | [adapter](references/adapter.md) |
| Two independent dimensions of variation are multiplying subclasses | Bridge | [bridge](references/bridge.md) |
| A tree of objects should support the same operation on leaves and groups | Composite | [composite](references/composite.md) |
| Optional responsibilities need to be combined around an object | Decorator | [decorator](references/decorator.md) |
| Clients must not coordinate a complex subsystem themselves | Facade | [facade](references/facade.md) |
| Measured memory pressure comes from repeated intrinsic object state | Flyweight | [flyweight](references/flyweight.md) |
| Access to an object needs a controlled stand-in with the same interface | Proxy | [proxy](references/proxy.md) |
| A request must be represented, queued, recorded, retried, or undone as data | Command | [command](references/command.md) |
| A request moves through handlers that may handle it or pass it onward | Chain of Responsibility | [chain-of-responsibility](references/chain-of-responsibility.md) |
| A small domain language needs expressions with defined interpretation rules | Interpreter | [interpreter](references/interpreter.md) |
| Callers need to traverse a collection without depending on its representation | Iterator | [iterator](references/iterator.md) |
| Peer objects communicate through a coordinator instead of many direct links | Mediator | [mediator](references/mediator.md) |
| State must be captured and restored without exposing its internals | Memento | [memento](references/memento.md) |
| One-to-many change notifications are needed between a subject and subscribers | Observer | [observer](references/observer.md) |
| An object's behavior and valid transitions depend on its current state | State | [state](references/state.md) |
| One of several interchangeable algorithms must be selected independently | Strategy | [strategy](references/strategy.md) |
| An algorithm's overall sequence is fixed, but selected steps vary | Template Method | [template-method](references/template-method.md) |
| New operations must be added across a relatively stable object structure | Visitor | [visitor](references/visitor.md) |

The table is a shortlist, not a checklist. Do not inspect every pattern or report on patterns unrelated to the identified problem.

## Non-negotiable rules

- **Do not force a pattern.** If no reference fits, say so and stop. If the current design is already simpler and adequate, leave it alone.
- **Prefer the simplest sufficient design.** A function, closure, map, discriminated union, options object, or native language construct often beats a class hierarchy.
- **No speculative flexibility.** Do not add extension points for hypothetical future requirements.
- **No abstraction for its own sake.** An interface needs a real boundary, substitution requirement, or independently useful contract. Testability alone is not sufficient justification.
- **No one-product factory by default.** Direct construction is preferable unless selection, lifecycle, or construction policy is genuinely variable.
- **No inheritance by default.** Prefer composition or functions unless the pattern specifically requires inheritance and the code benefits from it.
- **Do not confuse names with patterns.** A class named `Factory`, `Strategy`, `Provider`, or `Handler` does not prove the corresponding pattern is present.
- **Do not conflate adjacent patterns.** Use each reference's distinction notes. In particular, distinguish Factory Method from a simple factory function, Decorator from Proxy, Facade from Adapter, Strategy from State, and Chain of Responsibility from a pipeline that always runs every stage.
- **Preserve semantics.** Keep observable behavior, API contracts, error types/messages where relied upon, execution order, timing assumptions, concurrency behavior, resource ownership, and side effects unchanged unless explicitly authorized otherwise.
- **Avoid unrelated cleanup.** Do not bundle formatting, renaming, dependency upgrades, broad SOLID fixes, or unrelated refactors into the change.
- **Keep the diff explainable.** Every new role and layer must directly contribute to solving the named problem.
- **Do not add comments that merely announce the pattern or explain avoidable complexity.** Keep only comments that document a necessary constraint or non-obvious behavior, consistent with the repository.

## Completion report

Keep the report brief and evidence-based. Include:

1. **Design pressure:** the concrete problem found and where it occurs.
2. **Decision:** the pattern used, or why no pattern was warranted.
3. **Alternatives:** the simplest credible alternative considered and why it was accepted or rejected. Name another pattern only when it was a realistic candidate.
4. **Refactor:** the structural change and how it addresses the problem.
5. **Verification:** exact tests and checks run, with results.
6. **Not verified:** tests, edge cases, or behavior that could not be checked, plus any remaining risk.

Never claim a pattern was implemented unless the resulting structure satisfies its reference. Never claim tests passed unless they were actually run.
