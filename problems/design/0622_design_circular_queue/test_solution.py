"""Tests for 622. Design Circular Queue. Cases use LeetCode's format: operations, arguments, expected outputs."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    (["MyCircularQueue", "enQueue", "enQueue", "enQueue", "enQueue", "Rear", "isFull", "deQueue", "enQueue", "Rear"],
     [[3], [1], [2], [3], [4], [], [], [], [4], []],
     [None, True, True, True, False, 3, True, True, True, 4]),
    (["MyCircularQueue", "isEmpty", "isFull", "Front", "Rear", "deQueue"],
     [[2], [], [], [], [], []],
     [None, True, False, -1, -1, False]),                                                            # empty queue
    (["MyCircularQueue", "enQueue", "isFull", "enQueue", "Front", "Rear", "deQueue", "isEmpty", "isFull"],
     [[1], [7], [], [8], [], [], [], [], []],
     [None, True, True, False, 7, 7, True, True, False]),                                            # capacity 1
    (["MyCircularQueue", "enQueue", "enQueue", "deQueue", "enQueue", "enQueue", "Front", "Rear", "isFull"],
     [[3], [1], [2], [], [3], [4], [], [], []],
     [None, True, True, True, True, True, 2, 4, True]),                                              # wraps around
    (["MyCircularQueue", "enQueue", "enQueue", "isFull", "deQueue", "isFull", "deQueue", "isEmpty"],
     [[2], [5], [6], [], [], [], [], []],
     [None, True, True, True, True, False, True, True]),
    (["MyCircularQueue", "enQueue", "deQueue", "enQueue", "deQueue", "enQueue", "Front", "Rear"],
     [[2], [1], [], [2], [], [3], [], []],
     [None, True, True, True, True, True, 3, 3]),                                                    # head keeps moving
    (["MyCircularQueue", "enQueue", "enQueue", "enQueue", "deQueue", "deQueue", "Front", "Rear", "deQueue", "Front"],
     [[3], [0], [1000], [0], [], [], [], [], [], []],
     [None, True, True, True, True, True, 0, 0, True, -1]),                                          # zero is a real value
    (["MyCircularQueue", "deQueue", "enQueue", "Front", "Rear"],
     [[2], [], [9], [], []],
     [None, False, True, 9, 9]),
]

LONG = (
    ['MyCircularQueue', 'Rear', 'Rear', 'enQueue', 'Rear', 'Front', 'isEmpty', 'Rear', 'enQueue', 'enQueue', 'deQueue', 'Rear', 'enQueue', 'isEmpty', 'Front', 'Rear', 'isFull', 'Rear', 'Front', 'Front', 'isEmpty', 'isFull', 'enQueue', 'isEmpty', 'enQueue', 'Front', 'isEmpty', 'enQueue', 'isFull', 'enQueue', 'isFull', 'Rear', 'enQueue', 'isFull', 'enQueue', 'Front', 'Rear', 'isEmpty', 'Front', 'isEmpty', 'isFull', 'Front', 'Front', 'isEmpty', 'isFull', 'Rear', 'Front', 'enQueue', 'enQueue', 'enQueue', 'enQueue'],
    [[2], [], [], [23], [], [], [], [], [38], [30], [], [], [12], [], [], [], [], [], [], [], [], [], [14], [], [33], [], [], [42], [], [10], [], [], [19], [], [17], [], [], [], [], [], [], [], [], [], [], [], [], [23], [2], [31], [16]],
    [None, -1, -1, True, 23, 23, False, 23, True, False, True, 38, True, False, 38, 12, True, 12, 38, 38, False, True, False, False, False, 38, False, False, True, False, True, 12, False, True, False, 38, 12, False, 38, False, True, 38, 38, False, True, 12, 38, False, False, False, False],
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
