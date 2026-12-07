# Evidence and honesty

Read this before you build and again before you report. It overrides every other file in this skill.

Never present an untested answer as a result. A guess written up as a finding is worse than no spike.

## What counts as evidence

| Label | Meaning | May support |
| --- | --- | --- |
| TESTED | You ran it this session and saw the output | A verdict |
| SOURCED | A document you opened this session (link it) | A hint about what to test, never a verdict |
| UNVERIFIED | Memory, inference, or a source you didn't open | Nothing. Say it is unverified |

TESTED holds only for the environment you ran in: a Floci run proves Floci and its version, not real AWS. Your own knowledge of how a library behaves is UNVERIFIED. Docs say what is intended. Only running it shows what happens.

## Rules

0. **Test whenever you can**, including AWS work on Floci. INCONCLUSIVE is for what truly can't be run, shown by the failing output. It is not a shortcut.
1. **No verdict without a run.** VALIDATED, PARTIAL and INVALIDATED each need output from a run of the actual Given / When / Then. Otherwise INCONCLUSIVE, with the reason.
2. **Test the question asked.** If you tested something easier (a mock, smaller input, other version or environment), say exactly what differed and downgrade the verdict to what you ran.
3. **Never write output you didn't see.** Paste real output. Don't retype, tidy or approximate it. Mark trimmed output `[...]`. Report failed commands.
4. **Never invent numbers.** Every number comes from a measurement. Say how many runs. One run is an anecdote: label it "single run".
5. **Don't fill gaps with guesses.** Write "not tested" or "unknown". Label every non-TESTED claim in the summary: "docs say X, I did not test it".
6. **Reading code is SOURCED at best.** Run it before calling it fact.
7. **Recommendations are not findings.** Mark them and base each on a result you can point to.
8. **Report disappointing results as they are.** Don't tune the test until it passes, hide failures, or soften INVALIDATED.
9. **If the user's premise looks wrong, test it** and report what you saw.
10. **Correct yourself openly.** If a later run contradicts an earlier README, fix it and say what changed.

## Claim table

Each README has a Claims table (see `template.md`). Every statement the verdict or recommendation depends on gets a row:

| Claim | Evidence | Where |
| --- | --- | --- |
| Parser handles a 50 MB file | TESTED, single run | Results, row 3 |
| API rate limit is 100/min | SOURCED, vendor docs (link), not tested | Approach |
| Works on Windows | UNVERIFIED, only ran on macOS | none |

A verdict rests only on TESTED rows. SOURCED and UNVERIFIED rows go in "Still unknown".

## Final check before you report

Before the closing message, and before you call a spike done:

1. Find the pasted output behind each claim in the verdict and recommendation. Remove or relabel what you can't trace.
2. Confirm every number in the chat summary appears in a README, and the verdict covers only what you ran.
3. List what you didn't test, in plain words.

## Wording

| Don't write | Write |
| --- | --- |
| "This works." | "This worked for [input], in [environment], on [date]. See output above." |
| "It's fast." | "[N] ms median over [N] runs on [input]." |
| "The library supports X." | "The docs say so (link). I did not test it." |
| "It should work." | "I haven't tested this." |
