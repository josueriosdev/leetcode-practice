# 200. Number of Islands

## 2026-12-10

**Main DSA:** BFS with a deque (queue).

**My approach:** Go through the grid until I find a `'1'`, add one to the island count (`count += 1`), and run BFS from it (`bfs(r, c)`). The BFS uses a while loop on the queue, popping from the left (`r, c = q.popleft()`). Inside, a for loop goes through the directions (`for dr, dc in dirs`) and skips anything out of bounds or already seen / not able to visit (`continue`). Otherwise, mark it as visited (`grid[nr][nc] = '0'`) and add it to the queue (`q.append((nr, nc))`). Keep scanning the grid for the next island and return the count.

**What I used:** A directions variable, a deque for the queue, and changing the grid cell to `'0'` to mark it visited instead of an extra set, which saves memory.

**Key code:**
```python
q = deque([(r, c)])
grid[r][c] = '0'
while q:
    r, c = q.popleft()
    for dr, dc in dirs:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols) or grid[nr][nc] == '0':
            continue
        grid[nr][nc] = '0'          # mark when adding, not when popping
        q.append((nr, nc))
```

**Time and space:** O(n) time, where n is the number of cells (m × n). Space: not sure yet.

### Extra: how I got there (optional)

- I said: BFS with a queue. Scan the grid until I find a 1, run BFS on everything around it, keep borders in mind, stop at 0, mark explored cells as a different string or 0, count one per island, move top, right, bottom and left.
- You asked: when do I mark a cell, when it goes into the queue or when it comes out? In a 2×2 block of 1s, marking on pop puts the same cell in the queue more than once. I changed it to mark the cell when I add it to the queue.
- Bug: `SyntaxError` from a stray `:` at the end of `nr, nc = r+dr, c+dc:`, and an unfinished `if`.
- Bug: `UnboundLocalError` on `count += 1`, because my variable was named `islandcount`.
- Bug: `TypeError: cannot unpack non-iterable int object` on `r, c = q.popleft()`.
- I asked: What is wrong and why? You said: `deque((r,c))` goes through the tuple and adds `r` and `c` as two separate numbers, like `list((0, 0))` gives `[0, 0]`. I changed it to `deque([(r,c)])`.
  ```python
  deque((0, 0))      # deque([0, 0])    two numbers
  deque([(0, 0)])    # deque([(0, 0)])  one tuple
  ```
- I asked: Why does that work? You said: `deque(x)` adds each element of `x`. The list `[(r, c)]` has one element, the tuple, so the queue gets one item. `append` adds whatever you pass as a single item.
- I asked for tests to run in my terminal, with only a summary of the errors and no fix.
