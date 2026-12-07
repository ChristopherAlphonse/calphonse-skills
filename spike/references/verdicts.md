# Verdicts

Read when a spike's estimate is spent or its question is answered. `evidence.md` rules apply.

| Verdict | Meaning | Must include |
| --- | --- | --- |
| VALIDATED | You ran the Given / When / Then and the answer was yes | Pasted output, and the limits of what you ran |
| PARTIAL | Works only under constraints, or only part was run | Each constraint, what was run, what wasn't |
| INVALIDATED | You ran it and it doesn't work | The reason, with pasted output. This is a successful spike |
| INCONCLUSIVE | You couldn't run it, or the run didn't answer the question | Why, and what would be needed |

A verdict rests only on TESTED evidence. Docs, memory and code reading never produce one: with only those, it's INCONCLUSIVE.

## Writing it

- Lead with the answer and what you ran (input, environment, version). Every claim points to pasted output. Anything not TESTED goes under "Still unknown".
- Mark the recommendation as a recommendation. A real-build size, if given, is in story points, labeled an estimate with its basis, or left out. No hours or days.
- Report INVALIDATED and INCONCLUSIVE plainly. Don't soften one into PARTIAL or pick the verdict you expect.

## Weak vs strong

Bracketed values are placeholders. Fill them only with measured numbers.

Weak: "Verdict: VALIDATED. Streaming works fine."

Strong:
> Verdict: VALIDATED for [N] concurrent clients, on [environment], over [N] runs.
> - [N] chunks arrived in order, p95 latency [X] ms (command and output above).
> - At [M] clients p95 rose to [Y] ms, over the [Z] ms target.
> - Not tested: more than [M] clients, other operating systems.
> - Recommendation: use the library as-is, and load-test before launch.

Strong INVALIDATED: "The API returned [status] for [request] with a service-account token (output above). I did not test user tokens. Recommendation: ask the vendor whether service accounts are supported."

Strong INCONCLUSIVE: "I couldn't reach the sandbox from here (error above), so nothing was run. The docs (link) say it is supported. That is untested."

## After all spikes

Run the final check in `evidence.md`, then give a short chat summary:

- One line per spike: number, name, verdict.
- The overall recommendation: build, change approach, or stop.
- What wasn't tested, and the biggest remaining unknown.

