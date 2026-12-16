# Memento

**Category:** Behavioral

**Intent:** Capture and restore an object's state without exposing the object's internal representation to the code managing snapshots.

## Use when
- Undo/redo, checkpoints, rollback, or historical state restoration is required.
- The originator must control what state is captured and restored.
- Snapshot consumers should not depend on the originator's private fields.

## Detect
- A component exports opaque snapshots and can restore itself from one.
- A caretaker stores snapshots without interpreting their contents.

## Do not use when
- A simple immutable value copy or database transaction already provides the needed behavior.
- State is too large or contains external resources that cannot safely be snapshotted.
- No actual restoration requirement exists.

## Structure
- **Originator:** creates a snapshot and restores from it.
- **Memento:** opaque representation of the captured state, exposed only as much as necessary.
- **Caretaker:** stores and selects snapshots without modifying their contents.

## Trade-offs and checks
- Define snapshot consistency, deep versus shallow state, version compatibility, memory retention, and expiration.
- Do not snapshot live handles, open connections, subscriptions, or other resources as if they were ordinary data.
- Test restore fidelity, repeated restore, invalid snapshots, and state evolution between versions.

## Distinguish from
**Command** stores an operation or request; Memento stores state. Undo systems often use both: commands describe actions and mementos capture the state needed to reverse them.
