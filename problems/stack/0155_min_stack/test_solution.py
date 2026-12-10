"""Tests for 155. Min Stack. Cases use LeetCode's format: operations, arguments, expected outputs."""

import time

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
     [[], [-2], [0], [-3], [], [], [], []],
     [None, None, None, None, -3, None, 0, -2]),
    (["MinStack", "push", "push", "push", "getMin", "pop", "getMin"],
     [[], [0], [1], [0], [], [], []],
     [None, None, None, None, 0, None, 0]),
    (["MinStack", "push", "push", "push", "push", "getMin", "pop", "getMin", "pop", "getMin", "pop", "getMin"],
     [[], [2], [0], [3], [0], [], [], [], [], [], [], []],
     [None, None, None, None, None, 0, None, 0, None, 0, None, 2]),
    (["MinStack", "push", "top", "getMin"],
     [[], [5], [], []],
     [None, None, 5, 5]),
    (["MinStack", "push", "push", "getMin", "top", "pop", "getMin", "top"],
     [[], [-2147483648], [2147483647], [], [], [], [], []],
     [None, None, None, -2147483648, 2147483647, None, -2147483648, -2147483648]),
    (["MinStack", "push", "push", "push", "getMin", "pop", "getMin", "pop", "getMin"],
     [[], [3], [2], [1], [], [], [], [], []],
     [None, None, None, None, 1, None, 2, None, 3]),
    (["MinStack", "push", "push", "pop", "push", "getMin", "top"],
     [[], [1], [-1], [], [4], [], []],
     [None, None, None, None, None, 1, 4]),
    (["MinStack", "push", "push", "push", "pop", "pop", "push", "getMin"],
     [[], [-1], [-5], [-9], [], [], [7], []],
     [None, None, None, None, None, None, None, -1]),
]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    obj = getattr(sol, ops[0])(*args[0])
    got = [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]
    assert got == expected


def test_get_min_takes_constant_time():
    s = sol.MinStack()
    n = 30_000
    for v in range(n, 0, -1):
        s.push(v)
    start = time.perf_counter()
    assert all(s.getMin() == 1 for _ in range(n))
    assert time.perf_counter() - start < 1.0


def test_pop_takes_constant_time():
    s = sol.MinStack()
    n = 30_000
    for v in range(n, 0, -1):
        s.push(v)
    start = time.perf_counter()
    for v in range(1, n + 1):
        assert s.getMin() == v
        s.pop()
    assert time.perf_counter() - start < 1.0
