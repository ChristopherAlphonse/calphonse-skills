---
name: code-review-frontend
description: |
  Multi-agent PR review orchestrator. Discovers codebase quality standards first (lint, format, build,
  CI), then spawns specialized agents in parallel to surface real issues in the git diff.
  Agents report findings only: no fixes. Every finding is VERIFIED or tagged [ASSUMPTION].
  Includes a TypeScript + React 19 reviewer (anti-patterns, state management, type safety, useEffect abuse).
  Use when the PR or diff changes TypeScript, JavaScript, or React code. For other languages, use
  that stack's skill (python, dotnet, aws) with review-blind-spots and test-review.
---

# Multi-Agent Pre-Landing PR Review

**Contract:** Surface real issues, never invent. Every finding traces to the diff, a config file, or is an [ASSUMPTION]. This skill does not fix code, commit, push or modify files.

## Guardrails

- Review only the changed behavior and its direct integration points. No broad rewrites, abstractions or style churn unless they prevent a verified bug.
- Weak evidence: label the assumption or omit the finding. Prefer a repro, failing test, config violation or line-level reasoning.
- Read PRs/MRs (diff, comments, CI) with `gh` or `glab`, and `git` for the repo. Never `curl` or `wget`. Do not post. See [forge-cli](../pr-follow-up/references/forge-cli.md).
- Apply [review-blind-spots](../review-blind-spots/SKILL.md) to every changed line, in every agent. The diff alone does not verify the database, schema, other repo or consumer it talks to. Those gaps become findings.

## Evidence tiers

Every finding states how it was proved. Take each CRITICAL and HIGH finding as far down this list as is cheap, and say where it stopped.

| Tier | Meaning |
| --- | --- |
| `[ASSUMPTION]` | Believed, not traced to a line or config. |
| `VERIFIED (read)` | Traced to an exact diff line, config line, or library source line. |
| `VERIFIED (ran)` | A command or script against the real code showed the failure. Quote the command and output. |

Prefer a read-only command (`tsc --noEmit`, the project's lint, an existing test, a script in a temp dir) over arguing from the diff. Never modify tracked files for a repro. If a finding could not be run, say why.

## Files

Paths are relative to this skill: `checklist.md`, `references/typescript-react/{guide,antipatterns,react19-patterns,checklist}.md`, `TODOS-format.md`, and in `../vercel-react-best-practices/`: `references/frontend-patterns.md`, `SKILL.md` (70 rules, 8 categories), `rules/<rule>.md`.

## Step 0: Codebase context

**0a.** Read the `.planning/*.md` files on architecture, conventions, stack and CI (`find .planning -name "*.md" | head -20`). If context is missing, stop and run `/whats-going-on`, then `/lets-talk-about-it` if team conventions are still unclear. Do not review without context.

**0b.** In parallel, find the project's real quality standards: ESLint, Prettier, `tsconfig*.json`, the `package.json` scripts, the CI pipeline's lint/test/build steps, and stylelint/commitlint/lint-staged/husky configs (`find . -maxdepth 3`). Read each and record as **QUALITY_CONTEXT**: lint rules, format rules, TypeScript strictness, pre-commit hooks, CI gates. Agents cite this and never invent rules. If no tooling exists, tag that category `[ASSUMPTION: no config found]`.

## Step 1: Diff check

If `git branch --show-current` is the base branch, or `git fetch origin <base> --quiet && git diff origin/<base> --stat` is empty, say "Nothing to review" and stop. Otherwise read `git log origin/<base>..HEAD --oneline`, the full `git diff origin/<base>`, and `.planning/tasks/TODOS.md` if present.

## Step 2: Choose agents

Agents are additive. A `.test.tsx` change spawns three.

| Files changed | Agent | Reads | Focus | Tier |
| --- | --- | --- | --- | --- |
| any | `base-checklist` | `checklist.md` | every checklist category | deep |
| `.ts`, `.tsx` | `typescript-react-reviewer` | `references/typescript-react/` `guide`, `antipatterns`, `react19-patterns`, `checklist`, in that order | TS and React 19 correctness. Skip an issue the project's tsconfig/eslint already catches and say so. | deep |
| components, hooks, context, state | `frontend-patterns` | `../vercel-react-best-practices/references/frontend-patterns.md` | composition, state colocation, hook design, forms, accessibility, error boundaries. Skip React 19 hook correctness. | focused |
| `.ts` `.tsx` `.js` `.jsx` | `vercel-perf` | `../vercel-react-best-practices/SKILL.md`, then the full `rules/<rule>.md` of any rule that seems violated. Never report a rule you did not read. CRITICAL categories first (waterfalls, bundle). | performance | deep |

## Step 3: Spawn in parallel

Spawn all applicable agents in ONE message. Give each QUALITY_CONTEXT, the base branch, its row from the table, and this prompt:

```
You are a <focus> reviewer. Surface real issues, never invent them. Report findings only: fix nothing.

QUALITY CONTEXT: <QUALITY_CONTEXT>

1. Run: git diff origin/<base>
2. Read the files in your row, then review the diff against them.

EVIDENCE:
- VERIFIED: you can point to the diff line or config rule that proves it.
- [ASSUMPTION]: you believe it, but cannot trace it. Say what you assumed and what would confirm it (files outside the diff, config).
- Too weak to defend: omit it. A missed finding beats an invented one.

REPORT (exactly):
## [AGENT: <name>]
Model: <assigned model>
Skill: <files read>
### Quality Config Used
<configs referenced, or "None found">
### Findings
| # | Severity | File:Line | Evidence | Issue | What to Check |
(vercel-perf adds a Rule column and cites the rule file.)
### Verdict
BLOCK | WARN | PASS
### Top Finding
<most important, or "None">

VERDICT: BLOCK = a VERIFIED CRITICAL finding. WARN = HIGH findings, or a CRITICAL that is only [ASSUMPTION]. PASS = no findings.
```

## Step 4: Synthesize

Read every report. Check each cited `file:line` is in the diff, else drop the finding as unverifiable. Rerun every `VERIFIED (ran)` command and keep the finding only if the output matches. Merge duplicates and list all agents that found them. Add no finding an agent did not report.

```
# Pre-Landing Review
Branch / Base / Files changed (N, +X -Y) / Agents run / Codebase context (.planning | /whats-going-on | [ASSUMPTION: no map])

## Quality Config Summary
| Tool | Config Found | Key Rules Active |   (ESLint, Prettier, TypeScript, CI)

## Agent Summary
| Agent | Tier | Model | Verdict | Verified | Assumptions |
Tier is review depth, not a vendor. Assign any available model.
**Overall: BLOCK / WARN / PASS**

## CRITICAL: Must Address Before Merge
### 1. [CRITICAL · VERIFIED] file:line
Found by / Evidence / Issue / What to check

## HIGH PRIORITY, then INFORMATIONAL (same shape)

## Assumptions: Needs Human Validation
### 1. [ASSUMPTION] file:line
Found by / What was assumed / What would confirm it

## Scope Check
Intent (commits, TODOS) / Delivered (diff) / Status: CLEAN | DRIFT | MISSING
```

## Rules

- Read the full diff before reviewing. Pass QUALITY_CONTEXT to every agent.
- Never call a finding real, or something safe, without the diff line or config that proves it.
