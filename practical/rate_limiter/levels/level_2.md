# Level 2: counting the last `window` time units

About 15 minutes. Keep `FixedWindowLimiter` working.

### `SlidingWindowLimiter(limit, window)`
It takes the same arguments as `FixedWindowLimiter`.

### `allow(timestamp, client_id) -> bool`
Return `True` if this client has had fewer than `limit` requests **allowed**
in the last `window` time units, and count this request. Otherwise return
`False`.

"The last `window` time units" means timestamps `t` with
`timestamp - window < t <= timestamp`. A request at time `t` stops counting
at time `t + window`.

- Each client has its own count.
- A rejected request is not counted, so it never delays the next one.

## Example

`SlidingWindowLimiter(limit=2, window=10)`

| call | returns | why |
|---|---|---|
| `allow(8, "a")` | `True` | 1 in (−2, 8] |
| `allow(9, "a")` | `True` | 2 in (−1, 9] |
| `allow(10, "a")` | `False` | 8 and 9 still count. A fixed window would allow this |
| `allow(17, "a")` | `False` | 8 and 9 still count |
| `allow(18, "a")` | `True` | 8 stopped counting at 18 |
| `allow(19, "a")` | `True` | 9 stopped counting at 19 |
