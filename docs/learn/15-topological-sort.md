# Topological Sort

[Back to the guide](README.md)

A topological sort puts the nodes of a directed graph in a line so that every edge points forward. When edges mean "this must happen before that", the result is a valid order to do the work. The same process tells you when no valid order exists, because the dependencies form a cycle.

## How it works

### Dependencies as a directed graph

Draw one node per task and an arrow from X to Y when X must finish before Y. The in-degree of a node is the number of arrows pointing into it, which is the number of tasks it is still waiting on.

![A build pipeline as a directed graph with in-degree badges](images/15-topological-sort-1.svg)

A valid order exists exactly when the graph has no directed cycle. Such a graph is called a DAG (directed acyclic graph). There can be many valid orders. In the graph above, `test` and `docs` can go in either order, since neither depends on the other.

### Kahn's algorithm

A node with in-degree 0 waits on nothing, so it is safe to do it now. Kahn's algorithm repeats that observation.

1. Count the in-degree of every node.
2. Put every node with in-degree 0 in a queue.
3. Take a node out and append it to the order. For each arrow leaving it, subtract 1 from the target's in-degree, because one of the target's requirements is now done. If a target drops to 0, put it in the queue.
4. Repeat until the queue is empty.

Each node is appended only after all of its requirements were appended, since its in-degree reaches 0 only after every node pointing to it has been taken out. That is exactly the property a topological order needs.

### Cycle detection comes free

If the graph has a cycle, every node on it waits on another node on it. None of them can ever reach in-degree 0, so Kahn's algorithm stops early. Compare the length of the output to the number of nodes. If it is shorter, there is a cycle, and the nodes missing from the output are the ones on a cycle or downstream of one.

![Kahn's algorithm stalls on a cycle](images/15-topological-sort-3.svg)

### The DFS post-order alternative

Run a DFS and append a node to a list when it finishes, meaning after every node reachable from it has finished. A node therefore lands in the list after everything that depends on it. Reverse the list and every arrow points forward.

![DFS finishing order and its reverse](images/15-topological-sort-4.svg)

To detect a cycle with DFS, give each node one of three states, which are unvisited, in progress (on the current recursion path), and done. Reaching an in-progress node means you followed arrows back to a node that is still waiting for you to finish, which is a cycle. Reaching a done node is fine. It only means two paths share a descendant. A plain visited set cannot tell these two cases apart, which is why you need the third state.

### Peeling leaves from an undirected tree

The same "remove what is ready, then update the neighbors" idea works on an undirected tree, with degree in place of in-degree. A leaf is a node with degree 1. Remove all current leaves at once, lower the degree of each leaf's neighbor, and collect the neighbors that just became leaves as the next layer. When one or two nodes remain, they are the center of the tree.

![Peeling a tree layer by layer to find its center](images/15-topological-sort-5.svg)

Why the center? Every round shortens every longest path by one node at each end, so the last nodes standing are the middle of the longest path. Rooting the tree at a center gives the smallest possible height. The answer is at most two nodes because a longest path has either one middle node (odd node count) or two (even node count).

## Worked example

Order the six build tasks from the first diagram. The edges are fetch→config, fetch→compile, config→compile, compile→test, compile→docs, test→ship, and docs→ship. Starting in-degrees are fetch 0, config 1, compile 2, test 1, docs 1, ship 2.

![Kahn's algorithm step by step, showing in-degrees after each removal](images/15-topological-sort-2.svg)

- Only `fetch` has in-degree 0, so the queue starts as `[fetch]`.
- Taking out `fetch` lowers `config` to 0 and `compile` to 1. Only `config` joins the queue.
- Taking out `config` lowers `compile` to 0, so `compile` joins. It had to wait for both of its requirements.
- Taking out `compile` lowers both `test` and `docs` to 0, and both join.
- Taking out `test` lowers `ship` to 1. Taking out `docs` lowers `ship` to 0.
- Taking out `ship` empties the queue.

The order is fetch, config, compile, test, docs, ship. All 6 nodes came out, so there is no cycle.

## Code

```python
from collections import deque


def kahn_order(nodes, edges):
    graph = {n: [] for n in nodes}
    indegree = {n: 0 for n in nodes}
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1
    queue = deque(n for n in nodes if indegree[n] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == len(nodes) else None


def dfs_order(nodes, edges):
    graph = {n: [] for n in nodes}
    for before, after in edges:
        graph[before].append(after)
    state = {n: 0 for n in nodes}
    postorder = []

    def visit(node):
        state[node] = 1
        for nxt in graph[node]:
            if state[nxt] == 1:
                return False
            if state[nxt] == 0 and not visit(nxt):
                return False
        state[node] = 2
        postorder.append(node)
        return True

    for n in nodes:
        if state[n] == 0 and not visit(n):
            return None
    return postorder[::-1]


def tree_centers(n, edges):
    if n <= 2:
        return list(range(n))
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        neighbors[u].add(v)
        neighbors[v].add(u)
    leaves = [i for i in range(n) if len(neighbors[i]) == 1]
    remaining = n
    while remaining > 2:
        remaining -= len(leaves)
        next_leaves = []
        for leaf in leaves:
            parent = neighbors[leaf].pop()
            neighbors[parent].remove(leaf)
            if len(neighbors[parent]) == 1:
                next_leaves.append(parent)
        leaves = next_leaves
    return leaves


tasks = ["fetch", "config", "compile", "test", "docs", "ship"]
deps = [("fetch", "config"), ("fetch", "compile"), ("config", "compile"),
        ("compile", "test"), ("compile", "docs"), ("test", "ship"), ("docs", "ship")]
print(kahn_order(tasks, deps))
print(dfs_order(tasks, deps))
print(tree_centers(7, [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6)]))
```

`nodes` is every task (including ones with no edges), `edges` holds `(before, after)` pairs, both sort functions return `None` when there is a cycle, and `tree_centers` takes nodes numbered `0` to `n - 1` with undirected edges.

In `dfs_order`, state 0 is unvisited, 1 is in progress, and 2 is done. It uses recursion, so for graphs with thousands of nodes in a chain, prefer Kahn's algorithm or raise the recursion limit.

## Cost

Kahn's algorithm and the DFS version both run in O(V + E) time. Building the graph touches every edge once. Each node enters the queue (or is visited) once, and when it is processed, each of its outgoing edges is followed once. Space is O(V + E) for the adjacency list plus O(V) for the in-degree counts or states.

Leaf peeling on a tree is O(V), since a tree with V nodes has V - 1 edges and each node is removed once.

## Mistakes to watch for

- Getting the edge direction backwards. If the input says "Y requires X", the arrow goes from X to Y. Reversing it gives a reversed order, which looks plausible and is wrong.
- Leaving out nodes that have no edges. They have in-degree 0 and belong in the order, so build `indegree` from the full node list, not from the edges.
- Returning the partial order when there is a cycle. Always compare `len(order)` with the node count.
- Using a two-state visited set in the DFS version. It reports false cycles when two paths reach the same finished node, or misses real cycles, depending on how it is written.
- In leaf peeling, removing leaves one at a time instead of a full layer at a time. You may strip past the center and end with the wrong nodes.

## Variations

- Use a min-heap instead of a queue to get the lexicographically smallest valid order.
- Process Kahn's queue in rounds to group tasks into stages that can run in parallel. The number of rounds is the length of the longest dependency chain.
- Compute the longest path in a DAG by relaxing edges in topological order.
- Check whether the order is unique. It is unique exactly when the queue never holds more than one node.
- Count how many nodes each node depends on, directly or indirectly, by propagating sets along the order.
