"""Level 1: parsing still works, and the renderer draws paths correctly."""

import pytest

from maze import Maze, MazeError, Renderer

SMALL = """\
S..#....
.#.#.##.
.#...#..
.####.#.
......#E"""

SMALL_PATH = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (2, 4), (1, 4), (0, 4),
              (0, 5), (0, 6), (0, 7), (1, 7), (2, 7), (3, 7), (4, 7)]

SMALL_DRAWN = """\
S**#****
.#*#*##*
.#***#.*
.####.#*
......#E"""


def test_parse_size_start_and_end():
    maze = Maze.from_text(SMALL)
    assert (maze.height, maze.width) == (5, 8)
    assert maze.start == (0, 0)
    assert maze.end == (4, 7)


@pytest.mark.parametrize("text", ["....", "S..\n.E.\n..E", "S.\n.E.", ""])
def test_bad_mazes_raise(text):
    with pytest.raises(MazeError):
        Maze.from_text(text)


def test_trailing_newline_and_windows_line_endings():
    assert str(Maze.from_text(SMALL + "\n")) == SMALL
    assert str(Maze.from_text(SMALL.replace("\n", "\r\n"))) == SMALL


def test_neighbors_skip_walls_and_edges():
    maze = Maze.from_text(SMALL)
    assert sorted(maze.neighbors((0, 0))) == [(0, 1), (1, 0)]
    assert sorted(maze.neighbors((2, 3))) == [(2, 2), (2, 4)]


def test_render_without_a_path():
    assert Renderer(Maze.from_text(SMALL)).render() == SMALL


def test_render_keeps_start_and_end():
    assert Renderer(Maze.from_text(SMALL)).render(SMALL_PATH) == SMALL_DRAWN


def test_render_does_not_change_the_maze():
    maze = Maze.from_text(SMALL)
    Renderer(maze).render(SMALL_PATH)
    assert str(maze) == SMALL
    assert maze.cell((0, 1)) == "."


def test_two_renders_are_independent():
    maze = Maze.from_text("S...E")
    renderer = Renderer(maze)
    assert renderer.render([(0, 0), (0, 1), (0, 2)]) == "S**.E"
    assert renderer.render([(0, 3), (0, 4)]) == "S..*E"


def test_only_open_cells_get_the_path_symbol():
    maze = Maze.from_text("S>a1A.E")
    path = [(0, c) for c in range(7)]
    assert Renderer(maze).render(path) == "S>a1A*E"


def test_custom_path_symbol():
    maze = Maze.from_text("S..E")
    assert Renderer(maze, path_symbol="o").render([(0, 0), (0, 1), (0, 2), (0, 3)]) == "SooE"
