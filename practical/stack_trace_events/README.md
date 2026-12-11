# Stack trace events

| Reported at | Anthropic (technical phone screen, with onsite and online assessment variants), from candidate reports. |
|---|---|
| Years | About 2024 to Sep 2026. |
| Level seen | Software Engineer and ML Engineer roles. No report names a seniority level. |
| Time | About 40 minutes, 4 levels. |

A sampling profiler finds slow code by pausing a program many times a second
and writing down the whole call stack at that moment. The stack shows which
function is running, which function called it, and so on up to `main`. The
profiler never sees a call start or end. It only sees snapshots.

Your job is to turn those snapshots into a trace. A trace is a list of "this
function started at time t" and "this function ended at time t" events, the
format that tools like flame graphs and timeline viewers read. Later levels
add recursion, a noise filter for functions that only show up for a moment,
and a streaming version that emits events as samples arrive.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical stack_trace_events      # runs levels in order, stops at the first failing one
./lc.py practical stack_trace_events 3    # run only level 3
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level extends the same function, and level 4
adds a class.

Every level uses the same shapes. A sample is `(timestamp, stack)`, where
`timestamp` is a float and `stack` is a list of function names with the
outermost call first, like `(2.5, ["main", "parse", "read"])`. An event is a
tuple `(kind, timestamp, name)` where `kind` is `"start"` or `"end"`. Sample
timestamps strictly increase.

## Helpful to know

- Python tools that help here are `zip`, `enumerate`, `reversed`, list
  slicing and `dataclasses.dataclass`.
- Work two or three examples on paper first. Write the stacks side by side and
  mark what changed between each pair.
- Ask what exactly a "frame" is. Two calls can have the same name.
- The order of events matters as much as the events themselves. Decide what
  order a nested call's events must be in before you code.
- Interviewers ask you to explain the expected output for an example before
  you write anything. Practice saying why each event is there.

## Resources

- Python docs for [collections](https://docs.python.org/3/library/collections.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html)
- Reported in [Convert stack samples to an execution trace (prachub.com)](https://prachub.com/interview-questions/convert-stack-samples-to-execution-trace), [Anthropic onsite variant (fastprep.io)](https://www.fastprep.io/problems/anthropic-stable-stack-state-trace-events), [Stack trace question (Glassdoor)](https://www.glassdoor.com/Interview/Problem-was-to-implement-a-stack-trace-given-a-list-of-function-calls-QTN_7668330.htm)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical stack_trace_events`).
