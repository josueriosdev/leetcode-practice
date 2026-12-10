# Adding problems

[Back to README](../README.md)

## LeetCode problems

```bash
./lc.py add https://leetcode.com/problems/subsets/ -s backtracking
./lc.py add subsets -s backtracking                # a slug works too
./lc.py add some-slug -s my_topic --new-section    # make a new section
```

This creates the folder, writes the question, downloads its diagrams into
`assets/`, copies LeetCode's Python stub, keeps a copy of the stub in `.start/`
for `./lc.py reset`, adds a test file and refreshes the README index. Premium
problems are not supported because their text is not public.

The new `test_solution.py` has an empty `CASES` list. Add the examples from
the problem and any edge cases you can think of.

```python
CASES = [
    (([2, 3, 6, 7], 7), [[2, 2, 3], [7]]),   # (arguments, expected)
]
```

Design problems such as LRU Cache or Trie get LeetCode's own format instead.

```python
CASES = [
    (["LRUCache", "put", "get"], [[2], [1, 1], [1]], [None, None, 1]),
]
```

When the answer can come back in any order, sort it in the test before
comparing. Tree, graph and linked-list problems can use the helpers in
`common/structures.py` (`build_tree`, `find_node`, `build_graph`,
`graph_to_adj`, `build_list`, `list_values`).

## Writing good test cases

- Start with the examples from the problem statement.
- Add the edges, such as empty input, one element, all values the same,
  already sorted input and the largest size the constraints allow.
- Add one case that a slow solution would time out on, if the constraints are
  tight.
- If a test fails and you think the test is wrong, check the problem statement
  first, then LeetCode's own judge.

## Practical problems

Each practical problem is a folder in `practical/`.

```
practical/<name>/
├── README.md            task, where it's asked, hints, resources, notes, follow-ups
├── solution.py          stub with only the level 1 methods (or a given codebase)
├── levels/level_N.md    one file per level
├── tests/test_level_N.py
└── .start/              the starting code, for ./lc.py reset
```

`./lc.py practical` finds any folder that has a `tests/` directory, and each
`tests/test_level_N.py` is one level. Tests load `solution.py` with
`common.load_practical(__file__)`. Copy the starting code into `.start/` so
`./lc.py reset` works, and run `./lc.py index` afterwards so the problem shows
up in the README table. Keep reference solutions outside the repo.
