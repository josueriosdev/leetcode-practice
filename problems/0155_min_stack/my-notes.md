# 155. Min Stack

## 2026-12-11

**Main DSA:** Stack, plus a second list that tracks the smallest value.

**My approach:** Keep one stack with every value, and a second list that holds the smallest value at any point. On push, add the value to the stack, and add the smaller of the new value and the current smallest to the smallest list (`min(self.stack_smallest[-1], value)`). On pop, pop from both. Top reads the last value of the stack (`self.stack[-1]`), and getMin reads the last value of the smallest list (`self.stack_smallest[-1]`).

**What I used:** Two lists, `self.stack` and `self.stack_smallest`, and `min` on push.

**Key code:**
```python
def push(self, value: int) -> None:
    self.stack.append(value)
    if self.stack_smallest:
        value = min(self.stack_smallest[-1], value)
    self.stack_smallest.append(value)

def getMin(self) -> int:
    return self.stack_smallest[-1]
```

**Time and space:** O(1) time for every operation. O(n) space because of the extra list.

### Extra: how I got there (optional)

- I asked: What happens with `if stack` when the stack is empty? You said: an empty list is False, so the if body does not run, and in `if stack and stack[-1] == x` Python stops at `stack`, so `stack[-1]` never runs on an empty list.
- I asked: If I use a heap, is that the constant time it is asking for? You said: no. Heap push is O(log n), and pop has to remove the newest value, which can be anywhere in a heap, so that is O(n).
- Bug: `NameError: name 'stack_smallest' is not defined` in push, pop and getMin, because I created it in `__init__` without `self.`.
  ```python
  stack_smallest = []          # local, gone after __init__
  self.stack_smallest = []     # stored on the object
  ```
- I asked: Why does it need to be `self`? You said: `self.name` is stored on the object, so every method can reach it. A plain name in `__init__` is a local variable that disappears when `__init__` returns.
