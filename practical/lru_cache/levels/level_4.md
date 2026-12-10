# Level 4: stats

About 15 minutes. Everything from levels 1 to 3 still applies.

### `stats() -> dict`
Returns `{"hits": int, "misses": int, "evictions": int}` since the cache was
created.

- A `get` that finds a live entry is a hit. Any other `get` is a miss,
  including one that finds an expired entry.
- `in` and `len` never change the stats. `put` never changes hits or misses.
- An eviction is an entry removed to make space for a new key. Removing an
  expired entry in `get` is not an eviction, and neither is replacing a value.

### `most_accessed(n) -> list`
Returns up to `n` keys, most hits first. Only keys currently stored and not
expired are included, and keys with 0 hits still count. Ties go to the more
recently used key. Calling `most_accessed` does not count as using any entry,
does not change the stats, and removes nothing.

A key's hit count goes up by one on each hit and goes back to 0 on every
`put` for that key. The count is lost when the entry is removed.

### `memoize` exposes its cache
A decorated function has a `.cache` attribute holding the `LRUCache` it uses.
Each call with hashable arguments counts as exactly one hit or one miss on that
cache. A call where the original raises counts as a miss. A call that skips
the cache because of unhashable arguments counts as neither.

## Example

`c = LRUCache(2)`

| call | returns |
|---|---|
| `c.put("a", 1)`, `c.put("b", 2)` | |
| `c.get("a")`, `c.get("a")`, `c.get("b")`, `c.get("z")` | `1, 1, 2, None` |
| `c.most_accessed(2)` | `["a", "b"]` |
| `c.put("c", 3)` | `None`, and `"a"` is evicted: its last use came before `"b"`'s |
| `c.stats()` | `{"hits": 3, "misses": 1, "evictions": 1}` |
| `c.most_accessed(5)` | `["b", "c"]` |
