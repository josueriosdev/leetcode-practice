"""Tests for 133. Clone Graph. Graphs are adjacency lists with 1-indexed values."""

import pytest

from common import load_solution
from common.structures import build_graph, graph_nodes, graph_to_adj

sol = load_solution(__file__)

CASES = [
    [[2, 4], [1, 3], [2, 4], [1, 3]],
    [[]],
    [[2], [1]],
    [[2, 3], [1, 3], [1, 2]],                 # a cycle
    [[2, 3, 4], [1], [1], [1]],               # a star
    [[2], [1, 3], [2, 4], [3, 5], [4]],       # a path
]


def test_empty_graph():
    assert sol.Solution().cloneGraph(None) is None


@pytest.mark.parametrize("adj", CASES)
def test_cases(adj):
    original = build_graph(adj, sol.Node)
    clone = sol.Solution().cloneGraph(original)
    assert clone is not None
    assert graph_to_adj(clone) == [sorted(n) for n in adj]      # same shape
    old = {id(n) for n in graph_nodes(original)}
    assert all(id(n) not in old for n in graph_nodes(clone))     # no node is shared
    assert len(graph_nodes(clone)) == len(adj)                   # each node copied exactly once


def test_original_is_not_changed():
    adj = [[2, 3], [1, 3], [1, 2]]
    original = build_graph(adj, sol.Node)
    sol.Solution().cloneGraph(original)
    assert graph_to_adj(original) == adj
