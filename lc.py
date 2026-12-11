#!/usr/bin/env python3
"""lc: add, test and track interview practice problems. Standard library only; the tests need pytest.

  ./lc.py add <leetcode url or slug>                scaffold a new problem
  ./lc.py test [number] [pytest args]               run tests
  ./lc.py status                                    pass/fail table for every LeetCode problem
  ./lc.py index                                     rebuild the index in README.md
  ./lc.py practical [name] [level]                  build-it problems, one level at a time
  ./lc.py                                           home screen: progress and what to do next
  ./lc.py next                                      the next unsolved LeetCode problem
  ./lc.py reset <number | practical name>           put a problem back to its starting code
  ./lc.py hint <number | practical name>            show the next hint, one at a time
  ./lc.py calendar                                  activity grid for the past year, like GitHub's
  ./lc.py history [number | practical name]         every day you practiced and what you solved
"""

import argparse
import datetime as dt
import os
import shutil
import json
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

from common import history

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
PRACTICAL = ROOT / "practical"
README = ROOT / "README.md"
START, END = "<!-- INDEX:START -->", "<!-- INDEX:END -->"
START_DIR = ".start"
HINT_PROGRESS = ROOT / ".hint-progress.json"
DIFFICULTIES = ("Easy", "Medium", "Hard")
HINTS, AFTER = ".hints.md", ".after.md"
NOT_CODE = {"README.md", "levels", "tests", "mazes", "assets", START_DIR, "__pycache__"}


API = "https://leetcode.com/graphql"
QUERY = """query q($s: String!) { question(titleSlug: $s) {
  questionFrontendId title titleSlug difficulty content
  codeSnippets { langSlug code } } }"""
UA = {"User-Agent": "Mozilla/5.0", "Referer": "https://leetcode.com"}


# ---------------------------------------------------------------- fetching

def fetch(slug):
    body = json.dumps({"query": QUERY, "variables": {"s": slug}}).encode()
    req = urllib.request.Request(API, body, {**UA, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        q = json.load(r)["data"]["question"]
    if not q:
        sys.exit(f"No problem called '{slug}'.")
    if not q["content"]:
        sys.exit("That problem is premium, so the statement is not public.")
    return q


def slug_from(target):
    m = re.search(r"leetcode\.com/problems/([\w-]+)", target)
    return m.group(1) if m else target.strip("/ ")


class ToMarkdown(HTMLParser):
    """LeetCode statement HTML -> plain markdown. Downloads the diagrams too."""

    def __init__(self, assets):
        super().__init__(convert_charrefs=True)
        self.out, self.assets = [], assets
        self.in_pre = self.pre_start = False
        self.in_example = self.example_start = False
        self.lists, self.seen = [], set()

    def w(self, s):
        self.out.append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div" and "example-block" in (a.get("class") or ""):
            self.in_example = self.example_start = True
            self.w("\n\n```\n")
            return
        if self.in_example:
            if tag in ("p", "br") and not self.example_start:
                self.w("\n")
            elif tag == "li":
                self.w("\n- ")
            elif tag == "img":
                self.image(a.get("src", ""))
            return
        if tag == "p":
            self.w("\n\n")
        elif tag == "br":
            self.w("\n")
        elif tag == "pre":
            self.in_pre = self.pre_start = True
            self.w("\n\n```\n")
        elif tag == "code" and not self.in_pre:
            self.w("`")
        elif tag in ("strong", "b") and not self.in_pre:
            self.w("**")
        elif tag == "sup":
            self.w("^")
        elif tag == "sub":
            self.w("_")
        elif tag in ("ul", "ol"):
            self.lists.append([tag, 0])
            self.w("\n")
        elif tag == "li" and self.lists:
            self.lists[-1][1] += 1
            marker = "-" if self.lists[-1][0] == "ul" else f"{self.lists[-1][1]}."
            self.w("\n" + "  " * (len(self.lists) - 1) + marker + " ")
        elif tag == "img":
            self.image(a.get("src", ""))

    def handle_endtag(self, tag):
        if self.in_example:
            if tag == "div":
                self.in_example = False
                self.out[-1] = self.out[-1].rstrip()
                self.w("\n```\n\n")
            return
        if tag == "p":
            self.w("\n\n")
        elif tag == "pre":
            self.in_pre = False
            self.out[-1] = self.out[-1].rstrip()
            self.w("\n```\n\n")
        elif tag == "code" and not self.in_pre:
            self.w("`")
        elif tag in ("strong", "b") and not self.in_pre:
            self.w("**")
        elif tag in ("ul", "ol") and self.lists:
            self.lists.pop()
            self.w("\n")

    def handle_data(self, d):
        d = re.sub(r"[\u200b\u200c\u200d\ufeff]", "", d.replace("\xa0", " "))
        if self.in_example:
            if "\n" in d and not d.strip():
                return
            self.w(re.sub(r"\s+", " ", d))
            self.example_start = False
            return
        if self.in_pre:
            if self.pre_start:
                d, self.pre_start = d.lstrip("\n"), False
            self.w(d)
        else:
            self.w(re.sub(r"\s+", " ", d))

    def image(self, url):
        if not url or url in self.seen:
            return
        self.seen.add(url)
        name = url.rsplit("/", 1)[-1]
        if url.startswith("https://assets.leetcode.com/"):
            self.assets.mkdir(exist_ok=True)
            try:
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=20) as r:
                    (self.assets / name).write_bytes(r.read())
                url = f"assets/{name}"
            except OSError as e:
                print(f"  could not download {name} ({e}), linking the web copy")
        self.w(f"\n\n![diagram]({url})\n\n")

    def result(self):
        text = "".join(self.out).replace("****", "")

        def tidy_bold(m):
            inner = m.group(1)
            core = inner.strip()
            if not core:
                return inner
            lead = inner[:len(inner) - len(inner.lstrip())]
            trail = inner[len(inner.rstrip()):]
            return f"{lead}**{core}**{trail}"

        text = re.sub(r"\*\*([^*\n]+?)\*\*", tidy_bold, text)
        text = text.replace("** **", " ")
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n[ \t]+\n", "\n\n", text)
        return re.sub(r"\n{3,}", "\n\n", text).strip()


def add_missing_pass(lines):
    """LeetCode leaves method bodies empty (or docstring only). Add `pass` so the file imports."""
    out, i = [], 0
    indent_of = lambda l: len(l) - len(l.lstrip())
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        if not re.match(r"\s*def .*:\s*$", line):
            continue
        body_indent = indent_of(line) + 4
        j = i
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and indent_of(lines[j]) >= body_indent and lines[j].strip().startswith('"""'):
            close = j if lines[j].strip().count('"""') >= 2 else next(
                k for k in range(j + 1, len(lines)) if '"""' in lines[k])
            out.extend(lines[i:close + 1])
            i = j = close + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
        if j >= len(lines) or indent_of(lines[j]) < body_indent or lines[j].lstrip().startswith("#"):
            out.append(" " * body_indent + "pass")
    return out


def make_stub(q):
    """LeetCode's own python3 starting code, made runnable. No hints added."""
    snippet = next(c["code"] for c in q["codeSnippets"] if c["langSlug"] == "python3")
    lines, in_definition = [], False
    for line in (l.rstrip() for l in snippet.rstrip().splitlines()):
        if line == '"""' or line.startswith("from typing import"):
            continue
        # LeetCode ships helper classes (TreeNode, ListNode) commented out under a
        # "# Definition" line. Turn those on, and leave every other comment alone.
        if line.startswith("# Definition"):
            in_definition = True
        elif in_definition and line.startswith("# "):
            line = line[2:]
        elif in_definition and line.strip() in ("", "#"):
            in_definition = False
            line = ""
        lines.append(line)
    lines = add_missing_pass(lines)
    body = re.sub(r"\n+class ", "\n\n\nclass ", "\n".join(lines).rstrip()).lstrip("\n")
    body = re.sub(r"(# Definition[^\n]*)\n+", r"\1\n", body)
    body = re.sub(r"\n{4,}(# )", r"\n\n\n\1", body)
    body = re.sub(r"\n{3,}(    def )", r"\n\n\1", body)
    design = "class Solution:" not in snippet or bool(
        re.search(r"class Solution:\s*\n\s*def __init__\(self,", snippet))
    if design:
        name = re.search(r"^class (?!TreeNode|ListNode|Node\b)(\w+)", snippet, re.M).group(1)
    else:
        name = re.search(r"class Solution:.*?def (\w+)\(self", snippet, re.S).group(1)
    doc = f'"""{q["questionFrontendId"]}. {q["title"]}\nhttps://leetcode.com/problems/{q["titleSlug"]}/\n"""\n\n'
    return f"{doc}from typing import List, Optional\n\n\n{body}\n", name, design


TEST_TEMPLATE = '''"""Tests for {id}. {title}. Add cases as you think of them."""

import pytest

from common import load_solution

sol = load_solution(__file__)

# (arguments, expected)
CASES = [
    # (([1, 2, 3],), 6),
]


@pytest.mark.parametrize("args, expected", CASES)
def test_cases(args, expected):
    assert sol.Solution().{method}(*args) == expected
'''

DESIGN_TEST_TEMPLATE = '''"""Tests for {id}. {title}. Cases use LeetCode's format: operations, arguments, expected outputs."""

import pytest

from common import load_solution

sol = load_solution(__file__)

CASES = [
    # (["{method}", "someMethod"], [[], [1]], [None, 1]),
]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_cases(ops, args, expected):
    obj = getattr(sol, ops[0])(*args[0])
    got = [None] + [getattr(obj, op)(*a) for op, a in zip(ops[1:], args[1:])]
    assert got == expected
'''

README_TEMPLATE = """# {id}. {title}

{difficulty}, [LeetCode]({url})

Write your code in [solution.py](solution.py) and run `./lc.py test {num}`. The tests are in [test_solution.py](test_solution.py).

{content}

## Notes

"""


# ---------------------------------------------------------------- commands

def cmd_add(args):
    q = fetch(slug_from(args.target))
    num = int(q["questionFrontendId"]) if q["questionFrontendId"].isdigit() else q["questionFrontendId"]
    prefix = f"{num:04d}" if isinstance(num, int) else str(num)
    if list(PROBLEMS.glob(f"{prefix}_*")):
        sys.exit(f"Problem {num} already exists.")
    folder = PROBLEMS / f"{prefix}_{q['titleSlug'].replace('-', '_')}"
    folder.mkdir(parents=True)

    stub, method, design = make_stub(q)
    converter = ToMarkdown(folder / "assets")
    converter.feed(q["content"])
    converter.close()
    url = f"https://leetcode.com/problems/{q['titleSlug']}/"
    (folder / "README.md").write_text(README_TEMPLATE.format(
        id=q["questionFrontendId"], title=q["title"], difficulty=q["difficulty"],
        url=url, num=num, content=converter.result()))
    (folder / "solution.py").write_text(stub)
    (folder / START_DIR).mkdir()
    (folder / START_DIR / "solution.py").write_text(stub)
    template = DESIGN_TEST_TEMPLATE if design else TEST_TEMPLATE
    (folder / "test_solution.py").write_text(template.format(
        id=q["questionFrontendId"], title=q["title"], method=method))
    print(f"Created {folder.relative_to(ROOT)}. Add hints in {folder.relative_to(ROOT)}/{HINTS}.")
    cmd_index(args)


def read_problems():
    """Every problem folder, read back from its README header."""
    items = []
    if not PROBLEMS.exists():
        return items
    for p in sorted(PROBLEMS.iterdir()):
        if not (p / "solution.py").exists():
            continue
        head = (p / "README.md").read_text() if (p / "README.md").exists() else ""
        m = re.search(r"^# (\S+)\. (.+)$", head, re.M)
        d = re.search(r"^(Easy|Medium|Hard), \[LeetCode\]\(([^)]+)\)", head, re.M)
        asked = re.search(r"^Asked at (\d+) of the (\d+) companies", head, re.M)
        items.append({
            "path": p,
            "id": m.group(1) if m else p.name.split("_")[0].lstrip("0"),
            "title": m.group(2) if m else p.name,
            "difficulty": d.group(1) if d else "",
            "url": d.group(2) if d else "",
            "asked": int(asked.group(1)) if asked else 0,
        })
    items.sort(key=lambda i: (-i["asked"], i["path"].name))
    return items


def short(text):
    """First sentence of a README line, without parentheticals, for the index table."""
    text = re.sub(r"\s*\([^)]*\)", "", " ".join(text.split()))
    return text.split(". ")[0].rstrip(".")


def cmd_index(_args=None):
    items = read_problems()
    lines = [f"{len(items)} LeetCode problems, most asked first. The Companies column shows how many of the 54 "
             "tracked companies ask each one (LeetCode company tags, October 2026).", "",
             "### LeetCode", "", "| # | Problem | Difficulty | Companies | |", "|---|---|---|---|---|"]
    for i in items:
        rel = i["path"].relative_to(ROOT).as_posix()
        lines.append(f"| {i['id']} | [{i['title']}]({rel}/README.md) | {i['difficulty']} "
                     f"| {i['asked'] or ''} | [code]({rel}/solution.py) |")
    lines.append("")
    practicals = sorted(p for p in PRACTICAL.iterdir() if (p / "README.md").exists()) if PRACTICAL.exists() else []
    if practicals:
        lines += ["### Practical (build it)", "", "| Problem | Reported at | Years | Level seen | Time |", "|---|---|---|---|---|"]
        for p in practicals:
            head = (p / "README.md").read_text()
            title = re.search(r"^# (.+)$", head, re.M)
            row = lambda name: re.search(r"^\| " + name + r" \| (.+?) \|$", head, re.M)
            where, time, years, level = row("Reported at"), row("Time"), row("Years"), row("Level seen")
            rel = p.relative_to(ROOT).as_posix()
            lines.append(f"| [{title.group(1) if title else p.name}]({rel}/README.md) "
                         f"| {short(where.group(1)) if where else ''} | {short(years.group(1)) if years else ''} "
                         f"| {short(level.group(1)) if level else ''} | {re.split(r"[.,]", time.group(1))[0] if time else ''} |")
        lines.append("")
    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"README.md is missing the {START} ... {END} markers.")
    head, rest = text.split(START, 1)
    tail = rest.split(END, 1)[1]
    README.write_text(f"{head}{START}\n" + "\n".join(lines) + f"\n{END}{tail}")
    print("README index updated.")


def find(target):
    if target is None:
        return [PROBLEMS]
    if target.isdigit():
        hits = list(PROBLEMS.glob(f"{int(target):04d}_*"))
        if not hits:
            sys.exit(f"No problem numbered {target}.")
        return hits
    sys.exit(f"'{target}' is not a problem number. Use ./lc.py practical for practical problems.")


def cmd_test(args, extra):
    paths = [str(p) for p in find(args.target)]
    code = subprocess.run([sys.executable, "-m", "pytest", *paths, *extra], cwd=ROOT).returncode
    if code and "-x" not in extra and "--exitfirst" not in extra:
        print("\nTip: add -x to stop at the first failing case, e.g. ./lc.py test "
              f"{args.target or ''} -x".replace("  ", " "))
    sys.exit(code)


def pytest_counts(path):
    """(passed, not passed) for one test file or folder, without printing anything."""
    try:
        r = subprocess.run([sys.executable, "-m", "pytest", str(path), "--tb=no", "-p", "no:cacheprovider"],
                           cwd=ROOT, capture_output=True, text=True, timeout=120,
                           env={**os.environ, "LC_RECORD": "solves"})
    except subprocess.TimeoutExpired:
        return 0, 1
    n = {k: int(v) for v, k in re.findall(r"(\d+) (passed|failed|errors?|skipped)", r.stdout)}
    return n.get("passed", 0), n.get("failed", 0) + n.get("error", 0) + n.get("errors", 0)


def cmd_status(_args):
    items = read_problems()
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda i: pytest_counts(i["path"]), items))
    solved = 0
    print(f"{'#':>5}  {'Problem':<42} {'Difficulty':<10} Result")
    for i, (passed, bad) in zip(items, results):
        if bad == 0 and passed > 0:
            mark, solved = "pass", solved + 1
        elif passed + bad == 0:
            mark = "no test cases yet"
        else:
            mark = f"{passed}/{passed + bad} passing"
        title = i["title"] if len(i["title"]) <= 42 else i["title"][:39] + "..."
        print(f"{i['id']:>5}  {title:<42} {i['difficulty']:<10} {mark}")
    print(f"\n{solved}/{len(items)} solved")


def practical_levels(folder):
    return sorted((folder / "tests").glob("test_level_*.py"), key=lambda p: int(re.search(r"(\d+)", p.stem).group(1)))


def practical_progress(folder):
    """The first level that is not fully passing, its counts, and how many levels there are."""
    levels = practical_levels(folder)
    for n, test in enumerate(levels, 1):
        passed, bad = pytest_counts(test)
        if bad or not passed:
            return n, passed, bad, len(levels)
    return None, 0, 0, len(levels)


def cmd_practical(args, extra):
    folders = sorted(p for p in PRACTICAL.iterdir() if (p / "tests").is_dir()) if PRACTICAL.exists() else []
    if not args.name:
        with ThreadPoolExecutor(8) as pool:
            results = list(pool.map(practical_progress, folders))
        print(f"{'Problem':<22} Progress")
        for folder, (level, passed, bad, total) in zip(folders, results):
            if total == 0:
                mark = "no tests yet"
            elif level is None:
                mark = f"done, all {total} levels pass"
            else:
                mark = f"on level {level} of {total} ({passed}/{passed + bad} tests passing)"
            print(f"{folder.name:<22} {mark}")
        print("\nRun ./lc.py practical <name> to work on one.")
        return
    folder = PRACTICAL / args.name
    if not (folder / "tests").is_dir():
        sys.exit(f"No practical problem called '{args.name}'. Choices: {', '.join(f.name for f in folders)}")
    levels = practical_levels(folder)
    rel = folder.relative_to(ROOT)
    if not levels:
        sys.exit(f"{args.name} has no tests yet (expected {rel}/tests/test_level_1.py).")
    if args.level:
        if not 1 <= args.level <= len(levels):
            sys.exit(f"{args.name} has levels 1 to {len(levels)}.")
        print(f"Level {args.level} of {len(levels)}. Requirements: {rel}/levels/level_{args.level}.md\n", flush=True)
        sys.exit(subprocess.run([sys.executable, "-m", "pytest", str(levels[args.level - 1]), *extra], cwd=ROOT).returncode)
    for n, test in enumerate(levels, 1):
        passed, bad = pytest_counts(test)
        if bad or not passed:
            if n == 2:
                print("Level 1 passes.")
            elif n > 2:
                print(f"Levels 1-{n - 1} pass.")
            print(f"Level {n} of {len(levels)}: {passed}/{passed + bad} tests passing.")
            print(f"Requirements: {rel}/levels/level_{n}.md\n", flush=True)
            subprocess.run([sys.executable, "-m", "pytest", str(test), *extra], cwd=ROOT)
            sys.exit(1)
        print(f"Level {n}: pass", flush=True)
    print(f"\nAll {len(levels)} levels pass.")
    after = folder / AFTER
    if after.exists():
        print("\n" + after.read_text().strip())


def leetcode_results():
    items = read_problems()
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda i: pytest_counts(i["path"]), items))
    return list(zip(items, results))


def solved(result):
    passed, bad = result
    return passed > 0 and bad == 0


def practical_folders():
    return sorted(p for p in PRACTICAL.iterdir() if (p / "tests").is_dir()) if PRACTICAL.exists() else []


def cmd_next(_args):
    for item, result in leetcode_results():
        if not solved(result):
            rel = item["path"].relative_to(ROOT)
            print(f"Next: {item['id']}. {item['title']} ({item['difficulty']})")
            print(f"  read   {rel}/README.md")
            print(f"  write  {rel}/solution.py")
            print(f"  test   ./lc.py test {item['id']}")
            return
    print("Every LeetCode problem passes. Add more with ./lc.py add <slug>.")


def cmd_home(_args):
    lc = leetcode_results()
    folders = practical_folders()
    with ThreadPoolExecutor(8) as pool:
        prog = list(pool.map(practical_progress, folders))
    print_calendar()
    print("\nLeetCode problems")
    for level in DIFFICULTIES:
        rows = [r for i, r in lc if i["difficulty"] == level]
        if rows:
            print(f"  {level:<26} {sum(solved(r) for r in rows)}/{len(rows)}")
    total = sum(solved(r) for _, r in lc)
    print(f"  {'Total':<26} {total}/{len(lc)}")
    print("\nPractical problems")
    started = None
    for folder, (level, passed, bad, levels) in zip(folders, prog):
        if levels == 0:
            mark = "no tests yet"
        elif level is None:
            mark = f"done ({levels} levels)"
        else:
            mark = f"level {level} of {levels}"
            if level > 1 and started is None:
                started = folder.name
        print(f"  {folder.name:<26} {mark}")
    print("\nWhat next")
    nxt = next((i for i, r in lc if not solved(r)), None)
    if nxt:
        print(f"  LeetCode:  {nxt['id']}. {nxt['title']}  (./lc.py test {nxt['id']})")
    if started:
        print(f"  Practical: keep going on {started}  (./lc.py practical {started})")
    print("  Plan and habits: docs/study-plan.md, docs/practical-rounds.md")


def code_paths(folder):
    """What the learner edits in a problem folder: solution.py, or a given codebase."""
    if (folder / "solution.py").exists():
        return [folder / "solution.py"]
    return sorted(p for p in folder.iterdir() if p.name not in NOT_CODE and not p.name.startswith("."))


def find_problem(target):
    if target.isdigit():
        hits = list(PROBLEMS.glob(f"{int(target):04d}_*"))
        if hits:
            return hits[0]
    elif (PRACTICAL / target / "tests").is_dir():
        return PRACTICAL / target
    sys.exit(f"'{target}' is not a LeetCode problem number or a practical problem name.")


def cmd_reset(args):
    folder = find_problem(args.target)
    start = folder / START_DIR
    if not start.is_dir():
        sys.exit(f"{folder.relative_to(ROOT)} has no {START_DIR}/ copy to reset from.")
    names = ", ".join(p.name for p in sorted(start.iterdir()))
    if not args.yes:
        answer = input(f"Replace {names} in {folder.relative_to(ROOT)} with the starting code? "
                       "Your changes there will be lost. [y/N] ")
        if answer.strip().lower() not in ("y", "yes"):
            print("Nothing changed.")
            return
    for original in start.iterdir():
        target = folder / original.name
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
        if original.is_dir():
            shutil.copytree(original, target, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(original, target)
    history.forget(folder)
    progress = load_hint_progress()
    keys = [k for k in progress if k == folder.name or k.startswith(folder.name + ":")]
    for k in keys:
        del progress[k]
    if keys:
        HINT_PROGRESS.write_text(json.dumps(progress, indent=2, sort_keys=True) + "\n")
    print(f"Reset {folder.relative_to(ROOT)}" + (" and its hints." if keys else "."))


def load_hint_progress():
    try:
        return json.loads(HINT_PROGRESS.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def split_hints(text):
    """Numbered items ("1. ...") from a hints file, each possibly several lines long."""
    parts = re.split(r"^\d+\.\s+", text.strip(), flags=re.M)
    return [" ".join(p.split()) for p in parts[1:] if p.strip()]


def level_hints(text, level):
    m = re.search(rf"^## Level {level}\s*$(.*?)(?=^## Level |\Z)", text, re.M | re.S)
    return split_hints(m.group(1)) if m else []


def cmd_hint(args):
    folder = find_problem(args.target)
    rel = folder.relative_to(ROOT)
    text = (folder / HINTS).read_text() if (folder / HINTS).exists() else ""
    if folder.parent == PRACTICAL:
        level = args.level or practical_progress(folder)[0]
        if level is None:
            sys.exit(f"Every level of {folder.name} passes. Use ./lc.py hint {folder.name} <level> to see a level's hints.")
        hints, key, label = level_hints(text, level), f"{folder.name}:{level}", f"{folder.name}, level {level}"
    else:
        hints, key, label = split_hints(text), folder.name, folder.name
    if not hints:
        sys.exit(f"No hints written for {label} yet ({rel}/{HINTS}).")
    progress = load_hint_progress()
    shown = min(progress.get(key, 0) + 1, len(hints))
    progress[key] = shown
    HINT_PROGRESS.write_text(json.dumps(progress, indent=2, sort_keys=True) + "\n")
    print(f"Hints for {label}\n")
    for n, hint in enumerate(hints[:shown], 1):
        print(f"{n} of {len(hints)}. {hint}\n")
    if shown < len(hints):
        print("Run the same command again for the next hint.")
    else:
        print("That was the last hint.")


def print_calendar():
    days = history.activity(history.load())
    today = dt.date.today()
    year = {d: n for d, n in days.items() if (today - d).days < 365}
    solves = sum(1 for s in history.load()["solves"] if (today - dt.date.fromisoformat(s["date"])).days < 365)
    current, longest = history.streaks(days, today)
    print(f"{solves} solved in the past year, {len(year)} active day{'s' * (len(year) != 1)}, "
          f"streak {current} day{'s' * (current != 1)} (longest {longest})\n")
    print(history.calendar(days, today, color=history.use_color()))


def catch_up():
    """Notice solves made before history existed, testing only edited problems not yet marked solved."""
    solved = set(history.load()["solved"])
    todo = [i["path"] for i in read_problems() if i["path"].name not in solved and history.changed(i["path"])]
    todo += [f for f in practical_folders() if history.changed(f)]
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(lambda f: practical_progress(f) if f.parent == PRACTICAL else pytest_counts(f), todo))


def cmd_calendar(_args):
    catch_up()
    print_calendar()


def describe(key, titles):
    if key.startswith("practical/"):
        name, level = key.split("/", 1)[1].split(":")
        return f"{name}, level {level}"
    return titles.get(key, key)


def cmd_history(args):
    catch_up()
    data = history.load()
    titles = {i["path"].name: f"{i['id']}. {i['title']} ({i['difficulty']})" for i in read_problems()}
    match = None
    if args.target:
        folder = find_problem(args.target)
        match = lambda k: history.folder_for(k) == folder
    solves, worked, seen = {}, {}, set()
    for s in sorted(data["solves"], key=lambda s: s["date"]):
        if not match or match(s["key"]):
            again = " (again)" if s["key"] in seen else ""
            solves.setdefault(s["date"], []).append((s["key"], again))
            seen.add(s["key"])
    for day, problems in data["runs"].items():
        for k, n in problems.items():
            if not match or match(k):
                worked.setdefault(day, {})[k] = n
    if not solves and not worked:
        print("No history yet. Runs are saved each time you run tests, from ./lc.py or Cursor's test panel.")
        return
    for day in sorted(set(solves) | set(worked), reverse=True):
        runs = sum(worked.get(day, {}).values())
        weekday = dt.date.fromisoformat(day).strftime("%a")
        print(f"{day}  {weekday}  {runs} test run{'s' * (runs != 1)}")
        for k, again in solves.get(day, []):
            print(f"  solved     {describe(k, titles)}{again}")
        for k in sorted(worked.get(day, {})):
            if k not in {k for k, _ in solves.get(day, [])}:
                print(f"  worked on  {describe(k, titles)}")
        print()
    total = sum(len(v) for v in solves.values())
    print(f"{total} solve{'s' * (total != 1)} on {len(solves)} day{'s' * (len(solves) != 1)}.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    a = sub.add_parser("add", help="scaffold a problem from a LeetCode link or slug")
    a.add_argument("target")
    t = sub.add_parser("test", help="run tests for one problem, or everything")
    t.add_argument("target", nargs="?")
    sub.add_parser("status", help="pass/fail table for every LeetCode problem")
    sub.add_parser("index", help="rebuild the README index")
    sub.add_parser("next", help="the next unsolved LeetCode problem")
    r = sub.add_parser("reset", help="put a problem back to its starting code")
    r.add_argument("target")
    r.add_argument("-y", "--yes", action="store_true", help="do not ask first")
    h = sub.add_parser("hint", help="show the next hint for a problem, one at a time")
    h.add_argument("target")
    h.add_argument("level", nargs="?", type=int, help="practical problems only: which level (default: the one you are on)")
    sub.add_parser("calendar", help="activity grid for the past year")
    y = sub.add_parser("history", help="every day you practiced and what you solved")
    y.add_argument("target", nargs="?")
    p = sub.add_parser("practical", help="build-it problems: runs levels in order, stops at the first failing one")
    p.add_argument("name", nargs="?")
    p.add_argument("level", nargs="?", type=int)
    args, extra = ap.parse_known_args()
    if args.cmd == "test":
        cmd_test(args, extra)
    elif args.cmd == "practical":
        cmd_practical(args, extra)
        return
    elif extra:
        ap.error(f"unrecognized arguments: {' '.join(extra)}")
    {None: cmd_home, "add": cmd_add, "status": cmd_status, "index": cmd_index, "next": cmd_next, "reset": cmd_reset,
     "hint": cmd_hint, "calendar": cmd_calendar, "history": cmd_history}[args.cmd](args)


if __name__ == "__main__":
    main()
