# Observer

**Category:** Behavioral

**Intent:** Define a one-to-many dependency so a subject notifies registered observers when relevant state changes.

## Use when
- Multiple independent consumers need notification of a subject's changes.
- The subject should not know concrete subscriber types.
- Subscribers may register and unregister over time.

## Detect
- A subject maintains subscribers or publishes events.
- Observers implement a callback or subscription contract and receive notifications when the subject changes.

## Do not use when
- A direct function call is simpler and there is only one stable consumer.
- The notification path is difficult to trace and no decoupling benefit justifies it.
- A durable message broker is required; in-memory Observer does not provide persistence or delivery guarantees.

## Structure
- **Subject/publisher:** manages subscriptions and sends notifications.
- **Observer/subscriber:** receives updates through a common contract.
- **Concrete observers:** react to notifications without being named by the subject.

## Trade-offs and checks
- Define synchronous versus asynchronous delivery, ordering, error isolation, reentrancy, and whether notifications carry event data or require rereading state.
- Prevent leaks with explicit unsubscription and well-defined lifetimes.
- Avoid notifying while holding locks or exposing partially updated state.
- Do not silently change delivery guarantees when replacing direct calls with events.

## Distinguish from
**Mediator** coordinates peer interactions. **Publish/subscribe** systems often add brokered, topic-based, or distributed delivery semantics beyond the in-memory Observer pattern. An event emitter is an implementation mechanism, not a guarantee of durable messaging.
