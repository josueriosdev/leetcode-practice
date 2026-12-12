# 3. Longest Substring Without Repeating Characters

## 2026-12-10

**Main DSA:** Sliding window (two pointers) with a set.

**My approach:** Keep a sliding window with a left and a right pointer. Move the right pointer forward as long as there are no duplicates. If the character at the right is already in the set (`s[right] in seen`), move the left pointer up and remove characters from the set (`seen.remove(s[left])`, `left += 1`) until the right character is no longer in it (or left reaches right). Then add the right character (`seen.add(s[right])`), update the max count (`count = max(count, len(seen))`), and move right forward until it reaches the length of the string. Return the max count.

**What I used:** A set to track the unique, non-repeating characters in the current window, two pointers, and `max` for the count.

**Key code:**
```python
while right < len(s):
    if s[right] in seen:
        while left < right and s[right] in seen:
            seen.remove(s[left])
            left += 1
    seen.add(s[right])
    count = max(count, len(seen))
    right += 1
```

**Time and space:** O(n) time. The inner loop only runs as many times as there are characters in total, so it is about 2n, which drops to linear. O(m) space, where m is the number of unique characters.

### Extra: how I got there (optional)

- I asked: How do I run the tests for this problem? You said: `./lc.py test 3`.
- Bug: One version of my code had a while loop that never ended, and the test just hung.
- I asked: Can the tests catch a loop that never ends? You said: added a 6 second limit per test.
- Bug: `del seen[left]` failed with `TypeError`, because a set does not support deleting by index. I changed it so the tests passed.
  ```python
  del seen[left]           # TypeError: a set has no indexes
  seen.remove(s[left])     # remove the character itself
  ```
