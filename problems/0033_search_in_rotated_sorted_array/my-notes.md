# 33. Search in Rotated Sorted Array

## 2026-12-11

**Main DSA:** Binary search.

**My approach:**
1. Keep a left and a right pointer: `left, right = 0, len(nums) - 1`.
2. Loop while `left <= right`, so it ends once left passes right.
3. Recalculate the middle each step: `mid = (left + right) // 2`.
4. If the middle is the target, return it: `if nums[mid] == target: return mid`.
5. Work out which half is sorted: `if nums[mid] < nums[right]` means the right half is sorted, otherwise the left half is.
6. Right half sorted: if the target is inside its range (`nums[mid] < target <= nums[right]`), go right with `left = mid + 1`. Otherwise go left with `right = mid - 1`.
7. Left half sorted: if the target is inside its range (`nums[left] <= target < nums[mid]`), go left with `right = mid - 1`. Otherwise go right with `left = mid + 1`.
8. If the loop ends without finding it, `return -1`.

**What I used:** Two pointers plus a middle index, and comparisons with the ends of the sorted half.

**Key code:**
```python
while left <= right:
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < nums[right]:              # right half is sorted
        if nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1
    else:                                    # left half is sorted
        if nums[left] <= target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1
```

**Time and space:** O(log n) time, because each step throws away half. O(1) space.

### Extra: how I got there (optional)

- Hint 1: if you cut the array at the middle, what can you say about the two halves? I said: one half is always sorted.
- I said: check whether the number on the right is greater to tell which half is sorted. You said: `nums[mid] < nums[right]` means the right half is sorted, otherwise the left.
- I said: search whichever half is sorted if the target is in its range, otherwise the other side, then doubted it would work. We walked through `[4, 5, 6, 7, 0, 1, 2]` with target 0, and it does.
- I asked: How do I find mid? You said: `mid = (left + right) // 2` with `left, right = 0, len(nums) - 1`.
- I asked: What are the different ways to write binary search (`<=` vs `<`, `len` vs `len - 1`, rounding mid)? You said: exact value uses `left <= right` and `mid - 1`; boundary uses `left < right` and `right = mid`. These are now in `docs/learn/06-binary-search.md`.
- I asked: What are the checks, and do they go inside the other if? You said: first check which half is sorted, then inside each branch check if the target is between that half's ends. You added that structure to my code and I filled in the comparisons.
- Bug: `low, high` at the top did not match `left, right` in the loop.
- Bug: returned -1 when the target was at an end of the sorted half (for example `[1, 3]` with target 3), because I used `<` instead of `<=` on the ends.
  ```python
  nums[mid] < target < nums[right]     # misses target == nums[right]
  nums[mid] < target <= nums[right]    # includes the end
  ```
