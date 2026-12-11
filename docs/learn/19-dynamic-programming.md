# Dynamic Programming

[Back to the guide](README.md)

Dynamic programming (DP) solves a problem by breaking it into smaller versions of itself, solving each smaller version once, and reusing the stored answers. It turns brute-force recursion that repeats the same work exponentially often into a loop over a table, usually polynomial time. It applies whenever the best answer for a big input can be built from best answers for smaller inputs, and those smaller inputs overlap.

## How it works

### State, transition, base case

Every DP has three parts.

- The state is what a subproblem is about, written as a few numbers. For example, "the number of ways to climb `i` steps" has state `i`.
- The transition is the formula that computes one state from smaller states. If each move climbs 1 or 2 steps, the last move into step `i` came from `i - 1` or `i - 2`, so `ways(i) = ways(i - 1) + ways(i - 2)`.
- The base cases are the smallest states, answered directly. `ways(0) = 1` (one way to climb nothing, do nothing) and `ways(1) = 1`.

The transition is correct when it covers every possibility exactly once. Here every way to reach step `i` ends with either a 1-step or a 2-step, never both, so adding the two counts misses nothing and counts nothing twice.

### Why storing answers matters

Plain recursion on that formula calls the same state many times.

![Recursion tree for f(5) with repeated subproblems highlighted](images/19-dynamic-programming-1.svg)

`f(3)` is computed twice and `f(2)` three times, and the tree roughly doubles with each extra step, so the plain version takes exponential time. There are only six different states, `f(0)` to `f(5)`. Store each answer the first time and the whole computation is six small additions.

### Top-down vs bottom-up

Top-down keeps the recursive function and adds a cache. In Python, `@functools.cache` on the function does it in one line. The function is called only for states that are actually needed, and the order is worked out for you by the recursion. The cost is Python's recursion limit (about 1000 frames by default) and some function-call overhead.

Bottom-up fills a table in an order where every state's inputs are already filled. For `ways`, that is left to right.

![A 1D table where each cell depends on the two cells before it](images/19-dynamic-programming-2.svg)

Bottom-up has no recursion limit, is usually faster, and makes it easy to see when you can throw away old rows to save memory. A good habit is to write the top-down version first to get the state and transition right, then convert if you need to.

### 1D take-or-skip

Many problems give you items and, for each one, a yes or no choice. The classic is the 0/1 knapsack. Each item has a weight and a value, the bag holds at most `C` weight, and each item can be used at most once. Let `dp[c]` be the best value using the items considered so far with capacity `c`. For each new item, every capacity has two options. Skip the item and keep `dp[c]`, or take it and get `dp[c - weight] + value`. Keep the larger.

The loop over capacity must run from high to low. When you update `dp[c]` you read `dp[c - weight]`, a smaller index. Going downward, that smaller cell has not been touched yet for this item, so it still means "without this item", and the item is counted at most once.

### Unbounded choices

If each item can be used any number of times, run the same loop from low to high. Now `dp[c - weight]` may already include this item from earlier in the same pass, which is exactly what reuse means. One character of loop direction is the whole difference between the two problems.

![The same row updated with a downward loop and an upward loop](images/19-dynamic-programming-3.svg)

### 2D tables for grids and two strings

When the input is a grid, the state is a cell `(r, c)`. When the input is two sequences, the state is a pair of prefix lengths `(i, j)`, meaning "the first `i` items of one and the first `j` items of the other". Each cell depends on a few neighbors above and to the left, so filling row by row, left to right, always has the inputs ready.

The worked example below uses edit distance, the fewest single-character inserts, deletes, and replacements that turn one string into another. `dp[i][j]` is the edit distance from the first `i` letters of `a` to the first `j` letters of `b`. The base row and column are `dp[i][0] = i` (delete everything) and `dp[0][j] = j` (insert everything). If the last letters match, `dp[i][j] = dp[i - 1][j - 1]`, since that letter needs no edit. Otherwise you pay 1 for the last edit, which is one of three things.

- Delete `a`'s last letter, then solve `dp[i - 1][j]` (the cell above).
- Insert `b`'s last letter, then solve `dp[i][j - 1]` (the cell to the left).
- Replace `a`'s last letter with `b`'s, then solve `dp[i - 1][j - 1]` (the diagonal).

### Longest increasing subsequence in O(n log n)

The straightforward DP for the longest strictly increasing subsequence is O(n²). For each position, look back at every earlier smaller value. A faster method keeps a list `tails`, where `tails[k]` is the smallest possible last value of an increasing subsequence of length `k + 1` seen so far.

For each new value `x`, find the first position in `tails` holding a value `>= x` with binary search. If there is none, `x` extends the longest subsequence, so append it. Otherwise replace that position with `x`. The replacement is safe because a subsequence of the same length now ends in a smaller value, which can only make it easier to extend later. `tails` stays sorted, so binary search works, and its length is the answer.

![The tails list after each value of 3, 1, 4, 1, 5, 9, 2, 6](images/19-dynamic-programming-5.svg)

`tails` is not itself a valid subsequence. In the example it ends as `[1, 2, 5, 6]`, but 2 comes after 5 in the input. Only its length is meaningful. To recover an actual subsequence, also record, for each value, the index of the value before it.

### How to find the state

The hard part of DP is choosing the state. These questions help.

1. Write a brute-force recursion that makes one decision at a time. "Take this item or skip it." "Which letter edit happens last?"
2. Look at the arguments that change between calls. Those are the state. Anything that never changes is not part of it.
3. Ask whether the state holds everything the rest of the decisions depend on. If the future depends on whether you used the previous item, or how much capacity is left, that has to be in the state too.
4. Count the states and the work per state. If the total is too big, look for a smaller summary of the past that still determines the future.

Common state shapes are an index into the input (a prefix or suffix), two indices into two inputs, an index plus a remaining budget, and an index plus a small flag such as "holding" or "not holding".

## Worked example

Find the edit distance from `flaw` to `lawn`. Rows are prefixes of `flaw`, and columns are prefixes of `lawn`.

![Edit distance table for flaw to lawn with the dependencies of the last cell](images/19-dynamic-programming-4.svg)

| Row | Cells left to right | Why |
| --- | --- | --- |
| `""` | 0, 1, 2, 3, 4 | building `l`, `la`, `law`, `lawn` from nothing takes that many inserts |
| `f` | 1, 1, 2, 3, 4 | `f` vs `l` differ, best is replace (diagonal 0 + 1). The rest grow by one insert each. |
| `l` | 2, 1, 2, 3, 4 | `l` matches `l`, so copy the diagonal `dp[1][0] = 1`. That means "delete f, then match l". |
| `a` | 3, 2, 1, 2, 3 | `a` matches `a`, copy the diagonal `dp[2][1] = 1` |
| `w` | 4, 3, 2, 1, 2 | `w` matches `w`, copy the diagonal `dp[3][2] = 1`. The last cell `w` vs `n` differs, so 1 + min(3, 1, 2) = 2. |

The answer is the bottom-right cell, 2. Reading the choices backward from that cell gives one cheapest sequence. Insert `n` at the end, match `w`, `a`, and `l`, and delete `f` at the start.

## Code

```python
from bisect import bisect_left
from functools import cache


def ways_to_climb(n):
    @cache
    def ways(i):
        if i <= 1:
            return 1
        return ways(i - 1) + ways(i - 2)
    return ways(n)


def ways_to_climb_bottom_up(n):
    dp = [1] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def best_value_each_item_once(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


def best_value_reuse_items(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        for c in range(weight, capacity + 1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


def edit_distance(a, b):
    rows, cols = len(a) + 1, len(b) + 1
    dp = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        dp[i][0] = i
    for j in range(cols):
        dp[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[-1][-1]


def longest_increasing_length(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


print(ways_to_climb(5), ways_to_climb_bottom_up(5))
print(best_value_each_item_once([(2, 3), (3, 5)], 6), best_value_reuse_items([(2, 3), (3, 5)], 6))
print(edit_distance("flaw", "lawn"))
print(longest_increasing_length([3, 1, 4, 1, 5, 9, 2, 6]))
```

`items` is a list of `(weight, value)` pairs, `capacity` is the weight limit, `a` and `b` are any two sequences, and `nums` is a list of comparable values.

`dp[i][j]` uses `a[i - 1]` because row `i` stands for a prefix of length `i`, whose last letter is at index `i - 1`. For a non-decreasing subsequence instead of a strictly increasing one, use `bisect_right`.

## Cost

The time for any DP is the number of states times the work per state. The space is the size of the table, which you can often shrink.

| Function | Time | Space | Why |
| --- | --- | --- | --- |
| `ways_to_climb` | O(n) | O(n) | n states, constant work each. Two variables would make it O(1) space. |
| knapsack, either kind | O(n × C) | O(C) | n items times C capacities, one comparison each, with a single reused row |
| `edit_distance` | O(m × n) | O(m × n) | one cell per pair of prefixes. Keeping only the previous row makes it O(n) space. |
| `longest_increasing_length` | O(n log n) | O(n) | one binary search per value over a list of at most n items |

## Mistakes to watch for

- Looping capacity upward in a "use each item once" problem, or downward in a "reuse allowed" one. The code runs and returns a plausible but wrong number.
- Off-by-one between table indices and string indices. With a table of size `len(a) + 1`, row `i` reads `a[i - 1]`.
- Passing a list to a function decorated with `@cache`. Lists are not hashable, so it raises `TypeError`. Pass indices or tuples instead.
- Hitting `RecursionError` on a top-down solution when the state chain is thousands deep. Switch to bottom-up, or call `sys.setrecursionlimit` with care.
- Reporting `tails` as the longest increasing subsequence. It has the right length, but it is often not a subsequence of the input.

## Variations

- Counting instead of optimizing. Replace `max` or `min` with a sum, and use base value 1 for "one way to make nothing".
- When counting with reusable items, putting the item loop outside the capacity loop counts each combination once, and putting it inside counts every ordering separately.
- Grid paths, where `dp[r][c]` comes from the cell above and the cell to the left.
- Interval DP, where the state is a range `(i, j)` and the transition tries every split point inside it.
- State machine DP, where the state adds a small mode such as "holding an item" or "resting", with transitions between modes.
- Bitmask DP, where the state includes a set of used items stored as the bits of an integer (see [bit manipulation](20-bit-manipulation.md)).
- Rod cutting, where a rod of length n is cut into pieces with known prices, is the unbounded knapsack with weight equal to piece length.
