# Level 1: basic operations

About 10 minutes.

### `set(timestamp, key, field, value) -> None`
Store `value` in `field` of record `key`. Create the record if it does not
exist. Replace the value if the field already exists.

### `get(timestamp, key, field) -> str | None`
Return the value of `field` in record `key`, or `None` if the record or the
field does not exist.

### `delete(timestamp, key, field) -> bool`
Remove `field` from record `key`. Return `True` if the field existed and was
removed, `False` otherwise. A record with no fields left counts as not existing.

### `compare_and_set(timestamp, key, field, expected_value, new_value) -> bool`
Set `field` to `new_value` only if it currently holds exactly
`expected_value`. Return `True` if the swap happened, even when
`expected_value` and `new_value` are equal, and `False` otherwise. A missing
field never matches, so this method never creates a field.

## Example

| call | returns |
|---|---|
| `set(1, "user1", "name", "ana")` | `None` |
| `get(2, "user1", "name")` | `"ana"` |
| `get(3, "user1", "age")` | `None` |
| `compare_and_set(4, "user1", "name", "bob", "cy")` | `False` |
| `compare_and_set(5, "user1", "name", "ana", "cy")` | `True` |
| `get(6, "user1", "name")` | `"cy"` |
| `delete(7, "user1", "name")` | `True` |
| `delete(8, "user1", "name")` | `False` |
