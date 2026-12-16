# State

**Category:** Behavioral

**Intent:** Allow an object's behavior to change when its internal state changes, representing state-specific behavior and transitions explicitly.

## Use when
- Behavior depends on the current state and conditionals are growing across many operations.
- Valid actions and transitions differ by state.
- State-specific logic can be isolated without making transitions harder to understand.

## Detect
- Multiple methods repeat switches or conditionals over the same state field.
- State transitions and state-specific behavior are scattered across the object.
- A state object or explicit transition model can own the relevant behavior.

## Do not use when
- A small enum and one clear switch are easier to maintain.
- State has few transitions and little state-specific behavior.
- Introducing state classes would scatter a simple transition table across many files.

## Structure
- **Context:** exposes the stable API and holds the current state.
- **State contract:** defines operations whose behavior varies by state.
- **Concrete states:** implement state-specific behavior and may request transitions through the context.
- **Transition policy:** defines which transitions are valid and who owns the change.

## Trade-offs and checks
- Preserve transition rules, entry/exit effects, invalid-transition behavior, and persistence semantics.
- Avoid cyclic dependencies between states and context; keep ownership of transitions explicit.
- Consider an enum plus transition table or reducer before introducing classes.

## Distinguish from
**Strategy** swaps an algorithm chosen by a client or policy. **State** changes behavior as a consequence of the context's current state and often owns transition rules. The implementation shapes can look similar; the reason for changing is different.
