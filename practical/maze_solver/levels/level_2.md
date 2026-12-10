# Level 2: the solver gives up

About 10 minutes. Everything from level 1 still applies.

### `Solver(maze).shortest_path() -> list[tuple[int, int]] | None`
Return a shortest path from `S` to `E`, as a list of `(row, col)` tuples with
`S` first and `E` last. Each position is one move up, down, left or right from
the one before. Return `None` if `E` cannot be reached. The number of steps is
`len(path) - 1`.

- It must work on every maze in `mazes/`, including the two that are about
  200 by 200. The tests allow about a second for each.
- Calling it again gives the same length.
- `python3 -m maze.cli <file>` prints the drawn maze and the step count.

Today it returns `None` on the big mazes, and on some small open ones.

## Example

| maze | steps |
|---|---|
| `mazes/small.txt` | 15 |
| `S.#` / `#.#` / `#.E` | 4, and the only shortest path is `[(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)]` |
| `S.#.` / `..#E` | `None` |
| `mazes/big_open.txt` | 398 |
| `mazes/big_loops.txt` | 440 |

When several shortest paths exist, any of them is accepted.
