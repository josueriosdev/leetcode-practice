# 17. Letter Combinations of a Phone Number

## 2026-12-11

**Main DSA:** DFS, with a dictionary for lookup.

**My approach:** Map each digit 2 to 9 to its letters in a dictionary (`"2": "abc"`, ...). Then use DFS to go layer by layer, one digit per layer. For example, `"234"` gives `adg`, `adh`, `adi`, and so on. In the DFS, check if the length of `build` equals the length of `digits`. The build can only ever reach that length, so when it does, save it. Otherwise, loop over every letter `c` in `phone[digits[pos]]` and call DFS with `pos + 1` and `build + c`.

**What I used:** A dictionary from digit to letters, a recursive `dfs(pos, build)`, a `combos` list, and `build + c` to make a new string for each call.

**Key code:**
```python
def dfs(pos, build):
    if len(build) == len(digits):
        combos.append(build)
        return
    for c in phone[digits[pos]]:
        dfs(pos + 1, build + c)

dfs(0, "")
```

**Time and space:** Each digit multiplies the number of combinations by its letter count (3 × 3 = 9 for `"23"`). With up to 4 letters per digit, that is up to 4ⁿ combinations, and each takes about n steps to build. So time is O(4ⁿ × n). Space is O(n) for the recursion, one call per digit, not counting the output list.

### Extra: how I got there (optional)

- I asked: For `"23"`, is `"da"` not allowed because it is not a unique combination? You said: no, it is about position. The first letter has to come from 2 and the second from 3, and `d` is on 3.
- I asked you to create the dictionary for me, and you added `phone` to my solution.
- I asked: How do I change or append to something from an inner function? You said: `append` works without anything extra. Reassigning a name (`=`, `+=`) needs `nonlocal` inside the inner function.
- I asked for simple notes on backtracking and DFS.
- I asked: Can I loop over the characters like `for c in phone[digits[pos]]`? You said: yes, a string loops one character at a time.
- Bug: `AttributeError: 'str' object has no attribute 'append'`, because `build` started as `""`.
- I asked: How do I add to and pop from a string? You said: strings cannot change, so `build + c` makes a new one, and `build[:-1]` drops the last character. Passing `build + c` means there is nothing to undo.
  ```python
  s = s + "c"     # "add"
  s = s[:-1]      # "pop"
  ```
- I asked: What won't work if I pass it like that? You said: `build.pop()` still fails and is not needed, since `build` never changes.
- Bug: wrong answers for different digits (`"23"` gave `aa`, `ab`, ...), because I passed the same `pos` instead of moving to the next digit. Tests with all the same digit passed.
