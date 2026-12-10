# Level 4: files

About 15 minutes. Levels 1 to 3 must keep working.

### `FileIterator(path)`
Iterates through the lines of the text file at `path`.

- Each line is returned with leading and trailing whitespace removed (so no
  `"\n"`).
- Lines that are empty after stripping are skipped.
- The last line may or may not end with a newline.
- It has the same `get_state()` / `set_state(state)` contract as the other
  iterators, including the JSON rules from level 3. A state works on a new
  `FileIterator` opened on the same unchanged file.

### `MultiIterator` with files
`MultiIterator(sources)` now accepts a list whose items are either plain lists
or `FileIterator` objects, in any mix. Everything from level 2 and level 3
still holds. In the tests, each `FileIterator` passed in has not been advanced
yet, and a restored state is applied to a new `MultiIterator` built from new
`FileIterator` objects over the same files.

Try to have `MultiIterator` use only the public methods of a `FileIterator`
(`next`, `get_state`, `set_state`), not its internals. The tests cannot check
this, but it is the skill being tested.

## Example

`notes.txt` contains:

```
first

  second
third
```

```python
it = FileIterator("notes.txt")
next(it)                 # "first"
saved = it.get_state()
list(it)                 # ["second", "third"]

again = FileIterator("notes.txt")
again.set_state(saved)
next(again)              # "second"

mixed = MultiIterator([["x"], FileIterator("notes.txt"), []])
list(mixed)              # ["x", "first", "second", "third"]
```
