"""Tests for 22. Generate Parentheses. Any order is accepted."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (1, ["()"]),
    (2, ["(())", "()()"]),
    (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
]

CATALAN = {4: 14, 5: 42, 6: 132, 7: 429, 8: 1430}


def balanced(s):
    depth = 0
    for c in s:
        depth += 1 if c == "(" else -1
        if depth < 0:
            return False
    return depth == 0


@pytest.mark.parametrize("n, expected", CASES)
def test_cases(n, expected):
    assert sorted(sol.Solution().generateParenthesis(n)) == sorted(expected)


@pytest.mark.parametrize("n", sorted(CATALAN))
def test_every_valid_string_once(n):
    out = sol.Solution().generateParenthesis(n)
    assert len(out) == CATALAN[n]
    assert len(set(out)) == len(out)
    assert all(len(s) == 2 * n and set(s) <= {"(", ")"} and balanced(s) for s in out)
