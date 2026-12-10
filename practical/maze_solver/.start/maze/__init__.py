"""A small maze library: parse a maze, find a path through it, draw the path."""

from .grid import Maze, MazeError
from .render import Renderer
from .solver import Solver

__all__ = ["Maze", "MazeError", "Renderer", "Solver"]
