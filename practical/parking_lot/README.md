# Parking lot

| Reported at | One of the most common object-oriented (low-level design) interview problems across prep guides. It is asked in machine-coding rounds at many companies, usually in 45 to 60 minutes. |
|---|---|
| Years | 2025 to Feb 2026. |
| Level seen | Mid-level (Microsoft SDE II, Amazon) |
| Time | About 45 minutes, 3 levels. |

Build the software behind a parking lot, with spots of different sizes,
vehicles that need a spot that fits, tickets, fees, and later more than one
floor. Interviewers watch the class design as much as the result. A single
class that does everything works, but it is the most common way to lose
points.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical parking_lot      # runs levels in order, stops at the first failing one
./lc.py practical parking_lot 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. The tests only call the classes named in the
level files, so any other classes you add are up to you.

`park` and `leave` take a `timestamp` in minutes as their first argument, and
it never goes down from one of these calls to the next. Level 1 does not use
it yet. `fee` may be called with any timestamp.

## Helpful to know

- Python tools that help here are `class`, `dataclasses.dataclass`, `enum.Enum`, `dict`,
  `itertools.count` and `math.ceil`.
- Before coding, list the nouns in the problem (lot, spot, vehicle, ticket,
  ...) and decide which ones need to be their own class.
- Which rule is most likely to change next (vehicle sizes, prices, layout)?
  Keep that rule in one place.
- Invalid input such as an unknown vehicle type should fail loudly. The level
  files say how.

## Resources

- Python docs for [dataclasses](https://docs.python.org/3/library/dataclasses.html), [enum](https://docs.python.org/3/library/enum.html), [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol), [abc](https://docs.python.org/3/library/abc.html)
- Reported in [Top low-level design questions (lowleveldesignmastery.com)](https://www.lowleveldesignmastery.com/blog/low-level-design-interview-questions/)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical parking_lot`).
