"""Tests for 528. Random Pick with Weight. Picks are checked by how often each index comes up, never by one exact value. Cases use LeetCode's format: operations, arguments, expected outputs."""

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


def frequencies(w, picks=20_000, seed=528):
    random.seed(seed)
    s = sol.Solution(w)
    counts = Counter(s.pickIndex() for _ in range(picks))
    return counts, picks


@pytest.mark.parametrize("w", [
    [1, 3],
    [1, 1, 1, 1],
    [5, 1, 1, 1, 2],
    [10, 1, 30],
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [100000, 1],
])
def test_frequencies_match_the_weights(w):
    counts, n = frequencies(w)
    total = sum(w)
    assert set(counts) <= set(range(len(w))), "only valid indexes"
    for i, wi in enumerate(w):
        assert abs(counts[i] / n - wi / total) <= 0.03, (i, counts[i] / n, wi / total)


def test_every_index_comes_up():
    counts, _ = frequencies([3, 1, 4, 1, 5, 9, 2, 6])
    assert set(counts) == set(range(8))


def test_single_weight():
    random.seed(1)
    s = sol.Solution([1])
    assert all(s.pickIndex() == 0 for _ in range(100))


def test_huge_weight_dwarfs_the_rest():
    counts, n = frequencies([1, 100000, 1])
    assert counts[1] / n > 0.99


def test_official_example():
    random.seed(3)
    s = sol.Solution([1, 3])
    picks = [s.pickIndex() for _ in range(5)]
    assert all(p in (0, 1) for p in picks)


def test_many_weights_run_fast():
    seconds = timed_in_subprocess("""
        import random
        random.seed(9)
        s = sol.Solution([random.randint(1, 10**5) for _ in range(10_000)])
        for _ in range(10_000):
            s.pickIndex()
    """, limit=1.0)
    assert seconds < 1.0, "each pick should not walk every weight"
