# Maze solver

| Reported at | Meta (the AI-enabled coding round). Candidate reports call it the most reported prompt for that round. |
|---|---|
| Years | October 2025 to December 2026. Mentions fell after August 2026 as Meta rotated in other prompts. |
| Level seen | Mostly E4 to E7, plus one new-grad report. Prep sites say E3 may get this round, and interns do not. |
| Time | About 60 minutes, 5 levels. Aim for levels 1 to 4 in about 45 minutes. Level 5 is a stretch, and reports say reaching level 4 is the usual strong bar. |

You are handed a small maze library that someone else wrote. It parses maze
files, finds a path from `S` to `E`, and draws the path. It has bugs, and it is
missing features. Each level asks you to fix or extend it.

## This one is different

There is no blank `solution.py`. The code is already in `maze/`, and you edit
it in place, the way the real round works. Read `grid.py`, `solver.py`,
`render.py`, `cells.py` and `cli.py` before you run anything. Then read the
tests for your level, and make the smallest change that makes them pass.

Meta lets you use an AI assistant in the real round. To practice, do level 1
without AI. After that, use one if you like, and read every line it gives you
before you accept it. Candidates report that explaining the code matters as
much as passing the tests.

Write your code in the [maze/](maze/) package. The tests for each level are in [tests/](tests/).

## How to work it

```bash
./lc.py practical maze_solver       # runs levels in order, stops at the first failing one
./lc.py practical maze_solver 2     # run only level 2

cd practical/maze_solver
python3 -m maze.cli mazes/small.txt # solve a maze file and print it
```

Open `levels/level_N.md` only when the runner sends you there. Keep the public
names the tests use (`Maze`, `MazeError`, `Solver`, `Renderer` and their
methods). Everything else is yours to change. To start over from the original
buggy code, run `./lc.py reset maze_solver` from the repo root.

The real round varies. Candidates report that one given test can be wrong on
purpose, and since April 2026 the last part is sometimes "bombs that clear
walls" instead of weighted cells. If a test looks wrong, say so and explain why.

Maze files use `S` for the start, `E` for the end, `#` for walls and `.` for
open cells. Later levels add more symbols. Moves are one cell up, down, left
or right.

## Helpful to know

- Read the tests first. They show exactly what each method must return.
- Run the CLI on the files in `mazes/`. The big ones (about 200 by 200) show
  quickly whether a search is fast enough.
- When a test fails, find out why before changing code. Reports say
  interviewers watch how you debug as much as the fix.
- Python's default recursion limit is 1000, and a recursive search can go
  thousands of calls deep on the big mazes.
- Python tools that help here are `dict` and a `tuple` as a dict key.

## Resources

- Reported in [Meta's AI-enabled coding interview (hellointerview.com)](https://www.hellointerview.com/blog/meta-ai-enabled-coding), [AI Coding: Maze Solver (1point3acres.com)](https://www.1point3acres.com/interview/problems/company/meta/ai-coding-maze-solver)

## Notes



## Follow-ups

These appear when every level passes (`./lc.py practical maze_solver`).
