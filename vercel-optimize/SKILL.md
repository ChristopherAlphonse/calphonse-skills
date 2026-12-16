---
name: vercel-optimize
description: "Vercel cost and performance audit of a deployed project (Next.js, SvelteKit, Nuxt, limited Astro): metrics first, ranked recommendations tied to verified files. Use for a Vercel bill, slow or expensive routes, caching, Function Invocations, Build Minutes, Fast Data Transfer, Core Web Vitals."
---

# Vercel Optimize

The skill is Vercel's own, mounted as a git submodule at `upstream/` (upstream: the Vercel agent
skills repo). This file only routes. The skill lives in `upstream/skills/vercel-optimize/`.

If `upstream/` is empty, run `git submodule update --init vercel-optimize/upstream` from the repo
root. To take a newer upstream version, run `git submodule update --remote vercel-optimize/upstream`
and commit the new pointer.

## When to use it

- The user asks to cut a Vercel bill, or to find slow or expensive routes on a project already
  deployed to Vercel.
- Not for general React or Next.js code quality: that is
  [vercel-react-best-practices](../vercel-react-best-practices/SKILL.md). Not for CSP or
  `proxy.ts`: that is [nextjs-proxy-csp-hardening](../nextjs-proxy-csp-hardening/SKILL.md).

## Before you start

- The audit runs the Vercel CLI (`vercel metrics`, `vercel usage`, `vercel contract`,
  `vercel api`) against the user's Vercel account. Run it only when the user asked for a Vercel
  audit in this conversation, and confirm the project and team scope with them.
- It needs Vercel CLI v53+, a logged-in CLI session, a linked app directory and Node.js 20+.
  Route-level recommendations need Observability Plus. If any is missing, tell the user what to
  set up; never ask for, type or echo a token.

## Run it

1. Read `upstream/skills/vercel-optimize/SKILL.md` and follow it step by step. It is the
   authority; this file adds nothing to its pipeline.
2. Its commands use paths relative to that folder (`node scripts/...`, `references/...`). Run them
   from `upstream/skills/vercel-optimize/`, and pass the target project's paths as arguments.
3. Open a file under its `references/` or `lib/` only when its `SKILL.md` points you to it for
   the step you are on.
4. The run writes to a temp directory. Copy the final `report.md` to `.planning/` in the target
   project so it outlasts the session.

## Rules

- Never edit anything under `upstream/`. Changes belong in the upstream repo.
- The upstream checkout also holds other Vercel skills. Only `skills/vercel-optimize/` is in scope
  here.
