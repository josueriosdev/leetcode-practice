# Spreadsheet

| Reported at | OpenAI (several candidate reports). It comes up as "spreadsheet with formula evaluation". |
|---|---|
| Years | 2025 to 2026. |
| Level seen | Not stated in any report (OpenAI, Rippling, Ramp) |
| Time | About 55 minutes, 4 levels. |

Build the engine behind a small spreadsheet. Cells hold numbers or formulas
that add up other cells. When a cell changes, everything that depends on it
must show the new result. Later levels reject circular formulas, add range
sums, and need to stay fast on big sheets.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical spreadsheet      # runs levels in order, stops at the first failing one
./lc.py practical spreadsheet 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

## Helpful to know

- Python tools that help here are `str.split`, `str.strip`, `str.isdigit`, `re`, `ord` / `chr`
  and `collections.defaultdict`.
- Parsing and evaluating are separate jobs. Keep them in separate methods.
- Python's default recursion limit is 1000. One of the levels has a chain of
  formulas longer than that.
- When a change is rejected, the sheet has to look as if the call never
  happened. Ask what your code has already modified by the time it notices
  the problem.
- Write a few cases on paper first, such as a chain, a diamond (two paths to
  the same cell), and a formula that stops referring to a cell.

## Resources

- Python docs for [re](https://docs.python.org/3/library/re.html), [collections](https://docs.python.org/3/library/collections.html), [sys.setrecursionlimit](https://docs.python.org/3/library/sys.html#sys.setrecursionlimit)
- Reported in [OpenAI coding questions (hellointerview.com)](https://www.hellointerview.com/blog/openai-coding-questions), [OpenAI question bank (linkjob.ai)](https://www.linkjob.ai/interview-questions/openai-coding-interview/)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical spreadsheet`).
