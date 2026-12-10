# Practical rounds

[Back to README](../README.md)

Many companies now skip puzzles for at least one round and ask you to build
something small that works, such as a key-value store, a bank ledger or a rate
limiter. Candidates report this at Anthropic, OpenAI, Stripe, Coinbase, Ramp,
Meta and Airbnb, often through CodeSignal's four-level assessment. The
requirements arrive in levels, and each level builds on the code you already
wrote.

```bash
./lc.py practical                   # every practical problem and your level
./lc.py practical in_memory_db      # runs levels in order, stops at the first failing one
./lc.py practical in_memory_db 3    # just level 3
```

Open `levels/level_N.md` only when the runner points you to it. Not seeing
later levels ahead of time is part of the exercise.

Most problems start from a stub `solution.py` with only the level 1 methods.
One problem, `maze_solver`, hands you an existing codebase with bugs instead,
the way Meta's and DoorDash's newer rounds do.

## What candidates say matters

- Plan level 1 for change. Later levels add timestamps, expiry, history and
  merges, so code that is easy to extend beats clever code.
- Store objects instead of bare values when a thing might gain more attributes
  later.
- Read the tests. They show edge cases the text only implies.
- Get a level passing, then move on. Partial credit is real, and a passing
  level 3 beats a broken level 4.
- Patch instead of rewriting. Extracting a helper is almost always faster than
  starting over with 20 minutes left.
- Keep it readable, with clear names and small methods. Interviewers mark down
  over-engineering as much as hacks.
- Time yourself. Each problem lists a target, so stop there and note which
  level you reached.

Before a real CodeSignal assessment, spend 20 minutes in CodeSignal's own
[free practice environment](https://app.codesignal.com/assessments/practice)
to learn the editor. It has one sample of each question type, and companies
cannot see what you do there.

## Habits the given tests do not practice

The level files spell out every rule and the tests are handed to you. Real
rounds are vaguer, and part of the grade is how you work.

- Ask before you code. Before reading a level's examples, write down the
  questions you would ask the interviewer, then check whether the level file
  answers them.
- Write two or three tests of your own for each level before running the given
  ones. Atlassian, Stripe and OpenAI candidates report writing their own.
- Talk out loud. Say your plan and trade-offs as if someone is listening, or
  run the problem as a mock with a friend or an AI playing the interviewer.
- Read AI output line by line on the codebase problems. Meta and Shopify allow
  an AI assistant and grade whether you understand what you accept.
- When time runs out, write down where you got to in the problem's Notes
  section or in `NOTES.md`.
