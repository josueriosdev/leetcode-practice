"""Tests for 210. Course Schedule II. Any valid order is accepted."""

import pytest

from common import load_solution

sol = load_solution(__file__)

# (numCourses, [[course, prerequisite], ...], is there a valid order)
CASES = [
    (2, [[1, 0]], True),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),
    (1, [], True),
    (3, [], True),
    (2, [[0, 1], [1, 0]], False),
    (3, [[0, 1], [1, 2], [2, 0]], False),
    (4, [[1, 0], [2, 3], [3, 2]], False),           # a cycle hidden next to a fine part
    (4, [[1, 0], [2, 1], [3, 2]], True),
    (5, [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]], True),
    (3, [[1, 0], [1, 0], [2, 1]], True),            # repeated edge
]


@pytest.mark.parametrize("n, prereqs, possible", CASES)
def test_cases(n, prereqs, possible):
    order = sol.Solution().findOrder(n, [list(p) for p in prereqs])
    if not possible:
        assert order == []
        return
    assert sorted(order) == list(range(n)), "every course exactly once"
    pos = {c: i for i, c in enumerate(order)}
    for course, pre in prereqs:
        assert pos[pre] < pos[course], f"{pre} must come before {course}"


def test_a_chain_has_only_one_order():
    assert sol.Solution().findOrder(4, [[1, 0], [2, 1], [3, 2]]) == [0, 1, 2, 3]
