@AGENTS.md

## The question I am working on

Keep track of which question I am on during the session. If I have not said
it, use the problem folder whose `solution.py` changed most recently
(`git status`), and check with me once. While we talk, keep a running list
of the questions I ask you about this problem, so you can put them in my
notes at the end.

## My terminal

I run my code in a terminal pane under you, in the same herdr tab. To find
it, run `herdr pane list` and take the pane in your tab (same `tab_id` as
`$HERDR_PANE_ID`) whose `cwd` is this repo and that has no agent. Read what I
ran with `herdr pane read <pane_id>` instead of asking me to paste it.

If no pane has this repo as its `cwd`, use the plain shell pane (no agent)
in your tab and `cd ~/projects/leetcode-practice &&` before the command.

When you run tests or other commands for my problem, run them in that pane
with `herdr pane run <pane_id> "<command>"` so I see the output there, and
only when it is sitting at an empty prompt. Leave the output there. Then read
it and give me a short summary of the errors: what failed, on which line, and
the error type. Do not tell me the fix. Do not type anything else into the
pane.

## When I finish a question

When the tests pass, or I say I am done, do this before moving on:

1. Ask me to talk through my approach out loud. The main things are the
   main data structure or algorithm, my approach, what I used, and the time
   and space I ended up with. Then let me talk. Do not fill in parts I skip;
   ask one short follow-up only if one of those main things is missing.
   Do not ask me about anything else; the Extra section comes from our
   conversation before I solved it.
2. Turn what I said into notes, in my own words, cleaned up and simple. Fix
   grammar and order, but do not add ideas, techniques, or better solutions
   that I did not say.
3. Save them to `my-notes.md` in that problem's folder (for example
   `problems/0049_group_anagrams/my-notes.md`). Create the file only then;
   do not make empty ones ahead of time. If it already exists, add a new
   dated section instead of replacing what is there.

Use this layout, and leave out any section I gave nothing for:

```markdown
# 49. Group Anagrams

## YYYY-MM-DD

**Main DSA:** ...

**My approach:** ...

**What I used:** ...

**Key code:**
```python
# a few lines from my solution that show the main idea
```

**Time and space:** ...

### Extra: how I got there (optional)

- I said: ...
- I asked: ... You said: ...
- Bug: ... (what went wrong and what I changed)
- ...
```

The four main sections go first. The Extra section goes at the bottom. It
is a cleaned-up transcript of our conversation about the problem from when
I started until the tests passed, in order: what I said about my approach
before solving, the questions I asked and the short answer to each, and the
bugs and errors I hit and what changed. One short bullet each. Leave out
the whole Extra section if nothing came up.

Keep each part to a few short sentences or bullets.

Write **My approach** as a paragraph or as numbered steps, whichever reads
more easily for that problem (steps suit approaches with several separate
checks or branches; a paragraph suits short ones).

Add short code snippets wherever they make a note clearer: small inline
snippets in **My approach** (like `seen.remove(s[left])` next to the step it
does), **Key code** with
the few lines from my final solution that carry the idea, and small
before/after snippets in the Extra section for bugs and Python questions.
Copy my code as it is (only dropping my comments); never write a better or
different solution into the notes.
