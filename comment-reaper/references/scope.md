# Scope verification

A comment exists in the file today; that does not make it this branch's. Proof is the comment's own line appearing as a `+` line in a fresh diff.

## Procedure

1. Resolve the base, never assume its name:
   `BASE=$(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || echo origin/main)`
   If that ref does not exist, try `origin/master`, then ask.
2. Run `python3 comment-reaper/scripts/added-comments.py --base "$BASE"`. It runs `git diff -U0 $BASE...HEAD` live and keeps only added lines that look like comments.
3. Full-file reads are for understanding code around a candidate, never for scope.
4. Named branch, not checked out: `git fetch origin <branch>`, then `git diff $BASE...origin/<branch> --stat`, and feed the script `--head origin/<branch>`.
5. Repo named but no path: search cwd and its parents. One match: use it. Several: ask.
6. No repo and no path given: ask. Otherwise never ask.

## Changed file is not a new file

A file in the diff may be mostly old. Only its `+` lines count. If you edited a pre-existing region by mistake, revert it to `git show $BASE:<path>` rather than patching over it.

## Staleness

Any edit, revert, or checkout invalidates earlier output. Re-run the script at the start of every hunt and before any "did I already do X" claim. Never save the diff to a file and reuse it.

## Script limits

It matches comment tokens by file extension, plus `prose` hits: `description` keys and Python docstrings (body lines included). It still misses prose in other string forms (JS template literals, Go raw strings, markdown outside `.md`) and may flag a `#` inside a code line it cannot parse. Read each hit in context; the script narrows the search, it does not judge.
