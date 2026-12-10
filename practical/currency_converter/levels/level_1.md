# Level 1: reading rates

About 10 minutes.

### `CurrencyConverter(rates)`
`rates` is a string of items separated by commas. Each item is
`FROM:TO:RATE`, meaning 1 unit of `FROM` buys `RATE` units of `TO`.

- Spaces around an item or around any of its three parts are ignored, so
  `" USD : EUR : 0.9 , EUR:GBP:0.8"` is valid.
- Currency codes are compared exactly as written, after trimming spaces.
- An empty string, or a string of only spaces, means there are no rates.
- In levels 1 to 3, each pair of currencies appears at most once, in one
  direction, and every item is well formed.

### `get_rate(from_currency, to_currency) -> float | None`
How many units of `to_currency` one unit of `from_currency` buys, using a
rate given directly in the input.

- A rate works in both directions.
- A currency converted to itself is `1.0` if that currency appears anywhere
  in the rates.
- Return `None` if either currency never appears in the rates.

In this level you only need pairs that have a direct rate. Two known
currencies with no direct rate are not tested here.

## Example

`CurrencyConverter("USD:EUR:0.9, EUR:GBP:0.8")`

| call | returns |
|---|---|
| `get_rate("USD", "EUR")` | `0.9` |
| `get_rate("EUR", "USD")` | `1.111...` |
| `get_rate("GBP", "EUR")` | `1.25` |
| `get_rate("EUR", "EUR")` | `1.0` |
| `get_rate("USD", "JPY")` | `None` |
