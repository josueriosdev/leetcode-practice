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

- Python tools that help here are `collections.deque`, `dict`, `//` and `%`.
- Draw a timeline with a window boundary on it before you code. Mark which
  requests count at a given moment. Off-by-one errors live at the boundary.
- Decide early what a rejected request costs the client. The level files say.
- Each level reuses ideas from the last. Notice which parts of your level 1
  code you wish you could plug into level 3.

## Resources

- Python docs for [collections.deque](https://docs.python.org/3/library/collections.html#collections.deque)
- Reported in [Stripe interview rounds (calibrd.com)](https://www.calibrd.com/interview-prep/stripe-interview), [Stripe interview experience (intervue.io)](https://www.intervue.io/blog/stripe-interview-experience)
- Once you have solved it, read [How Cloudflare counts requests at scale (blog.cloudflare.com)](https://blog.cloudflare.com/counting-things-a-lot-of-different-things/)

<details>
<summary>Topics this covers (open after you try it)</summary>

- fixed windows vs sliding windows
- queues of timestamps (`deque`)
- integer division to find a window
- per-key state in a dict keyed by a tuple
- swapping an algorithm behind one interface (strategy pattern)
</details>

## Notes



## Follow-ups (after all levels pass)

1. Your limiter remembers some data per client. How much, and what happens with ten million clients?
2. The API runs on twenty servers. How do they share one limit per client?
3. What are the trade-offs between the two counting rules you built? When would you pick each?
4. Two requests from one client arrive on two threads at the same instant. What can go wrong?
