# Level 1: accounts, deposits and transfers

About 10 minutes. All amounts are positive integers.

### `create_account(timestamp, account_id) -> bool`
Create an account with balance 0. Return `False` if an account with that id
already exists, `True` otherwise.

### `deposit(timestamp, account_id, amount) -> int | None`
Add `amount` to the account. Return the new balance, or `None` if the account
does not exist.

### `transfer(timestamp, source_account_id, target_account_id, amount) -> int | None`
Move `amount` from the source account to the target account. Return the
source's new balance. Return `None` and change nothing in any of these cases.

- Either account does not exist.
- The source and target are the same account.
- The source has less than `amount`.

## Example

| call | returns |
|---|---|
| `create_account(1, "a")` | `True` |
| `create_account(2, "a")` | `False` |
| `create_account(3, "b")` | `True` |
| `deposit(4, "a", 100)` | `100` |
| `transfer(5, "a", "b", 30)` | `70` |
| `transfer(6, "a", "b", 500)` | `None` |
| `deposit(7, "b", 5)` | `35` |
| `deposit(8, "zzz", 5)` | `None` |
