# 347. Top K Frequent Elements

## 2026-12-11

**Main DSA:** Heap, with a dictionary as a frequency lookup table.

**My approach:** First, go through the list and use a dictionary to keep track of each number and its frequency (`freq[num] += 1`). Then push every (negative frequency, number) pair into a heap (`heapq.heappush(heap, (-value, key))`). A heap works well for top K, because popping gives the most frequent one first. Pop K times (`count, key = heapq.heappop(heap)`), add each number to a list, and return it.

**What I used:** `defaultdict(int)` for the frequencies, `heapq` with negative frequencies so the largest comes out first, tuples in the heap, and a result list.

**Key code:**
```python
freq = defaultdict(int)
for num in nums:
    freq[num] += 1

heap = []
for key, value in freq.items():
    heapq.heappush(heap, (-value, key))

for _ in range(k):
    count, key = heapq.heappop(heap)
    retlist.append(key)
```

**Time and space:** O(n log n) time, because every unique number gets pushed into the heap at O(log n) each, then K pops. O(n) space, because every number could have a frequency of one, so the frequency table and the heap could both hold n items.

### Extra: how I got there (optional)

- I asked: How do I use a heap, add to it, and what is the time? You said: `heapq.heappush` and `heapq.heappop` are O(log n), `h[0]` is O(1), `heapify` is O(n). Python only has a min-heap.
- I asked: How do I make a list a heap but turn everything negative? You said: `h = [-x for x in nums]`, then `heapq.heapify(h)` on its own line, and negate going in and coming out.
- I asked: How do I get the key and value out of a dictionary? You said: `for key, value in d.items()`.
- I asked: How do I add a tuple to a heap? You said: `heapq.heappush(h, (priority, item))`. Tuples compare by the first item.
- Bug: `ModuleNotFoundError` from a typo, `collecitons`.
- Bug: `ImportError` from `defaultDict`. The real name is all lowercase, `defaultdict`.
- I asked: Is it the imports? You said: yes. `heapq` is its own module, not part of `collections`, so it needs its own `import heapq`.
  ```python
  from collections import defaultdict
  import heapq
  ```
- Bug: `heapq.heappop()` was missing the heap argument.
