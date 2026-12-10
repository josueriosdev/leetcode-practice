"""Tests for 735. Asteroid Collision."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ([5, 10, -5], [5, 10]),
    ([8, -8], []),
    ([10, 2, -5], [10]),
    ([-2, -1, 1, 2], [-2, -1, 1, 2]),
    ([1, -2, -2, -2], [-2, -2, -2]),
    ([-2, 2, -1, -2], [-2]),
    ([5], [5]),
    ([-5], [-5]),
    ([3, 5, -6, 2, -1, 4], [-6, 2, 4]),
    ([1, -1, -2, -2], [-2, -2]),
    ([2, 1, -1, -2], []),
    ([1, 2, 3, -3], [1, 2]),
]


@pytest.mark.parametrize("asteroids, expected", CASES)
def test_cases(asteroids, expected):
    assert sol.Solution().asteroidCollision(list(asteroids)) == expected


def test_one_big_asteroid_clears_a_long_line():
    asteroids = [1] * 9_999 + [-1000]
    assert sol.Solution().asteroidCollision(asteroids) == [-1000]
