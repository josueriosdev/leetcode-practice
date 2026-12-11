# 200. Number of Islands

Medium, [LeetCode](https://leetcode.com/problems/number-of-islands/)

Write your code in [solution.py](solution.py) and run `./lc.py test 200`. The tests are in [test_solution.py](test_solution.py).

Asked at 32 of the 54 companies tracked (LeetCode company tags, October 2026), most often at Snap, TikTok, Qualcomm, Tesla, ByteDance, ServiceNow, Oracle, Waymo.

Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return the number of islands.

An **island** is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

**Example 1:**

```
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
```

**Example 2:**

```
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`.

## Notes

