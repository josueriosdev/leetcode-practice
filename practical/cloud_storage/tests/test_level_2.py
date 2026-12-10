"""Level 2: get_n_largest."""

from common import load_practical

sol = load_practical(__file__)


def example():
    s = sol.CloudStorage()
    s.add_file("img/a.png", 300)
    s.add_file("img/b.png", 500)
    s.add_file("img/c.png", 300)
    s.add_file("doc.txt", 900)
    return s


def test_largest_with_prefix():
    assert example().get_n_largest("img/", 2) == [("img/b.png", 500), ("img/a.png", 300)]


def test_ties_break_by_name():
    assert example().get_n_largest("img/", 10) == [("img/b.png", 500), ("img/a.png", 300), ("img/c.png", 300)]


def test_no_match():
    assert example().get_n_largest("x", 3) == []
    assert sol.CloudStorage().get_n_largest("", 3) == []


def test_empty_prefix_matches_all():
    assert example().get_n_largest("", 2) == [("doc.txt", 900), ("img/b.png", 500)]


def test_prefix_is_a_prefix_not_a_substring():
    s = example()
    s.add_file("old/img/z.png", 1000)
    assert s.get_n_largest("img/", 1) == [("img/b.png", 500)]


def test_deleted_files_drop_out():
    s = example()
    s.delete_file("img/b.png")
    assert s.get_n_largest("img/", 1) == [("img/a.png", 300)]


def test_whole_name_as_prefix():
    assert example().get_n_largest("doc.txt", 5) == [("doc.txt", 900)]


def test_n_zero():
    assert example().get_n_largest("", 0) == []
