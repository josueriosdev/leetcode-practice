"""Characters used in maze files, and the four directions you can move in."""

from typing import Dict, Tuple

Position = Tuple[int, int]

WALL = "#"
OPEN = "."
START = "S"
END = "E"
PATH = "*"

DIRECTIONS: Dict[str, Position] = {
    "up": (-1, 0),
    "right": (0, 1),
    "down": (1, 0),
    "left": (0, -1),
}


def step(position: Position, direction: str) -> Position:
    """The position one move away from `position` in `direction`."""
    dr, dc = DIRECTIONS[direction]
    return position[0] + dr, position[1] + dc
