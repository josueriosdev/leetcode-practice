# Resumable iterator

| Reported at | OpenAI (several candidate reports, phone screen and onsite) |
|---|---|
| Years | Oct 2024 to 2026. |
| Level seen | Not stated in any report (OpenAI screen and onsite) |
| Time | About 50 minutes, 4 levels. |

Build iterators that can save where they are and pick up from that exact spot
later, even in a different object or after the saved position has been written
to disk and read back. You start with a single list, then chain several
sources together, then read from real files.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical resumable_iterator      # runs levels in order, stops at the first failing one
./lc.py practical resumable_iterator 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level builds on the classes you already have.

Candidates report writing their own tests in this round. Before running the
given ones, write a small helper that saves the state at every position
(start and end included), restores it on a fresh iterator, and checks what
comes out next.

## Helpful to know

- Python tools that help here are the iterator protocol (`__iter__`, `__next__`, `StopIteration`),
  `json.dumps` / `json.loads`, `open`, `f.readline` and `f.tell` / `f.seek`.
  In text mode, `f.tell()` raises an error while you loop with `for line in f`.
- A state is a value you hand back to the caller. Ask what happens if the
  caller holds on to it while the iterator keeps moving.
- What is the smallest amount of information that pins down a position?
  Values can repeat, so the values themselves are not enough.
- Restoring a state can move an iterator backwards as well as forwards.
- Test the edges, such as empty inputs, the first position, and the position
  after the last item.

## Resources

- Python docs for [Iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types), [json](https://docs.python.org/3/library/json.html), [io: tell and seek](https://docs.python.org/3/library/io.html#io.TextIOBase.tell)
- Reported in [OpenAI coding questions (hellointerview.com)](https://www.hellointerview.com/blog/openai-coding-questions), [OpenAI question bank (linkjob.ai)](https://www.linkjob.ai/interview-questions/openai-coding-interview/)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical resumable_iterator`).
