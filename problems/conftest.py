import sys

import pytest


@pytest.fixture(autouse=True)
def _deep_recursion():
    """Allow recursive solutions on the deepest inputs the constraints allow, as LeetCode's judge does."""
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old, 100_000))
    yield
    sys.setrecursionlimit(old)


def pytest_make_parametrize_id(config, val, argname):
    """Name each case after its input, so a failure shows which input broke."""
    text = repr(val).replace(" ", "")
    return text if len(text) <= 40 else text[:37] + "..."
