"""Tests for 198. House Robber."""

import signal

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
    ([1, 2, 3, 1], 4),
    ([2, 7, 9, 3, 1], 12),
    ([0], 0),
    ([5], 5),
    ([2, 1], 2),
    ([1, 3, 1], 3),
    ([2, 1, 1, 2], 4),
    ([4, 1, 2, 7, 5, 3, 1], 14),
    ([0, 0, 0], 0),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().rob(list(nums)) == expected


def test_longest_street():
    assert sol.Solution().rob([400] * 100) == 20_000
    assert sol.Solution().rob([1, 400] * 50) == 20_000
