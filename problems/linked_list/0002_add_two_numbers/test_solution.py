"""Tests for 2. Add Two Numbers. Digits are stored in reverse order, written as Python lists."""

import pytest

from common import load_solution
from common.structures import build_list, list_values

sol = load_solution(__file__)

CASES = [
    ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
    ([0], [0], [0]),
    ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),
    ([5], [5], [0, 1]),
    ([1], [9, 9, 9], [0, 0, 0, 1]),
    ([1, 8], [0], [1, 8]),
    ([0], [7, 3], [7, 3]),
    ([2, 4, 9], [5, 6, 4, 9], [7, 0, 4, 0, 1]),
]


def add(a, b):
    l1, l2 = build_list(a, sol.ListNode), build_list(b, sol.ListNode)
    return list_values(sol.Solution().addTwoNumbers(l1, l2))


@pytest.mark.parametrize("a, b, expected", CASES)
def test_cases(a, b, expected):
    assert add(a, b) == expected


def to_digits(n):
    return [int(d) for d in reversed(str(n))]


def test_hundred_digit_numbers():
    a, b = int("9" * 100), int("1" + "0" * 98 + "1")
    assert add(to_digits(a), to_digits(b)) == to_digits(a + b)


def test_numbers_too_big_for_64_bits():
    a, b = 3 ** 200 % 10 ** 100, 7 ** 150 % 10 ** 100
    assert add(to_digits(a), to_digits(b)) == to_digits(a + b)
