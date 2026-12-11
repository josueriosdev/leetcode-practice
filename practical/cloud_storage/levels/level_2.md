# Level 2: largest files

About 10 minutes. Everything from level 1 still applies.

### `get_n_largest(prefix, n) -> list[tuple[str, int]]`
Return the `n` largest files whose name starts with `prefix`, as
`(name, size)` pairs. `n` is 0 or more.

- Sort by size, largest first. Break ties by name in plain string order
  (Python's `<` on strings, so `"B"` comes before `"a"`).
- Return fewer than `n` if fewer files match, and `[]` if none do.
- An empty prefix matches every file.

## Example

| call | returns |
|---|---|
| `add_file("img/a.png", 300)` | `True` |
| `add_file("img/b.png", 500)` | `True` |
| `add_file("img/c.png", 300)` | `True` |
| `add_file("doc.txt", 900)` | `True` |
| `get_n_largest("img/", 2)` | `[("img/b.png", 500), ("img/a.png", 300)]` |
| `get_n_largest("img/", 10)` | `[("img/b.png", 500), ("img/a.png", 300), ("img/c.png", 300)]` |
| `get_n_largest("x", 3)` | `[]` |
