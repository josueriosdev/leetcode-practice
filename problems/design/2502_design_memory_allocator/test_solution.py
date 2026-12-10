"""Tests for 2502. Design Memory Allocator. Cases use LeetCode's format: operations, arguments, expected outputs."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (["Allocator", "allocate", "allocate", "allocate", "freeMemory", "allocate", "allocate", "allocate", "freeMemory", "allocate", "freeMemory"],
     [[10], [1, 1], [1, 2], [1, 3], [2], [3, 4], [1, 1], [1, 1], [1], [10, 2], [7]],
     [None, 0, 1, 2, 1, 3, 1, 6, 3, -1, 0]),
    (["Allocator", "allocate", "allocate"], [[3], [3, 1], [1, 2]], [None, 0, -1]),                    # full
    (["Allocator", "allocate"], [[3], [4, 1]], [None, -1]),                                          # bigger than memory
    (["Allocator", "allocate", "allocate", "allocate", "freeMemory", "allocate"],
     [[6], [2, 1], [2, 2], [2, 3], [2], [2, 4]],
     [None, 0, 2, 4, 2, 2]),                                                                         # reuses the freed hole
    (["Allocator", "allocate", "allocate", "allocate", "freeMemory", "freeMemory", "allocate"],
     [[6], [1, 1], [1, 2], [1, 1], [1], [1], [2, 5]],
     [None, 0, 1, 2, 2, 0, 2]),                                                                      # one id owns two blocks; freeing twice; cell 0 alone is too small
    (["Allocator", "allocate", "allocate", "allocate", "freeMemory", "allocate"],
     [[5], [1, 1], [1, 2], [1, 3], [2], [2, 4]],
     [None, 0, 1, 2, 1, 3]),                                                                         # a 1-cell hole is too small for 2
    (["Allocator", "allocate", "allocate", "freeMemory", "freeMemory", "allocate"],
     [[4], [2, 1], [2, 2], [1], [2], [4, 3]],
     [None, 0, 2, 2, 2, 0]),                                                                         # freed blocks join up
    (["Allocator", "freeMemory"], [[4], [7]], [None, 0]),
    (["Allocator", "allocate", "allocate", "freeMemory", "allocate", "allocate"],
     [[5], [2, 1], [1, 2], [1], [1, 3], [3, 4]],
     [None, 0, 2, 2, 0, -1]),                                                                        # leftmost free block that fits
]

LONG = (
    ['Allocator', 'freeMemory', 'freeMemory', 'freeMemory', 'allocate', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'allocate', 'freeMemory', 'freeMemory', 'allocate', 'allocate', 'allocate', 'allocate', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'allocate', 'freeMemory', 'allocate', 'allocate', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'allocate', 'allocate', 'allocate', 'freeMemory', 'allocate', 'freeMemory', 'freeMemory', 'freeMemory', 'freeMemory', 'allocate'],
    [[9], [1], [2], [2], [4, 2], [1, 2], [2, 4], [4, 2], [1], [4, 2], [1, 2], [2], [3], [2, 2], [2, 4], [3, 4], [2, 3], [3, 1], [3, 1], [3, 4], [2], [2, 1], [1, 3], [1], [4, 3], [1, 4], [2, 2], [2, 4], [3, 3], [1], [3, 3], [1, 2], [3, 2], [1, 3], [3], [1, 2], [3], [2], [1], [4], [3, 3]],
    [None, 0, 0, 0, 0, 4, 5, -1, 0, -1, 7, 6, 0, 0, 2, -1, 7, -1, -1, -1, 2, 0, 4, 2, -1, 0, -1, -1, -1, 0, -1, 1, -1, -1, 3, 4, 0, 2, 0, 5, 0],
)


def run(ops, args):
    obj = getattr(sol, ops[0])(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    assert run(ops, args) == expected


def test_long_sequence():
    ops, args, expected = LONG
    assert run(ops, args) == expected
