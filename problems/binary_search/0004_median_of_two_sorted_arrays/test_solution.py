"""Tests for 4. Median of Two Sorted Arrays."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (([1, 3], [2]), 2.0),
    (([1, 2], [3, 4]), 2.5),
    (([], [1]), 1.0),
    (([2], []), 2.0),
    (([1, 1], [1, 1]), 1.0),
    (([1, 2, 3], [4, 5, 6]), 3.5),
    (([4, 5, 6], [1, 2, 3]), 3.5),
    (([100000], [100001]), 100000.5),
    (([1, 3, 5, 7, 9], [2]), 4.0),
    (([-5, 3, 6, 12, 15], [-12, -10, -6, -3, 4, 10]), 3.0),
    (([0, 0, 0, 0, 0], [-1, 0, 0, 0, 0, 0, 1]), 0.0),
    (([-1000000, 1000000], [0]), 0.0),
    (([1, 2], [-1, 3]), 1.5),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().findMedianSortedArrays(*args) == pytest.approx(expected)


def test_large_interleaved_arrays():
    evens, odds = list(range(0, 2000, 2)), list(range(1, 2000, 2))
    assert sol.Solution().findMedianSortedArrays(evens, odds) == pytest.approx(999.5)


def test_large_unequal_lengths():
    a, b = list(range(1000)), list(range(1000, 1001))
    assert sol.Solution().findMedianSortedArrays(a, b) == pytest.approx(500.0)
