# Union-Find

[Back to the guide](README.md)

Union-find (also called a disjoint set union, or DSU) keeps track of items split into groups that only ever merge. It answers two questions, "are these two items in the same group?" and "merge these two groups", each in nearly constant time. It shines when connections arrive one at a time and you need to know about groups as they form.

## How it works

### The parent array

Each group is stored as a tree, and each item points to a parent in its tree. The root of the tree points to itself and acts as the group's name. A single list, `parent`, holds the whole forest. At the start every item is its own group, so `parent[i] == i` for every `i`.

![A parent array and the forest it describes](images/16-union-find-1.svg)

`find(x)` follows parent pointers from `x` until it reaches a node that points to itself, and returns that root. Two items are in the same group exactly when `find` returns the same root for both.

`union(a, b)` finds both roots. If they are the same, the items are already grouped and nothing changes. Otherwise, it points one root at the other, which merges the two trees into one.

### Path compression

Without any care, trees can grow into long chains, and `find` would walk the whole chain every time. Path compression fixes this during `find`. Once you know the root, go back along the path you walked and point every node on it straight at the root. The answer for those nodes does not change, since they were all in the root's group anyway, but the next `find` on any of them takes one step.

![A chain before and after path compression](images/16-union-find-2.svg)

### Union by size (or rank)

When merging, always attach the smaller tree under the root of the larger one. Every node in the attached tree moves one step farther from its root. Moving the smaller tree means fewer nodes get deeper, and the tree height grows only when needed.

![Attaching the smaller tree keeps the result shallow](images/16-union-find-3.svg)

There is a neat argument for why this keeps trees short. A node only gets deeper when its tree is the smaller one, so the group it belongs to at least doubles in size each time. A group of n items can double at most log2(n) times, so no node is ever more than log2(n) steps from its root. Union by rank uses an upper bound on height instead of size, and works the same way.

With both path compression and union by size, a sequence of operations costs O(α(n)) each on average. α is the inverse Ackermann function, which stays at most 4 for any input size you could ever store, so treat it as constant.

### Detecting a redundant edge

Feed the edges of an undirected graph to `union` one at a time. If `union(a, b)` finds that `a` and `b` already share a root, there was already a path between them, and this edge closes a loop. That edge is redundant, because removing it leaves every node just as connected. The same check tells you whether a graph is a tree (no edge was redundant and everything ends in one group).

### Grouping items that share something

When items should be in the same group if they share any attribute (a tag, an address, a keyword), you do not need to compare every pair. Keep a dictionary from each attribute to the first item that had it. For each item and each of its attributes, if the attribute was seen before, union the item with that first owner. Otherwise, record the item as the owner. Sharing is transitive through the unions, so if A shares a tag with B and B shares a different tag with C, all three end up together. At the end, group items by `find(item)`.

## Worked example

Six items, 0 to 5, receive the unions (0, 1), (2, 3), (3, 1), (4, 5), and (1, 2), in that order. Ties in size attach the second root under the first.

![Union-find forest after each operation](images/16-union-find-4.svg)

| Step | Operation | Roots found | Action | parent after | size of root |
| --- | --- | --- | --- | --- | --- |
| 0 | start | | | [0, 1, 2, 3, 4, 5] | all 1 |
| 1 | union(0, 1) | 0 and 1 | tie, 1 goes under 0 | [0, 0, 2, 3, 4, 5] | size[0] = 2 |
| 2 | union(2, 3) | 2 and 3 | tie, 3 goes under 2 | [0, 0, 2, 2, 4, 5] | size[2] = 2 |
| 3 | union(3, 1) | 2 and 0 | tie, 0 goes under 2 | [2, 0, 2, 2, 4, 5] | size[2] = 4 |
| 4 | union(4, 5) | 4 and 5 | tie, 5 goes under 4 | [2, 0, 2, 2, 4, 4] | size[4] = 2 |
| 5 | union(1, 2) | 2 and 2 | same root, redundant | [2, 2, 2, 2, 4, 4] | unchanged |

In step 3, `find(3)` returns 2 and `find(1)` walks 1 to 0 and returns 0. The roots differ, so the trees merge. In step 5, `find(1)` walks 1 to 0 to 2, and path compression re-points 1 straight at 2 on the way. Then `find(2)` is 2, the roots match, and `union` returns `False`. The edge (1, 2) is redundant. Two groups remain, {0, 1, 2, 3} and {4, 5}.

## Code

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True


def group_by_shared_key(items):
    uf = UnionFind(len(items))
    first_owner = {}
    for i, keys in enumerate(items):
        for key in keys:
            if key in first_owner:
                uf.union(i, first_owner[key])
            else:
                first_owner[key] = i
    groups = {}
    for i in range(len(items)):
        groups.setdefault(uf.find(i), []).append(i)
    return list(groups.values())


uf = UnionFind(6)
for a, b in [(0, 1), (2, 3), (3, 1), (4, 5), (1, 2)]:
    print((a, b), uf.union(a, b), uf.parent)
print(group_by_shared_key([{"tea", "milk"}, {"coffee"}, {"milk", "sugar"}, {"juice"}, {"sugar", "coffee"}]))
```

`n` is the number of items (numbered `0` to `n - 1`), `union` returns `False` when the two items were already grouped, `groups` counts how many groups remain, and each entry of `items` is the set of keys one item has.

If your items are strings or tuples rather than numbers, map each one to an index first with a dictionary, or store `parent` and `size` as dictionaries and add an item the first time you see it.

## Cost

With path compression and union by size, `find` and `union` run in O(α(n)) amortized time, which is effectively constant. A batch of m operations on n items costs O(n + m α(n)). Space is O(n) for the two lists.

With only one of the two optimizations, operations are O(log n) amortized. With neither, a bad order of unions builds a chain and each `find` is O(n).

`group_by_shared_key` makes one union per (item, key) pair, so it runs in about O(K) time where K is the total number of keys across all items, plus O(n) to collect the groups.

## Mistakes to watch for

- Comparing `parent[a] == parent[b]` instead of `find(a) == find(b)`. Two items can be in the same tree with different direct parents, like 1 and 3 in step 4 above.
- Linking the items instead of their roots, as in `parent[a] = b`. That cuts `a` off from its old tree and can split a group apart. Always link `parent[root_a] = root_b`.
- Writing a recursive `find` without union by size on a large input. Before compression kicks in, a chain can be thousands of nodes deep and hit Python's recursion limit.
- Grouping by `parent[i]` at the end instead of `find(i)`. Some nodes may not have been compressed yet and still point to a non-root.
- Comparing every pair of items to see if they share a key. That is O(n²). Map each key to its first owner instead.

## Variations

- Count connected components by starting at n and subtracting one on each successful union.
- Kruskal's minimum spanning tree algorithm uses union-find to skip edges that would form a loop.
- Track extra data per root, such as group size, minimum element, or sum, and combine it inside `union`.
- Weighted union-find stores an offset from each node to its parent, which answers questions like "how much heavier is A than B" when you only know pairwise ratios or differences.
- On a grid, number each cell `r * cols + c` to use a flat parent list, and union neighboring cells as they open up.
- Union-find cannot split a group. If edges get deleted, process the operations in reverse so deletions become additions.
