"""Tests for 207. Course Schedule. prerequisites[i] = [course, the course you must take first]."""

import random

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (1, [], True),
    (1, [[0, 0]], False),
    (3, [[0, 1], [1, 2], [2, 0]], False),
    (4, [[1, 0], [2, 1], [3, 2]], True),
    (5, [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]], True),
    (5, [[1, 0], [2, 3], [3, 4], [4, 2]], False),
    (3, [[1, 0], [2, 0], [2, 1]], True),
    (6, [[0, 1], [2, 3], [4, 5]], True),
]


@pytest.mark.parametrize("n, prereqs, expected", CASES)
def test_cases(n, prereqs, expected):
    assert sol.Solution().canFinish(n, [list(p) for p in prereqs]) is expected


def test_long_chain():
    n = 2000
    chain = [[i + 1, i] for i in range(n - 1)]
    assert sol.Solution().canFinish(n, chain) is True


def test_long_chain_closed_into_a_cycle():
    n = 2000
    chain = [[i + 1, i] for i in range(n - 1)] + [[0, n - 1]]
    assert sol.Solution().canFinish(n, chain) is False


def test_dense_graph_without_a_cycle():
    rng = random.Random(5)
    edges = set()
    while len(edges) < 5000:
        a, b = rng.sample(range(2000), 2)
        edges.add((max(a, b), min(a, b)))
    assert sol.Solution().canFinish(2000, [list(e) for e in edges]) is True
