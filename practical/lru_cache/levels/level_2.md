# Level 2: expiry

About 10 minutes. Everything from level 1 still applies.

### `LRUCache(capacity, clock=time.monotonic)`
`clock` is a function that takes no arguments and returns the current time as
a number. Use it for all time checks. `LRUCache(capacity)` must still work.

### `put(key, value, ttl=None) -> None`
If `ttl` is given, the entry expires `ttl` time units after this `put`. It
counts as expired once `clock() >= time of the put + ttl`. Without `ttl` the
entry never expires, even if an earlier `put` for the same key gave it one.
Raise `ValueError` if `ttl` is given and is not greater than 0.

## Rules that change

- `get` on an expired entry returns `None` and removes the entry.
- `key in cache` is `False` for an expired entry.
- `len(cache)` counts every stored entry, including expired ones that have not
  been removed yet. Apart from eviction, only `get` removes an expired entry.
  `in` and `len` never remove anything.
- A `put` on a key that is still stored replaces the entry in place, even if it
  has expired. Nothing is evicted.
- When a new key needs space, remove the least recently used entry, whether or
  not it has expired. Expired entries get no priority, so a live entry can be
  evicted while an expired one stays.

## Example

`c = LRUCache(2, clock=clock)`, where `clock()` starts at 0

| time | call | returns |
|---|---|---|
| 0 | `c.put("token", "abc", ttl=5)` | `None` |
| 4 | `c.get("token")` | `"abc"` |
| 5 | `c.get("token")` | `None` |
| 5 | `len(c)` | `0` |
| 6 | `c.put("k", 1, ttl=1)` then `c.put("k", 2)` | `None` |
| 100 | `c.get("k")` | `2` |
