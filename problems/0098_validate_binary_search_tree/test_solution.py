"""Tests for 98. Validate Binary Search Tree. Trees are level-order lists, None is a gap."""

import pytest

from common import load_solution
from common.structures import build_tree

sol = load_solution(__file__)

CASES = [
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),
    ([1], True),
    ([2, 2, 2], False),                                  # equal values are not allowed
    ([1, 1], False),
    ([0, -1], True),
    ([2147483647], True),
    ([-2147483648], True),
    ([3, 1, 5, 0, 2, 4, 6], True),
    ([5, 4, 6, None, None, 3, 7], False),                # 3 is right of 5 but smaller than it
    ([10, 5, 15, None, None, 6, 20], False),             # 6 is right of 10 but smaller than it
    ([32, 26, 47, 19, None, None, 56, None, 27], False),  # 27 is left of 32 but right of 26
    ([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], True),
]


@pytest.mark.parametrize("values, expected", CASES)
def test_cases(values, expected):
    root = build_tree(values, sol.TreeNode)
    assert sol.Solution().isValidBST(root) is expected
