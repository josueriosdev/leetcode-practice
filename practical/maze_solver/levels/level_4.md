# Level 4: keys and doors

About 15 minutes. Everything from levels 1 to 3 still applies.

Mazes can now contain keys `a`, `b`, `c`, `d` and doors `A`, `B`, `C`, `D`.

- Stepping onto a key picks it up. Keys are never used up, so one `a` opens
  every `A` for the rest of the walk.
- You may step onto a door only if you already hold its key. Without it, the
  door is a wall.
- A path may visit the same cell more than once, for example to go back after
  picking up a key.
- `shortest_path` returns the fewest steps under all the rules so far.

## Example

`mazes/keys.txt`:

```
S.A.E
.####
...a.
```

| maze | steps | why |
|---|---|---|
| `mazes/keys.txt` | 14 | go down for the key, come back through `S`, then through the door |
| `S.A.E` | `None` | no key |
| `SaA.A.E` | 6 | one key, two doors |
| `S.A.E` / `.###.` / `.a...` | 8 | the open way round is shorter than fetching the key |
| `a.S>A.E` | 8 | |
| `a<S.A.E` | `None` | the `<` lets you reach the key but not come back |
| `mazes/keys_medium.txt` | 310 | three doors on the way, in order |
