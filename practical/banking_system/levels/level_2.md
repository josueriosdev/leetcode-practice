# Level 2: top spenders

About 10 minutes. Everything from level 1 still applies.

### `top_spenders(timestamp, n) -> list[tuple[str, int]]`
Return the `n` accounts that have sent the most money, as
`(account_id, total_out)` pairs.

- `total_out` is the sum of every successful transfer out of the account.
  Deposits and incoming transfers do not count. Failed transfers do not count.
- Sort by `total_out`, largest first. Break ties by `account_id` in alphabetical order.
- Accounts that never sent anything are included, with `0`.
- If there are fewer than `n` accounts, return all of them.

## Example

| call | returns |
|---|---|
| `create_account(1, "a")`, `create_account(2, "b")`, `create_account(3, "c")` | |
| `deposit(4, "a", 100)`, `deposit(5, "b", 100)` | |
| `transfer(6, "a", "b", 40)` | `60` |
| `transfer(7, "b", "c", 40)` | `100` |
| `transfer(8, "a", "c", 10)` | `50` |
| `top_spenders(9, 2)` | `[("a", 50), ("b", 40)]` |
| `top_spenders(10, 5)` | `[("a", 50), ("b", 40), ("c", 0)]` |
