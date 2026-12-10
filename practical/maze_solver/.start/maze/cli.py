"""Solve a maze file and print it: python3 -m maze.cli mazes/small.txt"""

import sys

from .grid import Maze
from .render import Renderer
from .solver import Solver


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("usage: python3 -m maze.cli <maze file>")
        return 2
    maze = Maze.from_file(args[0])
    path = Solver(maze).shortest_path()
    if path is None:
        print("no path")
        return 1
    print(Renderer(maze).render(path))
    print(f"{len(path) - 1} steps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
