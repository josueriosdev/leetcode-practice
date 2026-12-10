# Level 2: several lists

About 15 minutes. `ListIterator` must keep working.

### `MultiIterator(lists)`
Iterates through every item of `lists[0]`, then every item of `lists[1]`, and
so on, as if they were one long list. Think of each inner list as one file.

- Any of the lists can be empty, including the first and the last, and all of
  them at once. Empty lists are skipped.
- `MultiIterator([])` has nothing to iterate.
- It has the same `get_state()` and `set_state(state)` contract as
  `ListIterator`. A state works on any `MultiIterator` built over equal lists.

Do not change the lists you were given.

## Example

```python
it = MultiIterator([[1, 2], [], [3], []])
next(it)                 # 1
next(it)                 # 2
saved = it.get_state()
list(it)                 # [3]
it.set_state(saved)
next(it)                 # 3
```
