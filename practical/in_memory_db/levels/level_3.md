# Level 3: expiry (TTL)

About 15 minutes. Everything from levels 1 and 2 still applies.

### `set_with_ttl(timestamp, key, field, value, ttl) -> None`
Like `set`, but the field only lives for `ttl` time units. It exists at times
`timestamp` through `timestamp + ttl - 1` and is gone from `timestamp + ttl`
on. This is the half-open window `[timestamp, timestamp + ttl)`. `ttl` is at
least 1.

```
set_with_ttl(10, "s", "token", "abc", 5)

time    10   11   12   13   14   15   16
value   abc  abc  abc  abc  abc  None None
        [-------- window --------)
```

### `compare_and_set_with_ttl(timestamp, key, field, expected_value, new_value, ttl) -> bool`
Like `compare_and_set`, but on success the field gets the new value and the
new expiry window `[timestamp, timestamp + ttl)`.

## Rules that change

- Every method from earlier levels treats an expired field as if it does not
  exist. That includes `get`, `delete`, both compare-and-sets and both scans.
- A plain `set` or `compare_and_set` on a field gives it a value with no
  expiry, even if it had one before.
- `delete` on an expired field returns `False`.

## Example

| call | returns |
|---|---|
| `set_with_ttl(10, "s", "token", "abc", 5)` | `None` |
| `get(14, "s", "token")` | `"abc"` |
| `get(15, "s", "token")` | `None` |
| `set_with_ttl(20, "s", "token", "xyz", 10)` | `None` |
| `set(21, "s", "token", "forever")` | `None` |
| `get(100, "s", "token")` | `"forever"` |
