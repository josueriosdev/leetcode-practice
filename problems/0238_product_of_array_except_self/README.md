# 238. Product of Array Except Self

Medium, [LeetCode](https://leetcode.com/problems/product-of-array-except-self/)

Write your code in [solution.py](solution.py) and run `./lc.py test 238`. The tests are in [test_solution.py](test_solution.py).

Asked at 13 of the 54 companies tracked (LeetCode company tags, October 2026), most often at PayPal, Nvidia, Amazon, Meta, Bloomberg, Adobe, ServiceNow, Microsoft.

Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`.

The product of any prefix or suffix of `nums` is **guaranteed** to fit in a **32-bit** integer.

You must write an algorithm that runs in `O(n)` time and without using the division operation.

**Example 1:**

```
Input: nums = [1,2,3,4]
Output: [24,12,8,6]
```

**Example 2:**

```
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
```

**Constraints:**

- `2 <= nums.length <= 10^5`
- `-30 <= nums[i] <= 30`
- The input is generated such that `answer[i]` is **guaranteed** to fit in a **32-bit** integer.

**Follow up:** Can you solve the problem in `O(1)` extra space complexity? (The output array **does not** count as extra space for space complexity analysis.)

## Notes

