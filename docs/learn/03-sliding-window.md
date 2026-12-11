# Sliding window

[Back to the guide](README.md)

A sliding window is a contiguous stretch of an array or string, tracked by a left edge and a right edge that only move forward. Instead of recomputing each subarray from scratch, you update a running summary as one item enters on the right and one leaves on the left. That turns "check every subarray", which is O(n^2) or worse, into O(n).

## How it works

The window is the range `a[lo..hi]`. You keep a small summary of what is inside it, such as a sum, a count of each value, or the number of distinct items. When `hi` moves right, you add the new item to the summary. When `lo` moves right, you remove the old one. Each update is O(1), so the summary is always ready without rescanning the window.

### Fixed size

When the window must hold exactly `k` items, every step adds one item and removes one. Build the first window, then slide it one position at a time.

![A window of size 3 sliding one step at a time](images/03-sliding-window-1.svg)

The sum of the next window is the old sum, minus the item that left, plus the item that entered. Each slide costs two operations, no matter how big `k` is.

### Variable size with a condition

When the task asks for the longest or shortest window that satisfies a condition, the window grows and shrinks. Move `hi` forward one step at a time. After each step, move `lo` forward while the window is in the wrong state.

- For the longest valid window, shrink while the window is invalid, then record its length. The window is as long as it can be for this `hi`.
- For the shortest valid window, shrink while the window is still valid, and record the length before each shrink.

This only works when the condition is monotonic. For the longest window, every window inside a valid window must also be valid. For the shortest window, every window that contains a valid window must also be valid. For sums, that means no negative numbers. With negatives, adding an item can lower the sum, so the window cannot tell which way to move. Use prefix sums in that case.

### Counts inside the window

Some conditions depend on what the window contains, such as "at most k distinct letters" or "no letter twice". Keep a dict from item to how many times it is in the window. Increase the count when an item enters. Decrease it when an item leaves, and delete the key when its count reaches zero, so `len(counts)` is always the number of distinct items.

![Counts dict changing as the window grows and shrinks](images/03-sliding-window-3.svg)

In the picture, the window may hold at most 2 distinct letters. Adding `c` at `hi = 3` makes 3 keys, so `lo` moves right. Each `a` that leaves lowers its count, and when it hits zero the key is deleted. Then 2 keys remain and the window is valid again. The step at `hi = 4` is skipped in the picture because the window simply grows.

## Worked example

Find the length of the shortest run of `[2, 1, 5, 2, 3, 2]` whose sum is at least 7. All values are positive, so a variable window works.

![Each row shows the window after one step of hi](images/03-sliding-window-2.svg)

| hi | add | sum | shrinking | window after | best |
|---|---|---|---|---|---|
| 0 | 2 | 2 | none, 2 is below 7 | [0, 0] | none |
| 1 | 1 | 3 | none | [0, 1] | none |
| 2 | 5 | 8 | record 3, drop a[0] = 2, sum is 6 | [1, 2] | 3 |
| 3 | 2 | 8 | record 3, drop 1 (sum 7), record 2, drop 5 (sum 2) | [3, 3] | 2 |
| 4 | 3 | 5 | none | [3, 4] | 2 |
| 5 | 2 | 7 | record 3, drop 2, sum is 5 | [4, 5] | 2 |

The answer is 2, from `[5, 2]` at indices 2 and 3.

This never misses a shorter answer. For any `hi`, the loop moves `lo` as far right as it can while the sum stays at least 7, so it finds the shortest valid window that ends at `hi`. Once a value is dropped from the left, it never needs to come back. A window starting further left and ending later would only be longer.

## Code

```python
from collections import defaultdict


def max_fixed_window(a, k):
    s = sum(a[:k])
    best = s
    for r in range(k, len(a)):
        s += a[r] - a[r - k]           # one in on the right, one out on the left
        best = max(best, s)
    return best


def shortest_at_least(a, target):      # a must have no negative numbers
    best = float("inf")
    s = lo = 0
    for hi, x in enumerate(a):
        s += x
        while s >= target:             # valid, so record it, then try smaller
            best = min(best, hi - lo + 1)
            s -= a[lo]
            lo += 1
    return 0 if best == float("inf") else best


def longest_at_most_k_distinct(s, k):
    counts = defaultdict(int)
    best = lo = 0
    for hi, ch in enumerate(s):
        counts[ch] += 1
        while len(counts) > k:         # broken, so shrink until valid again
            counts[s[lo]] -= 1
            if counts[s[lo]] == 0:
                del counts[s[lo]]
            lo += 1
        best = max(best, hi - lo + 1)
    return best
```

`a` or `s` is the input, `k` is the window size or the allowed number of distinct items, and `target` is the sum the window must reach.

## Cost

`hi` moves forward n times. `lo` also only moves forward, so across the whole run the inner `while` loop executes at most n times in total, not n times per step. That makes the time O(n) even though the code has a nested loop. The space is O(1) for a sum, and O(k) or O(size of the alphabet) for a counts dict.

## Mistakes to watch for

- Computing the length as `hi - lo` instead of `hi - lo + 1`. Both edges are inside the window.
- Recording the answer in the wrong place. For the longest window, record after the shrink loop. For the shortest, record inside it, before `lo` moves.
- Using `if` instead of `while` to shrink. One step left may not be enough to make the window valid again.
- Leaving zero counts in the dict, which makes `len(counts)` overcount the distinct items.
- Using a variable window on data with negative numbers, where growing the window can lower the sum.

## Variations

- To count windows instead of finding the best one, note that each valid window ending at `hi` adds `hi - lo + 1` new subarrays when the condition is "at most".
- "Exactly k" often equals "at most k" minus "at most k - 1", which turns a hard condition into two easy windows.
- To find every place where a window holds the same letters as a pattern, use a fixed window of the pattern's length and compare count dicts.
- The window can track any summary that supports add and remove, such as a sum, a product of positives, or a count of items that break a rule.
