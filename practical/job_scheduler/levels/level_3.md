# Level 3: dependencies

About 15 minutes. Everything from levels 1 and 2 still applies.

### `add(timestamp, task_id, depends_on=()) -> bool`
`depends_on` lists tasks that must be done before this one can be reserved.
`add(timestamp, task_id)` still works and means no dependencies.

- A dependency may name a task that has not been added yet. The task waits
  until that one is added and done.
- If adding the task would make a cycle (a task that ends up depending on
  itself, directly or through others), raise `ValueError` and change
  nothing. A task listing itself is a cycle.
- Adding an id that already exists still returns `False`, before any cycle
  check.

### Rules that change

- `reserve` skips a task until every one of its dependencies is done. The
  order among reservable tasks is the same as in level 2. When the
  dependencies finished does not matter.
- When a task dies, every task that depends on it, directly or through
  others, dies at the same moment, unless it is already done or dead. They
  join `dead_letter` right after it, in the order they were added.
- A task added with a dependency that is already dead is dead as soon as it
  is added (`add` still returns `True`). Like any death, it takes the tasks
  that depend on it with it.

## Example

An arrow from one task to another means the second depends on the first.

```
build ──> test ──> deploy ──> build2
  │                  ^
  └──────────────────┘
```

`q = WorkQueue(max_attempts=1)`

| call | returns |
|---|---|
| `q.add(1, "deploy", depends_on=["build", "test"])` | `True` |
| `q.add(2, "build")` | `True` |
| `q.add(3, "test", depends_on=["build"])` | `True` |
| `q.add(4, "build2", depends_on=["deploy"])` | `True` |
| `q.add(5, "build", depends_on=[])` | `False` |
| `q.add(6, "x", depends_on=["x"])` | raises `ValueError` |
| `q.reserve(7)` | `"r1"` (`"build"`, the only task with nothing to wait for) |
| `q.reserve(8)` | `None` |
| `q.fail(9, "r1")` | `True` |
| `q.dead_letter()` | `["build", "deploy", "test", "build2"]` |
