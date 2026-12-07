# Build

Read when you start writing code for a spike.

## Layout

One standalone, numbered directory per spike, with a README from `template.md`:

```
spikes/
├── 001-websocket-streaming/   (README.md, main.py)
├── 002a-pdf-parse-pdfjs/
└── 002b-pdf-parse-camelot/
```

Create `spikes/` at the repo root, or reuse the folder the repo already uses. Copy `template.md` to `NNN-name/README.md` and fill in the top sections before coding.

## Make it touchable

Pick the first that fits: a CLI that prints observable output, a minimal HTML page, a small server with one endpoint, or a test with clear assertions.

## Keep it throwaway

Hardcode everything. Skip bundlers, Docker, env files, config, abstractions, and error handling beyond the question. If "cleaning up" takes two days, it was a bad spike.

## Test honestly

- Run the happy path, then an edge case and a failure case (empty, huge or malformed input, a timeout, a missing permission). Follow surprises.
- Measure rather than describe, and record how many runs each number comes from. Repeat timing runs.
- Paste the exact command and real output into the README, unedited. A verdict without evidence is an opinion.
- Record failures. Don't work around them silently or report a result from a different setup without saying so.
- Record the environment: OS, runtime and library versions, date.
- Fill "Actual" only after the run, never with expected output.

## Safety

- AWS: Floci with dummy credentials, never real AWS. Follow `aws-floci.md`.
- No real credentials. Use throwaway or sandbox services for non-AWS, and ask if none exist.
- Don't touch shared systems (databases, queues, deployed services, production APIs) without asking.
- Keep secrets out of commits and pasted output.
- No global installs: use a local venv or `npx`/`uvx`.

## Parallel comparison spikes

If two approaches each need real engineering, run one sub-agent per approach. Give each the Given / When / Then, its own directory, its story-point estimate (stop and report if the work outgrows it), `template.md` including the verdict, and the `evidence.md` rules.

A sub-agent's report is not evidence. Open its README, check the pasted output supports each claim, and re-run the command if anything looks off. Don't pass on an unchecked verdict. You write the head-to-head (`comparison.md`). Build 10-line prototypes yourself.
