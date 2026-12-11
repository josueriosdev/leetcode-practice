"""Tests for common/history.py. Run with: python3 -m pytest tests"""

import datetime as dt

import pytest

from common import history

DAY = dt.date(2026, 12, 10)  # a Thursday


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.setenv("LC_HISTORY_FILE", str(tmp_path / "history.json"))
    monkeypatch.setattr(history, "RECORD", "on")
    monkeypatch.setattr(history, "ROOT", tmp_path)
    monkeypatch.setattr(history, "PROBLEMS", tmp_path / "problems")
    monkeypatch.setattr(history, "PRACTICAL", tmp_path / "practical")
    for name, edited in (("0001_two_sum", True), ("0002_add", False)):
        folder = tmp_path / "problems" / name
        (folder / ".start").mkdir(parents=True)
        (folder / ".start" / "solution.py").write_text("stub\n")
        (folder / "solution.py").write_text("mine\n" if edited else "stub\n")
    return tmp_path


def test_key_for(repo):
    assert history.key_for(repo / "problems/0001_two_sum/test_solution.py") == "0001_two_sum"
    assert history.key_for(repo / "practical/lru/tests/test_level_2.py") == "practical/lru:2"
    assert history.key_for(repo / "tests/test_history.py") is None


def test_record_counts_runs_and_logs_a_solve_once(repo):
    history.record({"0001_two_sum": (0, 3), "0002_add": (0, 3)}, {"0001_two_sum", "0002_add"}, DAY)
    history.record({"0001_two_sum": (3, 0)}, {"0001_two_sum"}, DAY)
    history.record({"0001_two_sum": (3, 0)}, {"0001_two_sum"}, DAY + dt.timedelta(days=1))
    data = history.load()
    assert data["runs"] == {"2026-12-10": {"0001_two_sum": 2}, "2026-12-11": {"0001_two_sum": 1}}
    assert data["solves"] == [{"date": "2026-12-10", "key": "0001_two_sum"}]


def test_partial_run_does_not_solve(repo):
    history.record({"0001_two_sum": (1, 0)}, set(), DAY)
    assert history.load()["solves"] == []


def test_solves_mode_skips_runs(repo, monkeypatch):
    monkeypatch.setattr(history, "RECORD", "solves")
    history.record({"0001_two_sum": (3, 0)}, {"0001_two_sum"}, DAY)
    data = history.load()
    assert data["runs"] == {}
    assert [s["key"] for s in data["solves"]] == ["0001_two_sum"]


def test_reset_lets_a_problem_be_solved_again(repo):
    history.record({"0001_two_sum": (3, 0)}, {"0001_two_sum"}, DAY)
    history.forget(repo / "problems" / "0001_two_sum")
    history.record({"0001_two_sum": (3, 0)}, {"0001_two_sum"}, DAY + dt.timedelta(days=2))
    assert [s["date"] for s in history.load()["solves"]] == ["2026-12-10", "2026-12-12"]


def test_streaks():
    days = {DAY - dt.timedelta(days=i): 1 for i in (1, 2, 5, 6, 7)}
    assert history.streaks(days, DAY) == (2, 3)
    assert history.streaks({**days, DAY: 2}, DAY) == (3, 3)
    assert history.streaks(days, DAY + dt.timedelta(days=1)) == (0, 3)


def test_busiest_day_is_darkest():
    assert [history.level(n, 3) for n in (0, 1, 2, 3)] == [0, 2, 3, 4]


def test_calendar_grid_covers_30_days():
    days = {DAY: 4, DAY - dt.timedelta(days=1): 1, DAY - dt.timedelta(days=40): 9}
    grid = history.calendar(days, DAY)
    lines = grid.splitlines()
    assert len(lines) == 9  # months, 7 weekdays, legend
    cells = "".join(line[5:] for line in lines[1:8]).replace(" ", "")
    assert len(cells) == 30
    wednesday, thursday, friday = (line[5:] for line in lines[4:7])
    assert thursday.split()[-1] == "█"  # the busiest day is darkest; the 9 from 40 days ago is not shown
    assert wednesday.split()[-1] == "░"
    assert len(friday.split()) == len(thursday.split()) - 1  # tomorrow is not drawn
