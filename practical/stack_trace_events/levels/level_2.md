# Level 2: recursion, and finishing the trace

About 8 minutes. Everything from level 1 still applies.

### Repeated names
A name can now appear more than once in a stack, as in the recursive stack
`["main", "walk", "walk", "visit"]`. Each position in the stack is its own
frame, and its depth is its index, so the outermost frame is at depth 0. A
frame keeps running only while every frame from depth 0 down to it is
unchanged. Once something changes at some depth, the frame at that depth and
every deeper frame have ended, even if a function with the same name shows up
again at that depth or deeper.

### `to_events(samples, finish=None) -> list[tuple[str, float, str]]`
It works as in level 1, with one new argument. If `finish` is a number, every
frame still running after the last sample ends at `finish`, innermost first.
If it is `None`, nothing extra ends, as before. `finish` is never smaller than
the last sample's timestamp.

Two identical samples in a row produce no events between them.

## Example

```python
samples = [
    (1.0, ["main", "a", "b", "a"]),
    (2.0, ["main", "a", "a"]),
]
to_events(samples)
# [("start", 1.0, "main"), ("start", 1.0, "a"), ("start", 1.0, "b"), ("start", 1.0, "a"),
#  ("end", 2.0, "a"), ("end", 2.0, "b"), ("start", 2.0, "a")]
```

At time 2.0 the frame at depth 2 changed from `b` to `a`, so the old `a` at
depth 3 and `b` at depth 2 both ended, and a new `a` started at depth 2. The
outer `a` at depth 1 kept running.

```
depth   1.0    2.0
  0     main   main   keeps running
  1     a      a      keeps running
  2     b      a      b ends, a new a starts
  3     a             ends
```

```python
to_events([(1.0, ["main", "a"])], finish=4.0)
# [("start", 1.0, "main"), ("start", 1.0, "a"),
#  ("end", 4.0, "a"), ("end", 4.0, "main")]
```
