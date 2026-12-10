# Level 2: converting through other currencies

About 10 minutes. Everything from level 1 still applies.

### `get_rate(from_currency, to_currency) -> float | None`
Now `get_rate` also works when the two currencies have no direct rate but
you can get from one to the other through a chain of conversions.

- Return `None` if both currencies appear in the rates but no chain connects
  them.
- In this level you can assume the rates are consistent. Every chain between
  two currencies gives the same answer, up to rounding.

## Example

`CurrencyConverter("USD:EUR:0.9,EUR:GBP:0.8,JPY:KRW:9.5")`

| call | returns | why |
|---|---|---|
| `get_rate("USD", "GBP")` | `0.72` | 0.9 × 0.8 |
| `get_rate("GBP", "USD")` | `1.388...` | 1 / 0.72 |
| `get_rate("USD", "KRW")` | `None` | no chain connects them |
| `get_rate("KRW", "JPY")` | `0.105...` | |
