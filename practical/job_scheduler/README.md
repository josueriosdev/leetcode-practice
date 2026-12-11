# Job scheduler

| Reported at | OpenAI (technical screen, "fault-tolerant work queue"), Rubrik (system coding round) and PhonePe (machine coding), from candidate reports. |
|---|---|
| Years | 2025 to Oct 2026. |
| Level seen | One intern report with a simpler scheduler, mid-level (L4) at Rubrik and senior (5-7 years) at PhonePe. OpenAI reports do not state a level. |
| Time | About 60 minutes, 4 levels. |

Build the queue behind a job runner. Workers take tasks from it, then report
back that they finished or failed. Failed tasks get another try, up to a
limit, and tasks that keep failing are set aside. Later levels add workers
that go silent, waiting longer between retries, tasks that must wait for
other tasks, and finally running everything for real on threads.

Write your code in [solution.py](solution.py). The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical job_scheduler      # runs levels in order, stops at the first failing one
./lc.py practical job_scheduler 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

In levels 1 to 3, every method that changes something takes a `timestamp`.
Timestamps are integers, and they strictly increase from one call to the next.
There is no real clock, so nothing happens between calls unless a timestamp
says so. Level 4 runs for real, on threads.

## Helpful to know

- Python tools that help here are `dict`, `itertools.count`,
  `dataclasses.dataclass`, `threading` and `concurrent.futures`.
- A task moves through a few states. Write them down, with every arrow
  between them, before you write any code.
- Ask what happens to a token after it has been used once, and after its
  task has been handed to someone else.
- When something "expires at" a time, ask what should happen if no method is
  called at exactly that time.
- For the threaded level, ask how the runner knows it is finished, as opposed
  to every task waiting on one that is still running.

## Resources

- Python docs for [threading](https://docs.python.org/3/library/threading.html), [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- Reported in [Rubrik L4 interview (LeetCode)](https://leetcode.com/discuss/interview-experience/6730864/), [PhonePe workflow engine round (LeetCode)](https://leetcode.com/discuss/post/7770543/phonepe-software-engineer-5-7-years-bang-tppy/), [OpenAI fault-tolerant task queue (prachub.com)](https://prachub.com/interview-questions/fault-tolerant-task-queue-with-retries-a-dead-letter-queue-and-task-dependencies)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical job_scheduler`).
