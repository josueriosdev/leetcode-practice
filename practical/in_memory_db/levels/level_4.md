# Level 4: reading the past

About 15 minutes. Everything from levels 1 to 3 still applies.

### `get_when(timestamp, key, field, at_timestamp) -> str | None`
Return the value that `get(at_timestamp, key, field)` would have returned if
it had been called at `at_timestamp`.

- `at_timestamp` is always between `1` and `timestamp`.
- Count every change made at or before `at_timestamp`. That means sets,
  deletes, successful compare-and-sets and expiry.
- Changes made after `at_timestamp` do not matter, even though they have
  already happened.

Calling `get_when` does not change anything.

## Example

| call | returns |
|---|---|
| `set(1, "a", "x", "v1")` | `None` |
| `set(5, "a", "x", "v2")` | `None` |
| `delete(8, "a", "x")` | `True` |
| `get_when(9, "a", "x", 3)` | `"v1"` |
| `get_when(10, "a", "x", 5)` | `"v2"` |
| `get_when(11, "a", "x", 8)` | `None` |
| `get_when(12, "a", "x", 1)` | `"v1"` |
