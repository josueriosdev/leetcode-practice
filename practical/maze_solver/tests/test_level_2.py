"""Level 2: shortest_path finds a shortest path, or None, quickly."""

from maze import Maze, Solver
from maze.cli import main
from maze_helpers import MAZES, check_path, solve_in_subprocess

SMALL = (MAZES / "small.txt").read_text()


def test_small_maze_shortest_length():
    path = Solver(Maze.from_text(SMALL)).shortest_path()
    assert check_path(SMALL, path) == 15


def test_path_is_a_list_of_tuples():
    path = Solver(Maze.from_text(SMALL)).shortest_path()
    assert isinstance(path, list)
    assert all(isinstance(p, tuple) and len(p) == 2 for p in path)


def test_only_one_shortest_path():
    text = "S.#\n#.#\n#.E"
    assert Solver(Maze.from_text(text)).shortest_path() == [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2)]


def test_start_next_to_end():
    assert Solver(Maze.from_text("SE..")).shortest_path() == [(0, 0), (0, 1)]


def test_unreachable_end():
    assert Solver(Maze.from_text("S.#.\n..#E")).shortest_path() is None


def test_solving_twice_gives_the_same_answer():
    solver = Solver(Maze.from_text(SMALL))
    first = solver.shortest_path()
    assert len(solver.shortest_path()) == len(first)


def test_open_room(tmp_path):
    room = tmp_path / "room.txt"
    rows = ["." * 15 for _ in range(15)]
    rows[0] = "S" + rows[0][1:]
    rows[14] = rows[14][:14] + "E"
    room.write_text("\n".join(rows))
    path, _ = solve_in_subprocess(room)
    assert check_path(room.read_text(), path) == 28


def test_big_open_maze_is_fast():
    path, seconds = solve_in_subprocess(MAZES / "big_open.txt")
    assert check_path((MAZES / "big_open.txt").read_text(), path) == 398
    assert seconds < 1.0, f"took {seconds:.2f}s"


def test_big_maze_with_loops_is_fast():
    path, seconds = solve_in_subprocess(MAZES / "big_loops.txt")
    assert check_path((MAZES / "big_loops.txt").read_text(), path) == 440
    assert seconds < 1.0, f"took {seconds:.2f}s"


def test_big_unreachable_maze(tmp_path):
    rows = ["." * 200 for _ in range(200)]
    rows[0] = "S" + rows[0][1:]
    rows[197] = "." * 197 + "###"
    rows[198] = "." * 197 + "#.."
    rows[199] = "." * 197 + "#.E"
    big = tmp_path / "walled_off.txt"
    big.write_text("\n".join(rows))
    path, seconds = solve_in_subprocess(big)
    assert path is None
    assert seconds < 1.0, f"took {seconds:.2f}s"


def test_command_line(capsys):
    assert main([str(MAZES / "small.txt")]) == 0
    out = capsys.readouterr().out
    assert "S**#****" in out and "......#E" in out
    assert "15 steps" in out
