"""Tests for 227. Basic Calculator II. Division truncates toward zero."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    ("3+2*2", 7),
    (" 3/2 ", 1),
    (" 3+5 / 2 ", 5),
    ("42", 42),
    ("0", 0),
    ("1-1+1", 1),
    ("14-3/2", 13),
    ("2*3+4", 10),
    ("1+2*5/3+6/4*2", 6),
    ("100/10/3", 3),
    ("1-2*3", -5),
    ("12 - 3 * 4 / 5", 10),
    ("0-7/2", -3),
    ("2147483647", 2147483647),
]


@pytest.mark.parametrize("s, expected", CASES)
def test_cases(s, expected):
    assert sol.Solution().calculate(s) == expected


def test_long_expression():
    s = "+".join(["1"] * 150_000)
    assert sol.Solution().calculate(s) == 150_000
