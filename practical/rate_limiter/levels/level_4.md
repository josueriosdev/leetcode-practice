# Level 4: choosing the rule per endpoint

About 10 minutes. Keep everything from levels 1 to 3 working.

A rule, in `rules` or as `default`, may now have a third element naming the
counting rule, either `(limit, window, "fixed")` or `(limit, window, "sliding")`.

- A two-element rule still means sliding, so level 3 code that calls
  `RateLimiter` keeps working unchanged.
- `"fixed"` uses the level 1 counting rule, with windows starting at 0.
- Any other name raises `ValueError` when the `RateLimiter` is created.

For a `"fixed"` rule, `retry_after` on a rejection is the time until the next
window starts.

## Example

`RateLimiter({"/charge": (2, 10, "fixed"), "/refund": (1, 10, "sliding")}, default=(1, 5))`

| call | returns | why |
|---|---|---|
| `check(1, "a", "/charge")` | `(True, 0)` | |
| `check(2, "a", "/charge")` | `(True, 0)` | |
| `check(3, "a", "/charge")` | `(False, 7)` | next window starts at 10 |
| `check(4, "a", "/refund")` | `(True, 0)` | |
| `check(10, "a", "/charge")` | `(True, 0)` | new window |
| `check(10, "a", "/refund")` | `(False, 4)` | the request at 4 stops counting at 14 |
