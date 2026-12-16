# Composite

**Category:** Structural

**Intent:** Compose objects into a tree and let clients treat individual objects and groups uniformly through a shared component contract.

## Use when
- The domain is naturally hierarchical.
- The same operation should apply to a leaf or recursively to a group of children.
- Clients should not need repeated leaf-versus-group branching.

## Detect
- Nodes share an operation contract.
- Composite nodes contain child components and implement operations by delegating to those children.

## Do not use when
- The data is flat or only one caller needs a one-off traversal.
- Leaves cannot meaningfully satisfy the proposed common contract.
- A plain recursive data type and function would be simpler.

## Structure
- **Component:** the common operation contract.
- **Leaf:** terminal node that performs the operation.
- **Composite:** stores children of the component type and delegates or aggregates operations.
- **Client:** operates through the component contract.

## Trade-offs and checks
- Decide who owns child mutation, parent links, cycle prevention, ordering, and duplicate membership.
- Do not add meaningless no-op `add` or `remove` methods to leaves merely to force uniformity.
- Define aggregation and error behavior for empty or partially failing branches.
- Prevent cycles if the domain requires a tree rather than a general graph.

## Distinguish from
A **Visitor** adds operations across an existing object structure. **Composite** defines the tree and uniform leaf/group behavior. A recursive data structure alone is not automatically the GoF Composite pattern.
