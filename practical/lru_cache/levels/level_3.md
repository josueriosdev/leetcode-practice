# Level 3: a memoize decorator

About 15 minutes. Everything from levels 1 and 2 still applies.

### `memoize(maxsize=128)`
`memoize` is a decorator factory. Use it like this.

```python
@memoize(maxsize=2)
def slow_add(a, b=0):
    ...
```

Calling the decorated function with arguments it has seen before returns the
remembered result without calling the original function again.

- Each decorated function remembers at most `maxsize` results and forgets the
  least recently used one first, like `LRUCache`. Each decorated function has
  its own cache.
- Keyword arguments in a different order make the same call, so
  `f(a=1, b=2)` and `f(b=2, a=1)` call the original once.
- `f(1, 2)` and `f(1, b=2)` may be remembered separately. The tests do not
  check either way.
- A result of `None` is remembered like any other result.
- If the original raises, the exception passes through and nothing is
  remembered.
- If any argument cannot be hashed, such as a `list`, skip the cache and call
  the original every time. The cache raises no error of its own.
- The decorated function keeps the original's `__name__` and `__doc__`.

## Example

```python
calls = 0

@memoize(maxsize=2)
def square(x):
    global calls
    calls += 1
    return x * x

square(3); square(3)       # calls == 1
square(4); square(5)       # calls == 3, and 3 is forgotten
square(3)                  # calls == 4
square([1])                # TypeError from x * x, not from the cache
```
