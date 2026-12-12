# 56. Merge Intervals

## 2026-12-11

**Main DSA:** Sorting, then building a merged list.

**My approach:** First sort the intervals (`intervals.sort(key=lambda x: x[0])`). Start `merged` with a copy of the first interval (`[intervals[0].copy()]`). Go through each start and end, and compare the start with the previous end in `merged` (`start <= merged[-1][1]`). If they overlap, merge them by setting the end to whichever end is bigger (`max(merged[-1][1], end)`). If not, append the start and end to `merged` as a new interval (`merged.append([start, end])`). Return `merged`.

**What I used:** Sort, a `merged` list, and `max` for the end. I copy the first interval because without `.copy()`, `merged` would point to the same list as the original, and changing its end would change the input too.

**Key code:**
```python
intervals.sort(key=lambda x: x[0])
merged = [intervals[0].copy()]
for start, end in intervals:
    if start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)
    else:
        merged.append([start, end])
```

**Time and space:** O(n log n) time because of the sort. O(n) space, because `merged` can hold up to n intervals.
