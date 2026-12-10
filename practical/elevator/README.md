# Elevator system

| Reported at | Microsoft (low-level design round, several candidate reports), also Adobe, Box and Agoda. |
|---|---|
| Years | June 2024 to November 2025. |
| Level seen | Mid-level (Microsoft SWE II / SDE II, Adobe MTS-2). Intern versions of this question only show up before 2024. |
| Time | About 60 minutes, 4 levels. |

Build the controller for a building's elevators, as a simulation that moves
one tick at a time. You start with one car and the buttons inside it, then add
hall buttons that say which way people want to go, then several cars with a
dispatcher you can swap out, then taking a car out of service. Interviewers
watch whether the movement rules, the per-car state and the choice of car stay
in separate places as the requirements grow.

## How to work it

```bash
./lc.py practical elevator      # runs levels in order, stops at the first failing one
./lc.py practical elevator 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. The tests only call `ElevatorSystem` and the
methods named in the level files, so any other classes you add are up to you.

Nothing moves until you call `step()`. Each level file has tick-by-tick
tables. Trace them by hand before you code, because almost every bug in this
problem is off by one tick.

## Helpful to know

- Python tools that help here are `enum.Enum`, `dataclasses.dataclass`,
  `typing.Protocol`, `set`, `sorted`, `min` and `any`.
- List every state a car can be in, and what moves it from one state to the
  next. Write that down before writing code.
- Ask which rule is most likely to change next. It could be how a car picks a
  direction, which car answers a call, or what a car does when it breaks.
  Keep each in one place.
- Decide what a car needs to remember between ticks. Anything you can work
  out from the rest each time does not need storing.
- For each level, write one test of your own from the example table before
  running the given tests.

## Resources

- Python docs for [enum](https://docs.python.org/3/library/enum.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html), [typing.Protocol](https://docs.python.org/3/library/typing.html#typing.Protocol)
- Reported in [Microsoft SDE II (L61) interview with an elevator LLD round (GeeksforGeeks)](https://www.geeksforgeeks.org/interview-experiences/microsoft-interview-experience-for-sde-ii-level-61/), [Microsoft Software Engineer II onsite (interviewexperiences.in)](https://interviewexperiences.in/experience/microsoft/microsoft-software-engineer-ii-interview-experience-eu-on-side-rejection)
- Once you have solved it, read [The State pattern (refactoring.guru)](https://refactoring.guru/design-patterns/state), [Elevator algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Elevator_algorithm)

<details>
<summary>Topics this covers (open after you try it)</summary>

- State machines, with a small set of states and the rules that move between them
- Enums for states and directions
- The strategy pattern, with a dispatcher that can be swapped without touching the cars
- Sets of stops and what is ahead or behind (a set, then `any()` / `min()` over it)
- Tick-based simulation and deterministic tests
- Keeping rules (direction, dispatch) separate from mechanics (moving, doors)

</details>

## Notes



## Follow-ups (after all levels pass)

1. A car now needs two ticks to stop, so it must decide to stop one floor early. What changes?
2. Cars have a capacity. A full car should not take new hall calls. Where does that check go?
3. Write a dispatcher that minimises the average wait. What would it need to know that the snapshot does not give it?
4. `call` and `step` now run on different threads. What can go wrong, and what is the smallest fix?
5. How would you test that no call is ever lost, across thousands of random calls?
