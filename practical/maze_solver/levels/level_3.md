# Level 3: one-way cells

About 12 minutes. Everything from levels 1 and 2 still applies.

Mazes can now contain `>`, `<`, `^` and `v`. You may step onto one of these
cells from any side, but you may only leave it in the direction its arrow
points (`>` right, `<` left, `^` up, `v` down). If that direction is a wall or
off the edge, the cell is a dead end. `shortest_path` must follow this rule,
and the renderer leaves arrows as they are.

## Example

`mazes/one_way.txt`:

```
S.v.
##.#
E...
```

| maze | steps | why |
|---|---|---|
| `mazes/one_way.txt` | 6 | enter `v` from the left, leave downward |
| `S.....` / `#^##v#` / `E.....` | 10 | the `^` cannot be left downward, so go round through `v` |
| `S>>>E` | 4 | |
| `S<<<E` | `None` | the first arrow only lets you go back |

`Renderer(maze).render(path)` on `one_way.txt` draws this.

```
S*v.
##*#
E**.
```
