# Level 1: fixed windows

About 10 minutes.

### `FixedWindowLimiter(limit, window)`
`limit` and `window` are positive integers. Time is cut into windows of length
`window`, starting at 0. The windows are `[0, window)`, `[window, 2 * window)`,
and so on.

### `allow(timestamp, client_id) -> bool`
Return `True` if this client has had fewer than `limit` requests allowed in the
window that contains `timestamp`, and count this request. Otherwise return
`False`.

- Each client has its own count.
- A rejected request is not counted.
- Every new window starts from zero.

## Example

`FixedWindowLimiter(limit=2, window=10)`

| call | returns | why |
|---|---|---|
| `allow(1, "a")` | `True` | window [0, 10): 1 allowed |
| `allow(3, "a")` | `True` | 2 allowed |
| `allow(5, "a")` | `False` | limit reached |
| `allow(5, "b")` | `True` | another client |
| `allow(9, "a")` | `False` | still window [0, 10) |
| `allow(10, "a")` | `True` | window [10, 20) starts fresh |
