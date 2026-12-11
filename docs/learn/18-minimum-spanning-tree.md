# Minimum Spanning Tree

[Back to the guide](README.md)

A minimum spanning tree (MST) of a connected, undirected, weighted graph is the cheapest set of edges that still connects every node. It is the answer whenever you must link everything together, each link has a cost, and you want to pay as little as possible. Prim's and Kruskal's algorithms both find it greedily in about O(E log V) time.

## How it works

### What an MST is

A spanning tree uses some of the graph's edges so that every node is connected and there are no loops. A tree on V nodes always has exactly V - 1 edges. Fewer edges cannot connect everything, and one more edge would create a loop. The minimum spanning tree is the spanning tree with the smallest total weight. If several edges share a weight there can be more than one MST, but they all have the same total.

![A weighted graph with its minimum spanning tree highlighted](images/18-minimum-spanning-tree-1.svg)

An MST is not the same as a set of shortest paths. In the tree above, C reaches E through B and D for 2 + 5 + 3 = 10, while the direct edge C-E costs 6. The MST minimizes the total cost of the whole network, not the distance between any two particular nodes.

### The cut property, the reason greed works

Split the nodes into any two groups. Among the edges crossing between the groups, the cheapest one belongs to some MST. Here is why. Take any MST that does not use that cheapest crossing edge `e`. Adding `e` creates a loop, and that loop has to cross between the groups a second time through some other edge `f`. Since `e` is the cheapest crossing edge, `f` costs at least as much. Swap `f` out for `e` and you get a spanning tree that costs no more. So choosing the cheapest crossing edge never hurts.

Both algorithms apply this property over and over. They differ in which split they look at.

### Prim with a heap

Prim grows one tree from a starting node. The split is "nodes in the tree" versus "everything else", and each step adds the cheapest edge that crosses it.

![Prim's tree so far, with the edges crossing the cut](images/18-minimum-spanning-tree-3.svg)

A min-heap holds `(weight, node)` for edges leading out of the tree. Pop the smallest. If the node is already in the tree, the entry is stale, so skip it. Otherwise add the node, add the weight to the total, and push every edge from the new node to nodes not yet in the tree. This looks almost exactly like Dijkstra. The only difference is that the heap key is the weight of the single edge, not the total distance from the start.

### Kruskal with union-find

Kruskal ignores the idea of one growing tree. Sort all edges by weight and walk through them from cheapest to most expensive. Take an edge if its two ends are in different groups, and skip it if they are already connected, because then it would close a loop. [Union-find](16-union-find.md) answers "already connected?" and merges the groups in nearly constant time. Stop after V - 1 edges.

Each taken edge is the cheapest edge crossing between its own group and the rest, since every cheaper edge has already been considered and either taken or skipped as a loop. So the cut property says it is safe.

### Dense vs sparse graphs

A sparse graph has E close to V. A dense graph has E close to V², for example when every pair of nodes has an edge and the weight is computed from the two nodes.

- Kruskal costs O(E log E) to sort. It is simple and fast on sparse graphs given as an edge list. On a dense graph, it has to build and sort about V²/2 edges first.
- Prim with a heap costs O(E log V). It works well when you have an adjacency list.
- Prim with a plain array (no heap) keeps `best[v]`, the cheapest known edge from the tree to each outside node. Each step scans all V nodes to find the minimum, then updates `best` from the new node. That is O(V²) total with no sorting and no heap, which beats both other options when E is about V², and it never stores the edges at all.

## Worked example

Find the MST of the graph above with Kruskal. Sorted edges are A-C 1, B-C 2, D-E 3, A-B 4, B-D 5, C-E 6, C-D 8.

![Kruskal's decisions on each edge in sorted order](images/18-minimum-spanning-tree-2.svg)

The first three edges join nodes in different groups, so all three are taken, leaving groups {A, B, C} and {D, E}. A-B costs 4, but A and B are already connected through C, so taking it would form the loop A-C-B. B-D joins the two remaining groups. That makes 4 edges for 5 nodes, so the algorithm stops with total weight 11, and C-E and C-D are never needed.

Prim from A reaches the same total.

| Step | Pop | Action | Total | Heap after |
| --- | --- | --- | --- | --- |
| start | | push (0, A) | 0 | (0,A) |
| 1 | (0,A) | add A, push (1,C) (4,B) | 0 | (1,C) (4,B) |
| 2 | (1,C) | add C, push (2,B) (8,D) (6,E) | 1 | (2,B) (4,B) (6,E) (8,D) |
| 3 | (2,B) | add B, push (5,D) | 3 | (4,B) (5,D) (6,E) (8,D) |
| 4 | (4,B) | B already in tree, skip | 3 | (5,D) (6,E) (8,D) |
| 5 | (5,D) | add D, push (3,E) | 8 | (3,E) (6,E) (8,D) |
| 6 | (3,E) | add E, all 5 nodes in tree | 11 | stop |

The order differs from Kruskal's (Prim adds B-D before D-E, because D-E does not touch the tree until D is in), but the chosen edges and the total are the same.

## Code

```python
import heapq


def kruskal(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total, chosen = 0, []
    for w, u, v in sorted(edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            total += w
            chosen.append((u, v, w))
            if len(chosen) == n - 1:
                break
    return total, chosen


def prim(graph, start):
    in_tree = set()
    total = 0
    heap = [(0, start)]
    while heap and len(in_tree) < len(graph):
        w, node = heapq.heappop(heap)
        if node in in_tree:
            continue
        in_tree.add(node)
        total += w
        for nxt, cost in graph[node]:
            if nxt not in in_tree:
                heapq.heappush(heap, (cost, nxt))
    return total if len(in_tree) == len(graph) else None


def prim_dense(n, cost):
    INF = float("inf")
    best = [INF] * n
    best[0] = 0
    in_tree = [False] * n
    total = 0
    for _ in range(n):
        u = min((i for i in range(n) if not in_tree[i]), key=lambda i: best[i])
        in_tree[u] = True
        total += best[u]
        for v in range(n):
            if not in_tree[v]:
                best[v] = min(best[v], cost(u, v))
    return total


raw = [("A", "B", 4), ("A", "C", 1), ("B", "C", 2), ("B", "D", 5), ("C", "D", 8), ("C", "E", 6), ("D", "E", 3)]
index = {name: i for i, name in enumerate("ABCDE")}
print(kruskal(5, [(w, index[u], index[v]) for u, v, w in raw]))

graph = {name: [] for name in "ABCDE"}
for u, v, w in raw:
    graph[u].append((v, w))
    graph[v].append((u, w))
print(prim(graph, "A"))
```

In `kruskal`, nodes are numbered `0` to `n - 1` and each edge is a `(weight, u, v)` tuple so that sorting orders by weight. In `prim`, `graph` maps each node to `(neighbor, weight)` pairs with both directions listed. In `prim_dense`, `cost(u, v)` returns the edge weight between any two nodes, computed on demand. `prim` returns `None` if the graph is not connected.

The `find` in `kruskal` uses path halving (each node skips to its grandparent), a one-loop alternative to full path compression with the same performance.

## Cost

Kruskal takes O(E log E) time to sort, plus nearly O(E) for the union-find work, so O(E log E) overall. Since E is at most V², log E is at most 2 log V, so this is also written O(E log V). Space is O(V) for union-find plus the sorted edge list.

Prim with a heap takes O(E log V) time. Each edge pushes at most one entry from each side, and each push or pop costs O(log E). Space is O(V + E).

Prim with an array takes O(V²) time, since each of the V steps scans and updates V entries. Space is O(V).

## Mistakes to watch for

- Running an MST algorithm on a directed graph. MST is defined for undirected graphs, and for directed ones you need a different algorithm (minimum arborescence).
- Forgetting to check that the result has V - 1 edges, or that Prim reached every node. If not, the graph is disconnected and there is no spanning tree, only a spanning forest.
- In Kruskal, sorting `(u, v, w)` tuples. Python sorts by the first element, so put the weight first or pass `key=lambda e: e[2]`.
- In Prim, adding to the total when you push instead of when you pop a node not yet in the tree. A node can be pushed several times with different weights, and only the first pop counts.
- Building all V² edges for Kruskal on a complete graph when the array version of Prim would avoid both the memory and the sort.

## Variations

- Maximum spanning tree. Sort descending in Kruskal, or use a max-heap in Prim.
- Some nodes or edges are required. Union the required edges first, then run Kruskal on the rest.
- A "virtual node" connected to every node with weight equal to that node's standalone cost turns "build here or connect to a neighbor" choices into one MST.
- Minimize the largest edge on a path between two nodes. The path between them inside the MST does this.
- Stop Kruskal early once a target number of groups remains, which gives a clustering with the largest possible gap between clusters.
