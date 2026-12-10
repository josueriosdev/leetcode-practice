"""Level 2: MultiIterator over several lists."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def test_iterates_lists_in_order():
    assert list(sol.MultiIterator([[1, 2], [3], [4, 5]])) == [1, 2, 3, 4, 5]


@pytest.mark.parametrize("lists, expected", [
    ([[], [1], [2]], [1, 2]),
    ([[1], [], [], [2]], [1, 2]),
    ([[1], [2], []], [1, 2]),
    ([[], [], []], []),
    ([], []),
    ([[]], []),
])
def test_empty_lists_are_skipped(lists, expected):
    assert list(sol.MultiIterator(lists)) == expected


def test_stays_exhausted():
    it = sol.MultiIterator([[1], []])
    next(it)
    for _ in range(3):
        with pytest.raises(StopIteration):
            next(it)


def test_state_at_a_boundary_between_lists():
    it = sol.MultiIterator([[1, 2], [], [3], []])
    next(it)
    next(it)
    saved = it.get_state()
    assert list(it) == [3]
    it.set_state(saved)
    assert next(it) == 3


def test_rewind_across_lists():
    it = sol.MultiIterator([["a", "b"], ["c"], ["d", "e"]])
    next(it)
    saved = it.get_state()
    next(it)
    next(it)
    next(it)
    it.set_state(saved)
    assert list(it) == ["b", "c", "d", "e"]


def test_rewind_after_exhausting_everything():
    it = sol.MultiIterator([[1], [2], [3]])
    saved = it.get_state()
    assert list(it) == [1, 2, 3]
    it.set_state(saved)
    assert list(it) == [1, 2, 3]


def test_state_moves_to_another_multi_iterator():
    lists = [[1, 2], [], [3, 4]]
    it = sol.MultiIterator(lists)
    next(it)
    next(it)
    next(it)
    other = sol.MultiIterator([[1, 2], [], [3, 4]])
    other.set_state(it.get_state())
    assert list(other) == [4]


def test_get_state_does_not_advance():
    it = sol.MultiIterator([[1], [2]])
    next(it)
    it.get_state()
    assert next(it) == 2


def test_every_position_resumes_correctly():
    lists = [[], ["a"], [], ["b", "c"], ["d"], []]
    flat = ["a", "b", "c", "d"]
    for k in range(len(flat) + 1):
        it = sol.MultiIterator(lists)
        for _ in range(k):
            next(it)
        saved = it.get_state()
        fresh = sol.MultiIterator(lists)
        fresh.set_state(saved)
        assert list(fresh) == flat[k:], f"after {k} items"


def test_input_lists_are_not_changed():
    lists = [[1, 2], [3]]
    list(sol.MultiIterator(lists))
    assert lists == [[1, 2], [3]]
