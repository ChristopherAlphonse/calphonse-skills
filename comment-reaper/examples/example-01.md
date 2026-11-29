# Example: hunt a branch

Input: "reap this branch".

```
$ python3 comment-reaper/scripts/added-comments.py
src/billing.py:41	line	# loop over invoices and sum them
src/billing.py:58	line	# IMPORTANT do not remove, breaks prod
src/billing.py:73	suppress	# type: ignore
src/test_billing.py:12	aaa	# Arrange
src/test_billing.py:20	aaa	# Assert, totals are rounded half-even
```

Judgment:

| Hit | Verdict |
| --- | --- |
| 41 narration | Kill |
| 58 scent. `git log -S` shows the guarded `legacy_total()` has no callers | Kill. No flag, the code is dead |
| 73 suppression. Rule catches a real Optional misuse | Kill, flag `MUST KILL  billing.py:73  parse_amount  return a typed Result so no ignore is needed` |
| test 12 bare banner | Kill |
| test 20 banner with reason | Rewrite as `# totals are rounded half-even` only if it passes the keep list, else kill |

Report:

```
Yes... Ha ha ha... Yes!

Files: 2   Deletions: 4
MUST KILL: billing.py:73 parse_amount: return a typed Result, no ignore needed
Skips: none
```

Mistake to avoid: an old `# TODO` at src/billing.py:5 is not in the script output, so it is not ours. Leave it even if it is ugly.
