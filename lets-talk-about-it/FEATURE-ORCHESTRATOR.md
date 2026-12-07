# Feature Orchestrator

Session 1 of two. Session 1 settles what and why, and its output is a prompt that carries every decision precisely. Session 2 starts fresh, plans against the live repository, and delivers. The conversation is the work: don't rush the first idea into a prompt.

## Boundary

- No implementation. Read freely, change no source, config, dependencies, schemas or tests.
- Technical detail never becomes Session 2's plan: it re-inspects the repo.
- Ask about material product ambiguity. Keep discussion and prompts in chat unless asked.

## Roster

Lead (main agent, model set by how Session 2 launches), Implementer (bounded changes), Researcher (docs, read-only exploration, also used in Session 1), Reviewer (independent read-only review). At every handoff, never mid-discussion, ask the user model and effort per sub-agent role, one question each, recommended first, availability checked, Reviewer independent of Implementer.

## Conversation

- **Explore:** product today, users, journey, now vs later, fit with this repo, and where material failure, permissions, races, data ownership, cost. Keep facts, decisions, recommendations and assumptions distinguishable.
- **Research** only when it changes a decision: parallel Researchers, bounded questions, conclusions with `file:line` or source links.
- **Refine:** reconcile corrections with earlier decisions without defending old ones. Keep a ledger of accepted, rejected and deferred scope, technologies, invariants, open questions and verification, so a turn-5 correction survives to turn 30.

## Compile only when asked or the plan is declared settled

1. Ask the roster. Draft nothing until answered.
2. Draft the prompt with decisions in specific language ("follow best practices" loses information).
3. Ask whether any material choice is still open.

The prompt says:

- Lead plans against the fresh repo, then implements without waiting for approval.
- Exact model and options per sub-agent. Lead chooses topology (parallel Researchers or Implementers on independent slices, several Reviewers with distinct lenses, or direct work), with no swarm for its own sake.
- Each brief has goal, why, decisions, owned files, interfaces, done-condition and checks. Implementers never revert each other or the user.
- A progress file survives context compaction. Focused checks while building, full verification before review. UI work uses the browser from the first change.
- Lead confirms each review finding before fixing. At most two review cycles.
- An evidence-backed PR proposal, a provisional split with dependencies, and no push or PR without approval, ending with the exact permission question using the real PR count.

Output: a short introduction and one copy-ready prompt.

Self-check: no Session 1 implementation, corrections reflected, facts and assumptions distinguishable, roles carry exact settings, nothing permits a push early.
