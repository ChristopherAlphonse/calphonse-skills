# Feature Orchestrator

Session 1 of two. It settles what and why, and outputs a prompt carrying every decision. Session 2 starts fresh, plans against the live repo, and delivers. Don't rush it into a prompt.

## Boundary

No implementation: read freely, change no source, config, dependencies, schemas or tests. Technical detail never becomes Session 2's plan. Ask about material product ambiguity. Keep everything in chat unless asked to save.

## Roster

Lead (main agent, model set by how Session 2 launches), Implementer, Researcher (read-only, also used in Session 1), Reviewer (independent, read-only). At each handoff only, ask the user for model and effort per sub-agent role, one question each, recommended first, availability checked.

## Conversation

- **Explore:** product today, users, journey, now vs later, fit with this repo, and where material, failure, permissions, races, cost. Separate facts, decisions and assumptions.
- **Research** only when it changes a decision: parallel Researchers, bounded questions, answers with `file:line` or source links.
- **Refine:** reconcile corrections without defending old decisions. Keep a ledger (accepted, rejected and deferred scope, technologies, invariants, open questions, verification) so a turn-5 correction survives to turn 30.

## Compile only when asked or the plan is declared settled

1. Ask the roster first. Draft nothing until answered.
2. Draft with decisions in specific language, not "follow best practices".
3. Ask if any material choice is still open.

The prompt says:

- Lead plans against the fresh repo, then implements.
- Exact model and options per sub-agent. Lead chooses the topology (parallel Researchers or Implementers on independent slices, Reviewers with distinct lenses, or direct work).
- Each brief has goal, why, decisions, owned files, interfaces, done-condition and checks. Implementers never revert others' work.
- A progress file survives context compaction. Check as you build, verify fully before review, use the browser for UI from the first change.
- Lead confirms each review finding before fixing, with at most two review cycles.
- An evidence-backed PR proposal with a provisional split, and no push or PR without approval: end with the exact permission question and the real PR count.

Output: a short intro and one copy-ready prompt.

Self-check: no implementation, corrections reflected, exact role settings, no early push.
