# 20-day plan

[Back to README](../README.md)

This plan is built for intern and new-grad loops, which are still mostly
LeetCode-style rounds plus an online assessment. It covers 48 of the most
asked problems in the repo, picked to cover every topic, and four practical
problems. Plan on 90 minutes to two hours a day.

Every fifth day is a review day. Review days add at most two short problems.

| Day | Topic | LeetCode | Also |
|---|---|---|---|
| 1 | Arrays and hashing | 56, 347, 49 | |
| 2 | Hashing and prefix sums | 128, 560, 238 | |
| 3 | Two pointers | 15, 11, 42 | |
| 4 | Sliding window | 3, 76 | `stack_trace_events`, 40 minutes |
| 5 | Review | 48, 54 | Redo two problems you missed on days 1 to 4 |
| 6 | Stack | 735, 155, 227, 394 | |
| 7 | Binary search | 33, 875, 34, 162 | |
| 8 | Linked lists and heaps | 23, 2, 215 | `banking_system`, timed at 90 minutes (the real CodeSignal limit) |
| 9 | Trees | 98, 236, 124 | |
| 10 | Review | | A mock online assessment (see below) |
| 11 | Graphs | 200, 994, 207 | |
| 12 | Graphs | 210, 127, 133 | |
| 13 | Backtracking | 17, 22, 39, 78 | |
| 14 | Online assessment practice | 79 | `in_memory_db`, timed at 90 minutes (the real CodeSignal limit) |
| 15 | Review | | Redo three problems you missed on days 6 to 14 |
| 16 | Dynamic programming | 53, 198, 322 | |
| 17 | Dynamic programming | 5, 300, 1143 | |
| 18 | Design data structures | 981, 380, 622 | |
| 19 | Working in a given codebase | 55 | `maze_solver`, 60 minutes, levels 1 to 4 |
| 20 | Mock interview | | Two problems out loud, 45 minutes each, then a retro in `NOTES.md` |

## How to work a problem

1. Read the README and say the pattern out loud before you write code. The
   pattern picker in [templates.md](templates.md) helps when you are stuck.
2. Give a medium about 35 minutes. If you are stuck after that, look up one
   explanation, close it, and write the solution from memory.
3. Run `./lc.py test <number> -x` and fix one failure at a time.
4. Write what tripped you up in `NOTES.md` under "Mistakes to remember". Those
   are the problems you redo on review days.

## Review days

Pick the problems from your mistakes list, reset each one with
`./lc.py reset <number>`, and solve it again from a blank file without looking
at your old answer. A problem counts as learned once you solve it cold, so
keep anything you still miss on the list for the next review day.

## Mock online assessment (day 10)

Pick four mediums you have not done yet and give yourself 70 minutes for all
four. That is the format most intern and new-grad assessments use. Score
yourself by tests passed, not by problems finished.

## Practical days

Do them with the habits in [practical-rounds.md](practical-rounds.md). Ask
your clarifying questions first, write two or three tests of your own, and
talk through your plan. Stop at the time limit and note which level you
reached.

## After the 20 days

The other 27 problems are the next set, roughly in order of how often they
are asked: 239, 4, 295, 297, 31, 75, 71, 460, 2502, 528, 2043, 721, 787,
1011, 134, 1438, 974, 907, 1642, 310, 684, 1584, 743, 2406, 648, 137, 131.
For practical rounds, `job_scheduler` and `elevator` are the next two to try.
Add more LeetCode problems with `./lc.py add` (see
[adding-problems.md](adding-problems.md)).
