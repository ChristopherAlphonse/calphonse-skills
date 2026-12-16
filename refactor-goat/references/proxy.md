# Proxy

**Category:** Structural

**Intent:** Provide a stand-in with the same interface as a subject, controlling access to the real subject.

## Use when
- Access requires lazy creation, remote invocation, authorization, caching, rate limiting, lifecycle control, or another access policy.
- Clients should use the same contract whether they interact with the proxy or the real subject.
- The access concern is substantial enough to justify an explicit boundary.

## Detect
- A wrapper implements the subject's interface and forwards operations to a real subject.
- The wrapper adds an access-control or lifecycle step before or around delegation.

## Do not use when
- A direct function or ordinary dependency boundary is sufficient.
- The wrapper changes the interface for compatibility; that is Adapter.
- It adds only trivial forwarding with no access policy or deferred behavior.

## Structure
- **Subject:** common contract.
- **Real subject:** performs the actual work.
- **Proxy:** implements Subject, controls access, and delegates to the real subject.
- **Client:** depends only on Subject.

## Trade-offs and checks
- Keep observable semantics compatible: timing, exceptions, identity, concurrency, cancellation, and disposal may differ with lazy or remote access.
- Make caching, authorization, retries, and failure behavior explicit. A proxy must not silently weaken security or return stale data contrary to the contract.
- Avoid treating every wrapper as a proxy; identify the access-control purpose.

## Distinguish from
**Decorator** adds responsibilities to an object, often composably. **Proxy** controls access to the subject. **Adapter** changes the interface. **Facade** simplifies a subsystem.
