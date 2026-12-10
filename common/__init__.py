"""Helpers shared by every problem. These are test support, not part of any solution."""

import importlib.util
from pathlib import Path


def load_solution(test_file):
    """Import the solution.py that sits next to a test file.

    Every problem has a file called solution.py, so tests cannot just
    `import solution`. This loads each one under its own name instead.
    """
    path = Path(test_file).with_name("solution.py")
    spec = importlib.util.spec_from_file_location(f"solution_{path.parent.name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_practical(test_file):
    """Import the solution.py of a practical problem from one of its tests/ files."""
    path = Path(test_file).resolve().parent.parent / "solution.py"
    spec = importlib.util.spec_from_file_location(f"practical_{path.parent.name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
