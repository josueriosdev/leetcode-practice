"""Draw a path on top of a maze."""

from typing import Iterable, Optional

from .cells import PATH, Position
from .grid import Maze


class Renderer:
    def __init__(self, maze: Maze, path_symbol: str = PATH):
        self.maze = maze
        self.path_symbol = path_symbol

    def render(self, path: Optional[Iterable[Position]] = None) -> str:
        canvas = self.maze.grid
        for row, col in path or ():
            canvas[row][col] = self.path_symbol
        return "\n".join("".join(line) for line in canvas)
