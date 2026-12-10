# LRU cache

| Reported at | Anthropic (an LRU cache extended into a memoize decorator, expiry and stats, per several candidate reports). Also on reported question lists for OpenAI and Stripe. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | Mixed (one staff-level Anthropic report, plus reports from Shopify, Amazon and LinkedIn) |
| Time | About 55 minutes, 4 levels. |

Build a fixed-size cache that throws out the entry nobody has used for the
longest time. Then give entries an expiry time, wrap the cache in a decorator
that remembers a function's results, and finally make it report how well it
is working.

## How to work it

```bash
./lc.py practical lru_cache      # runs levels in order, stops at the first failing one
./lc.py practical lru_cache 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`.

From level 2 on, the cache reads time from a `clock` function you pass in.
The tests pass a fake clock they move by hand, so nothing depends on real
time.

## Helpful to know

- Python tools that help here are `dict`, `collections.OrderedDict`, `functools.wraps`,
  `time.monotonic` and `hash`. A `dict` keeps insertion order, but assigning
  to a key that already exists does not move it to the end.
- Can you get every operation to O(1) without `OrderedDict`? Then decide
  which version you would write in an interview, and why.
- Write down exactly which operations count as "using" an entry. The level
  files say.
- When a function returns `None`, how will your cache tell "stored None" from
  "not stored"?

## Resources

- Python docs for [collections.OrderedDict](https://docs.python.org/3/library/collections.html#collections.OrderedDict), [functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps), [time.monotonic](https://docs.python.org/3/library/time.html#time.monotonic)
- Reported in [Anthropic coding questions (linkjob.ai)](https://www.linkjob.ai/interview-questions/anthropic-coding-interview/)
- Once you have solved it, read [Cache replacement policies (Wikipedia)](https://en.wikipedia.org/wiki/Cache_replacement_policies), [functools.lru_cache, to compare with yours](https://docs.python.org/3/library/functools.html#functools.lru_cache)

<details>
<summary>Topics this covers (open after you try it)</summary>

- hash map plus doubly linked list (or `OrderedDict`)
- decorators and `functools.wraps`
- building hashable keys from args and kwargs
- expiry with an injected clock
- bookkeeping for stats
</details>

## Notes



## Follow-ups (after all levels pass)

1. Two threads call the same memoized function at once. What can go wrong, and how would you fix it?
2. How would you make the cache survive a restart without losing entries?
3. Your expired entries only leave when someone looks at them. When is that a problem, and what would you change?
4. How would you pick `maxsize` for a real service?
