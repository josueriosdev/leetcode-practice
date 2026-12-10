"""Find a way from S to E."""

from collections import deque
from typing import List, Optional

from .cells import Position
from .grid import Maze

MAX_STEPS = 10_000


class Solver:
    def __init__(self, maze: Maze):
        self.maze = maze
        self.steps = 0

    def shortest_path(self) -> Optional[List[Position]]:
        """The path from S to E as a list of positions, both ends included."""
        queue = deque([[self.maze.start]])
        self.steps = 0
        while queue:
            self.steps += 1
            if self.steps > MAX_STEPS:
                return None
            path = queue.popleft()
            here = path[-1]
            if here == self.maze.end:
                return path
            for nxt in self.maze.neighbors(here):
                if len(path) > 1 and nxt == path[-2]:
                    continue
                queue.append(path + [nxt])
        return None
