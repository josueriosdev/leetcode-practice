# Level 3: filtering out noise

About 12 minutes. Everything from levels 1 and 2 still applies.

A function that shows up in a single sample was probably very short, and
showing it clutters the trace. Add a filter.

### `to_events(samples, finish=None, min_samples=1) -> list[tuple[str, float, str]]`

As in level 2, a frame is a function at one depth, and it lasts only while
every frame outside it stays unchanged. A frame's **run** is the stretch of
consecutive samples it stays on the stack for.

- A frame only appears in the output if its run is at least `min_samples`
  samples long.
- Its start event uses the timestamp of the **first** sample of the run, not
  the sample where it reached `min_samples`.
- Its end event is at the first sample after the run, or at `finish`, as
  before. With `finish=None`, a run still going after the last sample has no
  end event.
- A frame whose run is too short produces no events at all.
- If a frame disappears and comes back later, that is a new run, counted from 1.

A frame's run can never be longer than its caller's run, so a callee is never
shown without its caller.

`min_samples=1` behaves exactly like level 2. The ordering rules from level 1
still hold for the output.

## Example

```python
samples = [
    (1.0, ["main"]),
    (2.0, ["main", "a"]),
    (3.0, ["main", "b"]),
    (4.0, ["main", "b"]),
    (5.0, ["main"]),
]
to_events(samples, min_samples=2)
# [("start", 1.0, "main"), ("start", 3.0, "b"), ("end", 5.0, "b")]
```

`a` was on the stack for one sample, so it is dropped. `b` was there for two,
so it counts and starts at 3.0, its first sample.

```python
to_events([(1.0, ["m"]), (2.0, ["m", "x"]), (3.0, ["m", "x"])], finish=9.0, min_samples=3)
# [("start", 1.0, "m"), ("end", 9.0, "m")]
```

`x` was only there for two samples.
