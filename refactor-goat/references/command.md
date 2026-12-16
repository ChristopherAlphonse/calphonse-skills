# Command

**Category:** Behavioral

**Intent:** Encapsulate a request as an object so it can be passed, queued, logged, retried, scheduled, remotely invoked, or undone independently of the sender.

## Use when
- Requests must outlive the immediate call that creates them.
- An invoker must trigger operations without knowing the receiver or concrete operation.
- The application needs operation history, replay, queueing, scheduling, auditing, or undo/redo.

## Detect
- A command contract represents an operation and its required data.
- Concrete commands execute or delegate to a receiver.
- An invoker stores or schedules commands and calls them later.

## Do not use when
- A direct function, callback, closure, or event handler is sufficient.
- The operation is immediate, stateless, and never needs to be stored or manipulated.
- The command object merely wraps a one-line call without creating useful decoupling.

## Structure
- **Command:** operation contract, commonly an `execute`-like method.
- **Concrete command:** captures the receiver and request data, or performs a genuinely simple operation itself.
- **Receiver:** owns the business behavior.
- **Invoker:** triggers or stores commands without depending on concrete command types.
- **Client:** creates and wires commands.

## Trade-offs and checks
- Define whether command data is a snapshot or a live reference; queued commands should not accidentally observe later mutations.
- Specify idempotency, retries, cancellation, failure reporting, ordering, serialization, and authorization where applicable.
- Undo requires enough prior state or a compensating operation; it is not automatic.

## Distinguish from
A callback is often a simpler representation of a request. **Command** earns its object form when the request itself needs identity, state, lifecycle, history, or transport. **Strategy** encapsulates an algorithm choice, not an individual request.
