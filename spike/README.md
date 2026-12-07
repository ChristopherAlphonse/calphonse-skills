# Spike Skill

Runs throwaway experiments, sized in story points, to answer a feasibility question before a real build. The deliverable is a verdict backed by pasted output, not the code. It reports nothing it didn't run this session.

```
spike this: can we stream 10k rows from Postgres to a CSV without running out of memory?
compare pdfjs vs camelot for extracting tables from PDFs
what should I spike next?
```

Don't use it when the answer is in the docs or code, the idea is already validated, or for production code.

## What happens

1. **Decompose.** 2-5 questions with Given / When / Then, risk and story points, ordered by risk.
2. **Align.** You choose: build all in this order, or adjust. No code before you answer.
3. **Research, build, verdict.** One approach and one runnable directory per spike, with an edge and a failure case, then VALIDATED, PARTIAL, INVALIDATED or INCONCLUSIVE with pasted results. If a spike outgrows its estimate, it stops and asks.

Docs, memory and code reading never produce a verdict. Only a run does. INVALIDATED is a successful spike.

## Optimization spikes

For "make this metric better" (loss, runtime, bundle size, p95), it runs an autoresearch loop: try one idea at a time, keep wins, revert regressions, log every run, and finish with clean mergeable branches. It runs in a disposable worktree, strips ambient credentials, stages only agreed files, and needs a secret scan before each keep commit. See `references/autoresearch.md`.

## Output

`spikes/NNN-name/README.md` per spike, from `references/template.md`, in a spoken voice. Then a chat summary: a verdict per spike, the recommendation, what wasn't tested, and the biggest unknown.

## Defaults

AWS and Terraform (or the repo's IaC tool). AWS runs on Floci, a local Docker emulator with dummy credentials, never real AWS. No real credentials or shared systems without asking. To change this, edit `SKILL.md` and `references/aws-floci.md`.

## Layout

`SKILL.md` has the instructions. `references/` has `decomposition`, `research`, `building`, `template`, `verdicts`, `evidence` (overrides everything), `comparison`, `frontier`, `aws-floci` and `autoresearch`. `scripts/autoresearch_helper.py` is a stdlib log helper (init, log, evaluate, status, summary). The Floci findings come from single runs on Floci 2.3.0, Terraform 1.17.1 and provider 6.71.0. Story points are estimates, not time.
