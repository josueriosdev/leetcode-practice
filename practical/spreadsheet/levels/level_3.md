# Level 3: circular references

About 10 minutes. Everything from levels 1 and 2 still applies.

`set_cell` must raise `ValueError` if the new value would make a cell depend
on itself, directly (`A1` set to `"=A1+1"`) or through other cells (`A1`
refers to `B1`, which refers to `A1`).

When it raises, the sheet is left exactly as it was before the call. Every
cell keeps its old value and its old formula, and later changes keep flowing
through as before.

Formulas that reach the same cell along two different paths are not circular.

## Example

| call | returns |
|---|---|
| `set_cell("A1", 5)` | `None` |
| `set_cell("B1", "=A1")` | `None` |
| `set_cell("A1", "=B1")` | raises `ValueError` |
| `get_cell("A1")` | `5` |
| `set_cell("A1", 6)` | `None` |
| `get_cell("B1")` | `6` |
