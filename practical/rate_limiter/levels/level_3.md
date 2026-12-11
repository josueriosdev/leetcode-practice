# Level 3: limits per endpoint, and when to retry

About 15 minutes. Keep the level 1 and 2 classes working.

### `RateLimiter(rules, default)`
- `rules` is a dict from endpoint name to `(limit, window)`, for example
  `{"/charge": (2, 10), "/refund": (1, 60)}`.
- `default` is a `(limit, window)` used for any endpoint not in `rules`.

### `check(timestamp, client_id, endpoint) -> tuple[bool, int]`
Apply the level 2 counting rule (the last `window` time units) to this
client on this endpoint.

- Every `(client_id, endpoint)` pair has its own count. Different endpoints
  never share a count, including two endpoints that both use `default`.
- If the request is allowed, return `(True, 0)` and count the request.
- If it is rejected, return `(False, retry_after)` and do not count it.
  `retry_after` is the smallest number of time units to wait so that a request
  at `timestamp + retry_after` would be allowed, assuming nothing else happens
  in between.

## Example

`RateLimiter({"/charge": (2, 10)}, default=(1, 5))`

| call | returns | why |
|---|---|---|
| `check(1, "a", "/charge")` | `(True, 0)` | |
| `check(3, "a", "/charge")` | `(True, 0)` | |
| `check(4, "a", "/charge")` | `(False, 7)` | the request at 1 stops counting at 11 |
| `check(4, "a", "/list")` | `(True, 0)` | default rule, its own count |
| `check(6, "a", "/list")` | `(False, 3)` | the request at 4 stops counting at 9 |
| `check(6, "a", "/other")` | `(True, 0)` | also default, but a separate count |
| `check(11, "a", "/charge")` | `(True, 0)` | |
