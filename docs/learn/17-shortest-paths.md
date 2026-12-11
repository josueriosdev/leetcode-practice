# Shortest Paths

[Back to the guide](README.md)

A shortest-path algorithm finds the cheapest way to get from one node to others when each edge has a cost. Which algorithm you need depends on the edge costs. BFS handles equal costs, Dijkstra handles non-negative costs, and Bellman-Ford relaxation handles negative costs or a cap on how many edges a path may use.

## How it works

### Unweighted edges, use BFS

When every edge costs the same, the cheapest path is the one with the fewest edges, and BFS finds it in O(V + E). See [graph traversal](14-graph-traversal.md) for why. The moment edges have different costs, fewest edges and cheapest stop being the same thing.

![Fewest edges versus cheapest path](images/17-shortest-paths-1.svg)

### Relaxation

All the weighted algorithms are built from one operation. Keep `dist[v]`, the cheapest cost found so far from the source to `v`, starting at infinity for every node except the source, which starts at 0. To relax an edge `u → v` with weight `w`, check whether going through `u` beats what you have.

```python
if dist[u] + w < dist[v]:
    dist[v] = dist[u] + w
```

`dist[v]` only ever goes down, and it always equals the cost of some real path. The algorithms differ in the order they relax edges.

### Dijkstra

Dijkstra's idea is to finalize nodes in order of distance, closest first. A min-heap holds `(distance, node)` pairs. Each round, pop the smallest. That node's distance is now final. Relax all of its outgoing edges, and push any neighbor whose distance improved.

Why is the popped distance final? Suppose the heap's smallest entry is node `u` with distance `d`. Any other path to `u` has to leave the set of finished nodes through some node still in the heap, and that node already costs at least `d`. With no negative edges, the rest of the path can only add cost, so no other path can beat `d`.

When a node's distance improves, you push a new pair instead of updating the old one, since Python's `heapq` cannot change an entry in place. The old pair stays in the heap. When it is popped later, its distance is larger than `dist[node]`, so you skip it. These are called stale entries.

### Why Dijkstra needs non-negative weights

The proof above says "the rest of the path can only add cost". A negative edge breaks that sentence.

![A negative edge makes Dijkstra finalize A too early](images/17-shortest-paths-3.svg)

Here A is popped with cost 2 and treated as final. Later, B is popped with cost 5, and the edge B → A with weight -4 shows that A really costs 1. A version that marks nodes done when popped returns the wrong answer of 2. The lazy version below would push A again and repair it, but anything already computed from A has to be redone too, so the running time can grow exponentially, and a negative cycle makes it run forever. If edges can be negative, use Bellman-Ford instead.

### Bellman-Ford relaxation with an edge limit

Bellman-Ford relaxes every edge, over and over. After round k, `dist[v]` is at most the cost of the cheapest path to `v` that uses k edges or fewer. The reason is that any cheapest path with k edges is a cheapest path with k - 1 edges plus one more edge, and round k relaxes that last edge. A shortest path without cycles uses at most V - 1 edges, so V - 1 rounds give the true answer even with negative weights. If a V-th round still improves something, the graph has a negative cycle.

To find the cheapest path that uses at most k edges, run exactly k rounds, but with one change. In each round, read distances from a copy made at the start of that round. Without the copy, an update made early in a round can be used by a later edge in the same round, and a path can grow by several edges in one round. Reading from the copy guarantees each round adds at most one edge.

## Worked example

Run Dijkstra from S on this directed graph. The edges are S→A 4, S→B 1, B→A 2, A→C 1, B→C 5, C→D 3, and B→D 8.

![Dijkstra's final distances and shortest-path tree](images/17-shortest-paths-2.svg)

| Step | Pop | What happens | dist after (S, A, B, C, D) | Heap after |
| --- | --- | --- | --- | --- |
| start | | push S | 0, inf, inf, inf, inf | (0,S) |
| 1 | (0,S) | A becomes 4, B becomes 1 | 0, 4, 1, inf, inf | (1,B) (4,A) |
| 2 | (1,B) | A improves to 1+2 = 3, C becomes 6, D becomes 9 | 0, 3, 1, 6, 9 | (3,A) (4,A) (6,C) (9,D) |
| 3 | (3,A) | C improves to 3+1 = 4 | 0, 3, 1, 4, 9 | (4,A) (4,C) (6,C) (9,D) |
| 4 | (4,A) | stale, since dist A is 3, skip | same | (4,C) (6,C) (9,D) |
| 5 | (4,C) | D improves to 4+3 = 7 | 0, 3, 1, 4, 7 | (6,C) (7,D) (9,D) |
| 6 | (6,C) | stale, skip | same | (7,D) (9,D) |
| 7 | (7,D) | no outgoing edges | same | (9,D) |
| 8 | (9,D) | stale, skip | same | empty |

The direct edge S→A costs 4, but the path S→B→A costs 3, and Dijkstra finds it because B (distance 1) is popped before A (distance 4). Each node's first pop happens at its final distance. Every later pop of the same node is stale.

Now the edge-limited version. On the graph below, the cheapest path from S to T uses three edges and costs 3. With fewer edges allowed, the best cost is higher.

![Bellman-Ford rounds with a copy of the previous round](images/17-shortest-paths-4.svg)

- Round 1 can only use paths of one edge, so A is 1, B is 5 (the direct edge), and T is 6.
- Round 2 reads round 1's values. B improves to 1 + 1 = 2 through A, and T improves to 1 + 4 = 5 through A. T does not use the new B yet, because round 2 reads B as 5 from the copy.
- Round 3 reads B as 2, so T improves to 2 + 1 = 3.

If round 1 had read and written the same dictionary, with edges processed in the order S→A, A→B, B→T, it would have set T to 3 in the first round, which is a three-edge path. That is the bug the copy prevents.

## Code

```python
import heapq


def dijkstra(graph, source):
    dist = {source: 0}
    heap = [(0, source)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for nxt, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(nxt, float("inf")):
                dist[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    return dist


def cheapest_with_edge_limit(nodes, edges, source, max_edges):
    INF = float("inf")
    dist = {n: INF for n in nodes}
    dist[source] = 0
    for _ in range(max_edges):
        prev = dict(dist)
        for u, v, w in edges:
            if prev[u] + w < dist[v]:
                dist[v] = prev[u] + w
    return dist


graph = {"S": [("A", 4), ("B", 1)], "B": [("A", 2), ("C", 5), ("D", 8)],
         "A": [("C", 1)], "C": [("D", 3)]}
print(dijkstra(graph, "S"))

edges = [("S", "A", 1), ("A", "B", 1), ("B", "T", 1), ("S", "B", 5), ("S", "T", 6), ("A", "T", 4)]
print(cheapest_with_edge_limit(["S", "A", "B", "T"], edges, "S", 2))
```

`graph` maps each node to a list of `(neighbor, weight)` pairs, `edges` is a flat list of `(from, to, weight)` triples, and nodes missing from the result of `dijkstra` are unreachable.

For plain Bellman-Ford with no edge limit, set `max_edges` to `len(nodes) - 1`. You can also drop the copy in that case, since reading fresh values only makes it converge faster.

## Cost

Dijkstra with a binary heap runs in O((V + E) log V) time. Each edge can push at most one entry, so the heap holds O(E) entries, and each push or pop costs O(log E), which is O(log V) since E is at most V². Space is O(V + E) for the graph, distances, and heap.

Edge-limited Bellman-Ford runs in O(k × E) time for k rounds, since each round scans every edge once. Plain Bellman-Ford is O(V × E). Space is O(V) for the two distance dictionaries, plus the edge list.

## Mistakes to watch for

- Using Dijkstra when some weights are negative. It can return wrong distances with no error.
- Forgetting the stale check `if d > dist[node]: continue`. The answer stays correct, but every stale entry re-relaxes its edges and the run time grows.
- Putting `(node, distance)` in the heap instead of `(distance, node)`. The heap orders by the first element of the tuple, so it would pop by node name.
- In the edge-limited version, updating `dist` in place within a round. Paths then grow by more than one edge per round and the limit is silently ignored.
- Off by one between edges and nodes. A path that passes through k intermediate nodes uses k + 1 edges, so it needs k + 1 rounds.

## Variations

- Stop Dijkstra early the first time the target is popped, since its distance is final at that moment.
- Store a parent for each node when its distance improves to rebuild the path.
- 0-1 BFS handles edge weights of only 0 and 1 with a deque, pushing 0-weight neighbors to the front and 1-weight neighbors to the back, in O(V + E).
- Run Dijkstra on a state graph, where a node is a tuple like (position, fuel left), when the cost depends on more than location.
- Maximize a product of probabilities by running Dijkstra with a max-heap, or with `-log(p)` as the weight.
- Floyd-Warshall computes all-pairs shortest paths in O(V³) with three nested loops, which suits small dense graphs.
