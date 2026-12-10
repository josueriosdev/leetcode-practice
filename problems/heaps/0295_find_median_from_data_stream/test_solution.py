"""Tests for 295. Find Median from Data Stream. Cases use LeetCode's format: operations, arguments, expected outputs."""

import random
import signal
import time

import pytest

from common import load_solution

sol = load_solution(__file__)


@pytest.fixture(autouse=True)
def time_limit():
    """Fail a test that runs past 10 seconds instead of hanging."""
    def stop(*_):
        pytest.fail("ran for more than 10 seconds; is the solution exponential or quadratic?")

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(10)
    yield
    signal.alarm(0)


CASES = [
    (["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
     [[], [1], [2], [], [3], []],
     [None, None, None, 1.5, None, 2.0]),
    (["MedianFinder", "addNum", "findMedian"], [[], [-7], []], [None, None, -7.0]),
    (["MedianFinder", "addNum", "addNum", "findMedian"], [[], [-1], [-2], []], [None, None, None, -1.5]),
    (["MedianFinder", "addNum", "addNum", "addNum", "findMedian"], [[], [5], [5], [5], []], [None, None, None, None, 5.0]),
    (["MedianFinder", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"],
     [[], [6], [], [10], [], [2], [], [6], []],
     [None, None, 6.0, None, 8.0, None, 6.0, None, 6.0]),
    (["MedianFinder", "addNum", "addNum", "addNum", "addNum", "findMedian"],
     [[], [4], [3], [2], [1], []],
     [None, None, None, None, None, 2.5]),
    (["MedianFinder", "addNum", "addNum", "findMedian"], [[], [-100000], [100000], []], [None, None, None, 0.0]),
]


def run(ops, args):
    obj = getattr(sol, ops[0])(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


def same(got, expected):
    return all(e is None and g is None or e is not None and g == pytest.approx(e) for g, e in zip(got, expected))


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    got = run(ops, args)
    assert len(got) == len(expected) and same(got, expected), got


def test_long_stream_with_a_median_after_every_number():
    rng = random.Random(9)
    finder = sol.MedianFinder()
    seen = []
    start = time.perf_counter()
    for i in range(10_000):
        x = rng.randint(-100_000, 100_000)
        finder.addNum(x)
        seen.append(x)
        if i % 997 == 0:
            ordered = sorted(seen)
            n = len(ordered)
            expected = ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
            assert finder.findMedian() == pytest.approx(expected)
        else:
            finder.findMedian()
    assert time.perf_counter() - start < 2, "findMedian should not sort everything on each call"
