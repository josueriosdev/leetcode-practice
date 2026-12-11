# 124. Binary Tree Maximum Path Sum

Hard, [LeetCode](https://leetcode.com/problems/binary-tree-maximum-path-sum/)

Write your code in [solution.py](solution.py) and run `./lc.py test 124`. The tests are in [test_solution.py](test_solution.py).

Asked at 15 of the 54 companies tracked (LeetCode company tags, October 2026), most often at DoorDash, Nutanix, Adobe, Citadel, Goldman Sachs, Amazon, Bloomberg, Datadog.

A **path** in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence **at most once**. Note that the path does not need to pass through the root.

The **path sum** of a path is the sum of the node's values in the path.

Given the `root` of a binary tree, return the maximum **path sum** of any **non-empty** path.

**Example 1:**

![diagram](assets/exx1.jpg)

```
Input: root = [1,2,3]
Output: 6
Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.
```

**Example 2:**

![diagram](assets/exx2.jpg)

```
Input: root = [-10,9,20,null,null,15,7]
Output: 42
Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.
```

**Constraints:**

- The number of nodes in the tree is in the range `[1, 3 * 10^4]`.
- `-1000 <= Node.val <= 1000`

## Notes

