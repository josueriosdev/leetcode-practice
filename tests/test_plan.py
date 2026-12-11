"""Tests for how ./lc.py next reads docs/study-plan.md. Run with: python3 -m pytest tests"""

import importlib.util

import pytest

spec = importlib.util.spec_from_file_location("lc", "lc.py")
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)

PLAN = """| Day | LeetCode | Also |
|---|---|---|
| 1 | [49](../problems/0049_a/README.md), [3](../problems/0003_b/README.md) | |
| 2 | [7](../problems/0007_c/README.md) | [`maze`](../practical/maze/README.md), 60 minutes, levels 1 to 4 |
| 3 | | Review: redo two problems |

## After the 20 days

Next set: [9](../problems/0009_d/README.md).
"""


@pytest.fixture
def plan(tmp_path, monkeypatch):
    (tmp_path / "plan.md").write_text(PLAN)
    for name in ("problems/0049_a", "problems/0003_b", "problems/0007_c", "problems/0009_d", "practical/maze"):
        (tmp_path / name).mkdir(parents=True)
    monkeypatch.setattr(lc, "ROOT", tmp_path)
    monkeypatch.setattr(lc, "PLAN", tmp_path / "plan.md")
    return tmp_path


def test_read_plan_keeps_order_levels_and_notes(plan):
    days = lc.read_plan()
    assert [d for d, _, _ in days] == ["Day 1", "Day 2", "Day 3", "After the 20 days"]
    assert days[1][1] == [(plan / "problems/0007_c", None), (plan / "practical/maze", 4)]
    assert days[1][2] == "60 minutes, levels 1 to 4"
    assert days[2][2] == "Review: redo two problems"


def test_next_skips_finished_problems_and_days(plan):
    finished = {plan / "problems/0049_a", plan / "problems/0003_b"}
    day, target, status, _ = lc.next_in_plan(lambda f, upto: f in finished)
    assert (day, target) == ("Day 2", plan / "problems/0007_c")
    assert status == [(plan / "problems/0007_c", False), (plan / "practical/maze", False)]
