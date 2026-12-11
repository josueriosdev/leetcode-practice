# Rate limiter

| Reported at | Stripe (practical coding round, built up over several parts). It is also one of the most asked object-oriented design problems in general. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | Mostly mid-level (Stripe, Atlassian, Shopify, Microsoft, Amazon). |
| Time | About 50 minutes, 4 levels. |

Build the piece of an API server that decides whether a client's request is
allowed or rejected because the client has sent too many. You start with the
simplest counting rule, then a stricter one, then per-endpoint limits that tell
the caller how long to wait, then a mix of both counting rules in one limiter.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical rate_limiter      # runs levels in order, stops at the first failing one
./lc.py practical rate_limiter 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Later levels add classes next to the earlier ones.

Every `allow` and `check` call takes a `timestamp` as its first argument.
Timestamps are integers of 0 or more. They never go down from one call to the
next, but several calls can share one timestamp. There is no real clock.

## Helpful to know

- Python tools that help here are `dict`, `//` and `%`.
- Draw a timeline with a window boundary on it before you code. Mark which
  requests count at a given moment. Off-by-one errors live at the boundary.
- Decide early what a rejected request costs the client. The level files say.
- Each level reuses ideas from the last. Notice which parts of your level 1
  code you wish you could plug into level 3.

## Resources

- Reported in [Stripe interview rounds (calibrd.com)](https://www.calibrd.com/interview-prep/stripe-interview), [Stripe interview experience (intervue.io)](https://www.intervue.io/blog/stripe-interview-experience)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical rate_limiter`).
