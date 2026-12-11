# Graph Traversal

[Back to the guide](README.md)

A graph is a set of things (nodes) and connections between them (edges). Traversal means visiting every node you can reach from a starting point, each one exactly once. Depth-first search (DFS) and breadth-first search (BFS) are the two ways to do it, and between them they answer reachability, connected groups, and fewest-steps questions in linear time.

## How it works

### Storing the graph

Most problems hand you edges as pairs. Turn them into an adjacency list, which is a dictionary from each node to the list of its neighbors. Looking up "who is next to X" then costs time proportional to X's neighbors instead of a scan over every edge.

![A graph and its adjacency list](images/14-graph-traversal-1.svg)

For an undirected edge `(u, v)`, add `v` to `u`'s list and `u` to `v`'s list. For a directed edge, add only `v` to `u`'s list.

### Grids are graphs too

A grid of cells is a graph where each open cell is a node and each cell connects to its up, down, left, and right neighbors. You do not need to build an adjacency list. A helper that yields the in-bounds, open neighbors of `(r, c)` plays the same role.

![A grid cell with its four neighbors, and the same grid drawn as a graph](images/14-graph-traversal-2.svg)

### DFS and BFS

Both algorithms keep a collection of nodes waiting to be explored and a visited set. They differ only in which waiting node they take next.

- DFS takes the most recently added node, so it uses a stack (or recursion, which uses the call stack). It runs down one path as far as it can, then backs up.
- BFS takes the oldest node, so it uses a queue. It visits every node at distance 1, then every node at distance 2, and so on.

![DFS and BFS visit orders on the same graph](images/14-graph-traversal-3.svg)

If you only need to know what is reachable, or which nodes form a connected group, either one works. DFS is often shorter to write. If you need the fewest steps, use BFS.

### The visited set

Graphs can contain cycles. Without a record of where you have been, A sends you to B, B sends you back to A, and the loop never ends. Add a node to the visited set at the moment you put it in the stack or queue, not when you take it out. Marking early guarantees each node enters the collection once. Marking late lets the same node be added several times by different neighbors before it is processed, which wastes time and can make BFS distances wrong.

### Why BFS finds the fewest steps

BFS takes nodes out of the queue in order of distance. The start is distance 0. Every node it adds while processing distance-0 nodes is distance 1, and those all sit in the queue before any distance-2 node. By induction, the queue always holds at most two neighboring distance values, smaller ones in front. So the first time BFS reaches a node, it got there by a shortest path, and the distance it records is final. This only holds when every edge counts as one step. Weighted edges need the methods in the shortest paths page.

### Multi-source BFS

Sometimes the question is "how far is each cell from the nearest X", with many X cells. Running one BFS per X repeats work. Instead, put every X in the queue at distance 0 before the loop starts. The layers then grow outward from all sources at once, and each cell is first reached by whichever source is closest, so the distance recorded is the distance to the nearest source.

![Multi-source BFS spreading from two sources at once](images/14-graph-traversal-5.svg)

### Copying a graph with an old-to-new map

To make a deep copy of a structure made of node objects that point to each other, traverse the original and keep a dictionary from each original node to its copy. When you meet a neighbor, look it up. If it has a copy already, link to that copy. If not, create one, store it in the map, and queue the original for processing. The map does two jobs. It acts as the visited set, so cycles do not loop forever, and it guarantees each original node gets exactly one copy, so shared neighbors stay shared.

![Original graph, the old-to-new dictionary, and the copy](images/14-graph-traversal-6.svg)

## Worked example

Find the fewest steps from A to F in the graph above, with edges A-B, A-C, B-D, C-E, D-F, and E-F. Neighbors are listed in alphabetical order.

| Step | Pop | Neighbors checked | Newly discovered (distance) | Queue after |
| --- | --- | --- | --- | --- |
| start | | | A (0) | A |
| 1 | A | B, C | B (1), C (1) | B, C |
| 2 | B | A seen, D | D (2) | C, D |
| 3 | C | A seen, E | E (2) | D, E |
| 4 | D | B seen, F | F (3) | E, F |
| 5 | E | C seen, F seen | none | F |
| 6 | F | target reached | | |

F was discovered while processing D, so its distance is 3. If you store each node's parent when you discover it (B from A, D from B, F from D), you can walk back from F to rebuild the path A, B, D, F. Notice that in step 5, E also touches F, but F is already in the visited set, so it is not added twice and its distance stays 3.

![BFS layers from A, colored by distance](images/14-graph-traversal-4.svg)

## Code

```python
from collections import deque


def build_graph(edges):
    graph = {}
    for u, v in edges:
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)
    return graph


def dfs(graph, start):
    seen = {start}
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        order.append(node)
        for nxt in reversed(graph[node]):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return order


def bfs_distances(graph, sources):
    dist = {s: 0 for s in sources}
    queue = deque(sources)
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def grid_neighbors(grid, r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] != "#":
            yield nr, nc


def copy_graph(start, get_neighbors, make_node, add_neighbor):
    old_to_new = {start: make_node(start)}
    queue = deque([start])
    while queue:
        old = queue.popleft()
        for nxt in get_neighbors(old):
            if nxt not in old_to_new:
                old_to_new[nxt] = make_node(nxt)
                queue.append(nxt)
            add_neighbor(old_to_new[old], old_to_new[nxt])
    return old_to_new[start]


graph = build_graph([("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("D", "F"), ("E", "F")])
print(bfs_distances(graph, ["A"]))
print(dfs(graph, "A"))
```

`graph` maps each node to a list of neighbors, `sources` is a list of start nodes (one item for plain BFS, many for multi-source), `"#"` marks a blocked grid cell, and the three functions passed to `copy_graph` read neighbors, create a copy of one node, and link two copies.

`bfs_distances` uses the distance dictionary as its visited set, since a node has a distance exactly when it has been discovered. To run it on a grid, either build a dictionary from each open cell to `list(grid_neighbors(grid, r, c))`, or call `grid_neighbors` directly inside the loop. The iterative `dfs` marks nodes when they are pushed, so its order can differ slightly from a recursive DFS. That does not matter when you only need what is reachable.

## Cost

Both DFS and BFS take O(V + E) time, where V is the number of nodes and E the number of edges. Each node enters the stack or queue once because of the visited set, and each node's neighbor list is scanned once when that node is processed, which adds up to every edge once (twice for undirected graphs, which is still O(E)). Space is O(V) for the visited set and the stack or queue. On an R by C grid, V is R times C and each cell has at most four edges, so the cost is O(R × C).

Recursive DFS also uses O(V) call stack in the worst case. Python's default recursion limit is about 1000, so a long chain or a large grid can crash a recursive version. The iterative version avoids that.

## Mistakes to watch for

- Marking a node visited when it is popped instead of when it is pushed. The same node gets queued many times, and on large inputs the run time blows up.
- Using `list.pop(0)` as a queue. It shifts every element and costs O(n) per pop. Use `collections.deque` and `popleft()`.
- Forgetting the bounds check or the blocked-cell check in a grid, or checking them in the wrong order so `grid[nr][nc]` runs with a negative or too-large index. In Python a negative index silently wraps around instead of failing.
- Running one BFS per source when the question asks for distance to the nearest of many sources. Seed all sources at distance 0 in a single BFS.
- Assuming a graph is connected. To visit every node, loop over all nodes and start a new traversal from each one not yet visited. The number of times you start one is the number of connected groups.

## Variations

- Count connected groups by starting a traversal from every unvisited node.
- Store a parent for each node during BFS to rebuild the actual shortest path.
- Use a 4-direction or 8-direction neighbor list on grids, depending on whether diagonal moves count.
- When the state is more than a position (for example, position plus keys collected), put the whole state tuple in the queue and the visited set.
- Bidirectional BFS runs from both ends and stops when the two frontiers meet, which explores far fewer nodes on wide graphs.
- Check whether an undirected graph is bipartite by BFS coloring neighbors with alternating colors.
