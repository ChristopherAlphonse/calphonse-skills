# Security Assurance Case

This case covers the `calphonse-skills` repository: the skill library, the `factory` orchestration engine, its local board/dashboard and the tracked CI workflows. It distinguishes controls enforced by code from guidance in documentation. Factory is a policy and workflow layer, not an OS sandbox; stage agents still run with the user's permissions.

## Threat Model

### System Description

- Skills are Markdown instruction sets installed into Claude Code, OpenCode or Kiro. They read and write project files through harness tools.
- `factory` chains skills as job stages. It tracks state under `.planning/factory*`, runs build jobs in per-job worktrees under `.worktrees`, advances on evidence files, and requires human clicks for approval, commit and unblock.
- `bin/guard` checks shell commands and file writes against a policy generated at install time. It fails closed.
- `bin/board` is a loopback-only HTTP dashboard used for viewing jobs, chat and human gates. It is not a remote service.
- CI runs CodeQL, npmscan and supply-chain checks on GitHub Actions.

### Actors

| Actor | Trust Level |
|-------|-------------|
| Local user | Trusted — installs skills, starts the board, approves gates |
| Stage agent | Semi-trusted — runs with the user's permissions inside per-stage write areas |
| Harness CLI | Semi-trusted — supplies tools; guard rules are installed into it |
| Board | Trust boundary — only the board handler can mark an action as human |
| Project code and tests | Semi-trusted — agents may run project commands that can use the network |

### Trust Boundaries

1. **Harness tools to guard**: every shell call and file edit is matched against generated deny/ask/allow rules; unmatched calls are blocked.
2. **Stage agent to job state**: `STATUS:`, `GATE:`, `VERDICT:` and `FINDINGS:` lines drive transitions. They are state-machine evidence, not cryptographic attestations.
3. **Board to engine**: `approve`, `commit` and `unblock` are accepted only from the board's authorized request handler; CLI calls and environment variables are rejected.
4. **Dashboard to board**: loopback Host check, one-time code, session cookie, `X-Factory: 1` header and a strict CSP.
5. **CI to repository**: GitHub Actions uses scoped permissions and pinned actions; dependency scans run on labeled PRs.

## Threat Summary

| ID | Threat | Mitigation |
|----|--------|------------|
| T1 | Destructive git operations | Deny rules cover force push, ref deletion, `commit --amend`, `reset --hard`, `clean -f`, hook bypass, `gh`, `glab`, `curl`, `wget`, `sh -c` and `git -C`; the guard additionally parses `git push` arguments. Plain commit and push are allowed by design. Remote branch protection is the backstop outside the agent's reach. |
| T2 | File writes outside a stage's area | Guard expands real paths and applies write rules to edit tools and shell redirects; protected paths include CI configs, hooks, `.env`, `.planning/factory/**`, `.gitattributes` and `.npmrc`. Allowed programs can still write through their own code. |
| T3 | Unauthorized approval or unblock | `approve`, `commit` and `unblock` are human-only through the board; spec approval records and checks a SHA-256; `unblock` is only valid from `needs-human`. No environment-variable bypass exists. |
| T4 | Runaway automation | Default `max_rounds` is 3; gate failures, rework and ship loops bump the round and park the job on `needs-human`. A human unblock can extend the limit. |
| T5 | Board XSS, clickjacking or DNS rebinding | Loopback-only binding, exact Host check, one-time code, `HttpOnly; SameSite=Strict` cookie, `X-Factory: 1` header, HMAC comparison, CSP, `no-store` and `nosniff`. Markdown is rendered as DOM nodes; Mermaid runs in a sandboxed iframe with `securityLevel: "strict"`. |
| T6 | Secret leakage | Board session, code and keys use `secrets.token_urlsafe()`; key hashes are written atomically with mode `0600`; comparisons use `hmac.compare_digest`. `git()` strips `FACTORY_HUMAN_KEY` from child environments. |
| T7 | Job state tampering | `integrity_problems()` cross-checks `job.json` against the audit log and verifies worktree branch/head; mismatches park the job on `needs-human`. This is detective, not preventive. |
| T8 | Dependency compromise | `npm ci --ignore-scripts`, `npm audit signatures`, `npm audit --audit-level=high`, pinned action SHAs and a tracked `package-lock.json`. |

## Secure Design Principles

| Principle | How Applied |
|-----------|-------------|
| **Least privilege** | Per-stage write areas, protected paths, generated deny rules and scoped CI permissions. Agents are not given subagent/web tools in stage runs. |
| **Fail-safe defaults** | Guard exits closed on unparseable input or error. Jobs default to `max_rounds: 3`, an empty `checks` command and a 1800s timeout. |
| **Complete mediation** | `tick` installs the guard for all three harnesses and `tick check` fails when installed rules drift from the generated policy. |
| **Economy of mechanism** | No remote service: the board binds to `127.0.0.1` and the dashboard uses same-origin fetches only. |
| **Separation of privilege** | Human actions are accepted only through the board handler; the CLI and environment cannot approve, commit or unblock. |
| **Least common mechanism** | One worktree per job, one agent at a time per project, fresh session code and keys on each board start. |
| **Psychological acceptability** | A printed one-time code starts board access; the UI shows evidence, gates and job state. |

## Countermeasures Against Common Weaknesses

| Weakness | Applicability | Countermeasure |
|----------|---------------|----------------|
| **CWE-78 OS Command Injection** | Shell commands are matched as segments against allow rules; every segment must match. `sh -c`, `bash -c`, `zsh -c`, `env`, `xargs` and wrapper commands are denied in generated policy. | Mitigated for guard-covered shells |
| **CWE-22 Path Traversal** | Write checks use real paths; protected paths are a mandatory floor; board file saves require a base hash and reject `KEY:`-style lines. | Mitigated for tool and shell-redirect writes |
| **CWE-79 XSS / CWE-1021 Clickjacking** | Dashboard markdown uses DOM construction, links get `noopener noreferrer`, Mermaid is sandboxed and strict, CSP restricts scripts/styles/frames, `X-Frame-Options: DENY`, `frame-ancestors 'none'`. Static trusted SVG strings still use `innerHTML`. | Mitigated |
| **CWE-798 Hard-coded Credentials** | No hardcoded secrets in code or workflows; board keys are generated per start. The chat key is passed to chat CLIs and is not stripped from git child environments. | Partial |
| **CWE-1104 Vulnerable Components** | npm dependencies are installed with `--ignore-scripts` and audited in CI; action SHAs are pinned. `typescript` is a `^5.8.0` range rather than an exact pin. | Partial |
| **Memory safety / races** | Factory is Python; test runner supports parallel groups with a pinned module for `test_autowatch`. No OS-level isolation between agents and the user's files. | Not applicable / bounded |

## Automated Verification

| Check | Tool | When |
|-------|------|------|
| Static analysis | CodeQL Advanced (actions, javascript-typescript, python) | Weekly, Friday 06:39 UTC (no push or PR trigger) |
| Dependency scan | npmscan, warn-only with PR comment | PR labeled `factory` touching `factory/package*.json` |
| Supply-chain check | Pinned npm 11.21.2, `npm ci --ignore-scripts`, `npm audit signatures`, `npm audit --audit-level=high`, local validators | PR labeled `factory` |
| Lint, format, typecheck, tests | `npm run verify`, `factory/scripts/*` | Local, manual; no workflow runs these |
| Commit policy | `.githooks/commit-msg`, commitlint, `check-commit-message` | Local commit hook |
| Route drift | `scripts/route --check` | Post-merge hook, warns only |

All tracked workflows pass `scripts/ci/validate-workflow-security.js` (pinned SHAs with version comments, `persist-credentials: false`, job timeouts). That validator runs in Supply-Chain Watch on `factory`-labeled PRs. A local, untracked `.github/workflows/factory.yml` (listed in `.git/info/exclude`) runs the factory lint and tests but is not part of the repository and is not pinned.

## Known Gaps

- `factory/policy.yaml` and `factory/policy.build.yaml` are specifications, not the runtime policy. `tick` loads `policy/<harness>` templates, adds stricter `BLOCKED` denies and project config. The raw templates alone do not enforce the full safety table.
- Rewrite formatters such as `prettier --write`, `gofmt -w` and `black` are installed for every stage, including review. The README claim that review never writes code is stronger than the enforced capability.
- Status lines are path-checked but not content-attested: a raw file tool inside an allowed write area can change them. The board editor and `job edit` block `KEY:`-style lines; the guard does not.
- An allowed program can write files itself; a process running as the user can read local state. Remote branch protection is the only control outside that trust domain.
- `scripts/install-swe-hook` writes user-level harness configs and sets local `core.hooksPath`; post-checkout and post-merge hooks invoke it.
- The repository is MIT licensed (`LICENCE`).
