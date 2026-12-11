# Algorithms guide

[Back to README](../../README.md)

One page per technique. Each page explains how it works, walks through a small
example with diagrams, and ends with a Python template, its cost and the
mistakes people make with it.

None of these pages names a problem from this repo. Working out which technique
a problem needs is part of the practice. Read a page to learn a technique, or
come back to it after you have solved a problem.

The code skeletons alone are in [templates.md](../templates.md).

| # | Technique | What it is |
|---|---|---|
| 1 | [Hashing](01-hashing.md) | Constant-time lookup, counting and grouping by a key |
| 2 | [Two pointers](02-two-pointers.md) | Two indices that move toward each other or in the same direction |
| 3 | [Sliding window](03-sliding-window.md) | A contiguous range that grows on one side and shrinks on the other |
| 4 | [Prefix sums](04-prefix-sums.md) | Totals from the start, so any range sum is one subtraction |
| 5 | [Stacks](05-stacks.md) | Last in, first out, including the monotonic stack |
| 6 | [Binary search](06-binary-search.md) | Halving a sorted range, or a range of possible answers |
| 7 | [Linked lists](07-linked-lists.md) | Dummy heads, reversing, fast and slow runners |
| 8 | [Trees](08-trees.md) | Depth-first and level-order walks, and binary search trees |
| 9 | [Tries](09-tries.md) | A tree of characters for fast prefix lookups |
| 10 | [Heaps](10-heaps.md) | Quick access to the smallest or largest item |
| 11 | [Backtracking](11-backtracking.md) | Building every candidate one choice at a time and undoing it |
| 12 | [Intervals](12-intervals.md) | Sorting by start, merging, and sweeping over events |
| 13 | [Greedy](13-greedy.md) | Taking the locally best choice, and proving it is safe |
| 14 | [Graph traversal](14-graph-traversal.md) | Depth-first and breadth-first search on graphs and grids |
| 15 | [Topological sort](15-topological-sort.md) | Ordering tasks so every dependency comes first |
| 16 | [Union-find](16-union-find.md) | Merging groups and asking whether two items share one |
| 17 | [Shortest paths](17-shortest-paths.md) | BFS, Dijkstra, and relaxation with an edge limit |
| 18 | [Minimum spanning tree](18-minimum-spanning-tree.md) | The cheapest set of edges that connects everything |
| 19 | [Dynamic programming](19-dynamic-programming.md) | Reusing answers to smaller versions of the problem |
| 20 | [Bit manipulation](20-bit-manipulation.md) | Working with the binary digits of a number directly |

The diagrams are SVG files in `images/`. Cursor's markdown preview
(`Cmd+Shift+V`) shows them.
