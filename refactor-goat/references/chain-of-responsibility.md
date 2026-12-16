# Chain of Responsibility

**Category:** Behavioral

**Intent:** Pass a request through a sequence of potential handlers, allowing each handler to process it or pass it to the next handler without the sender knowing which one will handle it.

## Use when
- More than one handler may be eligible and the handling decision belongs at each step.
- Handler order is meaningful or configurable.
- The sender should be decoupled from the concrete handler that accepts the request.

## Detect
- Handlers share a contract and can forward an unhandled request to a successor.
- Processing can stop when a handler accepts, rejects, or otherwise terminates the request.

## Do not use when
- Every stage must always run; a pipeline or sequence of functions is more accurate.
- One dispatcher can select a handler clearly with a map or switch.
- The chain's termination and unhandled-request behavior are undefined.

## Structure
- **Handler:** defines handling and, where appropriate, forwarding.
- **Concrete handlers:** process eligible requests or delegate onward.
- **Chain composition:** establishes order and termination behavior.
- **Client/sender:** submits a request without naming the final handler.

## Trade-offs and checks
- Define what happens if no handler accepts the request and whether multiple handlers may process it.
- Make ordering explicit and test short-circuit behavior.
- Avoid hidden cycles, accidental repeated handling, and swallowed failures.
- A linked-object chain is not mandatory; the pattern can be implemented as an ordered collection of handlers.

## Distinguish from
A **pipeline** normally runs each stage in sequence. Chain of Responsibility allows a handler to stop or forward responsibility. Middleware may use either model; its name alone does not establish the pattern.
