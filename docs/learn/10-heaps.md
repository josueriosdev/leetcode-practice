# Heaps

[Back to the guide](README.md)

A heap is a complete binary tree stored in a plain array, arranged so that every parent is no larger than its children. That one rule puts the smallest item at index 0, where you can read it in O(1), and lets you add or remove items in O(log n). Use a heap whenever you keep asking for the smallest or largest item of a collection that keeps changing.

## How it works

### The array layout

A heap fills its tree level by level, left to right, so the tree has no gaps and fits in an array. The node at index `i` has children at `2i + 1` and `2i + 2`, and its parent is at `(i - 1) // 2`. No pointers are needed.

![Min-heap shown as a tree and as its array](images/10-heaps-1.svg)

The heap rule only compares parents with children. Siblings and cousins can be in any order, which is why the array is not sorted and why `heap[-1]` is not the largest value.

### Push and pop

To push, append the new item at the end of the array and swap it with its parent while it is smaller than the parent. Each swap fixes the rule between those two nodes, and the rest of the tree was already fine, so when the item stops moving the whole heap is valid again.

![Pushing 1 into the heap with sift-up](images/10-heaps-2.svg)

To pop the smallest, take the root, move the last item into the root's place, and swap it down with its smaller child while it is larger than that child. Swapping with the smaller child matters, because that child becomes the parent of the other one and must not be larger than it.

A complete tree with n nodes is about log n levels tall, and each push or pop moves an item along one path, so both cost O(log n). Building a heap from an existing list with `heapify` costs only O(n), because most nodes sit near the bottom and move very little.

### Using heapq

Python's `heapq` module works on a normal list and keeps it as a min-heap.

| Call | What it does | Cost |
|---|---|---|
| `heapq.heappush(h, x)` | Add `x` | O(log n) |
| `heapq.heappop(h)` | Remove and return the smallest | O(log n) |
| `h[0]` | Read the smallest without removing it | O(1) |
| `heapq.heapify(h)` | Turn a list into a heap in place | O(n) |
| `heapq.heapreplace(h, x)` | Pop the smallest, then push `x`, in one step | O(log n) |
| `heapq.heappushpop(h, x)` | Push `x`, then pop the smallest, in one step | O(log n) |

For a max-heap, push `-x` and negate again when you read. For items with a priority, push tuples like `(priority, tiebreak, item)`. Tuples compare element by element, so if two priorities tie, Python compares the next field. A unique counter as the tiebreak keeps Python from ever comparing the items themselves, which fails for objects like dictionaries or custom nodes.

### Top k by keeping a heap of size k

To keep the k largest values from a stream, keep a min-heap that never holds more than k items. Its root is the smallest of the values you kept, so it is the k-th largest seen so far. A new value deserves a place only if it beats that root, and then it replaces the root. A min-heap may seem backwards for the largest values, but you need fast access to the weakest kept value because that is the one you evict. For the k smallest values, flip everything and keep a max-heap of size k.

The worked example below runs this on six values.

### Merging k sorted streams

To merge k sorted arrays (or files, or iterators) into one sorted output, push the first item of each one into a heap together with the index of its stream. Then repeatedly pop the smallest, output it, and push the next item from the same stream. The heap always holds exactly one item from each stream that still has items, namely its current head.

![Merging three sorted arrays with a heap of heads](images/10-heaps-4.svg)

This is correct because each stream is sorted, so the smallest remaining item overall must be the head of some stream, and the heap holds every head. The heap never holds more than k items, so each step costs O(log k).

### Two heaps for a running median

To report the median after each new number, split the numbers seen so far into a low half and a high half. Keep the low half in a max-heap (as negated values) and the high half in a min-heap. Maintain two rules. Every value in low is at most every value in high, and low holds the same number of values as high or exactly one more. With those rules, the median is the top of low when the count is odd, and the average of the two tops when it is even.

![Low half in a max-heap and high half in a min-heap](images/10-heaps-5.svg)

To add `x`, push it into low, then move low's largest value into high. That move guarantees the ordering rule, because whatever crosses over is the largest of low. If high now has more values than low, move high's smallest back to low. Both rules hold again, and each add costs a few heap operations, so O(log n).

| Add | low (max-heap) | high (min-heap) | Median |
|---|---|---|---|
| 5 | 5 | | 5 |
| 15 | 5 | 15 | 10 |
| 1 | 1, 5 | 15 | 5 |
| 3 | 1, 3 | 5, 15 | 4 |
| 8 | 1, 3, 5 | 8, 15 | 5 |

### Lazy deletion

A heap cannot remove an arbitrary item quickly, because finding it takes O(n). Lazy deletion skips the search. When an item should be removed, you record its id in a set and leave it in the heap. Before every read of the top, you pop and discard items whose ids are in that set.

![Lazy deletion marking an item and cleaning it at the top](images/10-heaps-6.svg)

This is correct because a removed item can only cause a wrong answer when it is the top. Items buried lower are never read, so it does not matter that they are still there. Each item is pushed once and popped at most once, so the total cost stays O(log n) per operation on average. Keep your own count of live items, because `len(heap)` includes the ones marked as removed.

## Worked example

Keep the 3 largest values of `5, 1, 8, 3, 9, 2`.

![Top 3 with a min-heap of size 3, step by step](images/10-heaps-3.svg)

The first three values go straight in because the heap has room. When 3 arrives, the heap is full and its root is 1, the weakest kept value. 3 beats it, so 3 replaces the root. When 9 arrives it beats the new root 3 and replaces it, and the heap reorders itself to put 5 on top. When 2 arrives it does not beat 5, so it can never be among the 3 largest and is skipped. The heap ends with 5, 8 and 9, and the root 5 is the 3rd largest value.

## Code

```python
import heapq
from itertools import count


def top_k_largest(values, k):
    heap = []
    for v in values:
        if len(heap) < k:
            heapq.heappush(heap, v)
        elif v > heap[0]:
            heapq.heapreplace(heap, v)
    return sorted(heap, reverse=True)


def merge_sorted(streams):
    heap = []
    for sid, stream in enumerate(streams):
        it = iter(stream)
        first = next(it, None)
        if first is not None:
            heap.append((first, sid, it))
    heapq.heapify(heap)
    out = []
    while heap:
        value, sid, it = heap[0]
        out.append(value)
        nxt = next(it, None)
        if nxt is None:
            heapq.heappop(heap)
        else:
            heapq.heapreplace(heap, (nxt, sid, it))
    return out


class RunningMedian:
    def __init__(self):
        self.low = []
        self.high = []

    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


class LazyMinHeap:
    def __init__(self):
        self.heap = []
        self.removed = set()
        self.ids = count()
        self.size = 0

    def push(self, priority):
        item_id = next(self.ids)
        heapq.heappush(self.heap, (priority, item_id))
        self.size += 1
        return item_id

    def remove(self, item_id):
        self.removed.add(item_id)
        self.size -= 1

    def _clean(self):
        while self.heap and self.heap[0][1] in self.removed:
            self.removed.discard(heapq.heappop(self.heap)[1])

    def peek(self):
        self._clean()
        return self.heap[0][0]

    def pop(self):
        self._clean()
        self.size -= 1
        return heapq.heappop(self.heap)[0]
```

`values` is any iterable of comparable items, `k` is how many to keep, `streams` is a list of sorted iterables (none containing `None`), and `item_id` is the handle `push` returns for later removal.

## Cost

| Technique | Time | Space | Why |
|---|---|---|---|
| Push, pop | O(log n) | | One path from root to leaf |
| Peek | O(1) | | The answer is at index 0 |
| `heapify` | O(n) | O(1) extra | Most nodes are near the bottom and sift only a little |
| Top k of n values | O(n log k) | O(k) | Each value costs at most one operation on a heap of size k |
| Merge k streams, N items total | O(N log k) | O(k) plus output | Each item is pushed and popped once on a heap of size k |
| Running median | O(log n) per add, O(1) per median | O(n) | A constant number of heap operations per add |
| Lazy deletion | O(log n) average per operation | Up to all items ever pushed | Each item is pushed once and popped once, marked or not |

## Mistakes to watch for

- Using a max-heap to find the k largest. You then have to hold all n values. A min-heap of size k holds only what you need.
- Pushing `(priority, item)` where `item` is a dictionary, list of mixed types, or custom object. When two priorities tie, Python compares the items and can raise `TypeError`. Add a counter as the second field.
- Forgetting to negate back when reading a max-heap built from negated values.
- Assuming the heap list is sorted, or that `heap[-1]` is the largest. Only `heap[0]` is guaranteed.
- With lazy deletion, reading `heap[0]` without cleaning first, or using `len(heap)` as the number of live items.

## Variations

- The k smallest values with a max-heap of size k, using negated values.
- Scheduling, where you always run the task with the earliest deadline or lowest cost next.
- Shortest paths in a weighted graph, which repeatedly pop the closest unsettled node from a min-heap.
- A sliding window median, which combines the two-heap median with lazy deletion for values leaving the window.
- `heapq.merge`, which merges sorted iterables lazily with the same idea.
- `heapq.nlargest` and `heapq.nsmallest`, which implement the size-k heap for you.
