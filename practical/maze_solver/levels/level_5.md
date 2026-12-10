# Level 5: some cells cost more

About 15 minutes. Everything from levels 1 to 4 still applies.

Mazes can now contain the digits `1` to `9`. Stepping onto a digit cell costs
that much. Stepping onto any other cell that is not a wall costs 1. You do not
pay for the start cell when you begin. Stepping back onto `S` later costs 1,
like any other open cell.

### `Solver(maze).cheapest_path() -> tuple[int, list[tuple[int, int]]] | None`
Return the lowest total cost from `S` to `E` and a path with that cost, as
`(cost, path)`. The path has the same format as in `shortest_path`. Return
`None` if `E` cannot be reached. Every rule so far applies, including walls,
one-way cells, keys and doors.

`shortest_path` is unchanged. It still counts steps and treats digits as
ordinary open cells. The renderer leaves digits as they are.

## Example

`mazes/weighted.txt`:

```
S9E
1#.
111
```

| call | returns |
|---|---|
| `cheapest_path()` on `weighted.txt` | `(6, [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (0, 2)])` |
| `shortest_path()` on `weighted.txt` | `[(0, 0), (0, 1), (0, 2)]`: 2 steps, through the 9 |
| `cheapest_path()` on `SE` | `(1, [(0, 0), (0, 1)])` |
| `cheapest_path()` on `S9E` | `(10, [(0, 0), (0, 1), (0, 2)])` |
| `cheapest_path()` on `S9A.E` / `.###.` / `1a99.` | cost 18: fetch the key, come back, take the door |
| `cheapest_path()` on `mazes/weighted_big.txt` | cost 463 |

When several cheapest paths exist, any of them is accepted.
