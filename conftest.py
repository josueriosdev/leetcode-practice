"""Records each test run in .history.json for ./lc.py calendar and ./lc.py history."""

import signal

import pytest

from common import history

TIME_LIMIT_SECONDS = 6

_results, _partial = {}, set()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    if not hasattr(signal, "SIGALRM"):
        yield
        return

    def stop(signum, frame):
        raise TimeoutError(f"test ran longer than {TIME_LIMIT_SECONDS}s: a loop may never end, or the code is too slow for this input")

    previous = signal.signal(signal.SIGALRM, stop)
    signal.setitimer(signal.ITIMER_REAL, TIME_LIMIT_SECONDS)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def _key(nodeid_or_path):
    return history.key_for(history.ROOT / str(nodeid_or_path).split("::")[0])


def pytest_deselected(items):
    for item in items:
        _partial.add(_key(item.nodeid))


def pytest_collectreport(report):
    if report.failed:
        k = _key(report.nodeid)
        if k:
            passed, failed = _results.get(k, (0, 0))
            _results[k] = (passed, failed + 1)


def pytest_runtest_logreport(report):
    k = _key(report.nodeid)
    if not k or report.skipped:
        return
    passed, failed = _results.get(k, (0, 0))
    if report.failed:
        _results[k] = (passed, failed + 1)
    elif report.when == "call":
        _results[k] = (passed + 1, failed)


def pytest_sessionfinish(session):
    if session.config.option.collectonly:
        return
    whole = not any("::" in a for a in session.config.args)
    can_solve = {k for k in _results if whole and k not in _partial}
    try:
        history.record(_results, can_solve)
    except OSError:
        pass
