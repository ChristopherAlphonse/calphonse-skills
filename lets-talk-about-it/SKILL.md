---
name: lets-talk-about-it
description: One-pass interrogation and coding guardrails. Stress-test plans, designs, code changes or domain terms against local code/docs, and hand off a settled feature as a copy-ready prompt with a sub-agent model roster. Use to explore, narrow, summarize or hand off without implementing.
---

# Lets Talk About It

One useful pass, not exhaustive.

- Read local evidence first (`CONTEXT.md`, `CONTEXT-MAP.md`, ADRs, specs, tests, source) and cite files.
- Ask one question at a time, only if the answer changes scope, architecture, risk or verification.
- State assumptions, contradictions and tradeoffs. Pick the simplest defensible path, name rejected alternatives, add nothing speculative.
- Edit surgically. Set success criteria and narrow verification first.

For approval docs, put **Decisions to approve** under the title (one plain sentence each) and `STATUS:` on line 1, and check wording with [simplify](../simplify/SKILL.md).

Update `CONTEXT.md` or an ADR only for durable terms or hard-to-reverse decisions: [CONTEXT-FORMAT.md](CONTEXT-FORMAT.md), [ADR-FORMAT.md](ADR-FORMAT.md). A feature exploration ending in a separate implementation session uses [FEATURE-ORCHESTRATOR.md](FEATURE-ORCHESTRATOR.md). No implementation here.
