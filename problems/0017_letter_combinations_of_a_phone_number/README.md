# 17. Letter Combinations of a Phone Number

Medium, [LeetCode](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)

Write your code in [solution.py](solution.py) and run `./lc.py test 17`. The tests are in [test_solution.py](test_solution.py).

Asked at 18 of the 54 companies tracked (LeetCode company tags, October 2026), most often at Dropbox, LinkedIn, Tesla, Microsoft, Uber, Amazon, ServiceNow, Snap.

Given a string containing digits from `2-9` inclusive, return all possible letter combinations that the number could represent. Return the answer in **any order**.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

![diagram](assets/1200px-telephone-keypad2svg.png)

**Example 1:**

```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

**Example 2:**

```
Input: digits = "2"
Output: ["a","b","c"]
```

**Constraints:**

- `1 <= digits.length <= 4`
- `digits[i]` is a digit in the range `['2', '9']`.

## Notes

