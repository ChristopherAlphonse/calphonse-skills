# Singleton

**Category:** Creational

**Intent:** Ensure a class has one instance within a defined runtime scope and provide a single access point to it.

## Use when
- Exactly one instance is a real invariant, not merely a convenient default.
- Multiple callers must coordinate through the same in-process state or resource.
- The ownership and lifetime of that instance are explicit.

## Detect
- Construction is restricted and a static accessor returns the same cached instance.
- The design intentionally enforces one instance within a process or runtime.

## Do not use when
- A dependency-injection container, application composition root, module scope, or explicit instance passing can manage the lifetime more clearly.
- Global access is being introduced to avoid passing dependencies.
- Tests need isolation or multiple instances are useful.
- "One per server" is assumed despite multiple processes, workers, containers, or isolates.

## Structure
- A controlled construction mechanism creates the instance once within a clearly stated scope.
- A stable accessor returns that instance.
- Clients use the shared instance without creating competing copies.

## Trade-offs and checks
- Singleton state is global mutable state in practice. It increases coupling and can make tests order-dependent.
- Define the scope precisely: module, process, worker, application container, or another boundary. A static singleton is not automatically distributed or cross-process.
- Verify initialization order, concurrency safety, shutdown, and resource disposal.
- When refactoring existing code, prefer injecting or passing the existing instance over adding a new singleton mechanism.

## Distinguish from
A dependency-injection **singleton lifetime** usually means one instance per container, not necessarily the GoF Singleton pattern. A shared immutable constant or stateless module is not automatically a Singleton design.
