# Research (per spike, before building)

Read after the user approves the spike table, before building each spike. Learn just enough to pick an approach. If research alone answers the question, don't build. Skip it for pure logic with no external dependencies.

## Steps

1. **Brief it** in 2-3 sentences: what the spike is, why it matters, the key risk.
2. **Check what the project has.** Search the repo for existing code, dependencies and conventions first, and reuse them. With no repo preference, default to AWS services and Terraform unless the question is about an alternative.
3. **List candidates** if there's a real choice:

   | Approach | Tool/Library | Pros | Cons | Status |
   | --- | --- | --- | --- | --- |

   Fill "Status" (maintained, abandoned, beta) from evidence: last release, open issues, download trend. Don't guess.
4. **Pick one and say why.** If two or more are credible, run comparison spikes.

## Tools

Web search and fetch (official docs over blogs, recent over old), shell to check what's installed (`pip show`, `npm ls`, `<tool> --version`), a library's README and `examples/` if it has no docs site, and a docs MCP server if the user has one.

## Rules

- Research gives SOURCED claims, never tested ones (`evidence.md`). Treat each documented capability as a hypothesis to test in the build.
- Never state a version, limit, feature or date from memory. Look it up in a source you open now, or write "unverified".
- Say when sources disagree or are old, and cite the source for any claim that decides the choice.
- Keep it small: it counts against the story points. What you couldn't verify goes in "Still unknown".
