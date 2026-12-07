---
name: spike
description: "Run throwaway experiments, sized in story points, to answer a feasibility question before committing to a real build, or run an autoresearch loop that optimizes a measurable metric by keeping wins and reverting regressions. Use when the user says 'spike this', 'is this even possible?', 'let me try X', 'quick prototype', 'proof of concept', 'compare A vs B', 'before I commit to Y', 'what should I spike next?', 'optimize this metric', 'make this faster/smaller', or 'run autoresearch'. Not for questions answerable by reading docs or code, and not for production implementation."
---

# Spike

A spike is a disposable experiment that answers one specific question so the team can decide or estimate with less risk. The deliverable is the **verdict**, not the code.

## Pick a mode

| Question | Mode | Read |
| --- | --- | --- |
| "Can we do X?" (feasibility, risk, a decision) | The spike loop below | each step's reference, when you reach it |
| "Make metric X better" (a measurable target) | Autoresearch loop: try an idea, measure, keep wins, revert regressions, then finalize into clean branches | `references/autoresearch.md`, followed instead of the step table |

Both modes use the same evidence rules.

## When NOT to use this

The answer is in the docs or code (research and answer), the idea is already validated (implement it), or it's production code.

## Loop

decompose → align → research → build → verdict, iterating on findings. Read each step's reference when you reach it, not up front.

| Step | What you do | Read |
| --- | --- | --- |
| 1. Decompose and align | Split the idea into 2-5 questions with Given / When / Then, risk and story points, riskiest first. Show the table and ask "Build all in this order, or adjust?". No code until answered. | `references/decomposition.md` |
| 2. Research | One approach per spike. Reuse what the repo has. Keep it short. | `references/research.md` |
| 3. Build | One standalone directory per spike, with real evidence, edge and failure cases. | `references/building.md`, `references/template.md` |
| 4. Verdict | VALIDATED, PARTIAL, INVALIDATED or INCONCLUSIVE, backed by pasted results. Run the final check, then summarize. | `references/verdicts.md`, `references/evidence.md` |

| Situation | Read |
| --- | --- |
| Spike touches any AWS service | `references/aws-floci.md` |
| Two or more approaches answer one question | `references/comparison.md` |
| Spikes exist and the user asks what to spike next | `references/frontier.md` |

## Non-negotiables

Read `references/evidence.md` before you build and before you report. It overrides everything else.

- Nothing is true unless you ran it this session and saw the output. Memory, docs and code reading are untested: label them so.
- Never invent or tidy output or numbers. Paste what the run printed. Every verdict rests on pasted output from a run of the actual question, else INCONCLUSIVE.
- Say what you did not test, every time. Trace each claim to output in a README, or remove or relabel it.
- Every spike has one testable question and a story-point estimate. Run the riskiest first.
- Never write "it works" after one happy-path run: test an edge case and a failure case. If it can be run, run it (Terraform against Floci too) instead of answering from assumption.
- Default stack is AWS and Terraform (or the repo's IaC tool). CDK or OpenTofu only if asked. AWS runs on Floci in Docker, never real AWS: report "on Floci [version]", never "works on AWS".
- No real credentials. Don't touch other shared systems without asking. Report INVALIDATED and INCONCLUSIVE plainly.
- In autoresearch mode, every keep rests on pasted metric output. A confidence score is advisory, and a single run is still a single run.
- Autoresearch runs only in a disposable worktree, never the main checkout. Follow the safety gate in `references/autoresearch.md` before any command that writes git state or executes the benchmark.

## Voice

Everything you write for the user (READMEs, verdicts, the chat summary) reads like a person talking: short sentences, "we" and "I", contractions, plain words, headings phrased as questions ("Why did we do this?"). If you can't say it out loud without stumbling, rewrite it. Style only: the evidence rules still win.

## Output

- `spikes/` at the repo root (or the folder the repo already uses), one `NNN-name/` directory per spike, each with a `README.md` from `references/template.md`.
- End with a chat summary: one line per spike with its verdict, the overall recommendation, what was not tested, and the biggest remaining unknown.
