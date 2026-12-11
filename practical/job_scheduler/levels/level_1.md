# Level 1: the queue

About 12 minutes.

### `WorkQueue(max_attempts=3)`
A task may be tried at most `max_attempts` times. `max_attempts` is at least 1.

### `add(timestamp, task_id) -> bool`
Add a task in the waiting state and return `True`. Return `False` and change
nothing if a task with that id was already added, whatever its state is now.

### `reserve(timestamp) -> str | None`
Hand the next waiting task to a worker and return a **reservation token**
for it. Return `None` if no task is waiting.

- The next task is the one that has been waiting longest. Tasks come out in
  the order they were added, and a task that goes back to waiting joins the
  end of the line.
- Tokens are `"r1"`, `"r2"`, `"r3"`, ... numbered across the whole queue.
- Each reservation is one attempt for that task.

### `complete(timestamp, token) -> bool`
The worker finished, so the task is done. Return `True`.

### `fail(timestamp, token) -> bool`
The worker failed, so the attempt is over. If the task has used fewer than
`max_attempts` attempts, it goes back to waiting. Otherwise it is dead.
Return `True`.

A token can be used once. `complete` and `fail` return `False` and change
nothing for a token that was never handed out or has already been used.

### `status(task_id) -> str | None`
Return `"waiting"`, `"running"` (reserved, not reported back yet), `"done"`
or `"dead"`. Return `None` for an unknown task.

### `task_of(token) -> str | None`
Return the task a token was handed out for, or `None` for an unknown token.
This works for used tokens too.

### `dead_letter() -> list[str]`
Return every dead task, in the order they died. Return a new list each time,
so changing it does not change the queue.

## Example

`q = WorkQueue(max_attempts=2)`

| call | returns |
|---|---|
| `q.add(1, "a")` | `True` |
| `q.add(2, "b")` | `True` |
| `q.reserve(3)` | `"r1"` |
| `q.task_of("r1")` | `"a"` |
| `q.fail(4, "r1")` | `True` |
| `q.status("a")` | `"waiting"` |
| `q.reserve(5)` | `"r2"` (task `"b"`: `"a"` went to the end of the line) |
| `q.reserve(6)` | `"r3"` (task `"a"`, second attempt) |
| `q.fail(7, "r3")` | `True` |
| `q.status("a")` | `"dead"` |
| `q.complete(8, "r2")` | `True` |
| `q.complete(9, "r2")` | `False` (already used) |
| `q.dead_letter()` | `["a"]` |
