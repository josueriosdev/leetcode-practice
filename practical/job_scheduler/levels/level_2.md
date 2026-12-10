# Level 2: silent workers and backoff

About 15 minutes. Everything from level 1 still applies.

### `WorkQueue(max_attempts=3, lease=None, retry_delay=0)`
`WorkQueue(max_attempts)` must still work, and behave exactly as in level 1.

### Leases
With `lease` set, a reservation made at time `t` expires at `t + lease`. A
worker must report back **before** that time, so `complete` or `fail` at
exactly `t + lease` is too late. With `lease=None`, reservations never expire.

- When a reservation expires, the attempt counts as failed **at the expiry
  time**, exactly as if `fail` had been called then.
- Its token is used up, so `complete` and `fail` with it return `False`.
- Expirations are handled at the start of every call that takes a timestamp,
  before the call does anything else. Several expirations are handled in
  order of expiry time, then token number.
- `status`, `task_of` and `dead_letter` take no timestamp. They show the state
  as of the last call that did.

### Backoff
After a failed attempt `k` (the first attempt is `k = 1`), the task goes back
to waiting but can only be reserved from time
`failed_at + retry_delay * 2 ** (k - 1)`. Before then its status is
`"waiting"`, but `reserve` skips it.

### Which task `reserve` picks
`reserve` picks the task that became reservable earliest. A new task becomes
reservable when it is added, and a failed one when its backoff ends. Ties go
to the task that was added first. With `retry_delay=0` and no lease, this is
the same line as in level 1.

## Example

`q = WorkQueue(max_attempts=3, lease=10, retry_delay=5)`

| call | returns |
|---|---|
| `q.add(1, "a")` | `True` |
| `q.reserve(2)` | `"r1"`, expires at 12 |
| `q.complete(12, "r1")` | `False`: expired at 12, failed attempt 1 at time 12 |
| `q.status("a")` | `"waiting"`, reservable from 12 + 5 = 17 |
| `q.reserve(16)` | `None` |
| `q.reserve(17)` | `"r2"` |
| `q.fail(18, "r2")` | `True`: attempt 2, reservable from 18 + 10 = 28 |
| `q.reserve(27)` | `None` |
| `q.reserve(28)` | `"r3"` |
