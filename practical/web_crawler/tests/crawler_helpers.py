"""Shared test helpers for the web crawler tests."""

import importlib.util
import threading
from pathlib import Path

_path = Path(__file__).resolve().parent.parent / "fake_web.py"
_spec = importlib.util.spec_from_file_location("web_crawler_fake_web", _path)
fake_web = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fake_web)
FakeWeb = fake_web.FakeWeb

H = "https://ex.com"


def u(path=""):
    return f"{H}/{path}"


def finishes(fn, *args, timeout=5.0, **kwargs):
    """Run fn in a thread and fail the test if it does not return within timeout."""
    box = {}

    def run():
        try:
            box["result"] = fn(*args, **kwargs)
        except BaseException as e:  # re-raised below so the test shows it
            box["error"] = e

    t = threading.Thread(target=run, daemon=True)
    t.start()
    t.join(timeout)
    assert not t.is_alive(), f"did not finish within {timeout}s (does it know when the crawl is over?)"
    if "error" in box:
        raise box["error"]
    return box["result"]


def wide_site(n):
    """The start page links to n - 1 pages, which link back to the start."""
    pages = {u(): [u(f"p{i}") for i in range(1, n)]}
    for i in range(1, n):
        pages[u(f"p{i}")] = [u()]
    return pages


def dense_site(n):
    """Every page links to every page, itself included."""
    urls = [u()] + [u(f"p{i}") for i in range(1, n)]
    return {x: list(urls) for x in urls}


def tree_site(depth, branching):
    pages, level = {}, [u()]
    for d in range(depth):
        nxt = []
        for parent in level:
            kids = [f"{parent.rstrip('/')}/{k}" if parent != u() else u(f"n{k}") for k in range(branching)]
            pages[parent] = kids
            nxt.extend(kids)
        level = nxt
    return pages
