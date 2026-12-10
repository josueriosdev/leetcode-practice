"""Level 1: ListIterator with get_state and set_state."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def test_iterates_in_order():
    assert list(sol.ListIterator(["a", "b", "c"])) == ["a", "b", "c"]


def test_works_in_a_for_loop_and_with_next():
    it = sol.ListIterator([1, 2, 3])
    assert next(it) == 1
    assert [x for x in it] == [2, 3]


def test_stays_exhausted():
    it = sol.ListIterator([1])
    next(it)
    for _ in range(3):
        with pytest.raises(StopIteration):
            next(it)


def test_empty_list():
    with pytest.raises(StopIteration):
        next(sol.ListIterator([]))


def test_get_state_does_not_advance():
    it = sol.ListIterator(["a", "b", "c"])
    next(it)
    it.get_state()
    it.get_state()
    assert next(it) == "b"


def test_set_state_rewinds():
    it = sol.ListIterator(["a", "b", "c"])
    next(it)
    saved = it.get_state()
    next(it)
    next(it)
    it.set_state(saved)
    assert list(it) == ["b", "c"]


def test_state_is_a_snapshot():
    it = sol.ListIterator([10, 20, 30, 40])
    saved = it.get_state()
    next(it)
    next(it)
    it.set_state(saved)
    assert next(it) == 10


def test_same_state_can_be_reused():
    it = sol.ListIterator(["a", "b", "c"])
    next(it)
    saved = it.get_state()
    for _ in range(3):
        it.set_state(saved)
        assert list(it) == ["b", "c"]


def test_state_moves_to_another_iterator():
    it = sol.ListIterator(["a", "b", "c"])
    next(it)
    next(it)
    other = sol.ListIterator(["a", "b", "c"])
    other.set_state(it.get_state())
    assert list(other) == ["c"]


def test_set_state_can_move_forward():
    ahead = sol.ListIterator([1, 2, 3, 4])
    next(ahead)
    next(ahead)
    next(ahead)
    behind = sol.ListIterator([1, 2, 3, 4])
    behind.set_state(ahead.get_state())
    assert list(behind) == [4]


def test_repeated_values_resume_at_the_right_place():
    it = sol.ListIterator([7, 7, 7, 8])
    next(it)
    next(it)
    other = sol.ListIterator([7, 7, 7, 8])
    other.set_state(it.get_state())
    assert list(other) == [7, 8]


def test_input_list_is_not_changed():
    items = [1, 2, 3]
    list(sol.ListIterator(items))
    assert items == [1, 2, 3]
