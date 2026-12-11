# Level 1: least recently used

About 15 minutes.

### `LRUCache(capacity)`
The cache holds at most `capacity` entries. Raise `ValueError` if `capacity` is less
than 1.

### `get(key) -> value | None`
Return the value stored for `key`, or `None` if there is none. A successful
`get` counts as using the entry.

### `put(key, value) -> None`
Store `value` for `key`, replacing any earlier value. This counts as using the
entry. If `key` is new and the cache is already full, first remove the entry
that was used least recently.

### `len(cache)` and `key in cache`
`len(cache)` is the number of stored entries. `key in cache` is `True` if the
key is stored. Checking with `in` does **not** count as using the entry.

In levels 1 and 2 the tests never store `None` as a value.

## Example

`c = LRUCache(2)`

| call | returns | cache afterwards, least recent first |
|---|---|---|
| `c.put("a", 1)` | `None` | a |
| `c.put("b", 2)` | `None` | a, b |
| `c.get("a")` | `1` | b, a |
| `c.put("c", 3)` | `None` | a, c (b was removed) |
| `c.get("b")` | `None` | a, c |
| `"a" in c` | `True` | a, c (no change) |
| `c.put("a", 10)` | `None` | c, a |
| `len(c)` | `2` | |
