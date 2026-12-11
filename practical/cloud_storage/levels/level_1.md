# Level 1: files

About 10 minutes. Sizes are positive integers. Names are exact and
case-sensitive, so `"report"` and `"Report"` are different files.

### `add_file(name, size) -> bool`
Add a file. Return `False`, and change nothing, if a file with that name
already exists. Return `True` otherwise.

### `get_file_size(name) -> int | None`
Return the size of the file, or `None` if it does not exist.

### `delete_file(name) -> int | None`
Delete the file and return its size, or `None` if it does not exist.

## Example

| call | returns |
|---|---|
| `add_file("a.txt", 100)` | `True` |
| `add_file("a.txt", 5)` | `False` |
| `get_file_size("a.txt")` | `100` |
| `delete_file("a.txt")` | `100` |
| `get_file_size("a.txt")` | `None` |
| `delete_file("a.txt")` | `None` |
