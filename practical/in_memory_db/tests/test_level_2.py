"""Level 2: scan and scan_by_prefix."""

from common import load_practical

sol = load_practical(__file__)


def filled():
    d = sol.InMemoryDB()
    d.set(1, "u", "city", "nyc")
    d.set(2, "u", "age", "30")
    d.set(3, "u", "cat", "yes")
    return d


def test_scan_sorted_by_field():
    assert filled().scan(4, "u") == [("age", "30"), ("cat", "yes"), ("city", "nyc")]


def test_scan_missing_record():
    assert filled().scan(4, "nobody") == []


def test_scan_by_prefix():
    d = filled()
    assert d.scan_by_prefix(4, "u", "c") == [("cat", "yes"), ("city", "nyc")]
    assert d.scan_by_prefix(5, "u", "ci") == [("city", "nyc")]
    assert d.scan_by_prefix(6, "u", "z") == []
    assert d.scan_by_prefix(7, "nobody", "c") == []


def test_empty_prefix_matches_everything():
    d = filled()
    assert d.scan_by_prefix(4, "u", "") == d.scan(5, "u")


def test_prefix_equal_to_whole_field_name():
    d = filled()
    assert d.scan_by_prefix(4, "u", "cat") == [("cat", "yes")]


def test_scan_reflects_updates_and_deletes():
    d = filled()
    d.set(4, "u", "age", "31")
    d.delete(5, "u", "cat")
    assert d.scan(6, "u") == [("age", "31"), ("city", "nyc")]


def test_scan_only_sees_its_own_record():
    d = filled()
    d.set(4, "v", "aaa", "other")
    assert d.scan(5, "u") == [("age", "30"), ("cat", "yes"), ("city", "nyc")]


def test_scan_after_every_field_is_deleted():
    d = sol.InMemoryDB()
    d.set(1, "k", "f", "v")
    d.delete(2, "k", "f")
    assert d.scan(3, "k") == []
