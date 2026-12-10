# Level 4: bad input and changing rates

About 10 minutes. Everything from levels 1 to 3 still applies.

### Malformed input
`CurrencyConverter(rates)` raises `ValueError` if any item is malformed. An
item is malformed if it has any of these problems.

- It does not have exactly three parts separated by `:`.
- A currency code is empty.
- The rate is something `float()` cannot parse, or it is not a finite number
  greater than 0. So `1e3` is fine, but `abc`, an empty rate, `0`, `-2`,
  `nan` and `inf` are not.
- It converts a currency to itself, like `USD:USD:1`.
- The item is empty. Two commas in a row, an item that is only spaces and a
  trailing comma all count.
- Its pair was already given in either direction, as in `USD:EUR:0.9`
  followed by `EUR:USD:1.1`.

An empty or all-spaces string is still valid and means no rates.

### `update_rate(from_currency, to_currency, rate) -> None`
Set the rate for this pair, replacing any earlier rate for the pair in either
direction. New currencies are allowed. Every later call to `get_rate` and
`best_rate` uses the new rate.

Raise `ValueError` and change nothing if the two currencies are the same, a
code is empty, or the rate is not a finite number greater than 0. Codes are
used exactly as given, with no trimming, and `rate` is always an `int` or a
`float`. As in level 2, `get_rate` is only tested on consistent rates.

## Example

`c = CurrencyConverter("USD:EUR:0.9")`

| call | returns |
|---|---|
| `CurrencyConverter("USD:EUR")` | raises `ValueError` |
| `CurrencyConverter("USD:EUR:abc")` | raises `ValueError` |
| `c.update_rate("EUR", "USD", 1.25)` | `None` |
| `c.get_rate("USD", "EUR")` | `0.8` |
| `c.update_rate("EUR", "GBP", 0.5)` | `None` |
| `c.get_rate("USD", "GBP")` | `0.4` |
| `c.update_rate("USD", "GBP", -1)` | raises `ValueError` |
