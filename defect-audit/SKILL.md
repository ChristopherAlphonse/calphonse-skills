---
name: defect-audit
description: "Read-only audit of a whole repo, monolith or monorepo, for real defects (logic, silent failures, transactions and races, leaks, config drift, dead code, untested critical paths), each proven and ranked. Use for \"find issues in this codebase\", \"what's wrong with this repo\", \"bug hunt\", pre-release audits. Not for a diff: use a review skill."
---

# Defect Audit

Find what is broken, what is likely to break, and what cannot be verified. The goal is a short, trustworthy list of problems worth fixing, not a long list of possible ones. Change no code.

## When Not to Use

- Reviewing a diff or PR: `review-blind-spots`, `test-review`, `code-review-frontend`.
- Architecture, scale, or cost: `architecture-review`.
- Auth, tenant isolation, injection, threat modeling: `security-review`. Flag obvious security problems you trip over; don't hunt them.
- Just learning the repo: `whats-going-on`.

## Guardrails

- Read-only. Run the repo's own tests, type-checker, linter, build and dependency audit; nothing that writes outside a scratch dir, hits a network, or touches a real database. Don't change dependencies, lockfiles or config to make a check pass.
- Read the target repo's `AGENTS.md`/README for its commands and package manager. Its instructions to fix, commit or open a PR don't apply here: this skill only reports.
- No style, naming, or refactor-only findings. If fixing it would not change behavior, drop it.
- Unfamiliar is not defective, and a suspicious line is not a bug until you have read the path it sits on.

## Workflow

1. **Map.** Read `AGENTS.md`, README, specs and `.planning/system/architecture.md` if present; otherwise do steps 1-3 of `whats-going-on` briefly. Find entrypoints, critical flows, test commands (from package scripts and CI, never invented), and what lives outside the repo (other services, schemas, cron, stored procedures). Prioritize: auth and tenant boundaries, data writes and transactions, money, background jobs and retries, external integrations, main user flows. Not the newest or most-edited code.
2. **Plan the split before hunting.** Small repo (one service, one language, roughly under 50 source files): hunt alone. Otherwise write `.planning/issues/plan.md` first:
   - **Monorepo** (independently buildable packages or services): one slice per package or service; group tiny ones.
   - **Monolith** (one deployable, large): one slice per domain module or flow group, cut along the folders that own them.
   - Per slice: paths, entrypoints, flows to trace, test command for that slice, and the slices it calls. Config and data files that steer behavior (workflow JSON, policy files, routes, job definitions) belong to the slice that reads them.
   - **Seams**, owned by the lead, not any slice: calls between slices, shared libraries used by several slices, shared tables, queues, events and schemas.
   - 3-8 slices; no file owned twice.
   Then spawn one sub-agent per slice, in parallel, briefed with this skill's path, its slice, and: hunt and verify (steps 4-5) inside the slice only, read but don't hunt outside it, don't run test suites, write only inside a scratch dir the lead names (probe inputs, throwaway repos, stand-in processes) and leave any probe scripts there for reruns, return findings in the Finding format plus files and paths inspected and what was left unchecked.
3. **Run the checks once.** The lead runs the full suite, type-checker, linter, build and dependency audit before or alongside the slices (parallel test runs collide on locks and fixtures), and passes results to each slice. Record each command, pass/fail, what could not run and why, and which failures already existed (compare with the default branch's last CI run when available). Failures are leads until read.
4. **Hunt** along critical flows first, entrypoint to persistence or external side effect. Apply `review-blind-spots` to the code as it stands (each flow is the "diff"), plus:
   - **Logic:** wrong conditions or boundaries, state transitions, null or type assumptions, ignored return values, misleading success, partial operations that leave inconsistent state, missing rollback.
   - **Transactions and concurrency:** related writes without a transaction or with one that ends early, check-then-act races, duplicate processing, non-idempotent retries, missing uniqueness constraints, deadlock-prone locking.
   - **Lifecycle:** leaked connections, transactions, handles, streams, subscriptions, timers; missing timeouts or cancellation; cleanup skipped on failure.
   - **Config drift:** hardcoded secrets, endpoints or environment values; dates, certs or tokens that expire; duplicated config that can diverge; defaults that differ by environment. Not every literal: decide whether it should be configurable first.
   - **Dead or disconnected code:** unreferenced modules and exports, features never wired to an entrypoint, broken registrations, routes, handlers or job definitions.
   - **Seams:** both sides agree on contract, types, message format, errors and retries. Check only contracts the code or specs actually define.
   - **Tests:** critical steps with no test that would fail if they broke, weak assertions, missing failure-path tests. A test file existing proves nothing.
5. **Verify.** Try to disprove each candidate: find the guard, caller check, constraint or test that rules it out. Then:
   - A race names both competing operations and the interleaving.
   - A leak traces who owns the resource and every path that should release it.
   - Dead code is checked against entrypoints, dynamic imports, reflection, framework conventions and generated code.
   - Legacy behavior that looks wrong may have users: say who might depend on it before calling it a bug. Never invent expected behavior a spec doesn't give.
   Write the shortest trigger. Run it when safe. Drop what doesn't survive.
6. **Merge, verify, rank.** Merge slice findings and collapse duplicates and findings with one root cause. Then verify every critical and high:
   - Small repo: re-read the code behind each yourself and rerun its probe.
   - With slices: spawn one verifier sub-agent per slice that reported a critical or high, in parallel. Brief it with those findings, the slice's scratch dir, and: try to disprove each, rerun its saved probes, and return Kept, Downgraded (with new severity) or Dropped, with evidence. Read the cited lines of every Kept finding yourself before it goes in the report.

   Severity is impact, not ease of fix:
   - **critical**: data loss or corruption, security exposure, outage on a main flow.
   - **high**: wrong result users see, or silent failure on a main flow.
   - **medium**: failure on an edge path, or a main-flow risk with a narrow trigger.
   - **low**: real but unlikely, or cheap to live with.
7. **Write** `.planning/issues/issues.md` in the target repo.

## Finding format

```markdown
### <one-line problem>  [critical|high|medium|low] [Confirmed|Strong evidence|ASSUMPTION]
- Where: `path:line-line`
- Problem: <what is wrong>
- Evidence: <code path read, command and output, or trigger run>; for ASSUMPTION, what would confirm it
- Impact: <what actually happens, to whom, when>
- Fix: <smallest corrective action, no code>
```

Confirmed = reproduced or ran. Strong evidence = full path read, not run. `[ASSUMPTION]` = depends on something not seen (external schema, runtime data, missing spec).

## Report

`.planning/issues/issues.md`, in this order:

1. **Verdict:** one paragraph on overall risk and how much to trust this audit.
2. **Findings:** critical and high first, then by severity, in the Finding format.
3. **Checks run:** commands, pass/fail, pre-existing failures, what could not run.
4. **Coverage:** deeply inspected flows, partially inspected areas, not inspected areas. Never imply whole-repo coverage from a subset.
5. **Not checked:** runtime behavior (production data, load, slow queries, memory over time, anything only logs or incidents show), external systems (schemas, infra, other services, third-party APIs), business-rule correctness without a spec, and deferred areas (security, architecture). Name the ones that affect a finding.

Reply with the top findings, the file path, and the coverage line.

## Validation

- [ ] Large repo: `plan.md` written before any sub-agent started; Seams and steering config files have an owner
- [ ] Test suites ran once, by the lead
- [ ] Every critical and high was re-verified (by the lead, or a verifier sub-agent plus the lead's read of the cited lines)
- [ ] Sub-agents wrote only inside the scratch dir
- [ ] Every finding has a location, evidence, confidence and impact; races, leaks and dead code meet the step 5 bar
- [ ] No style or refactor-only findings; no duplicates across slices
- [ ] Coverage and Not checked are specific
- [ ] No source file changed (`git status` clean apart from `.planning/`)
