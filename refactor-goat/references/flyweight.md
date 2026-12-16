# Flyweight

**Category:** Structural

**Intent:** Reduce memory use by sharing immutable intrinsic state across many fine-grained objects while keeping context-specific extrinsic state outside the shared flyweight.

## Use when
- Profiling or measurements show memory pressure from a large number of similar objects.
- A substantial portion of their state is identical and safely shareable.
- The shared state can be separated from per-instance context.

## Detect
- Many objects duplicate the same data.
- A factory or pool canonicalizes instances by intrinsic state and returns shared objects.
- Operations receive the changing extrinsic state separately.

## Do not use when
- Memory pressure has not been measured.
- The number of objects is modest or the shared state is small.
- Shared mutable state would create correctness or isolation risks.

## Structure
- **Flyweight:** holds immutable intrinsic state and accepts extrinsic state as operation input.
- **Factory/pool:** reuses flyweights by a collision-safe key.
- **Context:** stores per-use state and a flyweight reference, when useful.
- **Client:** separates shared data from per-instance data.

## Trade-offs and checks
- Measure before and after; the pool and keying logic have costs.
- Make shared state immutable or otherwise safely synchronized.
- Use collision-safe canonical keys; do not assume ad hoc string concatenation uniquely identifies state.
- Consider cache growth, eviction, concurrency, and object lifetime.
- Ensure extrinsic state is not accidentally retained by the shared object.

## Distinguish from
An ordinary cache reuses computed results or objects for performance. Flyweight specifically factors repeated intrinsic state out of many logical objects and shares that state. Do not use the pattern as a synonym for caching.
