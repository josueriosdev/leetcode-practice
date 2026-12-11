# Level 4: merging accounts and past balances

About 20 minutes. Everything from levels 1 to 3 still applies.

### `merge_accounts(timestamp, account_id_1, account_id_2) -> bool`
Merge account 2 into account 1. Return `False`, and change nothing, if the
ids are the same or either account does not exist.

After a merge, these hold.

- Account 1's balance includes account 2's balance.
- Account 1's `total_out` includes account 2's `total_out`.
- Account 2's pending payments now belong to account 1. They keep their ids
  and due times, and can only be cancelled through account 1.
- Account 2 no longer exists, and every method treats it as missing. It can
  be created again later as a new account with balance 0 and nothing spent.

### `get_balance(timestamp, account_id, time_at) -> int | None`
Return the account's balance at time `time_at`, counting everything that happened at
or before `time_at`, including payments that ran then. Return `None` if the
account did not exist at `time_at`. `time_at` is at most `timestamp`.

For a merged-away account 2, `get_balance` still returns its old balances for
times before the merge. It returns `None` from the merge time on, until the
account is created again.

## Example

| call | returns |
|---|---|
| `create_account(1, "a")`, `create_account(2, "b")` | |
| `deposit(3, "a", 50)`, `deposit(4, "b", 20)` | |
| `merge_accounts(5, "a", "b")` | `True` |
| `deposit(6, "b", 1)` | `None` |
| `get_balance(7, "a", 6)` | `70` |
| `get_balance(8, "a", 4)` | `50` |
| `get_balance(9, "b", 4)` | `20` |
| `get_balance(10, "b", 5)` | `None` |
| `get_balance(11, "a", 2)` | `0` |
