# Level 4: running it for real

About 18 minutes. Everything from levels 1 to 3 still applies.

### `run_all(handler, workers=4) -> dict[str, str]`
Run every waiting task, for real, on up to `workers` threads, and return the
status of every task in the queue once nothing more can run.

- `handler(task_id)` does the work. It runs on a worker thread. If it returns,
  the task is done. If it raises any exception, that attempt failed, and the
  retry rules and `max_attempts` from level 1 apply. Attempts used before
  `run_all` count toward `max_attempts`. A failed task is retried in the
  same `run_all` call.
- Dependencies and the "dead tasks take their dependents with them" rule
  still apply. A task is never started before all its dependencies are done.
- At most `workers` handlers run at the same time, and one task never has two
  handlers running at once.
- `lease` and `retry_delay` are ignored here, and `run_all` takes no
  timestamp.
- Tasks that can never run, because a dependency was never added, stay
  `"waiting"`, and `run_all` still returns.
- The tests only call `run_all` when no reservation is open.

Independent tasks should run in parallel. For example, 32 tasks that each
take 0.05 seconds, on 8 workers, should finish in well under a second.

## Example

```python
q = WorkQueue(max_attempts=2)
q.add(1, "build")
q.add(2, "test", depends_on=["build"])
q.add(3, "lint")

def handler(task_id):
    if task_id == "lint":
        raise RuntimeError("lint failed")
    time.sleep(0.05)

q.run_all(handler, workers=2)
# {"build": "done", "test": "done", "lint": "dead"}
# handler ran: build once, test once (after build finished), lint twice
```
