"""Tests for 124. Binary Tree Maximum Path Sum. Trees are level-order lists, None is a gap."""

import pytest

from common import load_solution
from common.structures import build_tree

sol = load_solution(__file__)

CASES = [
    ([1, 2, 3], 6),
    ([-10, 9, 20, None, None, 15, 7], 42),
    ([-3], -3),
    ([-2, -1], -1),
    ([-1, -2, -3], -1),
    ([2, -1], 2),
    ([1, -2, 3], 4),
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),
    ([9, 6, -3, None, None, -6, 2, None, None, 2, None, -6, -6, -6], 16),
    ([1, -1, -1, 1, 1, 1, 1], 1),
    ([10, -20, -20, 30, 30, 30, 30], 40),
    ([0, -1000, 1000], 1000),
]


@pytest.mark.parametrize("values, expected", CASES)
def test_cases(values, expected):
    assert sol.Solution().maxPathSum(build_tree(values, sol.TreeNode)) == expected


def test_very_deep_tree():
    """30,000 nodes in a line, the most the constraints allow."""
    n = 30_000
    assert sol.Solution().maxPathSum(build_tree([1] + [None, 1] * (n - 1), sol.TreeNode)) == n
    assert sol.Solution().maxPathSum(build_tree([-1] + [None, -1] * (n - 1), sol.TreeNode)) == -1
