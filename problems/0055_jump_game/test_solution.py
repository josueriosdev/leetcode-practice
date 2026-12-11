"""Tests for 55. Jump Game."""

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
    ([2, 3, 1, 1, 4], True),
    ([3, 2, 1, 0, 4], False),
    ([0], True),
    ([0, 1], False),
    ([1, 0, 1], False),
    ([2, 0, 0], True),
    ([1, 1, 0, 1], False),
    ([3, 0, 8, 2, 0, 0, 1], True),
    ([2, 0, 1, 0, 1], False),
    ([1, 2, 0, 1], True),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_cases(nums, expected):
    assert sol.Solution().canJump(list(nums)) is expected


def test_long_inputs():
    assert sol.Solution().canJump([1] * 10_000) is True
    assert sol.Solution().canJump([1] * 5_000 + [0] + [1] * 4_999) is False
    assert sol.Solution().canJump([9_999] + [0] * 9_999) is True


def test_many_ways_to_get_stuck():
    assert sol.Solution().canJump([2] * 40 + [0, 0, 1]) is False
