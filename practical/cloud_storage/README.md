# Cloud file storage

| Reported at | Anthropic, Ramp and Meta (CodeSignal assessment). Candidate reports list it as the third most common CodeSignal problem, after banking and the in-memory database. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | New grad to senior (CodeSignal's assessment is sent at every level). |
| Time | About 50 minutes, 4 levels. |

Build the bookkeeping behind a file storage service, the part that tracks
which files exist and who owns them. File contents are not stored, only names
and sizes. Later levels add search, users with storage limits, merging users,
and backups.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical cloud_storage      # runs levels in order, stops at the first failing one
./lc.py practical cloud_storage 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

There are no timestamps in this one. Every call happens right away.

## Helpful to know

- Python tools that help here are `dict`, `sorted(..., key=...)`, `str.startswith`,
  `copy` and `dataclasses.dataclass`.
- File names are unique across the whole service, not per user.
- Later levels care about who owns a file. Ask yourself early what you would
  need to answer "how much space is this user using?" quickly.
- Every method has a "what if it does not exist" case. The level files say
  what to return.

## Resources

- Python docs for [copy](https://docs.python.org/3/library/copy.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- Reported in [Anthropic CodeSignal guide (sundeepteki.org)](https://www.sundeepteki.org/advice/anthropic-codesignal-assessment-guide), [CodeSignal assessments 2026 (crackthatoffer.com)](https://crackthatoffer.com/questions/codesignal-interview-process-2026)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical cloud_storage`).
