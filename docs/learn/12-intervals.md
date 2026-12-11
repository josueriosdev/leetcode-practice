# Intervals

[Back to the guide](README.md)

Interval problems give you ranges such as `[start, end]` and ask how they overlap. Sorting by start puts intervals that can overlap next to each other, so one pass can merge them. A sweep line turns each interval into a +1 event at its start and a -1 event at its end, which tells you how many intervals cover any moment.

## How it works

### The overlap test

Two closed intervals `[a, b]` and `[c, d]` overlap exactly when `a <= d` and `c <= b`. In words, each one starts before the other ends. It is easier to remember the opposite. They are apart only when one ends before the other starts.

![Overlapping, touching and separate interval pairs](images/12-intervals-1.svg)

Before writing any code, decide what touching means. With closed intervals, `[1, 4]` and `[4, 7]` share the point 4 and count as overlapping. With half-open intervals such as `[1, 4)`, which is common for times and bookings, the first one is over before the second begins, so they do not overlap. This one decision changes `<=` to `<` in the merge, and it changes the tie order in a sweep.

### Sort by start, then merge

Sort the intervals by start. Then walk through them, keeping a list of merged blocks. For each interval, compare its start with the end of the last block.

- If it starts at or before that end, it overlaps the block, so extend the block's end to `max(block end, interval end)`.
- Otherwise it starts after the block ends, so it begins a new block.

Sorting is what makes one pass enough. Once an interval starts after the current block's end, every later interval starts even later, so none of them can reach back to the current block. That block is final and you never look at it again. The `max` is needed because a short interval can sit entirely inside the block, and taking its end would shrink the block.

### Sweep line with +1 and -1 events

To count how many intervals are active at each moment, split every interval into two events, `(start, +1)` and `(end, -1)`. Sort all events by time and walk through them with a running total. The total after each event is the number of intervals active right after that moment, and its largest value is the most intervals that overlap at once.

![Sweep line events and the active count over time](images/12-intervals-3.svg)

When an end and a start share a time, the order matters. For half-open intervals, process the -1 first, because the interval ending at that time is already over. Sorting `(time, delta)` tuples does this for free, since -1 sorts before +1. For closed intervals, the two do overlap at that point, so process the +1 first, for example by sorting on `(time, -delta)`.

The sweep works because the count only changes at event times. Between two consecutive events nothing starts or ends, so checking the count right after each event covers every moment.

| Time | Events | Active after |
|---|---|---|
| 1 | +1 | 1 |
| 2 | +1 | 2 |
| 4 | -1, then +1 | 2 |
| 5 | +1 | 3 |
| 6 | -1 | 2 |
| 7 | -1 | 1 |
| 8 | -1 | 0 |

The most intervals active at once is 3, during `[5, 6)`.

## Worked example

Merge the closed intervals `[6, 8], [1, 4], [2, 3], [9, 10], [4, 5]`. Sorted by start, they are `[1, 4], [2, 3], [4, 5], [6, 8], [9, 10]`.

![Sorted intervals and the merged result on a number line](images/12-intervals-2.svg)

| Step | Interval | Last block | Check | Blocks after |
|---|---|---|---|---|
| 1 | [1, 4] | none | | [1, 4] |
| 2 | [2, 3] | [1, 4] | 2 ≤ 4, end stays max(4, 3) = 4 | [1, 4] |
| 3 | [4, 5] | [1, 4] | 4 ≤ 4, end becomes 5 | [1, 5] |
| 4 | [6, 8] | [1, 5] | 6 > 5, new block | [1, 5], [6, 8] |
| 5 | [9, 10] | [6, 8] | 9 > 8, new block | [1, 5], [6, 8], [9, 10] |

Step 2 shows why the `max` matters. Writing `end = 3` there would shrink the block to `[1, 3]`, and step 3 would then wrongly start a new block at 4. Step 3 shows the closed-interval choice, since `[4, 5]` only touches `[1, 4]` and still joins it.

## Code

```python
def overlaps(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def merge(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def max_overlap(intervals):
    events = []
    for start, end in intervals:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()
    active = best = 0
    for _, delta in events:
        active += delta
        best = max(best, active)
    return best
```

`intervals` is a list of `[start, end]` pairs. `overlaps` and `merge` treat them as closed, and `max_overlap` treats them as half-open.

## Cost

| Technique | Time | Space | Why |
|---|---|---|---|
| Overlap test | O(1) | O(1) | Two comparisons |
| Merge | O(n log n) | O(n) | The sort dominates, and the pass is O(n) |
| Sweep line | O(n log n) | O(n) | 2n events to sort, then one pass |

If the coordinates are small integers, you can skip sorting the events. Add +1 and -1 into an array indexed by time (a difference array) and take a running sum, which costs O(n + range).

## Mistakes to watch for

- Not sorting, or sorting by end, before merging. The one-pass argument only holds when intervals arrive in order of start.
- Setting the block end to the new interval's end instead of the larger of the two. A contained interval then shrinks the block.
- Never deciding whether touching intervals overlap. The answer changes `<=` to `<` in the merge and flips the tie order in the sweep.
- Appending the input pair itself to the result and then changing its end. That edits the caller's data, so append a new list.
- Returning the running total at the end of a sweep instead of the largest total seen. After every interval has ended, the total is always 0.

## Variations

- Inserting a new interval into a sorted list of non-overlapping intervals in three phases (before, overlapping, after).
- Intersecting two sorted interval lists with two pointers, always advancing the one that ends first.
- Finding the free gaps between busy intervals by merging them and reading the spaces between blocks.
- A difference array when the coordinates are small integers.
- The fewest points that touch every interval, by sorting on end and placing a point at each uncovered interval's end.
- Keeping the starts and ends in two separate sorted lists and walking them with two pointers, which gives the same count as the sweep.
