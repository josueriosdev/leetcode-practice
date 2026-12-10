"""The Maze class: parsing, cell lookup and neighbours."""

from pathlib import Path
from typing import List, Optional

from .cells import DIRECTIONS, END, START, WALL, Position, step


class MazeError(ValueError):
    """Raised when maze text cannot be parsed."""


class Maze:
    def __init__(self, grid: List[List[str]]):
        if not grid or not grid[0]:
            raise MazeError("a maze needs at least one cell")
        width = len(grid[0])
        if any(len(row) != width for row in grid):
            raise MazeError("every row of a maze must have the same length")
        self.grid = grid
        self.start = self._find_one(START)
        self.end = self._find_one(END)

    @classmethod
    def from_text(cls, text: str) -> "Maze":
        lines = [line.rstrip("\r") for line in text.strip("\n").split("\n")]
        return cls([list(line) for line in lines if line])

    @classmethod
    def from_file(cls, path) -> "Maze":
        return cls.from_text(Path(path).read_text())

    @property
    def height(self) -> int:
        return len(self.grid)

    @property
    def width(self) -> int:
        return len(self.grid[0])

    def in_bounds(self, position: Position) -> bool:
        row, col = position
        return 0 <= row < self.height and 0 <= col < self.width

    def cell(self, position: Position) -> str:
        row, col = position
        return self.grid[row][col]

    def is_wall(self, position: Position) -> bool:
        return self.cell(position) == WALL

    def neighbors(self, position: Position) -> List[Position]:
        """Positions one move away that are inside the maze and not walls."""
        result = []
        for direction in DIRECTIONS:
            nxt = step(position, direction)
            if self.in_bounds(nxt) and not self.is_wall(nxt):
                result.append(nxt)
        return result

    def _find_one(self, symbol: str) -> Position:
        found: Optional[Position] = None
        for r, row in enumerate(self.grid):
            for c, value in enumerate(row):
                if value == symbol:
                    if found is not None:
                        raise MazeError(f"a maze must have exactly one {symbol!r}")
                    found = (r, c)
        if found is None:
            raise MazeError(f"a maze must have exactly one {symbol!r}")
        return found

    def __str__(self) -> str:
        return "\n".join("".join(row) for row in self.grid)
