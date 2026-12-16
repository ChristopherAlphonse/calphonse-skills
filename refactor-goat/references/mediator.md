# Mediator

**Category:** Behavioral

**Intent:** Centralize complex communication between peer objects so they do not maintain many direct references and coordination rules.

## Use when
- Peer components are tightly coupled through many direct interactions.
- Coordination logic is duplicated or distributed across participants.
- A well-defined interaction boundary can own the collaboration rules.

## Detect
- Components know about multiple peers and call one another in a web of dependencies.
- A mediator receives events or requests from participants and coordinates the resulting interactions.

## Do not use when
- One or two direct relationships are already clear.
- The mediator would become a god object containing all participant business logic.
- A simple event or callback is sufficient and no coordination policy is needed.

## Structure
- **Mediator:** defines or implements the collaboration protocol.
- **Concrete mediator:** coordinates participant interactions.
- **Colleagues/participants:** notify the mediator and expose the operations it needs; they avoid direct peer coordination where the mediator owns it.

## Trade-offs and checks
- Keep the mediator focused on interaction policy, not every participant's domain logic.
- Watch for growing conditional logic and excessive knowledge of participant internals.
- Define event ordering, reentrancy, error propagation, and lifecycle of registrations.

## Distinguish from
**Observer** distributes notifications from a subject to subscribers. **Mediator** coordinates interactions among peers. An event bus is not automatically a mediator; determine whether it owns meaningful collaboration rules.
