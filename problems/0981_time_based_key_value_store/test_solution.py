"""Tests for 981. Time Based Key-Value Store. Cases use LeetCode's format: operations, arguments, expected outputs."""

import subprocess
import sys
import textwrap
from pathlib import Path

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
    (["TimeMap", "set", "get", "get", "set", "get", "get"],
     [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]],
     [None, None, "bar", "bar", None, "bar2", "bar2"]),
    (["TimeMap", "get"], [[], ["nothing", 1]], [None, ""]),
    (["TimeMap", "set", "get"], [[], ["a", "x", 5], ["a", 4]], [None, None, ""]),                   # before the first set
    (["TimeMap", "set", "get"], [[], ["a", "x", 5], ["a", 5]], [None, None, "x"]),                  # exactly at the timestamp
    (["TimeMap", "set", "set", "set", "get", "get", "get"],
     [[], ["a", "v1", 10], ["a", "v2", 20], ["a", "v3", 30], ["a", 19], ["a", 20], ["a", 29]],
     [None, None, None, None, "v1", "v2", "v2"]),                                                     # the previous value, not the next
    (["TimeMap", "set", "set", "get", "get"],
     [[], ["a", "1", 1], ["b", "2", 2], ["a", 5], ["b", 1]],
     [None, None, None, "1", ""]),                                                                    # keys are separate
    (["TimeMap", "set", "set", "get"], [[], ["a", "same", 1], ["a", "same", 2], ["a", 3]], [None, None, None, "same"]),
    (["TimeMap", "set", "get", "get"], [[], ["love", "high", 10], ["love", 1], ["love", 10_000_000]], [None, None, "", "high"]),
]

LONG = (
    ['TimeMap', 'get', 'get', 'set', 'set', 'get', 'get', 'get', 'set', 'set', 'get', 'get', 'set', 'set', 'set', 'get', 'get', 'set', 'get', 'set', 'set', 'get', 'set', 'set', 'set', 'get', 'set', 'get', 'get', 'set', 'get', 'set', 'set', 'get', 'get', 'set', 'get', 'set', 'set', 'get', 'set', 'get', 'get', 'set', 'get', 'set', 'set', 'set', 'set', 'set', 'get'],
    [[], ['b', 1], ['b', 2], ['a', 'w3', 3], ['a', 'y5', 5], ['a', 0], ['b', 2], ['a', 1], ['a', 'x6', 6], ['b', 'y9', 9], ['a', 7], ['a', 7], ['b', 'x12', 12], ['b', 'z13', 13], ['a', 'w14', 14], ['a', 12], ['a', 0], ['a', 'w15', 15], ['b', 12], ['b', 'y18', 18], ['b', 'z20', 20], ['a', 3], ['a', 'x21', 21], ['a', 'y23', 23], ['a', 'y24', 24], ['b', 3], ['b', 'x25', 25], ['b', 25], ['b', 0], ['a', 'x28', 28], ['a', 6], ['b', 'z31', 31], ['b', 'x32', 32], ['a', 15], ['a', 23], ['b', 'w35', 35], ['a', 11], ['a', 'y36', 36], ['a', 'y39', 39], ['b', 38], ['a', 'x40', 40], ['a', 16], ['a', 25], ['b', 'w43', 43], ['b', 4], ['a', 'x46', 46], ['b', 'x47', 47], ['a', 'y49', 49], ['a', 'z51', 51], ['a', 'w52', 52], ['b', 44]],
    [None, '', '', None, None, '', '', '', None, None, 'x6', 'x6', None, None, None, 'x6', '', None, 'x12', None, None, 'w3', None, None, None, '', None, 'x25', '', None, 'x6', None, None, 'w15', 'y23', None, 'x6', None, None, 'w35', None, 'w15', 'y24', None, '', None, None, None, None, None, 'w43'],
)


def run(ops, args):
    obj = getattr(sol, ops[0])(*args[0])
    return [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    assert run(ops, args) == expected


def test_long_sequence():
    ops, args, expected = LONG
    assert run(ops, args) == expected


def test_many_gets_on_one_key_run_fast():
    seconds = timed_in_subprocess("""
        tm = sol.TimeMap()
        for t in range(1, 100_001):
            tm.set("k", str(t), t * 2)
        got = [tm.get("k", t * 2 + 1) for t in range(1, 100_001)]
        assert got[0] == "1" and got[-1] == "100000" and got[4999] == "5000"
        tm.set("s", "v", 200_001)
        assert all(tm.get("s", 10_000_000) == "v" for _ in range(200))
    """, limit=1.5)
    assert seconds < 1.5, "each get should not scan every timestamp"
