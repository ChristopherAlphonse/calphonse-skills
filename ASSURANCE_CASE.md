# Security Assurance Case

This case covers the `calphonse-skills` repository: the skill library, the repo-wide scripts and git hooks, and the tracked CI workflows. It distinguishes controls enforced by code from guidance in documentation. Skills are instructions, not a sandbox; an agent that follows them still runs with the user's permissions.

## Threat Model

### System Description

- Skills are Markdown instruction sets installed into Claude Code, OpenCode or Kiro. They read and write project files through harness tools.
- `scripts/route` picks skills from the prompt, changed files and git state. `scripts/route-hook` runs it on each prompt and never blocks one.
- `scripts/install-swe-hook` wires the status line, Kiro links and router hook, and OpenCode instructions into user-level harness configs. It also removes the old deleted `swe/hooks/activate` hook.
- `.githooks/commit-msg` rejects `Co-Authored-By` trailers and runs commitlint from the root `package.json`.
- CI runs CodeQL, npmscan and supply-chain checks on GitHub Actions.

### Actors

| Actor | Trust Level |
|-------|-------------|
| Local user | Trusted: installs skills, enables hooks, runs commands |
| Agent | Semi-trusted: runs with the user's permissions; skills shape its behavior but do not restrict it |
| Harness CLI | Semi-trusted: supplies tools and runs the prompt hook |
| Project code and tests | Semi-trusted: agents may run project commands that can use the network |

### Trust Boundaries

1. **Skill to agent**: skill text is guidance. Nothing in this repo enforces it at runtime.
2. **Prompt to router**: `route` matches the prompt with regexes from `scripts/route-rules.json` and runs only `git` read commands.
3. **Commit to repository**: the commit-msg hook checks every message once `core.hooksPath` is set to `.githooks`.
4. **CI to repository**: GitHub Actions uses scoped permissions and pinned actions; dependency scans run on labeled PRs.

## Threat Summary

| ID | Threat | Mitigation |
|----|--------|------------|
| T1 | Destructive git operations by an agent | Skills and global rules forbid force pushes and hook bypasses. This is guidance only; remote branch protection is the enforced backstop. |
| T2 | Work-specific names leaking into this public repo | `scripts/check-private-names` scans tracked and unignored files against a list kept outside the repo and prints `file:line` only. |
| T3 | Unwanted commit trailers or malformed messages | `.githooks/commit-msg` runs `check-commit-message` and commitlint and blocks the commit when either fails or commitlint is missing. |
| T4 | Dependency compromise | `npm ci --ignore-scripts`, `npm audit signatures`, `npm audit --audit-level=high`, pinned action SHAs and a tracked `package-lock.json`. |
| T5 | Router drift | `scripts/route --check` fails when a rule names a missing skill or an indexed skill has no rule. |

## Secure Design Principles

| Principle | How Applied |
|-----------|-------------|
| **Least privilege** | Scoped CI permissions; `persist-credentials: false` on checkout; review skills are read-only by instruction. |
| **Fail-safe defaults** | The commit hook blocks when commitlint is not installed. `check-private-names` treats a missing or empty list as an error. |
| **Economy of mechanism** | Router and hooks are standard-library Python and POSIX shell. The only npm dependencies are commitlint and its config. |
| **Psychological acceptability** | `route-hook` prints nothing on failure, so a broken router never blocks a prompt. |

## Countermeasures Against Common Weaknesses

| Weakness | Applicability | Countermeasure |
|----------|---------------|----------------|
| **CWE-78 OS Command Injection** | `route` and `route-hook` pass arguments as lists to `subprocess.run`, never through a shell. | Mitigated |
| **CWE-798 Hard-coded Credentials** | No secrets in code or workflows; the private-names list lives outside the repo. | Mitigated |
| **CWE-1104 Vulnerable Components** | npm dependencies are installed with `--ignore-scripts` and audited in CI; action SHAs are pinned. | Partial: audits run only on labeled PRs |

## Automated Verification

| Check | Tool | When |
|-------|------|------|
| Static analysis | CodeQL Advanced (actions, javascript-typescript, python) | Weekly, Friday 06:39 UTC (no push or PR trigger) |
| Dependency scan | npmscan, warn-only with PR comment | PR labeled `ci` touching `package.json` or `package-lock.json` |
| Supply-chain check | Pinned npm 11.21.2, `npm ci --ignore-scripts`, `npm audit signatures`, `npm audit --audit-level=high`, local validators | PR labeled `ci` |
| Router and commit tests | `python -m unittest tests.test_route tests.test_commit_message`, `tests/ci/*.test.js` | PR labeled `ci` (Validate Setup) |
| Commit policy | `.githooks/commit-msg`, commitlint, `check-commit-message` | Local commit hook |
| Route drift | `scripts/route --check` | Post-merge hook (warns only) and Validate Setup |

All tracked workflows pass `scripts/ci/validate-workflow-security.js` (pinned SHAs with version comments, `persist-credentials: false`, job timeouts). That validator runs in Supply-Chain Watch and Validate Setup on `ci`-labeled PRs.

## Known Gaps

- Skill rules (no force push, read-only reviews, no hook bypass) are instructions. An agent can ignore them; nothing here enforces them.
- `scripts/install-swe-hook` writes user-level harness configs and sets local `core.hooksPath`; post-checkout and post-merge hooks invoke it.
- An unlabeled PR runs no CI checks except the weekly CodeQL scan.
- The repository is MIT licensed (`LICENCE`).
