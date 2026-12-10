# Level 2: changes flow through

About 15 minutes. Everything from level 1 still applies.

Cells can now change at any time. After any `set_cell`, every cell must read
as if all formulas were evaluated fresh against the current sheet.

- A cell that refers to the changed cell shows the new result, and so does
  anything that refers to that cell, all the way down a chain.
- A formula can refer to a cell that is empty now and gets set later.
- If a formula is replaced (by a number or a different formula), the cells it
  used to refer to no longer affect it.

## Example

| call | returns |
|---|---|
| `set_cell("A1", 1)` | `None` |
| `set_cell("B1", "=A1+1")` | `None` |
| `set_cell("C1", "=B1+B1")` | `None` |
| `get_cell("C1")` | `4` |
| `set_cell("A1", 10)` | `None` |
| `get_cell("C1")` | `22` |
| `set_cell("B1", 0)` | `None` |
| `set_cell("A1", 99)` | `None` |
| `get_cell("C1")` | `0` |
