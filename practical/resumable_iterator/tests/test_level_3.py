"""Level 3: states survive JSON and work on new iterators."""

import json

import pytest

from common import load_practical

sol = load_practical(__file__)


def through_json(state):
    return json.loads(json.dumps(state))


def test_list_iterator_state_through_json():
    it = sol.ListIterator(["a", "b", "c"])
    next(it)
    fresh = sol.ListIterator(["a", "b", "c"])
    fresh.set_state(through_json(it.get_state()))
    assert list(fresh) == ["b", "c"]


def test_multi_iterator_state_through_json():
    it = sol.MultiIterator([["a"], ["b", "c"]])
    next(it)
    next(it)
    fresh = sol.MultiIterator([["a"], ["b", "c"]])
    fresh.set_state(through_json(it.get_state()))
    assert list(fresh) == ["c"]


def test_every_list_position_through_json():
    items = [3, 1, 4, 1, 5]
    for k in range(len(items) + 1):
        it = sol.ListIterator(items)
        for _ in range(k):
            next(it)
        fresh = sol.ListIterator(items)
        fresh.set_state(through_json(it.get_state()))
        assert list(fresh) == items[k:], f"after {k} items"


def test_every_multi_position_through_json():
    lists = [[], [1, 2], [], [], [3], [4, 5, 6], []]
    flat = [1, 2, 3, 4, 5, 6]
    for k in range(len(flat) + 1):
        it = sol.MultiIterator(lists)
        for _ in range(k):
            next(it)
        fresh = sol.MultiIterator(lists)
        fresh.set_state(through_json(it.get_state()))
        assert list(fresh) == flat[k:], f"after {k} items"


def test_state_at_the_very_end():
    it = sol.MultiIterator([[1], [2], []])
    list(it)
    fresh = sol.MultiIterator([[1], [2], []])
    fresh.set_state(through_json(it.get_state()))
    with pytest.raises(StopIteration):
        next(fresh)


def test_state_after_stop_iteration():
    it = sol.ListIterator([1, 2])
    list(it)
    with pytest.raises(StopIteration):
        next(it)
    fresh = sol.ListIterator([1, 2])
    fresh.set_state(through_json(it.get_state()))
    with pytest.raises(StopIteration):
        next(fresh)


def test_state_at_the_start_on_an_empty_multi_iterator():
    it = sol.MultiIterator([[], []])
    fresh = sol.MultiIterator([[], []])
    fresh.set_state(through_json(it.get_state()))
    assert list(fresh) == []


def test_saved_states_applied_out_of_order():
    lists = [["a", "b"], ["c", "d"]]
    it = sol.MultiIterator(lists)
    next(it)
    first = through_json(it.get_state())
    next(it)
    next(it)
    second = through_json(it.get_state())
    fresh = sol.MultiIterator(lists)
    fresh.set_state(second)
    assert next(fresh) == "d"
    fresh.set_state(first)
    assert list(fresh) == ["b", "c", "d"]


def test_restored_iterator_gives_a_working_state_too():
    lists = [[1], [2, 3], [4]]
    it = sol.MultiIterator(lists)
    next(it)
    a = sol.MultiIterator(lists)
    a.set_state(through_json(it.get_state()))
    next(a)
    b = sol.MultiIterator(lists)
    b.set_state(through_json(a.get_state()))
    assert list(b) == [3, 4]
