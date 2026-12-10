# Level 4: streaming

About 10 minutes. Everything from levels 1 to 3 still applies.

A real profiler cannot wait for the program to exit. Build a version that
takes samples one at a time and hands back events as soon as they are certain.

### `TraceBuilder(min_samples=1)`
`min_samples` means the same as in level 3.

### `add(timestamp, stack) -> list[tuple[str, float, str]]`
Take the next sample. Return the events that became certain because of it, in
the usual order, and only those (not ones returned by earlier calls).

- An end event is certain when a sample arrives that no longer has the frame.
- A start event is certain when the frame's run reaches `min_samples`. Its
  timestamp is still the first sample of the run.
- Raise `ValueError` if `timestamp` is not greater than the previous sample's.

### `finish(timestamp) -> list[tuple[str, float, str]]`
End every frame that is still running and whose run has reached
`min_samples`, at `timestamp`, innermost first. Return those events. Raise `ValueError` if `timestamp` is smaller
than the last sample's.

Feeding every sample to `add` and then calling `finish(f)`, and joining all
the returned lists, must give exactly `to_events(samples, finish=f,
min_samples=...)`.

## Example

```python
b = TraceBuilder(min_samples=2)
b.add(1.0, ["main"])           # []
b.add(2.0, ["main", "a"])      # [("start", 1.0, "main")]
b.add(3.0, ["main", "b"])      # []
b.add(4.0, ["main", "b"])      # [("start", 3.0, "b")]
b.add(5.0, ["main"])           # [("end", 5.0, "b")]
b.finish(6.0)                  # [("end", 6.0, "main")]
```
