# Level 1: the path is drawn wrong

About 8 minutes. Parsing already works. Drawing does not.

### `Renderer(maze, path_symbol="*").render(path=None) -> str`
Returns the maze as text, one line per row, joined with `\n` and no trailing
newline. `path` is a list of `(row, col)` positions.

- A path position whose cell is `.` is shown as `path_symbol`.
- Every other cell is shown as it is in the maze. That includes `S`, `E`, and
  any symbol later levels add.
- Rendering never changes the maze. Rendering twice with different paths gives
  two independent pictures, and `str(maze)` is the same before and after.

## Example

`mazes/small.txt` with the path the tests use:

```
expected                  what the code prints today
S**#****                  ***#****
.#*#*##*                  .#*#*##*
.#***#.*                  .#***#.*
.####.#*                  .####.#*
......#E                  ......#*
```

| call | returns |
|---|---|
| `Renderer(Maze.from_text("S...E")).render([(0, 0), (0, 1), (0, 2)])` | `"S**.E"` |
| then, on the same renderer, `.render([(0, 3), (0, 4)])` | `"S..*E"` |
| `Renderer(Maze.from_text("S>a1A.E")).render([(0, c) for c in range(7)])` | `"S>a1A*E"` |
