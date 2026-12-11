"""Practice history: which problems you worked on and solved, by day.

conftest.py records every pytest run here, whether it came from ./lc.py or
Cursor's test panel. ./lc.py calendar and ./lc.py history read it back.
"""

import datetime as dt
import fcntl
import json
import os
import shutil
import sys
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = ROOT / "problems"
PRACTICAL = ROOT / "practical"
START_DIR = ".start"
SKIP = {"__pycache__", ".pytest_cache"}

# LC_RECORD=off records nothing. LC_RECORD=solves notices newly solved problems
# but does not count a run (./lc.py status uses it, since it runs every test).
RECORD = os.environ.get("LC_RECORD", "on")


def history_file():
    return Path(os.environ.get("LC_HISTORY_FILE", ROOT / ".history.json"))


def empty():
    return {"runs": {}, "solves": [], "solved": []}


@contextmanager
def editing():
    """Read, change and write the history file while holding a lock on it."""
    path = history_file()
    with open(path, "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        try:
            data = {**empty(), **json.loads(f.read() or "{}")}
        except json.JSONDecodeError:
            data = empty()
        yield data
        f.seek(0)
        f.truncate()
        f.write(json.dumps(data, indent=1, sort_keys=True) + "\n")


def load():
    try:
        return {**empty(), **json.loads(history_file().read_text())}
    except (FileNotFoundError, json.JSONDecodeError):
        return empty()


# ---------------------------------------------------------------- keys

def key_for(test_path):
    """problems/0049_x/test_solution.py -> 0049_x; practical/lru/tests/test_level_2.py -> practical/lru:2."""
    p = Path(test_path).resolve()
    try:
        rel = p.relative_to(ROOT).parts
    except ValueError:
        return None
    if len(rel) == 3 and rel[0] == "problems" and rel[2] == "test_solution.py":
        return rel[1]
    if len(rel) == 4 and rel[0] == "practical" and rel[2] == "tests" and rel[3].startswith("test_level_"):
        return f"practical/{rel[1]}:{rel[3][len('test_level_'):-len('.py')]}"
    return None


def folder_for(key):
    if key.startswith("practical/"):
        return PRACTICAL / key.split("/", 1)[1].split(":")[0]
    return PROBLEMS / key


def code_files(folder):
    start = folder / START_DIR
    if not start.is_dir():
        return []
    files = []
    for top in start.iterdir():
        if top.name in SKIP:
            continue
        mine = folder / top.name
        if mine.is_dir():
            files += [p for p in mine.rglob("*") if p.is_file() and not SKIP & set(p.parts)]
        elif mine.exists():
            files.append(mine)
    return files


def changed(folder):
    """True once you have edited the starting code, so untouched problems never count as worked on."""
    start = folder / START_DIR
    if not start.is_dir():
        return True
    for original in start.rglob("*"):
        if not original.is_file() or SKIP & set(original.parts):
            continue
        mine = folder / original.relative_to(start)
        if not mine.exists() or mine.read_bytes() != original.read_bytes():
            return True
    return False


def last_edit(folder):
    times = [p.stat().st_mtime for p in code_files(folder)]
    return dt.date.fromtimestamp(max(times)) if times else dt.date.today()


# ---------------------------------------------------------------- recording

def record(results, can_solve, today=None):
    """results: {key: (passed, failed)} for one pytest run. can_solve: keys whose whole test file ran."""
    if RECORD == "off":
        return
    worked = {k: r for k, r in results.items() if changed(folder_for(k))}
    if not worked:
        return
    today = today or dt.date.today()
    with editing() as data:
        if RECORD != "solves":
            day = data["runs"].setdefault(today.isoformat(), {})
            for k in worked:
                day[k] = day.get(k, 0) + 1
        solved = set(data["solved"])
        for k, (passed, failed) in sorted(worked.items()):
            if k in can_solve and passed and not failed and k not in solved:
                when = last_edit(folder_for(k)) if RECORD == "solves" else today
                data["solves"].append({"date": when.isoformat(), "key": k})
                solved.add(k)
        data["solved"] = sorted(solved)


def forget(folder):
    """After a reset, solving the problem again shows up as a new solve."""
    if not history_file().exists():
        return
    prefix = f"practical/{folder.name}:"
    with editing() as data:
        data["solved"] = [k for k in data["solved"] if k != folder.name and not k.startswith(prefix)]


# ---------------------------------------------------------------- reading

def activity(data):
    """{date: count}, where count is test runs on problems you worked on plus problems solved."""
    counts = {}
    for day, problems in data["runs"].items():
        counts[day] = counts.get(day, 0) + sum(problems.values())
    for s in data["solves"]:
        counts[s["date"]] = counts.get(s["date"], 0) + 1
    return {dt.date.fromisoformat(d): n for d, n in counts.items()}


def streaks(days, today):
    """(current, longest) runs of consecutive active days. Today not done yet does not break the current one."""
    active = sorted(d for d, n in days.items() if n)
    longest = run = 0
    prev = None
    for d in active:
        run = run + 1 if prev and (d - prev).days == 1 else 1
        longest = max(longest, run)
        prev = d
    current, d = 0, today if days.get(today) else today - dt.timedelta(days=1)
    while days.get(d):
        current, d = current + 1, d - dt.timedelta(days=1)
    return current, longest


GREENS = (238, 22, 28, 34, 46)
PLAIN = ("·", "░", "▒", "▓", "█")


def level(n, top):
    if not n:
        return 0
    return min(4, -(-4 * n // max(top, 1)))


def use_color(stream=sys.stdout):
    return stream.isatty() and "NO_COLOR" not in os.environ and os.environ.get("TERM") != "dumb"


def cell(lvl, color):
    return f"\033[38;5;{GREENS[lvl]}m■\033[0m" if color else PLAIN[lvl]


def calendar(days, today=None, weeks=None, color=False):
    """GitHub-style grid: one column per week (Sunday on top), one cell per day, ending today."""
    today = today or dt.date.today()
    if weeks is None:
        weeks = max(4, min(53, (shutil.get_terminal_size((110, 20)).columns - 5) // 2))
    end = today + dt.timedelta(days=(5 - today.weekday()) % 7)  # the Saturday of this week
    start = end - dt.timedelta(days=7 * weeks - 1)
    in_range = [n for d, n in days.items() if start <= d <= today]
    top = max(in_range, default=0)

    months = [" "] * (2 * weeks + 2)
    last = None
    for w in range(weeks):
        first = start + dt.timedelta(days=7 * w)
        if first.month != last and (w == 0 or first.day <= 7):
            label = first.strftime("%b")
            if all(c == " " for c in months[2 * w:2 * w + 4]) and (w == 0 or months[2 * w - 1] == " "):
                months[2 * w:2 * w + 3] = label
            last = first.month
    lines = ["     " + "".join(months).rstrip()]
    for row in range(7):
        name = {1: "Mon", 3: "Wed", 5: "Fri"}.get(row, "")
        cells = []
        for w in range(weeks):
            d = start + dt.timedelta(days=7 * w + row)
            cells.append(" " if d > today else cell(level(days.get(d, 0), top), color))
        lines.append(f"{name:<4} " + " ".join(cells).rstrip())
    legend = " ".join(cell(i, color) for i in range(5))
    lines.append(f"     Less {legend} More")
    return "\n".join(lines)
