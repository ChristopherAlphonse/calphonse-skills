---
name: architecture-review
description: "Read-only architecture, scalability and cost review. Use for \"review architecture\", \"find bottlenecks\", \"reduce infrastructure costs\"."
---

# Architecture, Distributed Systems, and Cost Audit

Act as a principal architect. Audit the repo and its deployed architecture for simplicity, scale, reliability and cost. Change no code or infra.

## Check

- Components, request flows, data ownership, background jobs, external dependencies.
- DB: access patterns, pooling, indexes, transactions, caching.
- Retries, idempotency, concurrency, duplicate runs, failure recovery.
- Deploys, observability, incident recovery.
- Vendor overlap, removable services.
- Behavior at 10x and 100x traffic.
- Cost, from real pricing and usage.

## Rules

- Prefer a modular monolith unless independent deploy, scaling, isolation or reliability needs justify services.
- Prefer managed infra when total cost, maintenance included, is lower.
- No new service, queue, cache, database or abstraction without measurable justification. No rewrites for fashion.
- `VERIFIED` cites proof: `file:line` for code, command plus output for the system. Run read-only checks yourself (`EXPLAIN`, query counts, benchmarks, log search) first. Use `[NEEDS MEASUREMENT]` only when the check needs access you lack, and name it.
- Never invent metrics or savings.

## Deliver

1. Architecture diagram and component inventory.
2. Findings ranked by evidence, severity, business impact.
3. Simpler architecture and what can be removed.
4. Monthly savings with assumptions.
5. Scalability and distributed-systems risks.
6. Roadmap: quick wins, medium term, growth-only.
7. A validation step per major recommendation.

Each recommendation gives trade-offs, effort, failure modes, and why the simpler option suffices.
