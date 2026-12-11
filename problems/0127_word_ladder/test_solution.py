"""Tests for 127. Word Ladder. The answer counts words in the sequence, including beginWord."""

import random
import signal

import pytest

from common import load_solution

sol = load_solution(__file__)


@pytest.fixture(autouse=True)
def time_limit():
    """Fail a test that runs past 10 seconds instead of hanging."""
    def stop(*_):
        pytest.fail("ran for more than 10 seconds; is the solution exponential or quadratic?")

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(10)
    yield
    signal.alarm(0)


CASES = [
    (("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]), 5),
    (("hit", "cog", ["hot", "dot", "dog", "lot", "log"]), 0),
    (("a", "c", ["a", "b", "c"]), 2),
    (("hot", "dog", ["hot", "dog"]), 0),
    (("hot", "dog", ["hot", "dog", "dot"]), 3),
    (("hit", "hot", ["hot"]), 2),
    (("lost", "cost", ["most", "fist", "lost", "cost", "fish"]), 2),
    (("red", "tax", ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]), 4),
    (("abc", "xyz", ["abc", "xyz"]), 0),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    begin, end, words = args
    assert sol.Solution().ladderLength(begin, end, list(words)) == expected


def test_large_word_list():
    rng = random.Random(7)
    words = {"".join(rng.choice("abcd") for _ in range(6)) for _ in range(4000)}
    words.add("dddddd")
    words.discard("aaaaaa")
    assert sol.Solution().ladderLength("aaaaaa", "dddddd", sorted(words)) == 7
