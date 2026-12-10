# Level 1: samples to events

About 10 minutes.

### `to_events(samples) -> list[tuple[str, float, str]]`
Turn a list of samples into start and end events.

- Compare each stack with the previous one, outermost call first. Functions
  before the first position where the names differ keep running. From that
  position inward, every function in the previous stack **ends** at the new
  sample's timestamp, and every function in the new stack **starts** there.
  This holds even if the same name was there before, because it is a new
  call.
- Everything in the first sample starts at the first timestamp.
- Functions still on the stack in the last sample do **not** end.
- In this level, no name appears twice in the same stack.

Events come in time order. At the same timestamp, these rules set the order.

- All ends come before all starts.
- Ends go innermost first, so a callee ends before its caller.
- Starts go outermost first, so a caller starts before its callee.

A stack can be empty (`[]`), meaning nothing is running. An empty list of
samples gives `[]`.

## Example

```python
samples = [
    (1.0, ["main"]),
    (2.5, ["main", "func1"]),
    (3.1, ["main"]),
]
to_events(samples)
# [("start", 1.0, "main"),
#  ("start", 2.5, "func1"),
#  ("end", 3.1, "func1")]
```

`main` never ends because it is still on the stack in the last sample.

```python
to_events([(1.0, ["main", "a"]), (2.0, ["main", "b", "c"])])
# [("start", 1.0, "main"), ("start", 1.0, "a"),
#  ("end", 2.0, "a"), ("start", 2.0, "b"), ("start", 2.0, "c")]
```
