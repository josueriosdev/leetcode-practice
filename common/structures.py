"""Build and inspect trees and graphs from the list formats LeetCode uses."""

from collections import deque


def build_tree(values, node_cls):
    """Level-order list with None for gaps, e.g. [3, 9, 20, None, None, 15, 7].

    node_cls is the TreeNode class from the problem's own solution.py.
    """
    if not values or values[0] is None:
        return None
    root = node_cls(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = node_cls(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = node_cls(values[i])
            queue.append(node.right)
        i += 1
    return root


def find_node(root, val):
    """The node in the tree whose value is val (values are unique in the tests that use this)."""
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == val:
            return node
        stack.extend((node.left, node.right))
    raise ValueError(f"{val} is not in the tree")


def build_graph(adj, node_cls):
    """Adjacency list (1-indexed values, as in LeetCode) to a graph. Returns node 1, or None."""
    if not adj:
        return None
    nodes = [node_cls(i + 1) for i in range(len(adj))]
    for node, neighbours in zip(nodes, adj):
        node.neighbors = [nodes[n - 1] for n in neighbours]
    return nodes[0]


def graph_nodes(start):
    """Every node reachable from start."""
    if start is None:
        return []
    seen, queue = {id(start): start}, deque([start])
    while queue:
        for nxt in queue.popleft().neighbors:
            if id(nxt) not in seen:
                seen[id(nxt)] = nxt
                queue.append(nxt)
    return list(seen.values())


def graph_to_adj(start):
    """Graph back to a sorted adjacency list, so two graphs can be compared."""
    nodes = sorted(graph_nodes(start), key=lambda n: n.val)
    return [sorted(n.val for n in node.neighbors) for node in nodes]


def build_list(values, node_cls):
    """Python list to a linked list, e.g. [1, 2, 3] -> 1 -> 2 -> 3. Returns the head, or None."""
    head = None
    for v in reversed(values):
        head = node_cls(v, head)
    return head


def list_values(head, limit=100_000):
    """Linked list back to a Python list. Fails loudly on a cycle instead of looping forever."""
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
        if len(out) > limit:
            raise ValueError("list is longer than expected; is there a cycle?")
    return out
