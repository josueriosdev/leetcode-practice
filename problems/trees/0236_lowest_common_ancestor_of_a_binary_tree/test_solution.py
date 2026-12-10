"""Tests for 236. Lowest Common Ancestor of a Binary Tree."""

import pytest

from common import load_solution
from common.structures import build_tree, find_node

sol = load_solution(__file__)

TREE = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]

CASES = [
    (TREE, 5, 1, 3),
    (TREE, 5, 4, 5),      # a node can be its own ancestor
    (TREE, 6, 4, 5),
    (TREE, 7, 8, 3),
    (TREE, 6, 2, 5),
    (TREE, 7, 4, 2),
    (TREE, 0, 8, 1),
    (TREE, 3, 4, 3),      # the root is one of the two
    ([1, 2], 1, 2, 1),
    ([1, 2], 2, 1, 1),    # order of p and q does not matter
    ([1, None, 2, None, 3, None, 4], 3, 4, 3),   # a straight line
]


@pytest.mark.parametrize("values, p, q, expected", CASES)
def test_cases(values, p, q, expected):
    root = build_tree(values, sol.TreeNode)
    got = sol.Solution().lowestCommonAncestor(root, find_node(root, p), find_node(root, q))
    assert got is find_node(root, expected)
