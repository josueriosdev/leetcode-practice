# 20-day plan

[Back to README](../README.md)

This plan is built for intern and new-grad loops, which are still mostly
LeetCode-style rounds plus an online assessment. It covers 48 of the most
asked problems in the repo, chosen so every topic appears, and four practical
problems. Plan on 90 minutes to two hours a day.

Each day mixes problems that need different techniques, the way a real
interview does, and the plan never says what a problem needs. Every fifth day
is a review day and adds at most two short problems.

| Day | LeetCode | Also |
|---|---|---|
| 1 | 49, 3, 200 | |
| 2 | 56, 155, 17 | |
| 3 | 347, 33, 198 | |
| 4 | 11, 2 | `stack_trace_events`, 40 minutes |
| 5 | 48, 54 | Review: redo two problems you missed on days 1 to 4 |
| 6 | 128, 994, 735, 22 | |
| 7 | 238, 875, 236, 53 | |
| 8 | 15, 215 | `banking_system`, timed at 90 minutes (the real CodeSignal limit) |
| 9 | 560, 98, 39, 394 | |
| 10 | | Review: a mock online assessment (see below) |
| 11 | 34, 207, 78, 380 | |
| 12 | 227, 162, 322, 127 | |
| 13 | 76, 210, 981 | |
| 14 | 79 | `in_memory_db`, timed at 90 minutes (the real CodeSignal limit) |
| 15 | | Review: redo three problems you missed on days 6 to 14 |
| 16 | 42, 300, 622 | |
| 17 | 1143, 23, 133 | |
| 18 | 5, 124 | |
| 19 | 55 | `maze_solver`, 60 minutes, levels 1 to 4 (working in a given codebase) |
| 20 | | Mock interview: two problems out loud, 45 minutes each, then a retro in `NOTES.md` |

## How to work a problem

1. Read the README and work out the approach before you write code. What makes
   the obvious solution slow, and what would you need to know to do better? Say
   your plan out loud.
2. Give a medium about 35 minutes. When you are stuck, run
   `./lc.py hint <number>` for one hint, then try again before taking the next.
   If the last hint is not enough, look up one explanation, close it, and write
   the solution from memory.
3. Run `./lc.py test <number> -x` and fix one failure at a time.
4. Write what tripped you up in `NOTES.md` under "Mistakes to remember". Those
   are the problems you redo on review days.

## Review days

Pick problems from your mistakes list, reset each one with
`./lc.py reset <number>`, and solve it again from a blank file without looking
at your old answer. A problem counts as learned once you solve it cold, so
anything you still miss stays on the list for the next review day.

## Mock online assessment (day 10)

Pick four mediums you have not done yet and give yourself 70 minutes for all
four. That is the format most intern and new-grad assessments use. Score
yourself by tests passed, not by problems finished.

## Practical days

Use the habits in [practical-rounds.md](practical-rounds.md). Ask your
clarifying questions first, write two or three tests of your own, and talk
through your plan. Stop at the time limit and note which level you reached.

## After the 20 days

The other 27 problems are the next set, roughly in order of how often they
are asked: 239, 4, 295, 297, 31, 75, 71, 460, 2502, 528, 2043, 721, 787,
1011, 134, 1438, 974, 907, 1642, 310, 684, 1584, 743, 2406, 648, 137, 131.
For practical rounds, `job_scheduler` and `elevator` are the next two to try.
Add more LeetCode problems with `./lc.py add` (see
[adding-problems.md](adding-problems.md)).
