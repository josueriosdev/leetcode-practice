"""Test helpers. These check answers; they are not part of the maze package."""

import json
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

PROBLEM = Path(__file__).resolve().parent.parent
MAZES = PROBLEM / "mazes"
ARROWS = {">": (0, 1), "<": (0, -1), "^": (-1, 0), "v": (1, 0)}


def grid_of(text):
    return [line for line in text.strip("\n").split("\n") if line]


def find(grid, symbol):
    return next((r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == symbol)


def check_path(text, path):
    """Fail the test unless `path` is a legal walk from S to E. Returns the number of steps."""
    grid = grid_of(text)
    assert path is not None, "expected a path, got None"
    assert path, "expected a path, got an empty one"
    positions = [tuple(p) for p in path]
    assert positions[0] == find(grid, "S"), f"path starts at {positions[0]}, not at S"
    assert positions[-1] == find(grid, "E"), f"path ends at {positions[-1]}, not at E"
    keys = set()
    for here, there in zip(positions, positions[1:]):
        dr, dc = there[0] - here[0], there[1] - here[1]
        assert abs(dr) + abs(dc) == 1, f"{here} -> {there} is not one move up, down, left or right"
        assert 0 <= there[0] < len(grid) and 0 <= there[1] < len(grid[0]), f"{there} is outside the maze"
        symbol, leaving = grid[there[0]][there[1]], grid[here[0]][here[1]]
        assert symbol != "#", f"{there} is a wall"
        if leaving in ARROWS:
            assert (dr, dc) == ARROWS[leaving], f"left the one-way cell {here} ({leaving}) in the wrong direction"
        if symbol in "ABCD":
            assert symbol.lower() in keys, f"went through door {symbol} at {there} without key {symbol.lower()}"
        if symbol in "abcd":
            keys.add(symbol)
    return len(positions) - 1


def path_cost(text, path):
    grid = grid_of(text)
    total = 0
    for r, c in [tuple(p) for p in path][1:]:
        symbol = grid[r][c]
        total += int(symbol) if symbol in "123456789" else 1
    return total


_CHILD = textwrap.dedent("""
    import json, sys, time
    sys.path.insert(0, sys.argv[1])
    from maze import Maze, Solver
    maze = Maze.from_file(sys.argv[2])
    solver = Solver(maze)
    start = time.perf_counter()
    result = getattr(solver, sys.argv[3])()
    elapsed = time.perf_counter() - start
    print(json.dumps({"result": result, "elapsed": elapsed}))
""")


def solve_in_subprocess(maze_file, method="shortest_path", timeout=5):
    """Run one solve in a separate process so a search that never ends cannot hang the tests."""
    try:
        proc = subprocess.run(
            [sys.executable, "-c", _CHILD, str(PROBLEM), str(maze_file), method],
            capture_output=True, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        pytest.fail(f"{method}() on {Path(maze_file).name} did not finish within {timeout} seconds")
    if proc.returncode != 0:
        pytest.fail(f"{method}() on {Path(maze_file).name} crashed:\n{proc.stderr[-2000:]}")
    if not proc.stdout.strip():
        pytest.fail(f"{method}() on {Path(maze_file).name} printed nothing (did the code call sys.exit?)")
    data = json.loads(proc.stdout.strip().splitlines()[-1])
    return data["result"], data["elapsed"]
