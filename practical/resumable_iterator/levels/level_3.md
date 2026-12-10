# Level 3: states that survive a restart

About 10 minutes. Levels 1 and 2 must keep working.

States are now saved to disk between runs. These rules apply to both
`ListIterator` and `MultiIterator`.

- `json.loads(json.dumps(it.get_state()))` must give a state that
  `set_state` accepts. So a state may only be built from `dict`, `list`,
  `str`, `int`, `float`, `bool` and `None`. JSON turns tuples into lists and
  every dict key into a string.
- That state must work on a brand new iterator built over equal input, in a
  fresh object that has never been advanced.
- A state taken after the last item has been returned (or after
  `StopIteration`) restores to the end, so the next call raises
  `StopIteration`.

## Example

```python
import json

it = MultiIterator([["a"], ["b", "c"]])
next(it); next(it)
text = json.dumps(it.get_state())

fresh = MultiIterator([["a"], ["b", "c"]])
fresh.set_state(json.loads(text))
list(fresh)              # ["c"]
```
