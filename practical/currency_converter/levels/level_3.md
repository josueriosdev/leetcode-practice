# Level 3: the best rate

About 15 minutes. Everything from levels 1 and 2 still applies.

Real rates are not consistent. Going through a third currency can be better
or worse than converting directly.

### `best_rate(from_currency, to_currency) -> tuple[float, list[str]] | None`
Return the highest rate you can get from `from_currency` to `to_currency`,
together with the currencies along the way, starting with `from_currency` and ending
with `to_currency`.

- A path may not visit the same currency twice.
- Converting a currency to itself gives `(1.0, [currency])` if the currency
  appears in the rates.
- Return `None` if either currency does not appear or no path exists.
- The tests never have two paths with the same best rate.

`get_rate` is only tested on consistent rates, so it can stay as it is.

## Example

`CurrencyConverter("USD:EUR:0.9,USD:GBP:0.75,GBP:EUR:1.25")`

Each arrow points the way its rate was given. Every rate also works backwards.

```
         0.9
   USD ------> EUR
     \         ^
 0.75 \       / 1.25
       v     /
        GBP
```

| call | returns | why |
|---|---|---|
| `best_rate("USD", "EUR")` | `(0.9375, ["USD", "GBP", "EUR"])` | 0.75 × 1.25 beats 0.9 |
| `best_rate("EUR", "USD")` | `(1.111..., ["EUR", "USD"])` | via GBP gives only 1.0667 |
| `best_rate("USD", "USD")` | `(1.0, ["USD"])` | |
| `best_rate("USD", "JPY")` | `None` | |
