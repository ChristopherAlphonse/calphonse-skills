# Decompose and align

Read at the start of a spike, before any code. Turn a vague idea into 2-5 independent feasibility questions, one spike each.

## Steps

1. Restate the idea in one sentence and list what you're unsure about.
2. Turn each unknown into a question with observable output, written Given / When / Then.
3. Rate risk: how badly does the plan break if the answer is no?
4. Estimate story points (below).
5. Sort by risk, highest first. If the riskiest fails, the rest are moot.
6. Show the table and ask: "Build all in this order, or adjust?" Write no code until they answer.

| # | Spike | Given / When / Then | Risk | Points |
| --- | --- | --- | --- | --- |
| 001 | websocket-streaming | Given a WS connection, when the LLM streams tokens, then the client receives chunks in under 100ms | High | 3 |
| 002a | pdf-parse-pdfjs | Given a multi-page PDF, when parsed with pdfjs, then structured text is extractable | Medium | 2 |
| 002b | pdf-parse-camelot | Same question, different tool | Medium | 2 |

A **standard** spike is one approach, one question. A **comparison** shares the number and adds a letter suffix (`a`, `b`, `c`). See `comparison.md`.

## Spike types

Name the type to keep the question focused: Technical (can we build it this way?), Integration (can A talk to B?), Performance (fast enough?), Data (is it there and clean?), Architecture (does it fit our design?), Security (what does it require?), Design (can users use it?), Functional (what must it do?).

## Good questions

A good question names the input, the action and the measurable result.

| Bad | Better |
| --- | --- |
| "Look into Kafka" (no observable output) | "Given a local Kafka broker, when we publish 1k messages, then a consumer reads them in order" |
| "Is React good for this?" (opinion) | "Given 5k rows in a virtualized list, then scroll stays above 50 fps" |
| "Build the whole importer" (production work) | "Given a malformed CSV row, when parsed, then we can report the row number" |
| "Read the docs on OAuth" (research) | Answer from the docs. Spike only what they leave open |

## Story points

Size by relative effort and uncertainty, never hours or days. Fibonacci, unless the user has their own baseline:

| Points | Typical spike |
| --- | --- |
| 1 | One approach, one small run, no new setup |
| 2 | One approach, a few runs including an edge and a failure case |
| 3 | Real setup (a library, a service, Floci resources) and several cases |
| 5 | Several moving parts, two systems wired together, or an unfamiliar tool |
| 8 | Too big. Split it |

- Pick the smallest experiment that gives a useful answer. Label points as estimates. Each comparison approach gets its own. The user can change them.
- If the work clearly outgrows the estimate, stop, say what you found and the new estimate, and ask whether to continue. If the user says stop or the estimate is spent, write the verdict with what you have. "Not enough budget to tell" is a valid PARTIAL or INCONCLUSIVE.

## Skip decomposition when

The user already knows what to spike. Treat it as one spike, still with points and a Given / When / Then.
