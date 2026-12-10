"""Level 3: one-way cells."""

import pytest

from maze import Maze, Renderer, Solver
from maze_helpers import MAZES, check_path

ONE_WAY = (MAZES / "one_way.txt").read_text()


def solve(text):
    return Solver(Maze.from_text(text)).shortest_path()


def test_enter_from_the_side_and_leave_in_the_arrow_direction():
    assert solve(ONE_WAY) == [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0)]


def test_arrow_blocks_the_short_way():
    text = "S.....\n#^##v#\nE....."
    assert check_path(text, solve(text)) == 10


def test_arrows_in_a_row():
    assert check_path("S>>>E", solve("S>>>E")) == 4


def test_arrows_pointing_back_make_the_end_unreachable():
    assert solve("S<<<E") is None


@pytest.mark.parametrize("text", ["S>E", "E<S", "S\nv\nE", "E\n^\nS"])
def test_each_arrow_direction(text):
    assert check_path(text, solve(text)) == 2


def test_arrow_into_a_wall_is_a_dead_end():
    text = "Sv.E\n.#.#\n...."
    assert check_path(text, solve(text)) == 7
    assert solve("S>#E") is None


def test_arrow_pointing_off_the_edge():
    assert check_path("S.>\n..E", solve("S.>\n..E")) == 3


def test_rendering_leaves_arrows_alone():
    maze = Maze.from_text(ONE_WAY)
    assert Renderer(maze).render(Solver(maze).shortest_path()) == "S*v.\n##*#\nE**."


def test_level_2_mazes_still_work():
    small = (MAZES / "small.txt").read_text()
    assert check_path(small, solve(small)) == 15
