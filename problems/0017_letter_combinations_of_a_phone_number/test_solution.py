"""Tests for 17. Letter Combinations of a Phone Number. Any order is accepted."""

import pytest

from common import load_solution

sol = load_solution(__file__)

KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

CASES = [
    ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
    ("2", ["a", "b", "c"]),
    ("9", ["w", "x", "y", "z"]),
    ("77", ["pp", "pq", "pr", "ps", "qp", "qq", "qr", "qs", "rp", "rq", "rr", "rs", "sp", "sq", "sr", "ss"]),
]


@pytest.mark.parametrize("digits, expected", CASES)
def test_cases(digits, expected):
    assert sorted(sol.Solution().letterCombinations(digits)) == sorted(expected)


@pytest.mark.parametrize("digits", ["79", "2345", "9999", "7273"])
def test_every_combination_once(digits):
    out = sol.Solution().letterCombinations(digits)
    count = 1
    for d in digits:
        count *= len(KEYS[d])
    assert len(out) == count
    assert len(set(out)) == count
    assert all(len(w) == len(digits) and all(c in KEYS[d] for c, d in zip(w, digits)) for w in out)
