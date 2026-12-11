# 49. Group Anagrams

Medium, [LeetCode](https://leetcode.com/problems/group-anagrams/)

Write your code in [solution.py](solution.py) and run `./lc.py test 49`. The tests are in [test_solution.py](test_solution.py).

Asked at 20 of the 54 companies tracked (LeetCode company tags, October 2026), most often at Adobe, Yelp, Workday, Nvidia, Oracle, Nutanix, Visa, Apple.

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

**Example 1:**

```
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
Explanation:
- There is no string in strs that can be rearranged to form "bat".
- The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
- The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.
```

**Example 2:**

```
Input: strs = [""]
Output: [[""]]
```

**Example 3:**

```
Input: strs = ["a"]
Output: [["a"]]
```

**Constraints:**

- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Notes

