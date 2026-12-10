"""Level 3: dependencies."""

import pytest

from common import load_practical

sol = load_practical(__file__)


def test_waits_for_dependencies():
    q = sol.WorkQueue()
    q.add(1, "test", depends_on=["build"])
    q.add(2, "build")
    t = q.reserve(3)
    assert q.task_of(t) == "build"
    assert q.reserve(4) is None
    q.complete(5, t)
    assert q.task_of(q.reserve(6)) == "test"


def test_needs_every_dependency_done():
    q = sol.WorkQueue()
    q.add(1, "c", depends_on=["a", "b"])
    q.add(2, "a")
    q.add(3, "b")
    ta, tb = q.reserve(4), q.reserve(5)
    q.complete(6, ta)
    assert q.reserve(7) is None
    q.complete(8, tb)
    assert q.task_of(q.reserve(9)) == "c"


def test_dependency_never_added_keeps_waiting():
    q = sol.WorkQueue()
    q.add(1, "a", depends_on=["ghost"])
    assert q.reserve(2) is None
    assert q.status("a") == "waiting"


def test_order_ignores_when_dependencies_finished():
    q = sol.WorkQueue()
    q.add(1, "late", depends_on=["dep"])
    q.add(2, "dep")
    q.add(3, "plain")
    t = q.reserve(4)
    assert q.task_of(t) == "dep"
    q.complete(5, t)
    assert q.task_of(q.reserve(6)) == "late"   # added before "plain"


def test_cycles_are_rejected_and_change_nothing():
    q = sol.WorkQueue()
    with pytest.raises(ValueError):
        q.add(0, "self", depends_on=["self"])
    assert q.status("self") is None
    q.add(1, "a", depends_on=["b"])
    q.add(2, "b", depends_on=["c"])
    with pytest.raises(ValueError):
        q.add(3, "c", depends_on=["a"])
    assert q.status("c") is None
    assert q.add(4, "c") is True            # the rejected add left nothing behind
    t = q.reserve(5)
    assert q.task_of(t) == "c"


def test_duplicate_id_returns_false_before_cycle_check():
    q = sol.WorkQueue()
    q.add(1, "a")
    assert q.add(2, "a", depends_on=["a"]) is False


def test_diamond_is_not_a_cycle():
    q = sol.WorkQueue()
    q.add(1, "top")
    q.add(2, "left", depends_on=["top"])
    q.add(3, "right", depends_on=["top"])
    assert q.add(4, "bottom", depends_on=["left", "right"]) is True


def test_death_takes_dependents_with_it_in_add_order():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "deploy", depends_on=["build", "test"])
    q.add(2, "build")
    q.add(3, "test", depends_on=["build"])
    q.add(4, "build2", depends_on=["deploy"])
    q.add(5, "other")
    q.fail(7, q.reserve(6))
    assert q.dead_letter() == ["build", "deploy", "test", "build2"]
    assert q.status("other") == "waiting"


def test_indirect_dependent_added_earlier_still_sorted_by_add_order():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "x", depends_on=["y"])
    q.add(2, "y", depends_on=["z"])
    q.add(3, "z")
    q.fail(5, q.reserve(4))
    assert q.dead_letter() == ["z", "x", "y"]


def test_only_dependents_of_the_dead_task_die():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "a")
    q.add(2, "b", depends_on=["a"])
    q.add(3, "c", depends_on=["a"])
    q.complete(5, q.reserve(4))      # a done
    q.complete(7, q.reserve(6))      # b done
    q.add(8, "d", depends_on=["c"])
    q.fail(10, q.reserve(9))         # c dies
    assert q.dead_letter() == ["c", "d"]
    assert q.status("b") == "done"


def test_adding_after_a_dependency_died():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "a")
    q.fail(3, q.reserve(2))
    assert q.add(4, "b", depends_on=["a"]) is True
    assert q.status("b") == "dead"
    assert q.dead_letter() == ["a", "b"]


def test_expiry_death_also_takes_dependents():
    q = sol.WorkQueue(max_attempts=1, lease=5)
    q.add(1, "a")
    q.add(2, "b", depends_on=["a"])
    q.reserve(3)
    q.add(20, "c")
    assert q.dead_letter() == ["a", "b"]


def test_dead_on_add_takes_earlier_dependents():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "x", depends_on=["y"])
    q.add(2, "a")
    q.fail(4, q.reserve(3))
    assert q.add(5, "y", depends_on=["a"]) is True
    assert q.status("x") == "dead"
    assert q.dead_letter() == ["a", "y", "x"]


def test_rejected_add_leaves_no_dependency_edges():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "a", depends_on=["b"])
    q.add(2, "b")
    with pytest.raises(ValueError):
        q.add(3, "c", depends_on=["c", "b"])
    q.add(4, "c")
    q.fail(6, q.reserve(5))
    assert q.dead_letter() == ["b", "a"]
    assert q.status("c") == "waiting"


def test_task_already_dead_is_not_killed_twice():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "a")
    q.add(2, "b")
    q.add(3, "c", depends_on=["a", "b"])
    ta, tb = q.reserve(4), q.reserve(5)
    q.fail(6, ta)
    q.fail(7, tb)
    assert q.dead_letter() == ["a", "c", "b"]
