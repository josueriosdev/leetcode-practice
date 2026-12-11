# Trees

[Back to the guide](README.md)

Most binary tree problems are a traversal in which each node does a small amount of work and combines it with what its neighbors tell it. The two choices that decide the solution are which direction information flows (down from the parent or up from the children) and what each recursive call returns. Level-order BFS and the ordering rule of binary search trees cover most of what is left.

## How it works

A tree node has a value and up to two children. An empty child is `None`, and the recursion almost always stops there. Every technique below visits each node a fixed number of times, so the work is O(n).

### Top-down and bottom-up DFS

In a top-down walk, the parent passes information to its children as arguments. Depth, a running path sum, and an allowed value range are typical examples. Use it when a node's answer depends on its ancestors.

In a bottom-up walk, each call returns a summary of its own subtree and the parent combines the two summaries. Height, size, and subtree sum are typical examples. Use it when a node's answer depends on its descendants. Bottom-up code is a post-order traversal, because a node cannot finish until both children have reported.

![Top-down passes depth down, bottom-up returns height up](images/08-trees-1.svg)

The base case decides the meaning of every return value, so pick it carefully. If an empty tree has height 0, a leaf has height 1, and every other height follows from `1 + max(left, right)`.

### Returning two things from one call

Sometimes a parent needs more than one fact about each subtree. Checking whether a tree is balanced (at every node, the two subtree heights differ by at most 1) needs both the height and whether the subtree is already balanced. If you compute height with a separate function at every node, each height call walks the whole subtree again, and a long chain costs O(n²). Returning both facts as a tuple from one call keeps it at O(n), because each node is visited once.

A common form of this is a value that goes to the parent plus a best answer seen anywhere so far. The best answer might sit deep inside a subtree and never pass through the parent, so it cannot be the return value by itself. For example, to find the largest sum of any subtree, each call returns its own subtree sum to the parent and also updates a `best` variable held outside the recursion. You can return `(sum, best)` instead, but the outside variable is usually shorter.

### Level-order BFS

BFS visits the tree one level at a time using a queue. To know where one level ends, read the queue's length at the start of each round and pop exactly that many nodes. Those nodes are the whole current level, because each round pushes only children, and children all belong to the next level.

![Level-order BFS showing the queue at the start of each round](images/08-trees-3.svg)

Reach for BFS when the question is about levels or about the shallowest node with some property. BFS meets nodes in order of depth, so the first match it finds is the shallowest.

### BST ordering and valid ranges

In a binary search tree with distinct values, every value in a node's left subtree is smaller than the node, and every value in its right subtree is larger. Three useful facts follow.

1. An in-order traversal (left, node, right) visits the values in sorted order.
2. A search for a value follows a single path from the root, so it costs O(h) for a tree of height h.
3. Each node's value must fall inside an open range set by all of its ancestors. Going left from a node keeps the lower bound and lowers the upper bound to that node's value. Going right keeps the upper bound and raises the lower bound.

![Each BST node with its allowed range](images/08-trees-4.svg)

The ranges let you skip whole subtrees. If you want every value between `lo` and `hi`, and the current node is below `lo`, nothing in its left subtree can qualify, because all of it is even smaller. You only need to recurse right.

### Serialization

Serializing means turning a tree into a string that can be turned back into the same tree. A plain preorder list of values is not enough, because different shapes can give the same list. The fix is to write a marker such as `#` for every missing child. In preorder, each node is followed by its full left subtree and then its full right subtree, and with the markers every subtree's tokens end at a known point. A recursive reader can therefore consume tokens one at a time and rebuild exactly the original shape.

![Preorder with null markers and the token stream](images/08-trees-5.svg)

### Python recursion limits

CPython stops recursion at a depth of 1000 by default and raises `RecursionError`. A balanced tree with a million nodes is only about 20 levels deep, so this rarely matters there. A skewed tree, where every node has only one child, is a chain, and its depth equals its node count. You can raise the limit with `sys.setrecursionlimit(10**6)`. That works for moderate depths in recent versions, but very deep recursion can still crash the interpreter on some versions and platforms. The safe fix is to replace recursion with an explicit stack of `(node, state)` pairs, as `max_depth_iterative` does below.

## Worked example

Check whether this tree is balanced. Each call returns `(height, balanced)`, and a missing child returns `(0, True)`.

![Balanced check returning height and status at every node](images/08-trees-2.svg)

| Step | Node | Left returns | Right returns | Height gap | Node returns |
|---|---|---|---|---|---|
| 1 | 1 | (0, True) | (0, True) | 0 | (1, True) |
| 2 | 2 | (1, True) | (0, True) | 1 | (2, True) |
| 3 | 6 | (0, True) | (0, True) | 0 | (1, True) |
| 4 | 4 | (2, True) | (1, True) | 1 | (3, True) |
| 5 | 10 | (0, True) | (0, True) | 0 | (1, True) |
| 6 | 8 | (3, True) | (1, True) | 2 | (4, False) |

Every node below the root is fine, but at the root the left subtree is 3 tall and the right subtree is 1 tall. The gap of 2 breaks the rule, so the answer is `False`. Each node was visited once, and no height was computed twice.

## Code

```python
import sys
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_balanced(root):
    def walk(node):
        if not node:
            return 0, True
        lh, lok = walk(node.left)
        rh, rok = walk(node.right)
        return 1 + max(lh, rh), lok and rok and abs(lh - rh) <= 1

    return walk(root)[1]


def largest_subtree_sum(root):
    best = float("-inf")

    def total(node):
        nonlocal best
        if not node:
            return 0
        s = node.val + total(node.left) + total(node.right)
        best = max(best, s)
        return s

    total(root)
    return best


def level_order(root):
    levels, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels


def bst_range_sum(node, lo, hi):
    if not node:
        return 0
    if node.val < lo:
        return bst_range_sum(node.right, lo, hi)
    if node.val > hi:
        return bst_range_sum(node.left, lo, hi)
    return node.val + bst_range_sum(node.left, lo, hi) + bst_range_sum(node.right, lo, hi)


def serialize(root):
    out = []

    def walk(node):
        if not node:
            out.append("#")
            return
        out.append(str(node.val))
        walk(node.left)
        walk(node.right)

    walk(root)
    return ",".join(out)


def deserialize(data):
    tokens = iter(data.split(","))

    def build():
        tok = next(tokens)
        if tok == "#":
            return None
        node = TreeNode(int(tok))
        node.left = build()
        node.right = build()
        return node

    return build()


def max_depth_iterative(root):
    best, stack = 0, [(root, 1)] if root else []
    while stack:
        node, depth = stack.pop()
        best = max(best, depth)
        for child in (node.left, node.right):
            if child:
                stack.append((child, depth + 1))
    return best


sys.setrecursionlimit(10_000)
```

`root` and `node` are tree nodes, `lo` and `hi` are the inclusive value bounds, and `data` is a string made by `serialize`.

## Cost

| Technique | Time | Extra space | Why |
|---|---|---|---|
| DFS, top-down or bottom-up | O(n) | O(h) | Each node is visited once, and the call stack holds one frame per level |
| Level-order BFS | O(n) | O(w) | The queue holds at most one or two levels, where w is the widest level |
| BST search | O(h) | O(1) to O(h) | One path from the root |
| BST range query | O(h + k) | O(h) | One path per boundary plus the k nodes inside the range |
| Serialize and rebuild | O(n) | O(n) | One token per node and one per missing child |

Here h is the height. It is about log n for a balanced tree and n for a chain, so a skewed tree makes the O(h) costs linear.

## Mistakes to watch for

- Calling a separate height function inside a recursive check. Each node then recomputes heights below it, which is O(n²) on a chain. Return the height and the check together.
- Comparing a BST node only with its direct children. The rule involves all ancestors, so carry the range down instead.
- Reading `len(queue)` after you start appending children in a BFS round. Store the level size first, or levels will mix.
- Rebuilding a serialized tree with `tokens.pop(0)`. Each pop shifts the whole list, which makes the rebuild O(n²). Use an iterator or an index.
- Recursing on a tree that can be a long chain without thinking about the 1000-frame limit.

## Variations

- Root-to-leaf path sums with a running total passed down.
- Zigzag level order, or the last node of every level, from the same BFS loop.
- The k-th smallest value in a BST by stopping an in-order walk after k nodes.
- Rebuilding a BST from its preorder list by passing the allowed range down and consuming values that fit it.
- Serializing in level order instead of preorder, with `#` for missing children.
- An iterative in-order traversal that pushes left children onto a stack until it hits `None`.
