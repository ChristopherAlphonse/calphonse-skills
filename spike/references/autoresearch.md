# Optimization spikes (autoresearch)

Read only when the question is "make this metric better": a measurable target such as training loss, test runtime, bundle size, build time or p95 latency. The feasibility loop in `SKILL.md` doesn't apply here.

It is still a spike: the deliverable is a verdict backed by output you saw, and `evidence.md` overrides this file. The difference is that we run many small experiments and keep only the ones that measurably help.

The commands use `scripts/autoresearch_helper.py` (Python standard library only). Set `HELPER` to its path once at the start.

## Safety gate

This loop edits git state, runs a command we didn't write, and commits data. Do all seven checks at setup, and re-check the worktree guard before any revert or branch operation. If any fails, stop and say which.

1. **Disposable worktree, never the main checkout.** Revert discards changes. Create it from the agreed base with `git worktree add <path> <base-branch>` and work inside it.
   ```bash
   git_dir=$(cd "$(git rev-parse --git-dir)" && pwd -P)
   common_dir=$(cd "$(git rev-parse --git-common-dir)" && pwd -P)
   if [ "$git_dir" = "$common_dir" ]; then
     echo "Refusing to run in the main checkout. Use 'git worktree add' first." >&2
     exit 1
   fi
   ```
2. **Start clean.** A dirty tree holds work that isn't ours.
   ```bash
   [ -z "$(git status --porcelain)" ] || { echo "Working tree is dirty. Stop." >&2; exit 1; }
   umask 077
   ```
3. **Sanitize every user-supplied name.** Goals and group names become branch names, and `<file1>` becomes a git pathspec. Allow only `[a-z0-9._-]`, cap the length, never start with `-` or `.`.
   ```bash
   SLUG=$(printf '%s' "$GOAL" | tr '[:upper:]' '[:lower:]' \
     | sed -E 's/[^a-z0-9._-]+/-/g; s/^[.-]+//; s/-+$//' | cut -c1-40)
   [ -n "$SLUG" ] || { echo "Empty branch slug. Stop." >&2; exit 1; }
   SESSION_BRANCH="autoresearch/${SLUG}-$(date +%Y%m%d)"
   ```
   Pathspecs must be relative, appear verbatim in the agreed Files in Scope list, and contain no `..` or leading `/`.
4. **Strip ambient credentials from the benchmark.** It may be third-party code.
   ```bash
   env -u AWS_PROFILE -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY -u AWS_SESSION_TOKEN \
       -u GOOGLE_APPLICATION_CREDENTIALS -u AZURE_CLIENT_ID -u AZURE_CLIENT_SECRET \
       -u KUBECONFIG -u SSH_AUTH_SOCK -u GITHUB_TOKEN -u GH_TOKEN -u GLAB_TOKEN \
       -u OPENAI_API_KEY -u ANTHROPIC_API_KEY \
       timeout 600 bash autoresearch.sh
   ```
   On macOS use `gtimeout` if `timeout` is missing, and never drop the `env -u` scrubbing for that reason. Keep `DOCKER_HOST` only for a local emulator such as Floci, and follow `aws-floci.md` for AWS. If the command needs a real secret, don't run it: report that part INCONCLUSIVE.
5. **Keep secrets and real data out of evidence.** Paste only metric lines and a short sanitized note. Never put tokens, customer data, connection strings or credential files into the log, ASI, `autoresearch.md`, commit messages or README. Use synthetic or redacted fixtures. If a run prints a secret, treat it as `crash`, don't log the raw output, and tell the user what leaked.
6. **Scan before every keep commit** with the repo's staged secret scanner (`gitleaks protect --staged`, `trufflehog filesystem`, or the CI equivalent). If none is configured, stop and ask before committing the log.
7. **Stage explicit paths only.** Never `git add -A`: the benchmark may have written files we don't own.
   ```bash
   git add -- autoresearch.md autoresearch.sh autoresearch.checks.sh \
     autoresearch.jsonl autoresearch.ideas.md <files in scope>
   ```
   Don't push experiment branches to a shared remote. Publishing the clean branches needs the user's say-so.

Use it when we can name one primary metric, run a command that prints it, and change a bounded set of files. Not when the answer is in the docs, we can't measure the change (give a normal verdict), or it's production work.

## What do we need first?

Ask, or infer and write down: Goal (e.g. "reduce test runtime"), command (e.g. `pnpm build && du -sb dist`), primary metric (name, unit, direction), files in scope (the only files we may change), constraints (tests must pass, no new dependencies), and termination (fixed count, time budget, target value, or until interrupted).

The termination condition replaces the per-spike estimate check. Once agreed, never ask "should I continue?". If none was agreed, run until interrupted and keep the state files current.

## Where does state live?

On a throwaway branch, with the state files inside the spike's own directory (`spikes/NNN-name/`), so a fresh session can resume:

```bash
git switch "$SESSION_BRANCH" 2>/dev/null || git switch -c "$SESSION_BRANCH"
```

Read the in-scope source thoroughly first.

| File | Purpose |
| --- | --- |
| `autoresearch.md` | Living document: objective, metrics, scope, what's been tried |
| `autoresearch.sh` | Benchmark that prints `METRIC name=value` lines |
| `autoresearch.checks.sh` | Optional correctness checks, only when constraints need them |
| `autoresearch.jsonl` | Append-only experiment log |
| `autoresearch.ideas.md` | Backlog of untried ideas |

## autoresearch.md

A fresh agent with no memory must be able to read it and run the loop. Sections: Objective (what we optimize, on what workload), Metrics (primary with unit and direction, secondary as tradeoff monitors), How to Run (`bash autoresearch.sh` prints `METRIC name=value` lines), Files in Scope (each with what it does), Off Limits, Constraints, Termination, and What's Been Tried (wins, dead ends, insights, so we don't repeat a failed approach).

## autoresearch.sh

Pre-check fast (catch syntax errors in under a second), run the workload, print `METRIC` lines to stdout. For a noisy benchmark under five seconds, print the median of several runs. Slow workloads don't need that.

```bash
#!/bin/bash
set -euo pipefail
python3 -c "import ast; ast.parse(open('train.py').read())" || { echo "SYNTAX ERROR"; exit 1; }
output=$(uv run train.py 2>&1)
echo "METRIC val_bpb=$(echo "$output" | grep -oP 'val_bpb=\K[0-9.]+' | tail -1)"
```

Paste the full benchmark output into the spike README: the `METRIC` line alone isn't evidence.

## autoresearch.checks.sh

Only when constraints demand it ("tests must pass", "types must check"). Fast, using the repo's own commands (for example `pnpm test --run --reporter=dot` and `pnpm typecheck`). A failing check means the experiment didn't ship, even if the metric improved.

## Start

Initialize the log and commit the state files before the first measurement:

```bash
python3 "$HELPER" init --jsonl autoresearch.jsonl --name '<goal>' \
  --metric-name '<metric_name>' --direction <lower|higher>
git add autoresearch.md autoresearch.sh autoresearch.jsonl
git commit -m "autoresearch: initialize experiment session"
```

Then run the baseline and log it as a keep. It is experiment #1, and every later comparison uses it:

```bash
bash autoresearch.sh
python3 "$HELPER" log --jsonl autoresearch.jsonl \
  --commit "$(git rev-parse --short=7 HEAD)" --metric <baseline_value> --status keep \
  --description "baseline" --asi '{"hypothesis": "baseline measurement"}'
```

## One experiment

Loop until the termination condition, an interrupt, or exhausted context.

1. **Choose.** Read "What's Been Tried" and `autoresearch.ideas.md`. Pick one hypothesis from understanding the workload, not random variation.
2. **Change.** Edit only files in scope.
3. **Run.** Use the credential-scrubbed command from safety step 4, never a bare `bash autoresearch.sh`. Capture the full output locally and parse the `METRIC` lines. On crash or timeout, log `crash` and revert. If the checks script exists and the benchmark passed, run it the same way with `timeout 300`. On failure log `checks_failed` and revert. Never paste output containing a secret into the log.
4. **Evaluate.** `python3 "$HELPER" evaluate --jsonl autoresearch.jsonl --metric <value> --direction <lower|higher>` prints the decision, confidence and delta.
5. **Record.** Log first, then commit or revert.
6. **Journal.** Update "What's Been Tried" (wins, dead ends, current best) and the ideas backlog.

### Keep or discard

Primary improved: **keep**. Worse or unchanged: **discard**. Simpler code for the same result: **keep**. Ugly complexity for a tiny gain: usually **discard**. Discard a primary improvement only if a secondary metric degrades catastrophically.

### On a keep

Log before committing, so the entry is part of the commit:

```bash
python3 "$HELPER" log --jsonl autoresearch.jsonl \
  --commit "$(git rev-parse --short=7 HEAD)" --metric <value> --status keep \
  --description "<what we tried>" --asi '{"hypothesis": "<what we tried>"}'

# Stage only agreed paths, then the repo's staged secret scanner must pass.
git add -- autoresearch.md autoresearch.sh autoresearch.checks.sh \
  autoresearch.jsonl autoresearch.ideas.md <files in scope>
# gitleaks protect --staged  (or the repo's equivalent)

git commit -m "<description>

Result: {\"status\": \"keep\", \"<metric_name>\": <value>}"
```

For quotes or backticks in the description, use `git commit -F <file>`.

### On a discard, crash or failed check

Log before reverting, or the entry is lost:

```bash
python3 "$HELPER" log --jsonl autoresearch.jsonl \
  --commit "0000000" --metric <value_or_0> --status <discard|crash|checks_failed> \
  --description "<what we tried>" \
  --asi '{"hypothesis": "<what we tried>", "rollback_reason": "<why>"}'
```

Re-run the worktree guard first. Never use `git checkout -- .` or `git clean -fd` at the repo root: they discard other people's work and untracked files, which may include credentials. Back up the state files, revert the code, restore the state:

```bash
SPIKE_DIR="spikes/<NNN-name>"   # this spike's own directory, never "."
STATE_FILES=(autoresearch.jsonl autoresearch.md autoresearch.ideas.md)
backup=$(mktemp -d)
for f in "${STATE_FILES[@]}"; do cp "$SPIKE_DIR/$f" "$backup/$f"; done

# Restore only the agreed in-scope paths, not the whole tree.
for f in <files in scope>; do git restore --source=HEAD -- "$f"; done
# Clean only this spike's directory. Backups live outside it.
git clean -fd -- "$SPIKE_DIR"

for f in "${STATE_FILES[@]}"; do cp "$backup/$f" "$SPIKE_DIR/$f"; done
rm -rf "$backup"
```

Delete new in-scope files outside the spike directory by exact validated path only. Don't widen the clean.

## The log

Each line of `autoresearch.jsonl` is a config header or one result:

```json
{"type":"config","name":"...","metricName":"...","metricUnit":"...","bestDirection":"lower|higher"}
{"run":1,"commit":"abc1234","metric":1.234,"metrics":{"compile_us":4200},"status":"keep|discard|crash|checks_failed","description":"what we tried","timestamp":1711600000000,"segment":0,"confidence":2.1,"asi":{"hypothesis":"...","rollback_reason":"...","next_action_hint":"..."}}
```

Always write ASI, at least `{"hypothesis": "..."}`. On a discard or crash add `rollback_reason`, `next_action_hint` and anything learned. ASI is the only structured memory that survives a revert.

## Confidence score

After three experiments, the helper compares the change with the Median Absolute Deviation of the metric history. At 2.0x or more the gain is likely real, 1.0-2.0x is marginal, and under 1.0x it is within noise: repeat the experiment before keeping it, and note that in the journal. The score is advisory and never auto-discards.

## When context runs short

State lives in files, so a fresh session can resume. Around 15 experiments, context gets heavy: update `autoresearch.md`, commit the state files, and stop. On resume, read `autoresearch.md`, `autoresearch.jsonl` and `git log --oneline -20`, then run `python3 "$HELPER" status --jsonl autoresearch.jsonl`.

## Finalize

When the termination condition is met, the user interrupts, or context is exhausted, finalize. The original experiment branch stays intact.

1. **Summarize.**
   ```bash
   BASE_BRANCH=$(git symbolic-ref --quiet --short refs/remotes/origin/HEAD | sed 's|^origin/||')
   [ -n "$BASE_BRANCH" ] || { echo "Set the base branch explicitly. Stop." >&2; exit 1; }
   python3 "$HELPER" summary --jsonl autoresearch.jsonl
   git log --oneline --stat "$(git merge-base HEAD "$BASE_BRANCH")"..HEAD
   ```
2. **Group the keeps into changesets.** Each group is one coherent optimization with its own metric improvement and no files shared with another group, so branches merge independently. Merge groups that share files, or ask which wins. If everything touches one file, make one branch. Show the groups and wait for confirmation.
3. **Create a clean branch per group.**
   ```bash
   merge_base=$(git merge-base HEAD "$BASE_BRANCH")
   # GROUP_SLUG comes from the safety step 3 sanitizer; paths are validated there too.
   git switch -c "autoresearch/finalize/$GROUP_SLUG" "$merge_base"
   git checkout "$SESSION_BRANCH" -- <file1> <file2> ...
   git commit -m "<group description>

   Autoresearch results:
   - Metric: <name> improved from <baseline> to <best> (<delta>%)
   - Confidence: <score>x noise floor
   - Experiments: <count> total, <kept> kept"
   ```
4. **Verify and report.** Re-run the benchmark on each finalized branch with the same credential-scrubbed command, run the checks, confirm it merges with `$BASE_BRANCH`, then give one line per branch with before/after metric and whether it's ready for review. Name the preserved experiment branch.

## Evidence still wins

Every number comes from output pasted into the spike README. Label single runs and say how many runs a median covers. Report crashes, timeouts and failed checks. The rest goes under "Still unknown". Keep the voice from `SKILL.md`.
