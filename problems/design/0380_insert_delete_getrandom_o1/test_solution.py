"""Tests for 380. Insert Delete GetRandom O(1). Random results are checked by membership and spread, never by one exact value. Cases use LeetCode's format: operations, arguments, expected outputs."""

import random
import subprocess
import sys
import textwrap
from pathlib import Path
from collections import Counter

import pytest

from common import load_solution

sol = load_solution(__file__)


def timed_in_subprocess(workload, limit):
    """Run `workload` (code using `sol`) in a child process and return its run time.

    A slow solution is stopped after a few times the limit instead of hanging the run.
    """
    child = textwrap.dedent(f"""
        import importlib.util, json, time
        spec = importlib.util.spec_from_file_location("solution", {str(Path(__file__).with_name("solution.py"))!r})
        sol = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sol)
        start = time.perf_counter()
    """) + textwrap.dedent(workload) + "\nprint(json.dumps(time.perf_counter() - start))\n"
    try:
        proc = subprocess.run([sys.executable, "-c", child], capture_output=True, text=True, timeout=limit * 4 + 2)
    except subprocess.TimeoutExpired:
        pytest.fail(f"did not finish within {limit * 4 + 2:.0f} seconds; the limit is {limit} seconds")
    if proc.returncode != 0:
        pytest.fail("the timed run failed:\n" + proc.stderr[-2000:])
    return float(proc.stdout.strip().splitlines()[-1])

CASES = [
    (["RandomizedSet", "insert", "remove", "insert", "remove", "insert"],
     [[], [1], [2], [2], [1], [2]],
     [None, True, False, True, True, False]),
    (["RandomizedSet", "insert", "insert", "remove", "remove", "insert"],
     [[], [5], [5], [5], [5], [5]],
     [None, True, False, True, False, True]),
    (["RandomizedSet", "insert", "insert", "insert", "remove", "remove", "remove", "insert"],
     [[], [-1], [0], [2**31 - 1], [0], [-1], [2**31 - 1], [0]],
     [None, True, True, True, True, True, True, True]),
]


def run(ops, args):
    obj = getattr(sol, ops[0])(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    assert run(ops, args) == expected


def test_official_example_get_random():
    random.seed(1)
    s = sol.RandomizedSet()
    assert s.insert(1) is True
    assert s.remove(2) is False
    assert s.insert(2) is True
    assert s.getRandom() in (1, 2)
    assert s.remove(1) is True
    assert s.insert(2) is False
    assert all(s.getRandom() == 2 for _ in range(50))


def test_get_random_spreads_over_every_member():
    random.seed(380)
    s = sol.RandomizedSet()
    for v in range(10):
        s.insert(v)
    counts = Counter(s.getRandom() for _ in range(3000))
    assert set(counts) == set(range(10))
    assert all(150 <= c <= 450 for c in counts.values()), counts


def test_get_random_after_many_removes():
    random.seed(7)
    s = sol.RandomizedSet()
    for v in range(100):
        s.insert(v)
    for v in range(0, 100, 2):
        assert s.remove(v) is True
    seen = Counter(s.getRandom() for _ in range(5000))
    assert set(seen) == set(range(1, 100, 2)), "only members that are still there"


def test_random_sequence_against_a_plain_set():
    random.seed(2024)
    s, model = sol.RandomizedSet(), set()
    for _ in range(3000):
        v = random.randint(0, 30)
        if random.random() < 0.5:
            assert s.insert(v) is (v not in model)
            model.add(v)
        else:
            assert s.remove(v) is (v in model)
            model.discard(v)
        if model:
            assert s.getRandom() in model


def test_many_operations_run_fast():
    seconds = timed_in_subprocess("""
        s = sol.RandomizedSet()
        for v in range(100_000):
            s.insert(v)
        for v in range(0, 100_000, 3):
            s.remove(v)
        for _ in range(50_000):
            s.getRandom()
    """, limit=1.5)
    assert seconds < 1.5, "remove should not search the whole collection"
