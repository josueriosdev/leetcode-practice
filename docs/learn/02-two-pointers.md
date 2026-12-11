# Two pointers

[Back to the guide](README.md)

Two pointers means walking two indices through a sequence at once, where each step moves one of them according to a simple rule. Because no pointer ever moves backward, the whole walk takes O(n) steps. It replaces the O(n^2) "try every pair" loop, and it often works in place with O(1) extra memory.

## How it works

There are three common shapes. They differ in where the pointers start and what each one means.

### Opposite ends

Put `lo` at the start and `hi` at the end of a sorted array, and move them toward each other. To find a pair with a given sum, add `a[lo] + a[hi]` and compare it with the target. If the sum is too small, the only way to make it bigger is to replace `a[lo]` with something larger, so `lo` moves right. If it is too big, `hi` moves left. The loop stops when they meet.

![Opposite-ends pointers and the move rule](images/02-two-pointers-1.svg)

Why can we throw a value away for good? Suppose `a[lo] + a[hi]` is too big. Every other partner for `a[hi]` that is still in range sits at or right of `lo`, so it is at least `a[lo]`. All of those sums are too big as well. So `a[hi]` cannot be in any answer, and dropping it loses nothing. The same argument, mirrored, covers moving `lo`. The worked example below shows this on a grid of every pair.

The same shape checks whether a string reads the same backward, reverses an array in place, and compares items from both ends.

### Same direction (slow and fast)

Both pointers start at the left. `fast` reads every item, and `slow` marks where the next item worth keeping should be written. Everything left of `slow` is the finished output. To remove duplicates from a sorted array in place, `fast` copies a value to `slow` only when it differs from the last value kept.

![Slow and fast pointers removing duplicates](images/02-two-pointers-2.svg)

This is correct because `slow` never passes `fast`, so a write never destroys a value that has not been read yet.

On a linked list, "slow and fast" usually means speed. `slow` moves one node per step and `fast` moves two. When `fast` reaches the end, `slow` is at the middle. If the list has a cycle, `fast` laps `slow` and they meet inside the cycle, because the gap between them shrinks by one node on every step.

### Partitioning

Partitioning reorders an array so that items that pass a test come before items that fail it. `w` marks the end of the passing region and `r` scans. When `a[r]` passes, swap it with `a[w]` and move `w` forward. At every moment the array is split into three regions, passing `[0, w)`, failing `[w, r)` and unread `[r, n)`.

![Partition regions during the scan](images/02-two-pointers-3.svg)

The swap keeps both regions intact. `a[w]` is the first failing item (or `r` itself when no failing items exist yet), so swapping it to position `r` keeps the failing region packed, and the new passing item extends the passing region by one.

## Worked example

Find two values in the sorted array `[1, 3, 4, 6, 8, 11]` that add up to 10.

![Each step moves one pointer and rules out one value](images/02-two-pointers-4.svg)

| step | lo | hi | a[lo] + a[hi] | move |
|---|---|---|---|---|
| 1 | 0 | 5 | 1 + 11 = 12 | too big, so hi moves to 4 |
| 2 | 0 | 4 | 1 + 8 = 9 | too small, so lo moves to 1 |
| 3 | 1 | 4 | 3 + 8 = 11 | too big, so hi moves to 3 |
| 4 | 1 | 3 | 3 + 6 = 9 | too small, so lo moves to 2 |
| 5 | 2 | 3 | 4 + 6 = 10 | found, return (2, 3) |

The grid below holds every possible pair sum. Each move removes a full row or column, which is the picture behind the "why can we throw a value away" argument. Only five of the fifteen sums are ever computed, and the answer is never removed.

![Pair sums grid with rows and columns ruled out](images/02-two-pointers-5.svg)

## Code

```python
def pair_with_sum(a, target):          # a must be sorted
    lo, hi = 0, len(a) - 1
    while lo < hi:
        s = a[lo] + a[hi]
        if s == target:
            return lo, hi
        if s < target:
            lo += 1                    # need a bigger sum
        else:
            hi -= 1                    # need a smaller sum
    return None


def dedupe_sorted(a):                  # in place, returns the new length
    slow = 0                           # next slot to write
    for fast in range(len(a)):         # next item to read
        if slow == 0 or a[fast] != a[slow - 1]:
            a[slow] = a[fast]
            slow += 1
    return slow


def partition(a, keep):                # moves items where keep(x) is True to the front
    w = 0
    for r in range(len(a)):
        if keep(a[r]):
            a[w], a[r] = a[r], a[w]
            w += 1
    return w                           # a[:w] kept, a[w:] the rest
```

`a` is the list, `target` is the sum you want, and `keep` is any function that returns True for items that belong at the front, such as `lambda x: x % 2 == 0`.

## Cost

Each pointer only moves forward (or only backward for `hi`), and each one crosses the array at most once, so every function runs in O(n) time. They use a few integer variables and edit the list in place, so the extra space is O(1). If the input is not sorted and the method needs it sorted, sorting first costs O(n log n), which then dominates.

## Mistakes to watch for

- Using opposite ends on unsorted input. The "move lo to get a bigger sum" rule only holds when the array is sorted.
- Writing `while lo <= hi` for a pair search. When `lo == hi` the pair would use the same element twice.
- In slow and fast, comparing `a[fast]` with `a[fast - 1]` instead of the last kept value `a[slow - 1]`. It happens to work for plain deduplication but breaks variants such as "keep at most two copies".
- On a linked list, checking `fast.next.next` without first checking `fast` and `fast.next`, which crashes at the end of the list.
- Forgetting to skip equal values after a match when the task wants every distinct pair, which reports the same pair more than once.

## Variations

- To keep at most k copies of each value, compare `a[fast]` with `a[slow - k]`.
- A three-way partition around a pivot value (less, equal, greater) uses three pointers in one pass.
- To merge two sorted arrays, run one pointer in each array and always take the smaller head.
- To check whether one string is a subsequence of another, move a pointer in the short string only when the characters match.
