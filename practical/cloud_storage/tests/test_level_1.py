"""Level 1: add_file, get_file_size, delete_file."""

from common import load_practical

sol = load_practical(__file__)


def test_add_and_get():
    s = sol.CloudStorage()
    assert s.add_file("a.txt", 100) is True
    assert s.get_file_size("a.txt") == 100


def test_add_duplicate_keeps_original():
    s = sol.CloudStorage()
    s.add_file("a.txt", 100)
    assert s.add_file("a.txt", 5) is False
    assert s.get_file_size("a.txt") == 100


def test_get_missing():
    assert sol.CloudStorage().get_file_size("nope") is None


def test_delete_returns_size():
    s = sol.CloudStorage()
    s.add_file("a.txt", 100)
    assert s.delete_file("a.txt") == 100
    assert s.get_file_size("a.txt") is None


def test_delete_missing():
    s = sol.CloudStorage()
    assert s.delete_file("nope") is None
    s.add_file("a", 1)
    s.delete_file("a")
    assert s.delete_file("a") is None


def test_add_again_after_delete():
    s = sol.CloudStorage()
    s.add_file("a", 1)
    s.delete_file("a")
    assert s.add_file("a", 7) is True
    assert s.get_file_size("a") == 7


def test_names_are_exact():
    s = sol.CloudStorage()
    s.add_file("report", 1)
    s.add_file("report.pdf", 2)
    s.add_file("Report", 3)
    assert [s.get_file_size(n) for n in ("report", "report.pdf", "Report", "repor")] == [1, 2, 3, None]
