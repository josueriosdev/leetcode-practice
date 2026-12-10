"""Level 4: run_all on real threads."""

import threading
import time

from common import load_practical

sol = load_practical(__file__)


def finishes(fn, *args, timeout=5.0, **kwargs):
    """Run fn in a thread and fail the test if it does not return within timeout."""
    box = {}

    def run():
        try:
            box["result"] = fn(*args, **kwargs)
        except BaseException as e:
            box["error"] = e

    t = threading.Thread(target=run, daemon=True)
    t.start()
    t.join(timeout)
    assert not t.is_alive(), f"run_all did not finish within {timeout}s"
    if "error" in box:
        raise box["error"]
    return box["result"]


class Recorder:
    """A handler that records calls, timing and how many run at once."""

    def __init__(self, delay=0.0, failures=None):
        self.delay, self.failures = delay, dict(failures or {})
        self.lock = threading.Lock()
        self.calls, self.spans = [], {}
        self.in_flight = self.max_in_flight = 0
        self.running = set()
        self.overlap = False

    def __call__(self, task_id):
        with self.lock:
            self.calls.append(task_id)
            if task_id in self.running:
                self.overlap = True
            self.running.add(task_id)
            self.in_flight += 1
            self.max_in_flight = max(self.max_in_flight, self.in_flight)
            start = time.perf_counter()
        try:
            time.sleep(self.delay)
            with self.lock:
                left = self.failures.get(task_id, 0)
                if left:
                    self.failures[task_id] = left - 1 if left > 0 else left
                    raise RuntimeError(f"{task_id} failed")
        finally:
            with self.lock:
                self.in_flight -= 1
                self.running.discard(task_id)
                self.spans.setdefault(task_id, []).append((start, time.perf_counter()))


def test_runs_everything_and_returns_statuses():
    q = sol.WorkQueue()
    for i, name in enumerate("abc", start=1):
        q.add(i, name)
    rec = Recorder()
    assert finishes(q.run_all, rec, workers=2) == {"a": "done", "b": "done", "c": "done"}
    assert sorted(rec.calls) == ["a", "b", "c"]
    assert q.status("a") == "done"


def test_independent_tasks_run_in_parallel():
    q = sol.WorkQueue()
    for i in range(32):
        q.add(i + 1, f"t{i}")
    rec = Recorder(delay=0.05)
    start = time.perf_counter()
    result = finishes(q.run_all, rec, workers=8)
    elapsed = time.perf_counter() - start
    assert set(result.values()) == {"done"}
    assert len(rec.calls) == 32
    assert elapsed < 1.0, f"took {elapsed:.2f}s"
    assert 2 <= rec.max_in_flight <= 8


def test_never_more_than_workers_at_once():
    q = sol.WorkQueue()
    for i in range(12):
        q.add(i + 1, f"t{i}")
    rec = Recorder(delay=0.02)
    finishes(q.run_all, rec, workers=3)
    assert rec.max_in_flight <= 3
    assert not rec.overlap


def test_dependencies_finish_before_dependents_start():
    q = sol.WorkQueue()
    q.add(1, "deploy", depends_on=["build", "test"])
    q.add(2, "build")
    q.add(3, "test", depends_on=["build"])
    q.add(4, "docs")
    rec = Recorder(delay=0.03)
    finishes(q.run_all, rec, workers=4)
    end = {t: spans[-1][1] for t, spans in rec.spans.items()}
    start = {t: spans[0][0] for t, spans in rec.spans.items()}
    assert end["build"] <= start["test"]
    assert end["build"] <= start["deploy"] and end["test"] <= start["deploy"]


def test_retries_until_success():
    q = sol.WorkQueue(max_attempts=3)
    q.add(1, "flaky")
    rec = Recorder(failures={"flaky": 2})
    assert finishes(q.run_all, rec) == {"flaky": "done"}
    assert rec.calls.count("flaky") == 3


def test_always_failing_task_dies_and_takes_dependents():
    q = sol.WorkQueue(max_attempts=2)
    q.add(1, "bad")
    q.add(2, "after", depends_on=["bad"])
    q.add(3, "fine")
    rec = Recorder(failures={"bad": -1})
    result = finishes(q.run_all, rec, workers=2)
    assert result == {"bad": "dead", "after": "dead", "fine": "done"}
    assert rec.calls.count("bad") == 2
    assert "after" not in rec.calls
    assert q.dead_letter() == ["bad", "after"]


def test_any_exception_type_counts_as_failure():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "a")

    def handler(task_id):
        raise KeyError(task_id)

    assert finishes(q.run_all, handler) == {"a": "dead"}


def test_long_chain_finishes():
    q = sol.WorkQueue()
    q.add(1, "t0")
    for i in range(1, 60):
        q.add(i + 1, f"t{i}", depends_on=[f"t{i - 1}"])
    rec = Recorder()
    result = finishes(q.run_all, rec, workers=4)
    assert set(result.values()) == {"done"}
    assert rec.calls == [f"t{i}" for i in range(60)]


def test_unrunnable_tasks_stay_waiting():
    q = sol.WorkQueue()
    q.add(1, "a")
    q.add(2, "b", depends_on=["ghost"])
    rec = Recorder()
    assert finishes(q.run_all, rec) == {"a": "done", "b": "waiting"}
    assert rec.calls == ["a"]


def test_only_waiting_tasks_run():
    q = sol.WorkQueue(max_attempts=1)
    q.add(1, "done_already")
    q.add(2, "dead_already")
    q.complete(4, q.reserve(3))
    q.fail(6, q.reserve(5))
    q.add(7, "new")
    rec = Recorder()
    result = finishes(q.run_all, rec)
    assert result == {"done_already": "done", "dead_already": "dead", "new": "done"}
    assert rec.calls == ["new"]


def test_empty_queue_returns_at_once():
    assert finishes(sol.WorkQueue().run_all, Recorder()) == {}


def test_run_all_ignores_backoff_and_counts_earlier_attempts():
    q = sol.WorkQueue(max_attempts=2, retry_delay=1000)
    q.add(1, "a")
    q.add(2, "b")
    q.fail(4, q.reserve(3))
    calls = []

    def handler(t):
        calls.append(t)
        raise RuntimeError(t)

    assert finishes(q.run_all, handler) == {"a": "dead", "b": "dead"}
    assert calls.count("a") == 1
    assert calls.count("b") == 2
