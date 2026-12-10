# In-memory database

| Reported at | Anthropic, Coinbase, Meta, Ramp (CodeSignal assessment), The Trade Desk and OpenAI. It is the most consistently reported build-it problem. |
|---|---|
| Years | 2024 to 2026. |
| Level seen | New grad to senior (CodeSignal's assessment is sent at every level). Live versions at OpenAI and Lyft do not name a level. |
| Time | About 50 minutes, 4 levels. |

Build a small in-memory database. Each record is found by a `key` and holds
any number of `field -> value` pairs, like a row with named columns. Every key,
field and value is a string. Later levels add scans, expiry and reading the past.

## How to work it

```bash
./lc.py practical in_memory_db      # runs levels in order, stops at the first failing one
./lc.py practical in_memory_db 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

Every method takes a `timestamp` as its first argument. Timestamps are
integers, and they strictly increase from one call to the next. There is no
real clock, so nothing changes between calls unless a timestamp says so.

## Helpful to know

- Python tools that help here are `dict`, `sorted(..., key=...)`,
  `str.startswith`, `bisect` and `dataclasses.dataclass`.
- You will extend this class three times. Before writing level 1, ask what
  you would need to change if each value later carried extra information.
- For every method, decide what happens when the key exists but the field does
  not, and when neither exists. The level files say, so read them closely.
- Run the tests early and often. Each test name says what it checks.

## Resources

- Python docs for [bisect](https://docs.python.org/3/library/bisect.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- Reported in [Anthropic CodeSignal guide (sundeepteki.org)](https://www.sundeepteki.org/advice/anthropic-codesignal-assessment-guide), [CodeSignal assessments 2026 (crackthatoffer.com)](https://crackthatoffer.com/questions/codesignal-interview-process-2026), [In-memory KV problem (returnzero.dev)](https://returnzero.dev/problems/in-memory-kv)
- Once you have solved it, read [How Redis expires keys (redis.io)](https://redis.io/docs/latest/commands/expire/)

<details>
<summary>Topics this covers (open after you try it)</summary>

- nested hash maps (record -> field -> value)
- sorting with a key
- half-open time windows for expiry (TTL)
- keeping a history of values and searching it by time (`bisect`)
- designing a class that grows over four levels
</details>

## Notes



## Follow-ups (after all levels pass)

Talk through these out loud, as you would with an interviewer.

1. How much memory does your history use after a million writes to one field? How could you cap it?
2. Two threads call `compare_and_set` on the same field at once. What can go wrong, and what is the smallest fix?
3. How would you save this database to disk and load it back?
4. Some expired data is never read again. Does your design ever free it?
