# Backtracking

[Back to the guide](README.md)

Backtracking builds candidate answers one choice at a time and undoes each choice once everything that follows from it has been explored. It is a depth-first walk over a tree of partial answers, so it lists every valid answer exactly once without storing the whole tree. Pruning stops early on branches that cannot lead to a valid answer, which is what makes it fast enough in practice.

## How it works

Every backtracking solution has the same three moves inside a loop over the available choices.

```python
def go(state):
    if is_complete(state):
        record(state)
        return
    for choice in choices(state):
        if not can_work(state, choice):
            continue
        apply(state, choice)
        go(state)
        undo(state, choice)
```

You choose (apply the choice), explore (recurse), and un-choose (undo the choice). All calls share one `path` list, so the undo step is what makes this correct. When a recursive call returns, `undo` puts the state back exactly as the caller had it, so the next choice in the loop starts from the right place. Without the undo, the second sibling would inherit leftovers from the first.

The calls form a decision tree. The root is the empty answer, each edge is one choice, and each node is a partial answer.

![Decision tree for subsets of a, b, c](images/11-backtracking-1.svg)

### Subsets, combinations and permutations

These three are the same loop with small differences in where you record and which choices you allow.

| Task | Record when | Loop over | Recurse with | Count |
|---|---|---|---|---|
| Subsets | At every node | `i` from `start` to the end | `i + 1` | 2ⁿ |
| Combinations of size k | `len(path) == k` | `i` from `start` to the end | `i + 1` | C(n, k) |
| Permutations | `len(path) == n` | Every unused `i` | (no start) | n! |

For subsets and combinations, the `start` index is what prevents repeats. A child may only add items to the right of the last item chosen, so each group of items can be built in only one order. The set {a, b} is built as a then b, and never as b then a.

Permutations want every order, so they loop over all items and skip the ones already on the path, using a `used` array.

![Decision tree for permutations of a, b, c](images/11-backtracking-2.svg)

### Pruning

Pruning means skipping a choice when you can already tell that no answer lies below it. It does not change the answers, only how much of the tree you visit. The check goes before the recursive call, so the whole subtree is never entered.

A simple and common prune appears in combinations. If you still need `k - len(path)` items and fewer than that many remain from index `i` onward, no choice of `i` can finish. So the loop can stop at `n - (k - len(path))`. Other common prunes are a running total that already passed its limit (when all values are positive and sorted) and a board position that already breaks a rule.

### Skipping duplicates

If the input has repeated values, the plain loop produces repeated answers, because two equal values at the same position in the path start identical subtrees. The fix has two parts. Sort the input so equal values sit next to each other, and inside the loop skip `i` when `i > start` and `items[i] == items[i - 1]`.

![Subsets of a, a, b with the duplicate branch skipped](images/11-backtracking-4.svg)

The condition `i > start` matters. It skips a duplicate only when it would be a second choice at the same level, as a sibling. When `i == start`, the earlier copy is already on the path, so taking this copy too is a new answer (here `a a`).

## Worked example

Choose 3 items from `[a, b, c, d]` with the pruning rule above, so `i` goes no higher than `4 - (3 - len(path))`.

![Combinations of 3 from a, b, c, d with pruned branches](images/11-backtracking-3.svg)

| Step | Path before | Allowed `i` | Action | Path after |
|---|---|---|---|---|
| 1 | [ ] | 0 to 1 | choose a | [a] |
| 2 | [a] | 1 to 2 | choose b | [a, b] |
| 3 | [a, b] | 2 to 3 | choose c, record a b c, undo | [a, b] |
| 4 | [a, b] | 2 to 3 | choose d, record a b d, undo | [a, b] |
| 5 | [a, b] | | loop done, undo b | [a] |
| 6 | [a] | 1 to 2 | choose c | [a, c] |
| 7 | [a, c] | 3 to 3 | choose d, record a c d, undo | [a, c] |
| 8 | [a, c] | | loop done, undo c | [a] |
| 9 | [a] | | d is past the limit 2, loop done, undo a | [ ] |
| 10 | [ ] | 0 to 1 | choose b | [b] |
| 11 | [b] | 2 to 2 | choose c | [b, c] |
| 12 | [b, c] | 3 to 3 | choose d, record b c d, undo | [b, c] |
| 13 | [b, c], then [b] | | undo c, then undo b | [ ] |
| 14 | [ ] | | c and d are past the limit 1, done | [ ] |

The four answers are `a b c`, `a b d`, `a c d` and `b c d`, which matches C(4, 3) = 4. Without pruning the code would still be correct, but it would also enter the branches c, d, a d and b d only to find they cannot reach 3 items.

## Code

```python
def subsets(items):
    results, path = [], []

    def go(start):
        results.append(path[:])
        for i in range(start, len(items)):
            path.append(items[i])
            go(i + 1)
            path.pop()

    go(0)
    return results


def combinations(items, k):
    results, path = [], []

    def go(start):
        if len(path) == k:
            results.append(path[:])
            return
        last = len(items) - (k - len(path))
        for i in range(start, last + 1):
            path.append(items[i])
            go(i + 1)
            path.pop()

    go(0)
    return results


def permutations(items):
    results, path, used = [], [], [False] * len(items)

    def go():
        if len(path) == len(items):
            results.append(path[:])
            return
        for i in range(len(items)):
            if used[i]:
                continue
            used[i] = True
            path.append(items[i])
            go()
            path.pop()
            used[i] = False

    go()
    return results


def subsets_no_dups(items):
    items = sorted(items)
    results, path = [], []

    def go(start):
        results.append(path[:])
        for i in range(start, len(items)):
            if i > start and items[i] == items[i - 1]:
                continue
            path.append(items[i])
            go(i + 1)
            path.pop()

    go(0)
    return results
```

`items` is the input sequence and `k` is the size of each combination. `path` is the partial answer shared by all calls, and `path[:]` saves a copy of it.

## Cost

| Task | Time | Extra space | Why |
|---|---|---|---|
| Subsets | O(n · 2ⁿ) | O(n) | 2ⁿ answers, each copied in O(n) |
| Combinations of size k | O(k · C(n, k)) | O(k) | C(n, k) answers, each copied in O(k), and pruning keeps dead branches out |
| Permutations | O(n · n!) | O(n) | n! leaves, each copied in O(n) |

The extra space is the recursion depth plus the path, not counting the output. The output itself is as large as the time bound, so these are as fast as any method that lists every answer can be.

## Mistakes to watch for

- Appending `path` instead of `path[:]`. Every saved answer is then the same list object, which is empty by the time the search ends.
- Forgetting the undo, or undoing something other than what was applied (for example, popping the path but leaving `used[i]` set).
- Recursing with `start + 1` instead of `i + 1`. The next level then restarts too far left and produces repeated or out-of-order answers.
- Skipping duplicates without sorting first, or writing `i > 0` instead of `i > start`, which drops valid answers that use both copies of a value.
- Running the prune check after the recursive call. It must come before, or the subtree is explored anyway.

## Variations

- Placing n queens on an n by n board, one per row, pruning with sets of used columns and diagonals.
- Filling a Sudoku grid cell by cell, pruning with sets for each row, column and box.
- Permutations of input with duplicates, which sort first and skip `i` when `items[i] == items[i - 1]` and the earlier copy is not used.
- Letting an item be chosen more than once by recursing with `i` instead of `i + 1`.
- Stopping at the first solution by having `go` return `True` and returning as soon as a call does.
