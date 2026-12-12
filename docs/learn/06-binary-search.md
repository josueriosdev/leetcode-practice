# Binary search

[Back to the guide](README.md)

Binary search finds a target in sorted data by checking the middle and throwing away the half that cannot contain the answer. Each check halves what is left, so it takes O(log n) steps instead of O(n). It also works on things that are not arrays at all, as long as a yes or no question flips from "no" to "yes" exactly once as the input grows.

## How it works

Keep a range `[lo, hi)` that is guaranteed to contain the answer. Look at the middle index `mid`. One comparison tells you which half the answer is in, so you move `lo` or `hi` to `mid` and the range shrinks by half. Stop when the range is one position wide.

![The search range halves at each step](images/06-binary-search-1.svg)

The loop is correct because of one promise, called the invariant. Before and after every step, the answer is inside `[lo, hi)`. Every move must keep that promise. If `a[mid] < x`, then `mid` and everything left of it are too small, so `lo = mid + 1` is safe. Otherwise `a[mid]` might be the answer, so `hi = mid` keeps it in range. The loop ends when `lo == hi`, and that position is the answer.

### Two ways to write the loop

There are two common shapes. Pick one by asking what you are looking for, then keep every line of that shape together. Most bugs come from taking half of one and half of the other.

| | Exact value | Boundary (first true) |
|---|---|---|
| Use it when | you look for one value and can return the moment you see it | there is no exact match to stop on, and you narrow down to one position |
| Start | `lo, hi = 0, len(a) - 1` | `lo, hi = 0, len(a)` (or `len(a) - 1` if the answer is surely inside) |
| Loop | `while lo <= hi` | `while lo < hi` |
| Why that test | when `lo == hi`, one item is still unchecked | when `lo == hi`, that position is the answer |
| Found it | `return mid` | there is no early return |
| Go right | `lo = mid + 1` | `lo = mid + 1` |
| Go left | `hi = mid - 1`, because `mid` was already checked | `hi = mid`, because `mid` might be the answer |
| After the loop | the value is not there, return `-1` | return `lo` |

Quick way to pick:

- "Return the index of `x`, or -1": exact value.
- "Is `x` in this sorted list or grid?": exact value.
- "First or last position of `x`": boundary.
- "Where would `x` be inserted?": boundary.
- "First item that is bad / big enough / true": boundary.
- "Smallest speed, time or size that works": boundary, over the answer range.
- "Smallest value or turning point in a shifted list": boundary.

```python
# exact value
lo, hi = 0, len(a) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if a[mid] == x:
        return mid
    elif a[mid] < x:
        lo = mid + 1
    else:
        hi = mid - 1
return -1

# boundary: first index where test(mid) is true
lo, hi = 0, len(a)
while lo < hi:
    mid = (lo + hi) // 2
    if test(mid):
        hi = mid
    else:
        lo = mid + 1
return lo
```

How to compute `mid` depends on which side keeps it:

| The moves are | Use | Why |
|---|---|---|
| `lo = mid + 1` and `hi = mid` (or `hi = mid - 1`) | `mid = (lo + hi) // 2`, rounds down | both moves shrink the range |
| `lo = mid` and `hi = mid - 1` | `mid = (lo + hi + 1) // 2`, rounds up | with two items left, rounding down gives `mid == lo`, so `lo = mid` never moves and the loop never ends |

`lo + (hi - lo) // 2` gives the same value as `(lo + hi) // 2`. It avoids integer overflow in Java and C++. Python integers do not overflow, so either is fine there.

Before running, trace the loop on a one-item and a two-item range. If the range does not get smaller at every step, the loop never ends.

### First and last position

The safest way to write binary search is to never ask "is this the target?" Instead, ask a yes or no question that is false for a while and then true for the rest, and find the first true.

![Two yes or no tests and where each one flips](images/06-binary-search-2.svg)

- The lower bound of `x` is the first index where `a[i] >= x`. If `x` is in the array, this is its first position. If not, it is where `x` would be inserted.
- The upper bound of `x` is the first index where `a[i] > x`. The last position of `x` is the upper bound minus 1.

When the lower bound equals the upper bound, `x` is not in the array. Python's `bisect.bisect_left` and `bisect.bisect_right` compute exactly these two, and are worth using in real code.

### Rotated or partially ordered input

Binary search does not need the whole array sorted. It needs a test at `mid` that tells you which side the answer is on.

A sorted array that was rotated, such as `[6, 7, 9, 1, 2, 4, 5]`, is two rising runs. Every value in the upper run is bigger than the last element, and every value in the lower run is at most the last element. So comparing `a[mid]` with `a[hi]` tells you which run `mid` is in. If `a[mid] > a[hi]`, `mid` is in the upper run and the minimum is to its right. Otherwise `mid` is in the lower run, and the minimum is `mid` or to its left.

![Finding the minimum of a rotated sorted array](images/06-binary-search-3.svg)

The general idea is to find any property that holds on one side of the answer and fails on the other. Then binary search on that property.

### Searching over the answer space

Sometimes there is no array to search. The task asks for the smallest (or largest) number that satisfies a condition, such as the least time, the smallest budget or the shortest length. If you can write a function `ok(v)` that checks whether a candidate `v` works, and `ok` is monotonic, then binary search over the possible values of `v`.

Monotonic means that once `ok(v)` is true, it stays true for every larger `v`. More time never makes a task impossible, for example. The values then look like `F F F ... F T T ... T`, which is the same shape as the lower bound above. You need a low end that surely fails or is the answer, and a high end that surely works.

## Worked example

Three machines make one item every 2, 3 and 7 minutes. They work at the same time. What is the least number of minutes `T` to make at least 10 items?

In `T` minutes, a machine that needs `m` minutes per item makes `T // m` items. So `ok(T)` is `T // 2 + T // 3 + T // 7 >= 10`. More time can only make more items, so `ok` is monotonic. `T = 1` is a safe low end. A safe high end is the fastest machine working alone, `2 * 10 = 20`, which surely makes 10 items.

![The range of candidate times shrinks to one value](images/06-binary-search-4.svg)

| step | lo | hi | mid | items at mid | ok(mid) | move |
|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 10 | 5 + 3 + 1 = 9 | no | lo = 11 |
| 2 | 11 | 20 | 15 | 7 + 5 + 2 = 14 | yes | hi = 15 |
| 3 | 11 | 15 | 13 | 6 + 4 + 1 = 11 | yes | hi = 13 |
| 4 | 11 | 13 | 12 | 6 + 4 + 1 = 11 | yes | hi = 12 |
| 5 | 11 | 12 | 11 | 5 + 3 + 1 = 9 | no | lo = 12 |

Now `lo == hi == 12`, so 12 minutes is the answer. When `ok(mid)` is true, `mid` might be the answer, so `hi = mid` keeps it. When it is false, `mid` and everything below it fail, so `lo = mid + 1`. The range always contains the first true value, and it shrinks every step.

## Code

```python
def find_exact(a, x):                  # index of x in sorted a, or -1
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        elif a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def lower_bound(a, x):                 # first index with a[i] >= x, or len(a)
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(a, x):                 # first index with a[i] > x, or len(a)
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] <= x:
            lo = mid + 1
        else:
            hi = mid
    return lo


def first_true(lo, hi, ok):            # smallest v in [lo, hi] with ok(v), ok(hi) must be True
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid                   # mid works, the answer is mid or left of it
        else:
            lo = mid + 1               # mid fails, the answer is right of it
    return lo


def rotated_min(a):                    # sorted list rotated at an unknown point, no duplicates
    lo, hi = 0, len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] > a[hi]:
            lo = mid + 1               # the drop is to the right of mid
        else:
            hi = mid                   # mid is in the lower run
    return a[lo]
```

`a` is a sorted list, `x` is the value you look for, and `ok` is any function of one integer that is false up to some point and true after it, such as `lambda t: sum(t // m for m in [2, 3, 7]) >= 10`.

## Cost

Each step halves the range, so a range of size n takes about log2(n) steps, which is O(log n) time. The search itself uses O(1) space. When searching over answers, each step also calls `ok`, so the total is O(log(range) * cost of ok). In the worked example, `ok` costs one pass over the machines, and the range is 1 to 20.

## Mistakes to watch for

- Mixing range conventions. If `hi` is exclusive (`len(a)`), loop on `lo < hi` and set `hi = mid`. If `hi` is inclusive (`len(a) - 1`) and you look for an exact match, loop on `lo <= hi` and set `hi = mid - 1`. Mixing them causes infinite loops or skipped items. See [Two ways to write the loop](#two-ways-to-write-the-loop).
- Writing `lo = mid` instead of `lo = mid + 1`. With `mid = (lo + hi) // 2`, a range of two items keeps `mid == lo` forever and the loop never ends.
- Choosing answer bounds that do not contain the answer. Check that `ok(hi)` is surely true, or the search returns `hi` when nothing works.
- Using a check that is not monotonic. If `ok` can go true, false, true, binary search silently returns a wrong value.
- Reading `a[lo]` after the loop without checking `lo < len(a)`. A lower bound of `len(a)` means every item is smaller than `x`.

## Variations

- To find the largest value where `ok` is true, search for the first value where it becomes false and subtract 1.
- For real-number answers, loop a fixed number of times (say 100) or until `hi - lo` is below a tolerance, and set `lo = mid` or `hi = mid` with no `+ 1`.
- On a matrix whose rows are sorted and each row starts after the previous one ends, treat it as one sorted list and map index `k` to row `k // cols` and column `k % cols`.
- To count how many items fall in `[l, r]` in a sorted list, compute `upper_bound(a, r) - lower_bound(a, l)`.
- With duplicates in a rotated array, `a[mid] == a[hi]` gives no information. Shrink with `hi -= 1` in that case, which costs O(n) in the worst case.
