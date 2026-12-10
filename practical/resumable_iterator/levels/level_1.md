# Level 1: one list

About 10 minutes.

### `ListIterator(items)`
Iterates over the list `items` from first to last. It works with `next()` and
in a `for` loop. When it runs out it raises `StopIteration`, and keeps
raising it on every later call.

### `get_state() -> state`
Returns a snapshot of the current position. Calling it does not move the iterator.
The state can be anything you like, but it must stay valid while the
iterator keeps moving.

### `set_state(state) -> None`
Move to the position recorded in `state`. This works on the iterator the
state came from and on any other `ListIterator` built over an equal list. It
can move forwards or backwards, and the same state can be used any number of
times.

Do not change the list you were given.

## Example

```python
it = ListIterator(["a", "b", "c"])
next(it)                 # "a"
saved = it.get_state()
next(it)                 # "b"
next(it)                 # "c"
it.set_state(saved)
next(it)                 # "b"

other = ListIterator(["a", "b", "c"])
other.set_state(saved)
list(other)              # ["b", "c"]
```
