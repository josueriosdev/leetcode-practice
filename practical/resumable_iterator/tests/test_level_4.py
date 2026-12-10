"""Level 4: FileIterator, and MultiIterator over files and lists."""

import json

import pytest

from common import load_practical

sol = load_practical(__file__)

NOTES = "first\n\n  second\nthird\n"


def write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text)
    return str(path)


def through_json(state):
    return json.loads(json.dumps(state))


def test_lines_are_stripped_and_blanks_skipped(tmp_path):
    path = write(tmp_path, "notes.txt", NOTES)
    assert list(sol.FileIterator(path)) == ["first", "second", "third"]


@pytest.mark.parametrize("text, expected", [
    ("", []),
    ("\n\n   \n\t\n", []),
    ("only", ["only"]),
    ("a\nb", ["a", "b"]),
    ("  a  \n\n\n  b\t\n", ["a", "b"]),
])
def test_file_edge_cases(tmp_path, text, expected):
    assert list(sol.FileIterator(write(tmp_path, "f.txt", text))) == expected


def test_file_state_on_a_new_file_iterator(tmp_path):
    path = write(tmp_path, "notes.txt", NOTES)
    it = sol.FileIterator(path)
    next(it)
    saved = through_json(it.get_state())
    assert list(it) == ["second", "third"]
    again = sol.FileIterator(path)
    again.set_state(saved)
    assert next(again) == "second"


def test_file_every_position(tmp_path):
    text = "\n".join(["", "a", "", "b", "c", "   ", "d", ""])
    path = write(tmp_path, "f.txt", text)
    flat = ["a", "b", "c", "d"]
    for k in range(len(flat) + 1):
        it = sol.FileIterator(path)
        for _ in range(k):
            next(it)
        fresh = sol.FileIterator(path)
        fresh.set_state(through_json(it.get_state()))
        assert list(fresh) == flat[k:], f"after {k} lines"


def test_file_rewind_on_the_same_iterator(tmp_path):
    path = write(tmp_path, "f.txt", "1\n2\n3\n")
    it = sol.FileIterator(path)
    saved = it.get_state()
    assert list(it) == ["1", "2", "3"]
    it.set_state(saved)
    assert list(it) == ["1", "2", "3"]


def test_repeated_lines(tmp_path):
    path = write(tmp_path, "f.txt", "x\nx\nx\ny\n")
    it = sol.FileIterator(path)
    next(it)
    next(it)
    fresh = sol.FileIterator(path)
    fresh.set_state(through_json(it.get_state()))
    assert list(fresh) == ["x", "y"]


def test_multi_iterator_mixes_files_and_lists(tmp_path):
    path = write(tmp_path, "notes.txt", NOTES)
    mixed = sol.MultiIterator([["x"], sol.FileIterator(path), []])
    assert list(mixed) == ["x", "first", "second", "third"]


def test_multi_iterator_with_files_every_position(tmp_path):
    a = write(tmp_path, "a.txt", "a1\n\na2\n")
    empty = write(tmp_path, "empty.txt", "\n\n")
    b = write(tmp_path, "b.txt", "b1")

    def build():
        return sol.MultiIterator([sol.FileIterator(empty), sol.FileIterator(a), [], ["m"],
                                  sol.FileIterator(empty), sol.FileIterator(b)])

    flat = ["a1", "a2", "m", "b1"]
    for k in range(len(flat) + 1):
        it = build()
        for _ in range(k):
            next(it)
        fresh = build()
        fresh.set_state(through_json(it.get_state()))
        assert list(fresh) == flat[k:], f"after {k} items"


def test_multi_iterator_with_files_rewinds(tmp_path):
    a = write(tmp_path, "a.txt", "1\n2\n")
    b = write(tmp_path, "b.txt", "3\n4\n")
    it = sol.MultiIterator([sol.FileIterator(a), sol.FileIterator(b)])
    next(it)
    saved = it.get_state()
    assert list(it) == ["2", "3", "4"]
    it.set_state(saved)
    assert list(it) == ["2", "3", "4"]


def test_list_and_multi_still_work():
    assert list(sol.ListIterator([1, 2])) == [1, 2]
    assert list(sol.MultiIterator([[1], [], [2]])) == [1, 2]


def test_file_iterator_after_the_end(tmp_path):
    path = write(tmp_path, "notes.txt", NOTES)
    it = sol.FileIterator(path)
    assert list(it) == ["first", "second", "third"]
    for _ in range(2):
        with pytest.raises(StopIteration):
            next(it)
    state = through_json(it.get_state())
    fresh = sol.FileIterator(path)
    fresh.set_state(state)
    with pytest.raises(StopIteration):
        next(fresh)
