"""Tests for 297. Serialize and Deserialize Binary Tree. Any string format works, as long as the tree comes back the same."""

import random
from collections import deque

import pytest

from common import load_solution
from common.structures import build_tree

sol = load_solution(__file__)


def level_order(root):
    out, q = [], deque([root])
    while q:
        n = q.popleft()
        if n is None:
            out.append(None)
        else:
            out.append(n.val)
            q.append(n.left)
            q.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


def round_trip(root):
    data = sol.Codec().serialize(root)
    assert isinstance(data, str)
    return load_solution(__file__).Codec().deserialize(data)


CASES = [
    [],
    [1],
    [1, 2, 3, None, None, 4, 5],
    [-1, 0, 1],
    [1, None, 2, None, 3],
    [0, 0, 0, 0, None, None, 0],
    [-1000, 1000, -1000],
    [3, 9, 20, None, None, 15, 7, 1, None, None, 2],
]


@pytest.mark.parametrize("values", CASES)
def test_round_trip(values):
    root = build_tree(values, sol.TreeNode)
    rebuilt = round_trip(root)
    assert level_order(rebuilt) == level_order(root)
    if root is not None:
        assert rebuilt is not root


def test_values_with_several_digits_and_signs():
    root = build_tree([12, -345, 6789, None, -10], sol.TreeNode)
    assert level_order(round_trip(root)) == [12, -345, 6789, None, -10]


def test_random_tree_of_a_thousand_nodes():
    rng = random.Random(2)
    nodes = [sol.TreeNode(rng.randint(-1000, 1000)) for _ in range(1000)]
    for i, node in enumerate(nodes[1:], 1):
        parent = nodes[rng.randrange(i)]
        while parent.left and parent.right:
            parent = parent.left if rng.random() < 0.5 else parent.right
        if parent.left is None and (parent.right is not None or rng.random() < 0.5):
            parent.left = node
        else:
            parent.right = node
    assert level_order(round_trip(nodes[0])) == level_order(nodes[0])


def test_deep_tree():
    """A line of 10,000 nodes, the most the constraints allow."""
    values = [0]
    for i in range(1, 10_000):
        values += [i, None]
    root = build_tree(values, sol.TreeNode)
    assert level_order(round_trip(root)) == level_order(root)


def test_decode_in_a_different_order_than_encoded():
    first = build_tree([1, 2, 3], sol.TreeNode)
    second = build_tree([7, None, 8, 9], sol.TreeNode)
    codec = sol.Codec()
    a, b = codec.serialize(first), codec.serialize(second)
    fresh = load_solution(__file__)
    assert level_order(fresh.Codec().deserialize(a)) == [1, 2, 3]
    assert level_order(fresh.Codec().deserialize(b)) == [7, None, 8, 9]
    assert level_order(fresh.Codec().deserialize(a)) == [1, 2, 3]
