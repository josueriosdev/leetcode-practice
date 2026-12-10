# Parking lot

| Reported at | One of the most common object-oriented (low-level design) interview problems across prep guides. It is asked in machine-coding rounds at many companies, usually in 45 to 60 minutes. |
|---|---|
| Years | 2025 to Feb 2026. |
| Level seen | Mid-level (Microsoft SDE II, Amazon) |
| Time | About 45 minutes, 3 levels. |

Build the software behind a parking lot, with spots of different sizes,
vehicles that need a spot that fits, tickets, fees, and later more than one
floor.
Interviewers watch the class design as much as the result. A single class
that does everything works, but it is the most common way to lose points.

## How to work it

```bash
./lc.py practical parking_lot      # runs levels in order, stops at the first failing one
./lc.py practical parking_lot 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. The tests only call the classes named in the
level files, so any other classes you add are up to you.

`park` and `leave` take a `timestamp` first, in minutes. Level 1 does not use
it yet. `park` and `leave` timestamps never go down from one call to the next.
`fee` may be called with any timestamp.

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
- Once you have solved it, read [The Strategy pattern (refactoring.guru)](https://refactoring.guru/design-patterns/strategy)

<details>
<summary>Topics this covers (open after you try it)</summary>

- object-oriented class design
- choosing the smallest spot that fits
- a pluggable pricing rule (strategy pattern)
- enums
- searching across floors
- validating input
</details>

## Notes



## Follow-ups (after all levels pass)

1. Add electric vehicle spots that only electric cars may use. Which classes change?
2. Prices now differ on weekends. Where does that logic go?
3. Two entrance gates call `park` at the same moment for the last spot. What happens, and how would you prevent it?
4. A car is parked in a large spot because medium was full. Should it be moved when a medium spot frees up? What would that take?
5. Change the rule to fill the highest floor first, or the spot nearest the entrance. How many places in your code change?
