# 56. Merge Intervals

## 2026-12-11

**Main DSA:** Sorting, then building a merged list.

**My approach:** First sort the intervals. Start `merged` with a copy of the first interval. Go through each start and end, and compare the start with the previous end in `merged`. If they overlap, merge them by setting the end to whichever end is bigger. If not, append the start and end to `merged` as a new interval. Return `merged`.

**What I used:** Sort, a `merged` list, and `max` for the end. I copy the first interval because without `.copy()`, `merged` would point to the same list as the original, and changing its end would change the input too.

**Time and space:** O(n log n) time because of the sort. O(n) space, because `merged` can hold up to n intervals.
