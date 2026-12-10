# Currency converter

| Reported at | Stripe (technical screen and onsite). Several candidates report it as a multi-part problem. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | Not stated in any report (Stripe phone screen and onsite, Rippling, Coinbase). |
| Time | About 45 minutes, 4 levels. |

You get exchange rates as one string, like `"USD:EUR:0.9,EUR:GBP:0.8"`, and
answer questions about converting money. The levels go from reading rates
directly, to converting between currencies that have no direct rate, to
finding the best deal, and end with input you cannot trust.

## How to work it

```bash
./lc.py practical currency_converter      # runs levels in order, stops at the first failing one
./lc.py practical currency_converter 2    # run only level 2
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. Each level adds to the same class.

## Helpful to know

- Python tools that help here are `str.split`, `str.strip`, `float` and `math.isfinite`.
- `"USD:EUR:0.9"` means 1 USD buys 0.9 EUR. Work out what 1 EUR buys before
  you write any code.
- Draw the example rates on paper. Ask what shape they make and what you would
  do by hand to get from one currency to any other.
- Rates are compared with a tolerance in the tests, so `0.72` and
  `0.7200000001` are the same answer. Paths in `best_rate` are compared
  exactly.

## Resources

- Python docs for [str.split](https://docs.python.org/3/library/stdtypes.html#str.split), [float](https://docs.python.org/3/library/functions.html#float), [math.isfinite](https://docs.python.org/3/library/math.html#math.isfinite)
- Reported in [Stripe interview rounds (calibrd.com)](https://www.calibrd.com/interview-prep/stripe-interview), [Stripe interview experience (intervue.io)](https://www.intervue.io/blog/stripe-interview-experience)

<details>
<summary>Topics this covers (open after you try it)</summary>

- string parsing and input validation
- graphs with weighted edges and their inverses
- BFS or DFS to find a path
- searching all simple paths (backtracking)
- comparing floats with a tolerance
</details>

## Notes



## Follow-ups (after all levels pass)

1. How does your converter scale to 200 currencies with rates between every pair?
2. Real rates change every second. What would you cache, and when would you throw it away?
3. If going around a loop of conversions returns more money than you started with, what does that mean, and how could you detect it?
4. Why do payment systems usually store money as integers of the smallest unit instead of floats?
