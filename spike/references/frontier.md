# Frontier mode: what to spike next

Read when spikes exist and the user asks "what should I spike next?".

1. List `spikes/` and read each README's question and verdict.
2. Look for gaps:
   - **Integration risks:** validated spikes that touch the same resource but were tested separately.
   - **Data handoffs:** spike A's output assumed compatible with spike B's input, never proven.
   - **Gaps:** capabilities the plan assumes that no spike covers.
   - **Alternatives:** other angles on PARTIAL or INVALIDATED spikes, or "Still unknown" items.
3. Propose 2-4 candidates in the `decomposition.md` table, ordered by risk. Let the user pick. Don't start building.

Rules:

- Base each candidate on something in an existing README, and say which.
- Quote verdicts as the READMEs state them, and flag one with no pasted output as unsupported. If there are no gaps, say so.
