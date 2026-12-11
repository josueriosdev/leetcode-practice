# 215. Kth Largest Element in an Array

Medium, [LeetCode](https://leetcode.com/problems/kth-largest-element-in-an-array/)

Write your code in [solution.py](solution.py) and run `./lc.py test 215`. The tests are in [test_solution.py](test_solution.py).

Asked at 14 of the 54 companies tracked (LeetCode company tags, October 2026), most often at Meta, Morgan Stanley, LinkedIn, Qualcomm, ServiceNow, Amazon, IBM, Oracle.

Given an integer array `nums` and an integer `k`, return the `k^th` largest element in the array.

Note that it is the `k^th` largest element in the sorted order, not the `k^th` distinct element.

Can you solve it without sorting?

**Example 1:**

```
Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
```

**Example 2:**

```
Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
```

**Constraints:**

- `1 <= k <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`

## Notes

