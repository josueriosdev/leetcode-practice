"""Level 5: weighted cells and cheapest_path."""

from maze import Maze, Solver
from maze_helpers import MAZES, check_path, path_cost, solve_in_subprocess

WEIGHTED = (MAZES / "weighted.txt").read_text()


def cheapest(text):
    return Solver(Maze.from_text(text)).cheapest_path()


def check(text, result, cost):
    assert result is not None, "expected (cost, path), got None"
    got_cost, path = result
    check_path(text, path)
    assert path_cost(text, path) == got_cost, "the cost returned does not match the path returned"
    assert got_cost == cost


def test_example():
    check(WEIGHTED, cheapest(WEIGHTED), 6)


def test_returns_a_pair():
    result = cheapest(WEIGHTED)
    assert isinstance(result, tuple) and len(result) == 2


def test_shortest_path_still_counts_steps():
    path = Solver(Maze.from_text(WEIGHTED)).shortest_path()
    assert check_path(WEIGHTED, path) == 2


def test_start_costs_nothing():
    check("SE", cheapest("SE"), 1)
    check("S9E", cheapest("S9E"), 10)


def test_no_weights_means_cost_equals_steps():
    small = (MAZES / "small.txt").read_text()
    check(small, cheapest(small), 15)


def test_unreachable():
    assert cheapest("S.#.\n..#E") is None
    assert cheapest("S.A.E") is None


def test_weights_and_keys():
    text = "S9A.E\n.###.\n1a99."
    check(text, cheapest(text), 18)


def test_weights_and_arrows():
    text = "S1<1E\n.###.\n....."
    check(text, cheapest(text), 8)


def test_big_weighted_maze():
    result, seconds = solve_in_subprocess(MAZES / "weighted_big.txt", "cheapest_path")
    text = (MAZES / "weighted_big.txt").read_text()
    assert result is not None
    check(text, (result[0], result[1]), 463)
    assert seconds < 2.0, f"took {seconds:.2f}s"
