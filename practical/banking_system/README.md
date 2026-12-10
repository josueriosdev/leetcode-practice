# Banking system

| Reported at | Anthropic, Coinbase, Airbnb and Ramp (CodeSignal assessment). Candidate reports call it the most common CodeSignal build-it problem. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | New grad to senior (CodeSignal's assessment is sent at every level). |
| Time | About 60 minutes, 4 levels. |

Build the core of a small bank. Accounts hold an integer balance. Money comes
in by deposit and moves between accounts by transfer. Later levels rank
accounts by spending, add payments that run in the future, merge accounts, and
look up past balances.

## How to work it

```bash
./lc.py practical banking_system      # runs levels in order, stops at the first failing one
./lc.py practical banking_system 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

Every method takes a `timestamp` as its first argument. Timestamps are
integers, and they only go up from one call to the next. There is no real
clock, so nothing happens between calls unless a timestamp says so.

## Helpful to know

- Python tools that help here are `dict`, `sorted(..., key=...)`, `heapq`, `bisect`,
  `itertools.count` and `dataclasses.dataclass`.
- An account will gain more state at every level. Ask what an account is
  before deciding how to store one.
- For every method, decide what happens with a missing account, a
  same-account transfer, and an amount larger than the balance. The level
  files say.
- List every method that changes a balance. Later levels need all of them to
  behave the same way, so keep that logic in one place.

## Resources

- Python docs for [heapq](https://docs.python.org/3/library/heapq.html), [itertools.count](https://docs.python.org/3/library/itertools.html#itertools.count), [bisect](https://docs.python.org/3/library/bisect.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- Reported in [Anthropic CodeSignal guide (sundeepteki.org)](https://www.sundeepteki.org/advice/anthropic-codesignal-assessment-guide), [CodeSignal assessments 2026 (crackthatoffer.com)](https://crackthatoffer.com/questions/codesignal-interview-process-2026)

<details>
<summary>Topics this covers (open after you try it)</summary>

- hash maps of account objects
- sorting with tie-breaks
- events that run at a future time (a heap or ordered queue)
- recording history so past states can be read back
- merging two records without losing data
</details>

## Notes



## Follow-ups (after all levels pass)

1. Why do real banks store money as integer cents rather than floats?
2. Two transfers out of the same account run at the same moment on two threads. What breaks, and how would you stop it?
3. A scheduled payment fails for lack of funds. What would a real product do instead of skipping it silently?
4. How would your balance history behave with ten years of daily activity? What would you change?
