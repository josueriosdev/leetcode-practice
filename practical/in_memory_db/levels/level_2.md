# Level 2: scans

About 10 minutes. Everything from level 1 still applies.

### `scan(timestamp, key) -> list[tuple[str, str]]`
Return every `(field, value)` pair in record `key`, sorted by field name in
plain string order (what Python's `sorted` gives). Return an empty list if the
record does not exist.

### `scan_by_prefix(timestamp, key, prefix) -> list[tuple[str, str]]`
Like `scan`, but return only fields whose name starts with `prefix`. An empty
prefix matches every field.

## Example

| call | returns |
|---|---|
| `set(1, "u", "city", "nyc")` | `None` |
| `set(2, "u", "age", "30")` | `None` |
| `set(3, "u", "cat", "yes")` | `None` |
| `scan(4, "u")` | `[("age", "30"), ("cat", "yes"), ("city", "nyc")]` |
| `scan_by_prefix(5, "u", "c")` | `[("cat", "yes"), ("city", "nyc")]` |
| `scan_by_prefix(6, "u", "ci")` | `[("city", "nyc")]` |
| `scan(7, "nobody")` | `[]` |
