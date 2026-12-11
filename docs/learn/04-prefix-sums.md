# Prefix sums

[Back to the guide](README.md)

A prefix sum array stores the running total of a list, so the sum of any contiguous range becomes one subtraction. After O(n) setup, each range sum costs O(1) instead of O(n). Paired with a hash map, the same idea finds subarrays with a given sum in one pass, even when the list has negative numbers and a sliding window would fail.

## How it works

Define `P[0] = 0` and `P[j] = a[0] + a[1] + ... + a[j - 1]`. So `P[j]` is the sum of the first `j` items, and `P` has one more entry than `a`. Think of `P[j]` as sitting on the boundary just before `a[j]`.

The sum of `a[l..r]` (both ends included) is `P[r + 1] - P[l]`. Both prefixes contain `a[0..l-1]`, and subtracting cancels that shared part. Only `a[l..r]` remains.

![Prefix array aligned with the input](images/04-prefix-sums-1.svg)

### Prefix sum plus a hash map

Now flip the question. Instead of "what is the sum of this range?", ask "which ranges have sum `k`?". A range that ends just before position `j` and starts at position `i` has sum `P[j] - P[i]`. That equals `k` exactly when `P[i] = P[j] - k`.

So walk left to right, computing `P[j]` as you go. Before moving on, ask a hash map whether the value `P[j] - k` appeared as an earlier prefix. If it did, every earlier position with that prefix value starts a range that sums to `k` and ends here. What you store depends on the question.

- To find the longest such range, store the first position where each prefix value appeared. The earliest start gives the longest range.
- To count such ranges, store how many times each prefix value appeared, and add that number to the total.

Seed the map with prefix value 0 at position 0. That stands for the empty prefix and lets a range that starts at index 0 be found.

Negative numbers do not break this, because the method never assumes that the running total only goes up. It only compares two totals.

### Totals from both sides

Some tasks need, for each index `i`, a summary of everything to its left and everything to its right. Build it with two passes. The first pass goes left to right and stores the total before `i`. The second goes right to left and stores the total after `i`. Then each index reads both answers in O(1).

![Totals before and after each index](images/04-prefix-sums-3.svg)

Nothing here is specific to addition. Any operation that you can accumulate step by step works the same way. For multiplication, start both passes at 1 instead of 0 and combine with `*`. Running max and running min also work.

## Worked example

Find the length of the longest run of `[2, -1, 3, 1, -2, 4]` that sums to 4. A sliding window cannot do this, because the negative numbers mean the sum can fall when the window grows.

![Matching prefix values mark the runs that sum to 4](images/04-prefix-sums-2.svg)

| j | a[j - 1] | P[j] | need P[j] - 4 | first seen before this step | match | best |
|---|---|---|---|---|---|---|
| 1 | 2 | 2 | -2 | {0: 0} | no | 0 |
| 2 | -1 | 1 | -3 | {0: 0, 2: 1} | no | 0 |
| 3 | 3 | 4 | 0 | {0: 0, 2: 1, 1: 2} | at 0, length 3 | 3 |
| 4 | 1 | 5 | 1 | {..., 4: 3} | at 2, length 2 | 3 |
| 5 | -2 | 3 | -1 | {..., 5: 4} | no | 3 |
| 6 | 4 | 7 | 3 | {..., 3: 5} | at 5, length 1 | 3 |

The answer is 3, for `a[0..2] = 2 - 1 + 3`. Each match is a range from the stored position up to `j - 1`, and its length is `j` minus the stored position. Three matches occurred in total, which is what the counting version would return.

Keeping the first position matters. If a prefix value shows up again later, overwriting its position would make every future range that uses it shorter.

## Code

```python
from collections import defaultdict


def prefix_sums(a):
    p = [0]
    for x in a:
        p.append(p[-1] + x)
    return p                           # sum(a[l:r]) == p[r] - p[l]


def longest_with_sum(a, k):
    first = {0: 0}                     # prefix value -> earliest position
    p = best = 0
    for j, x in enumerate(a, 1):
        p += x
        if p - k in first:
            best = max(best, j - first[p - k])
        first.setdefault(p, j)         # keep the earliest, never overwrite
    return best


def count_with_sum(a, k):
    seen = defaultdict(int)            # prefix value -> how many times seen
    seen[0] = 1
    p = total = 0
    for x in a:
        p += x
        total += seen[p - k]
        seen[p] += 1
    return total


def before_and_after(a):
    n = len(a)
    before, after = [0] * n, [0] * n
    for i in range(1, n):
        before[i] = before[i - 1] + a[i - 1]
    for i in range(n - 2, -1, -1):
        after[i] = after[i + 1] + a[i + 1]
    return before, after
```

`a` is the input list and `k` is the target sum. In `prefix_sums`, `p[r] - p[l]` uses Python's half-open slice convention, so it covers `a[l]` through `a[r - 1]`.

## Cost

Building the prefix array is one pass, so O(n) time and O(n) space. After that, each range sum is O(1). The hash map versions also make one pass with O(1) average work per item, so they take O(n) time and O(n) space for the map. The two-pass version is O(n) time and O(n) space for the two output lists.

## Mistakes to watch for

- Off by one between `P` and `a`. `P` has `n + 1` entries, and the range `a[l..r]` uses `P[r + 1] - P[l]`, not `P[r] - P[l]`.
- Forgetting to seed the map with prefix 0. Then any range that starts at index 0 is missed.
- Updating the map before checking it. With `k = 0` that pairs the current prefix with itself and counts an empty range.
- Overwriting the first position in the "longest" version. Use `setdefault` or check `if p not in first`.
- Using a prefix array when the values change between queries. Every update would cost O(n) to rebuild. A Fenwick tree handles updates and range sums in O(log n).

## Variations

- Prefix XOR gives the XOR of any range the same way, because XOR undoes itself.
- Turn a yes or no property into +1 and -1 to find ranges with equal counts of two kinds of items. You then look for ranges that sum to 0.
- A 2D prefix table `P[r][c]` gives the sum of any rectangle with four lookups.
- A difference array is the reverse idea. Add `v` at `l` and subtract it at `r + 1`, then a prefix sum applies many range updates in one pass.
