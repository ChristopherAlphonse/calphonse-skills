---
name: lets-talk-about-it
description: One-pass interrogation and coding guardrails. Stress-test plans, designs, code changes or domain terms against local code/docs, and hand off a settled feature as a copy-ready prompt with a sub-agent model roster. Use to explore, narrow, summarize or hand off without implementing.
---

# Lets Talk About It

One useful pass, not exhaustive.

- Read local evidence first (`CONTEXT.md`, `CONTEXT-MAP.md`, ADRs, specs, configs, tests, source). Cite files for key findings.
- Ask one question at a time, only if the answer changes scope, architecture, risk, terminology or verification.
- State assumptions, contradictions, tradeoffs and open decisions. Pick the simplest defensible path and name rejected alternatives. No speculative features or abstractions.
- Edit surgically, in local style. Set success criteria and the narrowest meaningful verification before implementing.

Output only what the task needs. For approval docs, put **Decisions to approve** under the title, one plain sentence each, `STATUS:` on line 1, and check wording with [simplify](../simplify/SKILL.md).

Update `CONTEXT.md` or an ADR only for durable terms or hard-to-reverse decisions actually resolved: [CONTEXT-FORMAT.md](CONTEXT-FORMAT.md), [ADR-FORMAT.md](ADR-FORMAT.md). For a multi-turn feature exploration ending in a separate implementation session, use [FEATURE-ORCHESTRATOR.md](FEATURE-ORCHESTRATOR.md). No implementation here.
