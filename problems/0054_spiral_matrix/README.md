# 54. Spiral Matrix

Medium, [LeetCode](https://leetcode.com/problems/spiral-matrix/)

Write your code in [solution.py](solution.py) and run `./lc.py test 54`. The tests are in [test_solution.py](test_solution.py).

Asked at 17 of the 54 companies tracked (LeetCode company tags, October 2026), most often at Capital One, Morgan Stanley, Oracle, Adobe, TikTok, Visa, Nutanix, Bloomberg.

Given an `m x n` `matrix`, return all elements of the `matrix` in spiral order.

**Example 1:**

![diagram](assets/spiral1.jpg)

```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```

**Example 2:**

![diagram](assets/spiral.jpg)

```
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

**Constraints:**

- `m == matrix.length`
- `n == matrix[i].length`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Notes

