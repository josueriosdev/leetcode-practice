# Level 4: ranges and big sheets

About 20 minutes. Everything from levels 1 to 3 still applies.

### Range sums
A term in a formula can also be `SUM(X:Y)`, the sum of every cell in the
rectangle with top-left corner `X` and bottom-right corner `Y`, empty cells
counting as `0`. For example `SUM(A1:B2)` is `A1 + A2 + B1 + B2`, and
`SUM(C3:C3)` is just `C3`. The first corner's letter and row are never
greater than the second's. A formula can mix ranges, cells and numbers, as in
`"=SUM(A1:A3) + B1 + 2"`. There are no spaces inside a `SUM(...)` term.

Ranges count as references for the rules of levels 2 and 3. A change to any
cell inside a range flows through, and a range that contains the cell being
set is circular.

### Big sheets
Sheets can now hold long chains (thousands of cells, each referring to the
previous one) and stacks of diamonds (row after row where both cells refer to
both cells of the row above), and cells can be read many times. The tests
check two things.

- Reading a cell is fast, even at the end of a long chain.
- Setting a cell is still correct and finishes in reasonable time.

The tests build a chain of 2,000 cells and read its last cell 10,000 times.
They also build a stack of diamonds 30 rows tall, then change `A1` from 1 to 2,
as drawn below. Each check has about a second.

```
row 1    A1 = 2           B1 = 1
           |    \       /    |
           |      \   /      |
           |      /   \      |
row 2    A2 = A1+B1       B2 = A1+B1         both read 3
row 3    A3 = A2+B2       B3 = A2+B2         both read 6
  ...
row 30   A30 = A29+B29    B30 = A29+B29      both read 3 * 2**28
```

## Example

| call | returns |
|---|---|
| `set_cell("A1", 1)` | `None` |
| `set_cell("A2", 2)` | `None` |
| `set_cell("B1", "=SUM(A1:A3) + 10")` | `None` |
| `get_cell("B1")` | `13` |
| `set_cell("A3", 5)` | `None` |
| `get_cell("B1")` | `18` |
| `set_cell("A2", "=SUM(A1:B1)")` | raises `ValueError` |
