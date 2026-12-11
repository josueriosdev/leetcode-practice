# Level 1: numbers and formulas

About 10 minutes.

Cells are named by one capital letter `A`-`Z` and a row number from `1` up,
like `"A1"`, `"C7"` or `"B12"`.

### `set_cell(cell, value) -> None`
`value` is either an `int` or a formula.

- An `int` can be negative.
- A formula is a string starting with `=` that adds terms with `+`. A term is
  a non-negative whole number or a cell name. Spaces can appear before or
  after any term or `+`. Examples are `"=A1+B2+5"`, `"=7"` and `"= A1 + A1 "`.

Setting a cell replaces whatever it held before.

### `get_cell(cell) -> int`
Returns the cell's number, or the result of its formula. A cell that was
never set is `0`, both when you read it and when a formula refers to it.

In this level, no test changes a cell after a formula that refers to it has
been set.

## Example

| call | returns |
|---|---|
| `set_cell("A1", 3)` | `None` |
| `set_cell("B1", "=A1+4")` | `None` |
| `get_cell("B1")` | `7` |
| `set_cell("C12", "= A1 + B1 + Z9")` | `None` |
| `get_cell("C12")` | `10` |
| `get_cell("D4")` | `0` |
