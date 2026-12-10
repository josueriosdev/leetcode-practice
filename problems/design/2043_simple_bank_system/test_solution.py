"""Tests for 2043. Simple Bank System. Cases use LeetCode's format: operations, arguments, expected outputs."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (["Bank", "withdraw", "transfer", "deposit", "transfer", "withdraw"],
     [[[10, 100, 20, 50, 30]], [3, 10], [5, 1, 20], [5, 20], [3, 4, 15], [10, 50]],
     [None, True, True, True, False, False]),
    (["Bank", "withdraw", "withdraw"], [[[5]], [1, 5], [1, 1]], [None, True, False]),                 # exact balance, then empty
    (["Bank", "deposit", "deposit", "withdraw"], [[[0, 0]], [3, 5], [3, 5], [2, 0]], [None, False, False, True]),  # account 3 does not exist
    (["Bank", "transfer", "transfer"], [[[10, 0]], [1, 3, 5], [3, 2, 5]], [None, False, False]),     # invalid account on either side
    (["Bank", "transfer", "withdraw", "withdraw"], [[[10, 0]], [1, 2, 11], [1, 10], [2, 1]], [None, False, True, False]),  # failed transfer changes nothing
    (["Bank", "transfer", "withdraw"], [[[10, 0]], [1, 1, 10], [1, 10]], [None, True, True]),        # to the same account
    (["Bank", "deposit", "withdraw", "withdraw"], [[[0]], [1, 10**12], [1, 10**12], [1, 1]], [None, True, True, False]),
    (["Bank", "transfer", "withdraw", "withdraw"], [[[7, 3]], [1, 2, 7], [2, 10], [1, 1]], [None, True, True, False]),
]

LONG = (
    ['Bank', 'transfer', 'withdraw', 'transfer', 'withdraw', 'deposit', 'deposit', 'transfer', 'transfer', 'transfer', 'withdraw', 'transfer', 'deposit', 'deposit', 'deposit', 'transfer', 'deposit', 'deposit', 'transfer', 'withdraw', 'withdraw', 'deposit', 'transfer', 'transfer', 'transfer', 'transfer', 'withdraw', 'withdraw', 'transfer', 'withdraw', 'deposit', 'transfer', 'transfer', 'transfer', 'withdraw', 'withdraw', 'transfer', 'transfer', 'withdraw', 'withdraw', 'deposit'],
    [[[19, 11, 8, 4]], [5, 6, 10], [3, 19], [2, 4, 19], [6, 23], [1, 22], [5, 13], [1, 1, 1], [1, 4, 18], [5, 3, 25], [6, 9], [5, 1, 23], [6, 24], [1, 12], [2, 25], [1, 5, 0], [6, 12], [1, 0], [3, 5, 3], [6, 3], [1, 6], [6, 2], [4, 6, 16], [4, 3, 17], [3, 6, 12], [5, 6, 22], [1, 5], [5, 1], [2, 4, 21], [1, 23], [5, 18], [6, 5, 12], [1, 4, 16], [5, 2, 21], [4, 18], [6, 11], [4, 2, 14], [3, 1, 18], [6, 12], [2, 0], [6, 6]],
    [None, False, False, False, False, True, False, True, True, False, False, False, False, True, True, False, False, True, False, False, True, False, False, True, False, False, True, False, True, True, False, False, False, False, True, False, False, True, False, True, False],
)


def run(ops, args):
    obj = getattr(sol, ops[0])(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    assert run(ops, args) == expected


def test_long_sequence():
    ops, args, expected = LONG
    assert run(ops, args) == expected
