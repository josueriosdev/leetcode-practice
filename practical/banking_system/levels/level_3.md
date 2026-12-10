# Level 3: scheduled payments

About 20 minutes. Everything from levels 1 and 2 still applies.

### `schedule_payment(timestamp, account_id, amount, delay) -> str | None`
Schedule a payment of `amount` out of the account, due at
`timestamp + delay`. `delay` is at least 1. Return a payment id, or `None` if
the account does not exist.

Payment ids are `"payment1"`, `"payment2"`, ... numbered across the whole bank
in the order they were scheduled.

### `cancel_payment(timestamp, account_id, payment_id) -> bool`
Cancel a payment that has not run yet. Return `True` if it was cancelled.
Return `False` if the account does not exist, or if the payment does not
exist, belongs to a different account, already ran, was already skipped, or
was already cancelled.

## How payments run

- A payment runs at its due time. Due payments run **before** any other
  method at that timestamp, so `cancel_payment` at exactly the due time is
  too late.
- Method calls do not happen at every timestamp. Any payment that came due
  since the last call must still be run before the current call does anything.
- Payments due at the same time run in the order they were scheduled.
- A payment takes `amount` out of the account. If the account has less than
  `amount` at that moment, the payment is skipped and never retried.
- A successful payment counts toward `total_out` in `top_spenders`.

## Example

| call | returns |
|---|---|
| `create_account(1, "a")` | `True` |
| `deposit(2, "a", 100)` | `100` |
| `schedule_payment(3, "a", 30, 5)` | `"payment1"` (due at 8) |
| `schedule_payment(4, "a", 500, 1)` | `"payment2"` (due at 5) |
| `deposit(7, "a", 1)` | `101` (payment2 was skipped at 5) |
| `deposit(8, "a", 1)` | `72` (payment1 ran first: 101 - 30 + 1) |
| `cancel_payment(9, "a", "payment1")` | `False` |
| `top_spenders(10, 1)` | `[("a", 30)]` |
