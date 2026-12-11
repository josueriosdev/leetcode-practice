"""Tests for 460. LFU Cache. Cases use LeetCode's format: operations, arguments, expected outputs."""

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
    (["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"],
     [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]],
     [None, None, None, 1, None, -1, 3, None, -1, 3, 4]),
    (["LFUCache", "put", "get", "put", "get", "get"],
     [[1], [1, 1], [1], [2, 2], [1], [2]],
     [None, None, 1, None, -1, 2]),                                                                  # capacity 1
    (["LFUCache", "put", "put", "put", "get", "get", "get"],
     [[2], [1, 1], [2, 2], [3, 3], [1], [2], [3]],
     [None, None, None, None, -1, 2, 3]),                                                            # tie on count: least recently used goes
    (["LFUCache", "put", "put", "get", "get", "put", "get", "get", "get"],
     [[2], [1, 1], [2, 2], [2], [1], [3, 3], [1], [2], [3]],
     [None, None, None, 2, 1, None, 1, -1, 3]),                                                      # same count; 2 was used less recently
    (["LFUCache", "put", "put", "put", "put", "get", "get"],
     [[2], [1, 1], [2, 2], [1, 10], [3, 3], [1], [2]],
     [None, None, None, None, None, 10, -1]),                                                        # put on an existing key counts as a use
    (["LFUCache", "put", "get"], [[2], [1, 1], [9]], [None, None, -1]),
    (["LFUCache", "put", "put", "get", "get", "get", "put", "get", "get"],
     [[2], [1, 1], [2, 2], [1], [1], [2], [3, 3], [2], [3]],
     [None, None, None, 1, 1, 2, None, -1, 3]),                                                      # lower count goes first
    (["LFUCache", "put", "put", "get", "put", "put", "get", "get", "get"],
     [[2], [1, 1], [2, 2], [1], [3, 3], [4, 4], [1], [3], [4]],
     [None, None, None, 1, None, None, 1, -1, 4]),                                                   # a new key starts at count 1 and can be evicted next
    (["LFUCache", "put", "put", "put", "get", "get"],
     [[3], [1, 0], [2, 0], [1, 5], [1], [2]],
     [None, None, None, None, 5, 0]),                                                                # updating a value
]

LONG = (
    ['LFUCache', 'get', 'get', 'get', 'put', 'put', 'put', 'get', 'get', 'get', 'get', 'get', 'put', 'get', 'put', 'put', 'get', 'put', 'put', 'get', 'put', 'get', 'get', 'get', 'put', 'get', 'put', 'put', 'put', 'put', 'get', 'get', 'put', 'get', 'get', 'put', 'put', 'get', 'put', 'put', 'get', 'get', 'get', 'put', 'put', 'put', 'get', 'put', 'put', 'put', 'get', 'get', 'get', 'get', 'put', 'get', 'put', 'put', 'put', 'get', 'get'],
    [[3], [4], [1], [1], [1, 65], [1, 56], [2, 12], [1], [1], [6], [1], [4], [2, 6], [2], [2, 70], [3, 72], [2], [5, 82], [1, 71], [5], [2, 64], [4], [4], [4], [2, 24], [2], [3, 68], [3, 94], [5, 10], [4, 22], [2], [4], [6, 10], [5], [3], [3, 77], [4, 9], [3], [6, 9], [6, 40], [6], [3], [6], [4, 46], [1, 64], [3, 17], [4], [4, 11], [4, 71], [2, 56], [3], [3], [4], [2], [2, 30], [1], [5, 24], [1, 19], [3, 79], [2], [5]],
    [None, -1, -1, -1, None, None, None, 56, 56, -1, 56, -1, None, 6, None, None, 70, None, None, 82, None, -1, -1, -1, None, 24, None, None, None, None, 24, 22, None, -1, -1, None, None, -1, None, None, 40, -1, 40, None, None, None, -1, None, None, None, -1, -1, 71, 56, None, 64, None, None, None, 30, -1],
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


def test_large_capacity_runs_fast():
    seconds = timed_in_subprocess("""
        c = sol.LFUCache(10_000)
        for i in range(100_000):
            c.put(i, i)
            if i % 3 == 0:
                c.get(i - 1)
        assert c.get(99_999) == 99_999
        assert c.get(0) == -1
    """, limit=1.5)
    assert seconds < 1.5, "eviction should not scan every key"
