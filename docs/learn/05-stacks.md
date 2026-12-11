# Stacks

[Back to the guide](README.md)

A stack is a list where you only add and remove at one end, the top. The last item in is the first one out, which matches anything that nests or needs to be undone in reverse order. A monotonic stack is a stack you keep sorted, and it answers "what is the next bigger (or smaller) item?" for every position in O(n) total, instead of O(n^2) by scanning ahead from each one.

## How it works

In Python, a plain list is a stack. `append` pushes onto the top, `pop()` removes the top, and `stack[-1]` peeks at it. All three are O(1).

### Matching, nesting and undo

Nested structures close in the reverse order they open. The most recent unclosed opener is always the one the next closer must match, and the top of the stack is exactly that item. So push each opener, and on each closer, pop the top and check that it is the matching opener.

![Stack contents after each character of a bracket string](images/05-stacks-1.svg)

The string is balanced only if three things hold. Every closer finds a matching opener on top. No closer arrives when the stack is empty. The stack is empty at the end.

Undo works the same way. Push each action as you perform it. To undo, pop the most recent action and reverse it. A second stack of undone actions gives you redo.

The stack also lets you save your place when you go one level deeper. When you enter a nested part, push the current state (a partial result, a counter, a position). When the nested part ends, pop the saved state and combine it with what the nested part produced. Recursion does the same thing with the call stack, and a manual stack is how you write it without recursion.

### Monotonic stack

To find the next greater value for every item, keep a stack of the items that have not found their answer yet. Before pushing a new value `x`, pop every item on top that is smaller than `x`. For each popped item, `x` is its answer, because `x` is the first value after it that is bigger. Then push `x`.

This keeps the stack in decreasing order from bottom to top. That order is what makes the method correct. When `x` arrives, the waiting items smaller than `x` are all at the top, so popping from the top finds every one of them and stops at the first item that is not smaller. Items left on the stack at the end have no greater value to their right.

Store indices on the stack, not values. With an index you can read the value and also write the answer into the right slot, or measure a distance between two positions.

Flipping the comparison or the direction gives the other three questions.

| want | pop while the top is | scan |
|---|---|---|
| next greater | smaller than x | left to right |
| next smaller | greater than x | left to right |
| previous greater | smaller than or equal to x, then the top is the answer | left to right |
| previous smaller | greater than or equal to x, then the top is the answer | left to right |

### Spans

A span asks how far back you can go from position `i` while every value is at most `a[i]`. That run stops at the previous greater value. So the span is `i` minus the index of the previous greater value, or `i + 1` if there is none.

![Span of a day reaches back to the previous greater price](images/05-stacks-3.svg)

To get it, pop every index whose value is less than or equal to `a[i]`. Those days can never be the stopping point for any later day, because `a[i]` is at least as big and closer. Whatever is left on top is the previous greater value.

## Worked example

Find the next greater value for each item in `[4, 2, 1, 5, 3, 6]`. Use -1 when there is none.

![Stack contents and pops at each step](images/05-stacks-2.svg)

| i | x | pops (they get x) | stack after, bottom to top |
|---|---|---|---|
| 0 | 4 | none | 4 |
| 1 | 2 | none | 4, 2 |
| 2 | 1 | none | 4, 2, 1 |
| 3 | 5 | 1, 2, 4 | 5 |
| 4 | 3 | none | 5, 3 |
| 5 | 6 | 3, 5 | 6 |

The answer is `[5, 5, 5, 6, 6, -1]`. The 6 is still on the stack at the end, so nothing to its right is bigger.

Notice that 4, 2 and 1 waited on the stack until 5 arrived and settled all three at once. That is why the method is linear. Each item is pushed once and popped at most once, so a step with many pops is paid for by the earlier steps that had none.

## Code

```python
OPENER = {")": "(", "]": "[", "}": "{"}


def balanced(s):
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in OPENER:
            if not stack or stack.pop() != OPENER[ch]:
                return False
    return not stack                   # leftovers were never closed


def next_greater(a):
    ans = [-1] * len(a)
    stack = []                         # indices whose answer is still unknown
    for i, x in enumerate(a):
        while stack and a[stack[-1]] < x:
            ans[stack.pop()] = x       # x is the first bigger value they have seen
        stack.append(i)
    return ans


def spans(a):
    ans, stack = [], []                # stack holds indices of earlier, bigger values
    for i, x in enumerate(a):
        while stack and a[stack[-1]] <= x:
            stack.pop()
        ans.append(i - stack[-1] if stack else i + 1)
        stack.append(i)
    return ans
```

`s` is a string of brackets, `a` is a list of numbers, and `OPENER` maps each closer to the opener it must match.

## Cost

Each function pushes every item once and pops it at most once, so the total work is O(n) even though `next_greater` and `spans` contain a `while` inside a `for`. The stack can hold all n items in the worst case, as with a strictly decreasing list, so the space is O(n).

## Mistakes to watch for

- Calling `stack.pop()` or `stack[-1]` on an empty stack. Check `if stack` first, as in `balanced` when a closer comes first.
- Forgetting the final check. `"(("` never fails a match, but it is not balanced, because the stack is not empty at the end.
- Using `<` where the task needs `<=`, or the reverse. With equal values, decide whether an equal item counts as "greater" and test a list with duplicates.
- Pushing values when you later need positions. Push indices so you can compute distances and fill the answer list.
- Forgetting the items still on the stack at the end. They have no answer, so they need a default such as -1 or the length of the list.

## Variations

- For a circular list, loop over the indices twice (`i % n`) so items near the end can find answers near the start.
- Scanning right to left with the same stack gives the next greater value from the other side.
- A stack of (value, count) pairs collapses runs of equal neighbors, for example to delete any letter that repeats k times in a row.
- A queue can be built from two stacks, one for pushing and one for popping, with O(1) amortized cost per operation.
- A depth-first search can use an explicit stack instead of recursion, which avoids Python's recursion limit on deep inputs.
