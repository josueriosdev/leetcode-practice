"""Level 1: add, reserve, complete, fail, status, task_of, dead_letter."""

from common import load_practical

sol = load_practical(__file__)


def queue(max_attempts=3):
    return sol.WorkQueue(max_attempts)


def test_reserve_hands_out_tasks_in_add_order():
    q = queue()
    assert q.add(1, "a") is True
    assert q.add(2, "b") is True
    t1, t2 = q.reserve(3), q.reserve(4)
    assert (t1, t2) == ("r1", "r2")
    assert (q.task_of(t1), q.task_of(t2)) == ("a", "b")
    assert q.reserve(5) is None


def test_empty_queue():
    q = queue()
    assert q.reserve(1) is None
    assert q.dead_letter() == []
    assert q.status("nope") is None
    assert q.task_of("r1") is None


def test_duplicate_add_changes_nothing():
    q = queue()
    q.add(1, "a")
    t = q.reserve(2)
    assert q.add(3, "a") is False
    assert q.status("a") == "running"
    q.complete(4, t)
    assert q.add(5, "a") is False
    assert q.status("a") == "done"


def test_statuses_through_a_success():
    q = queue()
    q.add(1, "a")
    assert q.status("a") == "waiting"
    t = q.reserve(2)
    assert q.status("a") == "running"
    assert q.complete(3, t) is True
    assert q.status("a") == "done"
    assert q.reserve(4) is None


def test_failed_task_goes_to_the_end_of_the_line():
    q = queue()
    for i, name in enumerate("abc", start=1):
        q.add(i, name)
    t = q.reserve(4)
    assert q.fail(5, t) is True
    assert q.status("a") == "waiting"
    assert [q.task_of(q.reserve(ts)) for ts in (6, 7, 8)] == ["b", "c", "a"]


def test_dies_after_max_attempts():
    q = queue(max_attempts=2)
    q.add(1, "a")
    q.fail(3, q.reserve(2))
    assert q.status("a") == "waiting"
    q.fail(5, q.reserve(4))
    assert q.status("a") == "dead"
    assert q.dead_letter() == ["a"]
    assert q.reserve(6) is None


def test_max_attempts_one_dies_on_first_failure():
    q = queue(max_attempts=1)
    q.add(1, "a")
    q.fail(3, q.reserve(2))
    assert q.status("a") == "dead"


def test_tokens_are_used_once():
    q = queue()
    q.add(1, "a")
    q.add(2, "b")
    t = q.reserve(3)
    assert q.complete(4, t) is True
    assert q.complete(5, t) is False
    assert q.fail(6, t) is False
    assert q.status("a") == "done"
    t2 = q.reserve(7)
    assert q.fail(8, t2) is True
    assert q.complete(9, t2) is False
    assert q.status("b") == "waiting"


def test_unknown_tokens_change_nothing():
    q = queue()
    q.add(1, "a")
    assert q.complete(2, "r1") is False
    assert q.fail(3, "r9") is False
    assert q.status("a") == "waiting"


def test_an_old_token_cannot_report_for_a_new_attempt():
    q = queue()
    q.add(1, "a")
    old = q.reserve(2)
    q.fail(3, old)
    new = q.reserve(4)
    assert new == "r2"
    assert q.complete(5, old) is False
    assert q.status("a") == "running"
    assert q.task_of(old) == "a"
    assert q.complete(6, new) is True


def test_dead_letter_keeps_death_order():
    q = queue(max_attempts=1)
    for i, name in enumerate("abc", start=1):
        q.add(i, name)
    ta, tb, tc = q.reserve(4), q.reserve(5), q.reserve(6)
    q.fail(7, tc)
    q.complete(8, tb)
    q.fail(9, ta)
    assert q.dead_letter() == ["c", "a"]
    q.dead_letter().append("junk")
    assert q.dead_letter() == ["c", "a"]


def test_duplicate_of_a_dead_task():
    q = queue(max_attempts=1)
    q.add(1, "a")
    q.fail(3, q.reserve(2))
    assert q.add(4, "a") is False
    assert q.status("a") == "dead"
    assert q.reserve(5) is None
