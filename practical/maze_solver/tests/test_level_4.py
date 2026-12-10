"""Level 4: keys and doors."""

from maze import Maze, Solver
from maze_helpers import MAZES, check_path, solve_in_subprocess

KEYS = (MAZES / "keys.txt").read_text()


def solve(text):
    return Solver(Maze.from_text(text)).shortest_path()


def test_fetch_the_key_then_come_back():
    assert check_path(KEYS, solve(KEYS)) == 14


def test_door_without_its_key():
    assert solve("S.A.E") is None


def test_key_behind_its_own_door():
    assert solve("S.Aa.E") is None


def test_one_key_opens_every_door_with_its_letter():
    assert check_path("SaA.A.E", solve("SaA.A.E")) == 6


def test_several_keys():
    assert check_path("SbaBA.E", solve("SbaBA.E")) == 6
    assert check_path("Sd.D.E", solve("Sd.D.E")) == 5
    assert solve("S.D.E") is None


def test_open_route_beats_a_door_route():
    text = "S.A.E\n.###.\n.a..."
    assert check_path(text, solve(text)) == 8


def test_keys_and_arrows_together():
    assert check_path("a.S>A.E", solve("a.S>A.E")) == 8
    assert solve("a<S.A.E") is None


def test_medium_maze_with_three_doors_on_the_way():
    path, seconds = solve_in_subprocess(MAZES / "keys_medium.txt")
    assert check_path((MAZES / "keys_medium.txt").read_text(), path) == 310
    assert seconds < 2.0, f"took {seconds:.2f}s"


def test_earlier_levels_still_work():
    one_way = (MAZES / "one_way.txt").read_text()
    assert check_path(one_way, solve(one_way)) == 6
