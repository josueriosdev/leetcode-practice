# Templates and pattern picker

[Back to README](../README.md)


Generic skeletons for the common patterns. Names like `done`, `neighbors` and
`valid` are placeholders.

## Backtracking

```python
def solve(items):
    results, path = [], []

    def go(start):
        if done(path):
            results.append(path[:])      # copy, path keeps changing
            return
        for i in range(start, len(items)):
            if not valid(items[i]):      # prune early
                continue
            path.append(items[i])        # choose
            go(i + 1)                    # explore (pass i to reuse an item)
            path.pop()                   # undo

    go(0)
    return results
```

If the input has duplicates, sort it first, then skip repeats with
`if i > start and items[i] == items[i - 1]: continue`.
Permutations use a `used` set instead of `start`.

## Tree DFS

```python
# top-down: carry information down
def walk(node, bound):
    if not node:
        return base_case
    bound = update(bound, node)
    return combine(walk(node.left, bound), walk(node.right, bound))

# bottom-up: return information up
def walk(node):
    if not node:
        return base_case
    left, right = walk(node.left), walk(node.right)
    return combine(node, left, right)    # use a nonlocal for a global answer
```

## Tree BFS (level order)

```python
from collections import deque

q, levels = deque([root]), []
while q:
    level = []
    for _ in range(len(q)):              # exactly one level per pass
        node = q.popleft()
        level.append(node.val)
        for child in (node.left, node.right):
            if child:
                q.append(child)
    levels.append(level)
```

## Graph DFS / BFS

```python
from collections import defaultdict, deque

graph = defaultdict(list)
for a, b in edges:
    graph[a].append(b)
    graph[b].append(a)                   # drop this line if directed

seen = {start}                           # mark when you push, not when you pop
q = deque([start])
while q:
    node = q.popleft()
    for nxt in graph[node]:
        if nxt not in seen:
            seen.add(nxt)
            q.append(nxt)
```

On a grid, the neighbors are the four directions, with a bounds check.

```python
R, C = len(grid), len(grid[0])
for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    r, c = row + dr, col + dc
    if 0 <= r < R and 0 <= c < C and (r, c) not in seen:
        ...
```

DFS finds components, paths and cycles. BFS gives the fewest steps when edges
are unweighted. Cloning or copying a graph needs a dict from old node to new node.

## Multi-source BFS

Put every starting cell in the queue before the loop. Count levels to get time
or distance. Anything never reached keeps its initial state.

## Topological sort (Kahn)

```python
indegree = {n: 0 for n in nodes}
for a, b in edges:                       # a -> b
    graph[a].append(b)
    indegree[b] += 1

q = deque(n for n in nodes if indegree[n] == 0)
order = []
while q:
    n = q.popleft()
    order.append(n)
    for m in graph[n]:
        indegree[m] -= 1
        if indegree[m] == 0:
            q.append(m)
# len(order) < len(nodes) means there is a cycle
```

## Union-Find

```python
parent = list(range(n))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]    # path compression
        x = parent[x]
    return x

def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False                     # already connected
    parent[ra] = rb
    return True
```

Good for "are these connected" and "group these" when pairs arrive one at a
time. Add union by size for near O(1).

## Dijkstra

```python
import heapq

dist = {start: 0}
heap = [(0, start)]
while heap:
    d, node = heapq.heappop(heap)
    if d > dist.get(node, float("inf")):
        continue                         # stale entry
    for nxt, w in graph[node]:
        nd = d + w
        if nd < dist.get(nxt, float("inf")):
            dist[nxt] = nd
            heapq.heappush(heap, (nd, nxt))
```

Needs non-negative weights.

## Binary search

```python
lo, hi = 0, len(a) - 1                   # or the range of possible answers
while lo < hi:
    mid = (lo + hi) // 2
    if ok(mid):
        hi = mid                         # answer is mid or smaller
    else:
        lo = mid + 1
return lo
```

## Sliding window

```python
left = 0
for right, x in enumerate(a):
    add(x)
    while window_is_bad():
        remove(a[left])
        left += 1
    best = max(best, right - left + 1)
```

## Memoized recursion (DP)

```python
from functools import cache

@cache
def f(i, j):
    if base_case(i, j):
        return value
    return best_of(f(i + 1, j), f(i, j + 1))
```

Define the state first (what two or three numbers fully describe a
sub-problem), then the transition, then the base case.

## Heap / top-k

```python
import heapq
heap = []
for x in items:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)              # heap[0] is the kth largest
```

## Which pattern?

| The question says | Think |
|---|---|
| all subsets, permutations, combinations | backtracking |
| connected, grouped, merge | union-find or DFS |
| order, dependencies, prerequisites | topological sort |
| fewest steps, unweighted | BFS |
| cheapest or fastest, weighted | Dijkstra |
| validate, ancestor, depth, path in a tree | tree DFS |
| by level, left to right | tree BFS |
| sorted, or "minimum value that works" | binary search |
| longest or shortest subarray or substring | sliding window |
