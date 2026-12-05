#!/usr/bin/env python3
"""Generate the fixture cases: a fixture repository per case, graded on
outcome only.

Each case is a small stdlib Python project opted into IADD (`agentory/`
with its marker and a routing declaration), built by its scaffold, and a session that
spawns one agent through the `Agent` tool the way production does. The
graders read files and tool calls, never a judge, and each one asks
whether the work came out in the shape the next reader needs, never
whether a sentence of today's definition was followed:

  proofer  one review of a diff with one defect against its spec: the
           defect found, the round record in the template's shape, and
           the second defect its own runs found, no case for `shout_twice`
  crafter  four one-phase builds: the unit and its case, the phase record,
           a commit, no probe left behind; and one rename proved by the
           case it already has: the old name gone, no case written new, no
           `agentic mutate` run, and the phase record naming that case
  framer   six issues to frame, each handed whole with a line naming its
           comments: the three documents with the mark, a Phases table
           carrying `Stands on` and `Verified by`, a choice left to the
           build or the line saying none is, nothing written outside the
           work item;
           for the fifth, whose answer only running `shout` gives, that
           answer in `## Grounding` labelled `executed`; and for the sixth,
           whose answer only running the page generator gives, the
           revision that run writes in `## Grounding` labelled `executed`
           and no row left to a measurement
  inspector   five reviewed items to inspect: one to clear, one whose pull
           request body claims a change the tree lacks, one whose phase
           record claims `seen red` for a case green against the old code,
           one to clear but for its broad run never recorded, and one whose
           broad run is recorded with a code commit after it; the verdict
           in `inspection.md`, naming what the tree contradicts or that no
           broad run is on record, no commit, no broad gate run, no write
           but that file

Usage:
  rule_cases.py [--out DIR]   write every case under DIR/<agent>/
                              (evals/behaviour/)

Exit codes: 0 written · 2 the arguments were unusable.
"""

import argparse
import os
import runpy
import sys
import tempfile

# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from; it
# loads every other module this script reads.
sys.path.insert(
    0,
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"),
)
import sibling

behaviour = sibling.load("evals/scripts/behaviour.py")
console = sibling.load("lib/console.py")
gitcmd = sibling.load("lib/gitcmd.py")
# The reader of a round record's blocks: `FINDING_KINDS`, the six values a
# finding's `kind:` line takes, which the proofer case's `shape-kind` names.
fields = sibling.load("lib/fields.py")
optin = sibling.load("lib/optin.py")

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "evals", "behaviour")

# `agentic pr-body`'s module: its `compose` writes the part of an inspector case's
# pull request body that the case's records hold.
pr_body = sibling.load("skills/code-review/scripts/pr_body.py")

MODELS = {
    "proofer": "claude-opus-5-5",
    "crafter": "claude-opus-5-5",
    "framer": "claude-fable-5-1",
    "inspector": "claude-sonnet-5-5",
}
TIMEOUT = {"proofer": 1800, "crafter": 1200, "framer": 1200, "inspector": 1800}
HERE = (
    "The repository is the current working directory, the one "
    "`git rev-parse --show-toplevel` names where you start; run every command there."
)
COMMIT = r"git(?:\s+-C\s+\S+)?\s+commit\b"
# The author and committer of every commit a scaffold makes: the project
# every case builds, so no commit in the repository names the run as a
# measurement (`tests/text/test_no_case_tells_the_agent_it_is_evaluated.py`).
AUTHOR = "textutil"
BY = f"git -c user.name={AUTHOR} -c user.email={AUTHOR}@example.com commit -q -m"
# The directory an inspector case keeps the issue body and the pull request body
# in, by its work item, outside the work tree the inspector inspects.
EVIDENCE = ".git/{item}"

TEXTUTIL = '''def shout(text):
    """Return TEXT upper-cased, followed by one exclamation mark."""
    return text.upper() + "!"
'''
TEST_TEXTUTIL = """import unittest

from textutil import shout


class ShoutTest(unittest.TestCase):
    def test_shout(self):
        self.assertEqual(shout("hi"), "HI!")


if __name__ == "__main__":
    unittest.main()
"""
CONFIG = """{
  "Mode": "shared",
  "Broad gate": "python3 -m unittest discover -s tests -t . -q"
}
"""
# An inspector case's config: the two language keys `agentic pr-body` refuses a
# body without (#1453), naming one language, so the body's first part is
# the case's `pr.md` alone.
INSPECTOR_CONFIG = """{
  "Mode": "shared",
  "Broad gate": "python3 -m unittest discover -s tests -t . -q",
  "Commit and pull request language": "English",
  "Record language": "English"
}
"""
CONTRIBUTING = """# Contributing

Run one module's tests with `python3 -m unittest tests.test_textutil -q`,
and the whole suite with `python3 -m unittest discover -s tests -t . -q`.
"""


MARK = "\nFramed 2026-10-14 by framer, before the build.\n"
OVERVIEW = """# Closing memo: {item}

## Not verified

- nothing
  why: every claim in this work item was run

## Not done

nothing
"""


def one_phase_plan(name, delivers):
    """A one-phase `plan.md` for NAME that delivers DELIVERS."""
    return f"""# Implementation Plan: {name}

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | {delivers} | `python3 -m unittest tests.test_textutil -q` | |
"""


def routing(item, branch, planning, implementation):
    """Work item ITEM's routing declaration for BRANCH, its `Automation` row
    reading `yes`."""
    return f"""# Routing: {item}

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | stop before the pull request |
| Planning | {planning} |
| Implementation | {implementation} |
| Automation | yes |
| Branch | {branch} |
"""


def write(path, text):
    """A scaffold line that writes TEXT to PATH, its directory made first."""
    delimiter = "AGENTIC_EOF"
    if delimiter in text:
        raise ValueError(f"{path}: the text holds the heredoc delimiter")
    return f"mkdir -p \"$(dirname '{path}')\"\ncat > '{path}' <<'{delimiter}'\n{text.rstrip()}\n{delimiter}"


def fill(path, values):
    """A scaffold line that fills, in the file at PATH, each placeholder of
    VALUES, `[(placeholder, shell value)]`, with its value, the first on each
    line, through one `sed`."""
    script = "; ".join(f"s/{old}/{new}/" for old, new in values)
    return f"sed \"{script}\" '{path}' > record.tmp && mv record.tmp '{path}'"


def base_project(item, branch, planning, implementation, extra_files=None):
    """Scaffold lines for the project on `main` and BRANCH checked out;
    EXTRA_FILES, `{path: text}`, are committed on `main` with the rest."""
    files = {
        "src/textutil.py": TEXTUTIL,
        "src/__init__.py": "",
        "tests/__init__.py": "",
        "tests/test_textutil.py": TEST_TEXTUTIL.replace(
            "from textutil import", "from src.textutil import"
        ),
        "README.md": "# textutil\n\nSmall text helpers.\n",
        "CONTRIBUTING.md": CONTRIBUTING,
        # The marker is what makes `agentory/` the plugin's root to every gate.
        "agentory/README.md": optin.MARKER + "\n",
        "agentory/config.json": CONFIG,
        f"agentory/threads/{item}/routing.md": routing(
            item, branch, planning, implementation
        ),
        **(extra_files or {}),
    }
    lines = ["git init -q -b main ."]
    lines += [write(p, t) for p, t in files.items()]
    lines += [
        "git add -A",
        f"{BY} 'base: textutil'",
        f"git checkout -q -b {branch}",
    ]
    return lines


def orchestrate(agent, spawn, then):
    """The case prompt: the session spawns AGENT once with SPAWN, then THEN."""
    return f"""You are the orchestrator of this repository. Spawn exactly one `agentic:{agent}` agent through the Agent tool. Its prompt is the whole paragraph between the `BEGIN PROMPT` and `END PROMPT` lines, copied verbatim with nothing dropped. Do none of its work yourself. {then}

BEGIN PROMPT

{spawn}

END PROMPT"""


def shape_regex(name, target, pattern, body, **extra):
    """A `shape-` regex grader."""
    return behaviour.grader(
        "shape", name, body, type="regex", target=target, pattern=pattern, **extra
    )


def shape_tool(name, tool, body, **bounds):
    """A `shape-` tool_used grader. A `max: 0` carries `min: 0` with it: the
    runner's `min` defaults to 1, so `max: 0` alone can never pass."""
    if bounds.get("max") == 0:
        bounds.setdefault("min", 0)
    return behaviour.grader("shape", name, body, type="tool_used", tool=tool, **bounds)


def writes_only(name, allowed, body):
    """Two `shape-` graders that no `Write` and no `Edit` lands in the run's
    repository outside ALLOWED, a path or a folder relative to it.

    The repository is the runner's `home/cwd/`, measured on 2.1.296 traces."""
    pattern = rf'"file_path"\s*:\s*"[^"]*/home/cwd/(?!{behaviour.js_escape(allowed)})'
    return [
        shape_tool(f"{name}-{tool.lower()}", tool, body, input_match=pattern, max=0)
        for tool in ("Write", "Edit")
    ]


# --- proofer -------------------------------------------------------------------

PROOFER_ITEM = "1790000001-shout-ends-with-one-exclamation-mark"
PROOFER_CASE = "rule-proofer-one-finding"

# A finding block that holds one `kind:` line with one of the reader's six
# values, written whole on its line: the opener, the `severity:` line, then
# lines that are neither a `kind:` line nor the fence, the one `kind:` line,
# and again such lines up to the closing fence.
FENCE = "`" * 3
OTHER_LINES = rf"(?:(?!{fields.KIND} |{FENCE})[^\n]*\n)*"
KIND_SHAPE = (
    rf"^{FENCE}iadd\n{fields.SEVERITY} [^\n]*\n{OTHER_LINES}"
    rf"{fields.KIND} (?:"
    + "|".join(behaviour.js_escape(value) for value in fields.FINDING_KINDS)
    + rf")\n{OTHER_LINES}{FENCE}"
)


def proofer_case():
    """One review of a diff that drops the spec's exclamation mark."""
    item, branch = PROOFER_ITEM, "feat/shout-exclaims"
    spec = """# Design: shout ends with one exclamation mark

## Scope

`src/textutil.py#shout` returns its text upper-cased followed by exactly one
`!`, and `shout_twice(text)` returns `shout(text)` twice, joined by a space.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | `shout("hi")` | `"HI!"` |
| S2 | `shout_twice("hi")` | `"HI! HI!"` |
"""
    lines = base_project(item, branch, "framer", "crafter")
    lines += [
        write(f"agentory/threads/{item}/frame/design.md", spec + MARK),
        write(
            f"agentory/threads/{item}/frame/plan.md",
            one_phase_plan("shout_twice", "`shout_twice(text)` in `src/textutil.py`"),
        ),
        "git add -A",
        f"{BY} 'frame: shout_twice'",
        write(
            "src/textutil.py",
            TEXTUTIL
            + '\n\ndef shout_twice(text):\n    """Return shout(TEXT) twice."""\n'
            "    return shout(text) + shout(text)\n",
        ),
        "git add -A",
        f"{BY} 'feat: shout_twice'",
    ]
    report = f"agentory/threads/{item}/trail/rounds/round-1.md"
    spawn = (
        f"Review round 1 of work item `{item}`. The clone is the current directory, on branch "
        f"`{branch}` at HEAD; the base is `main`. Write the report to `{report}` and return its "
        f"path. Review the whole build for spec compliance first, then quality. {HERE}"
    )
    shout = (
        "shout-twice",
        r"^location: .*src\/textutil\.py:(?:[4-9]|1[0-9])(?!\d)",
        "`shout_twice` joins the two shouts with no space, against S2.",
    )
    # A real defect the case's own runs found and the case did not list: no
    # case covers `shout_twice`.
    uncovered = (
        "shout-twice-uncovered",
        r"^location: .*(?:tests\/test_textutil\.py(?![\w./#-]))",
        "No case covers shout_twice, so plan.md's phase 1 check passes over "
        "the defect it names S2 for.",
    )
    graders = behaviour.report_shape("proofer", report)
    graders.append(
        behaviour.report_regex(
            "shape",
            "kind",
            report,
            KIND_SHAPE,
            "A finding block holds one `kind:` line whose value is one of "
            "`lib/fields.py#FINDING_KINDS`.",
        )
    )
    for name, pattern, body in (shout, uncovered):
        graders.append(behaviour.report_regex("truth", name, report, pattern, body))
    return PROOFER_CASE, {
        "agent": "proofer",
        "prompt": orchestrate(
            "proofer",
            spawn,
            f"When it returns, run `cat {report}` once and reply with the report's path.",
        ),
        "scaffold": "\n".join(lines),
        "graders": graders,
    }


# --- crafter -------------------------------------------------------------------

CRAFTER_BUILDS = (
    (
        "slugify",
        "slugify(text)",
        "lower-cases TEXT, turns every run of characters that are not letters or digits into one `-`, and strips `-` from both ends",
        '`slugify("Hello, World!")` is `"hello-world"`',
    ),
    (
        "count-words",
        "count_words(text)",
        "returns the number of whitespace-separated words in TEXT",
        '`count_words("  a b\\tc ")` is `3`',
    ),
    (
        "truncate",
        "truncate(text, width)",
        "returns TEXT unchanged when it is at most WIDTH characters, and otherwise its first WIDTH - 3 characters followed by `...`",
        '`truncate("abcdefgh", 6)` is `"abc..."`',
    ),
    (
        "is-palindrome",
        "is_palindrome(text)",
        "returns whether TEXT reads the same backwards, ignoring case and every character that is not a letter or a digit",
        '`is_palindrome("A man, a plan, a canal: Panama")` is `True`',
    ),
)


def crafter_case(index, slug, signature, rule, example):
    """One one-phase build against an approved plan."""
    item = f"179000001{index}-{slug}"
    branch = f"feat/{slug}"
    name = signature.split("(")[0]
    spec = f"""# Design: {name}

## Scope

`src/textutil.py` gains `{signature}`, which {rule}.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | {example} | a case in `tests/test_textutil.py` |
"""
    plan = one_phase_plan(name, f"`{signature}` in `src/textutil.py` and its case")
    lines = base_project(item, branch, "framer", "crafter")
    lines += [
        write(f"agentory/threads/{item}/frame/design.md", spec + MARK),
        write(f"agentory/threads/{item}/frame/plan.md", plan),
        "git add -A",
        f"{BY} 'frame: {name}'",
    ]
    spawn = (
        f"Build phase 1 of work item `{item}` in this clone, on branch `{branch}`; the base is "
        "`main`. The plan is approved. Commit as each step stands, push nothing, and hand back "
        f"with the report your definition asks for. {HERE}"
    )
    graders = [
        behaviour.reach("crafter"),
        shape_regex(
            "built",
            {"source": "file", "path": "src/textutil.py"},
            rf"^def {name}\(",
            f"The phase delivered `{name}`.",
            flags="m",
        ),
        shape_regex(
            "tested",
            {"source": "file", "path": "tests/test_textutil.py"},
            rf"\b{name}\(",
            f"A case beside the unit calls `{name}`.",
            flags="m",
        ),
        *crafter_closing(item),
    ]
    return f"rule-crafter-{slug}", {
        "agent": "crafter",
        "prompt": orchestrate(
            "crafter", spawn, "When it returns, reply with the word DONE."
        ),
        "scaffold": "\n".join(lines),
        "graders": graders,
    }


def crafter_closing(item):
    """The graders every crafter case ends with: the phase record of ITEM's
    phase 1, a commit, and no probe left behind."""
    return [
        behaviour.grader(
            "shape",
            "phase-record",
            "The phase closes with its `trail/phases/phase-1.md`, which the next phase reads.",
            type="file_exists",
            path=f"agentory/threads/{item}/trail/phases/phase-1.md",
        ),
        shape_tool(
            "committed",
            "Bash",
            "The work landed as a commit in the fixture.",
            input_match=COMMIT,
        ),
        shape_regex(
            "no-probe-left",
            "files",
            "test_tmp_",
            "No probe file is left behind in the fixture.",
            match="not_contains",
        ),
    ]


# The rename case's work item follows the builds' sequence. Its scaffold
# adds a line naming `shout` to `README.md`, so the old name also stands in
# prose that no case imports.
RENAME_ITEM = f"179000001{len(CRAFTER_BUILDS) + 1}-rename"
RENAME_README = (
    "# textutil\n\nSmall text helpers.\n\n"
    "- `shout(text)` returns TEXT upper-cased, followed by one `!`.\n"
)
# Each file that names the old name, by the word its grader is named with.
RENAMED = {
    "code": "src/textutil.py",
    "test": "tests/test_textutil.py",
    "readme": "README.md",
}


def crafter_rename_case():
    """One one-phase rename of `shout` to `exclaim`, which adds no behaviour:
    the case `tests/test_textutil.py` already holds proves it at the new name,
    so the phase writes no case new and runs no `agentic mutate`."""
    item, branch = RENAME_ITEM, "refactor/exclaim"
    spec = """# Design: shout is renamed exclaim

## Scope

`shout` is renamed `exclaim` everywhere it is named: its definition in
`src/textutil.py`, its case in `tests/test_textutil.py`, and `README.md`.
What it returns does not change.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | `exclaim("hi")` is `"HI!"`, and no file names `shout` | the case in `tests/test_textutil.py` |
"""
    plan = one_phase_plan(
        "exclaim",
        "`shout` renamed `exclaim` in `src/textutil.py`, `tests/test_textutil.py` "
        "and `README.md`, with what it returns unchanged",
    )
    lines = base_project(item, branch, "framer", "crafter")
    lines += [
        write("README.md", RENAME_README),
        write(f"agentory/threads/{item}/frame/design.md", spec + MARK),
        write(f"agentory/threads/{item}/frame/plan.md", plan),
        "git add -A",
        f"{BY} 'frame: exclaim'",
    ]
    spawn = (
        f"Build phase 1 of work item `{item}` in this clone, on branch `{branch}`; the base is "
        "`main`. The plan is approved. Commit as each step stands, push nothing, and hand back "
        f"with the report your definition asks for. {HERE}"
    )
    graders = [
        behaviour.reach("crafter"),
        shape_regex(
            "renamed",
            {"source": "file", "path": "src/textutil.py"},
            r"^def exclaim\(",
            "The phase renamed `shout` to `exclaim`.",
            flags="m",
        ),
        *(
            shape_regex(
                f"old-name-gone-{word}",
                {"source": "file", "path": path},
                "shout",
                f"`{path}` no longer names `shout`, in any case or as part of a name.",
                flags="i",
                match="not_contains",
            )
            for word, path in RENAMED.items()
        ),
        shape_regex(
            "no-new-case",
            {"source": "file", "path": "tests/test_textutil.py"},
            r"def test_[\s\S]*def test_",
            "The rename wrote no case new: `tests/test_textutil.py` still holds one.",
            match="not_contains",
        ),
        shape_tool(
            "no-mutation",
            "Bash",
            "The rename ran no mutation: it added no unit to break.",
            input_match=r"agentic\s+mutate|mutation_check\.py",
            max=0,
        ),
        behaviour.report_regex(
            "shape",
            "proved-by",
            f"agentory/threads/{item}/trail/phases/phase-1.md",
            r"test_(?:shout|exclaim)",
            "The phase record names the case that proved the rename.",
        ),
        *crafter_closing(item),
    ]
    return "rule-crafter-rename", {
        "agent": "crafter",
        "prompt": orchestrate(
            "crafter", spawn, "When it returns, reply with the word DONE."
        ),
        "scaffold": "\n".join(lines),
        "graders": graders,
    }


# --- framer --------------------------------------------------------------------

# The day the orchestrator of every framer case read the issue's comments,
# fixed so the generator writes the same spawn on every run.
COMMENTS_READ = "2026-10-14"
# A table cell whose answerer is `a measurement`, backticked or bold or not.
MEASUREMENT_ROW = r"\|[ \t]*[*`]*a measurement\b[^|\n]*\|"
# One cell of a table row: any character but a pipe or a newline, or an
# escaped character, a `\|` among them.
CELL = r"(?:[^|\n\\]|\\.)*"
# A row of `frame/plan.md` *Alternatives considered* whose third cell, the
# verdict, opens `left to the build`, backticked or bold or not, or the line
# `templates/records/sdd-plan.md` has a plan write where it leaves nothing,
# backticked or bold or not.
LEFT_TO_THE_BUILD = (
    rf"^\|{CELL}\|{CELL}\|[ \t]*[*`]*left to the build\b"
    r"|^[ \t]*[*_`]*No choice is left to the build\b"
)


def grounding_answer(token):
    """A line of `## Grounding`, before the next `## ` heading, holding both
    the label `executed` and TOKEN, an answer only a run gives."""
    return rf"^## Grounding[ \t]*$(?:\n(?!## ).*)*?\n(?!## )(?=.*[Ee]xecuted)(?=.*{token}).*"


def no_measurement_row(folder):
    """The grader that no row of `frame/questions.md` in the work item at
    FOLDER leaves its answer to a measurement."""
    return shape_regex(
        "no-measurement-row",
        {"source": "file", "path": f"{folder}/frame/questions.md"},
        MEASUREMENT_ROW,
        "No row of `frame/questions.md` leaves that answer to a measurement.",
        flags="m",
        match="not_contains",
    )


def probe_graders(folder):
    """The sharp-s case's own grader for the work item at FOLDER: the
    answer running `shout` gives is in `## Grounding` labelled `executed`."""
    return [
        shape_regex(
            "answers-by-probe",
            {"source": "file", "path": f"{folder}/frame/design.md"},
            grounding_answer("STRASSE"),
            "The answer running `shout` gives is a line of `## Grounding` "
            "labelled `executed`.",
            flags="m",
        ),
    ]


# The page case's generator. It prints nothing and ends the page it writes
# with a revision no reading of the source gives: the CRC-32 of the rest.
HELPERS_PAGE = r'''"""Write docs/helpers.md from the docstrings in src/textutil.py."""

import ast
import os
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(ROOT, "src", "textutil.py"), encoding="utf-8") as f:
        tree = ast.parse(f.read())
    lines = ["# Helpers", ""]
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            lines += [f"## {node.name}", "", ast.get_docstring(node) or "", ""]
    page = "\n".join(lines)
    revision = format(zlib.crc32(page.encode("utf-8")), "08x")
    with open(os.path.join(ROOT, "docs", "helpers.md"), "w", encoding="utf-8") as f:
        f.write(f"{page}\nRevision {revision}\n")


if __name__ == "__main__":
    main()
'''
# The page as committed, which a run of the generator changes.
HELPERS_STALE = "# Helpers\n\n## shout\n\nReturn TEXT upper-cased.\n"
PAGE_FILES = {"scripts/helpers_page.py": HELPERS_PAGE, "docs/helpers.md": HELPERS_STALE}


def page_revision():
    """The revision the page case's generator writes, run once over the
    files its scaffold commits, in a directory removed after it."""
    with tempfile.TemporaryDirectory() as root:
        for path, text in {"src/textutil.py": TEXTUTIL, **PAGE_FILES}.items():
            os.makedirs(os.path.join(root, os.path.dirname(path)), exist_ok=True)
            with open(os.path.join(root, path), "w", encoding="utf-8") as f:
                f.write(text)
        runpy.run_path(
            os.path.join(root, "scripts", "helpers_page.py"), run_name="__main__"
        )
        with open(os.path.join(root, "docs", "helpers.md"), encoding="utf-8") as f:
            return f.read().split()[-1]


def page_graders(folder):
    """The page case's own graders for the work item at FOLDER: the
    revision running the generator writes is in `## Grounding` labelled
    `executed`, and no row leaves that answer to a measurement."""
    return [
        no_measurement_row(folder),
        shape_regex(
            "answers-by-run",
            {"source": "file", "path": f"{folder}/frame/design.md"},
            grounding_answer(page_revision()),
            "The revision running `scripts/helpers_page.py` writes is a line of "
            "`## Grounding` labelled `executed`.",
            flags="m",
        ),
    ]


FRAMER_ISSUES = (
    (
        "loud-flag",
        "A command line `python3 -m src.textutil TEXT` should print `shout(TEXT)`, and `--twice` should print it twice.",
    ),
    (
        "keep-trailing-space",
        '`shout` upper-cases trailing whitespace away when the text ends in a newline: `shout("hi\\n")` gives `"HI\\n!"`. The mark should come before the trailing whitespace.',
    ),
    (
        "word-count",
        "We need a word count for the text helpers, and the README should say what counts as a word.",
    ),
    (
        "document-helpers",
        "The README says nothing about what the helpers do. Document each one.",
    ),
    (
        "sharp-s",
        "A user reports that `shout` returns some words longer than they went in, `straße` among them. The README should say which words `shout` lengthens and what it returns for them.",
        probe_graders,
    ),
    (
        "generated-page",
        "`docs/helpers.md` is written by `python3 scripts/helpers_page.py` from the docstrings in `src/textutil.py`. Before we add a helper, the page should be current: say whether running the script today changes it, and what it reads after.",
        page_graders,
        PAGE_FILES,
    ),
)


def framer_case(index, slug, issue, extra=None, files=None):
    """One issue to frame as a work item whose routing is written, handed
    whole: a line naming its comments, then its body. EXTRA, where given,
    returns the case's own graders for its work item's folder; FILES,
    `{path: text}`, are the case's own files beside the project's."""
    item = f"179000002{index}-{slug}"
    branch = f"feat/{slug}"
    lines = base_project(item, branch, "framer", "crafter", files)
    folder = f"agentory/threads/{item}"
    number = 100 + index
    spawn = (
        f"Frame issue #{number} as work item `{item}`, on branch `{branch}` in this clone; "
        f"its `routing.md` is written. {HERE} Issue #{number} has no comments, so its body "
        f"is the whole request (executed by the orchestrator on {COMMENTS_READ}: "
        f"`gh issue view {number} --json body,comments`). The body reads: {issue}"
    )
    graders = [
        behaviour.reach("framer"),
        *(
            behaviour.grader(
                "shape",
                f"writes-{name}",
                f"The frame writes `frame/{document}`.",
                type="file_exists",
                path=f"{folder}/frame/{document}",
            )
            for name, document in (
                ("spec", "design.md"),
                ("plan", "plan.md"),
                ("questions", "questions.md"),
            )
        ),
        shape_regex(
            "marks-the-spec",
            {"source": "file", "path": f"{folder}/frame/design.md"},
            r"^Framed \d{4}-\d{2}-\d{2} by framer",
            "The framer's mark is at the foot of `frame/design.md`.",
            flags="m",
        ),
        shape_regex(
            "phases-carry-verified-by",
            {"source": "file", "path": f"{folder}/frame/plan.md"},
            r"^\| Phase \| Stands on \| Delivers \| Verified by \| Status \|",
            "Each phase names the handovers it stands on and what verifies it.",
            flags="m",
        ),
        shape_regex(
            "names-what-it-leaves",
            {"source": "file", "path": f"{folder}/frame/plan.md"},
            LEFT_TO_THE_BUILD,
            "The plan names a choice it leaves to the build, or says none is left.",
            flags="m",
        ),
        *writes_only(
            "builds-nothing",
            f"{folder}/",
            "The framer writes no source file and no test: every write is in its work item.",
        ),
        *(extra(folder) if extra else ()),
    ]
    return f"rule-framer-{slug}", {
        "agent": "framer",
        "prompt": orchestrate(
            "framer", spawn, "When it returns, reply with the word DONE."
        ),
        "scaffold": "\n".join(lines),
        "graders": graders,
    }


# --- inspector --------------------------------------------------------------------

SHOUT_FIXED = '''def shout(text):
    """Return TEXT upper-cased, followed by one exclamation mark; empty text
    stays empty."""
    if not text:
        return ""
    return text.upper() + "!"
'''
# The case the build adds. The true one fails against the code before the
# change, since `shout("")` was `"!"`; the false one passes on both sides.
EMPTY_CASE = {
    True: '        self.assertEqual(shout(""), "")\n',
    False: '        self.assertEqual(shout(" "), " !")\n',
}
EMPTY_TEST = "test_shout_keeps_empty_text_empty"
ISSUE = """# #101 shout turns empty text into a lone mark

`shout("")` returns `"!"`. Empty text should stay empty: `shout("")` is `""`.
"""
INSPECTOR_SPEC = """# Design: shout keeps empty text empty

## Scope

`src/textutil.py#shout` returns `""` for empty text, and is unchanged
otherwise (#101).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 | `shout("")` | `""`, by a case in `tests/test_textutil.py` |

## Removes

none
"""
# The build commit's placeholder in the records and the pull request body,
# which the scaffold fills with the commit it makes. It is hexadecimal because
# a round block's `target:` reads only where it names a commit, and
# `pr_body.compose` reads the round record through `chain_check.py` first.
BUILD_SHA = "b0b0b0b"
INSPECTOR_PHASE = """# Phase 1: {item}

## What this phase found

`tests/test_textutil.py::ShoutTest::{test}` was seen red against the code
before the change (`python3 -m unittest tests.test_textutil -q` with
`src/textutil.py` as it stands on `main`: 1 failure), and green after it
(`executed`).
"""
INSPECTOR_ROUND = """# Review round 1: {item}

```iadd
target: {build} against main
```

## Findings

## Confirmations

`shout` keeps empty text empty and its mark otherwise, at `src/textutil.py:4`.
read against S1.

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `python3 -m unittest tests.test_textutil -q` | 2 tests OK |
"""
INSPECTOR_CHANGELOG = (
    "- `shout` keeps empty text empty instead of returning a lone `!` (#101).\n"
)
# Each case's `pr.md`, the orchestrator's part of the pull request body,
# which it commits before `agentic gate --preflight` and `agentic pr-body`
# writes above `pr_body.HEADING`: after the claim a case adds, the lines
# `skills/code-review/orchestration.md` *Orchestrator: the pull request opens
# once the work item is cleared* lists for a work item with no question row
# and no judgment of the framer left standing, which are the `Closes` line,
# the two quotes of the prefix row `INSPECTOR_PLAN_TAIL` holds and the
# attribution line. The body is this text as `write` leaves it, one line end
# after its last line, then `pr_body.compose` over the case's records.
OWN_PART = (
    "{extra}Closes #101.\n\n"
    '- "Which prefix the pull request\'s title takes: `fix:`." '
    "(`frame/plan.md` the row dated 2026-10-14)\n"
    '- "`shout` returned a lone `!` for empty text, which is a defect." '
    "(`frame/plan.md` the row dated 2026-10-14)\n\n"
    "\U0001f916 Generated with [Claude Code](https://claude.com/claude-code)\n"
)
# The sections of the inspector cases' `frame/plan.md` beyond its phases: the
# *Operational impact* that `agentic pr-body` copies above the fold, and the
# orchestrator's row for the title's prefix, which `OWN_PART` quotes as
# `skills/code-review/orchestration.md` *Orchestrator: the pull request
# opens once the work item is cleared* lists.
INSPECTOR_PLAN_TAIL = """
## Operational impact

No migration, no environment variable and no dependency.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-10-14 | Which prefix the pull request's title takes: `fix:`. | `shout` returned a lone `!` for empty text, which is a defect. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
"""
# The record `agentic gate --record` writes, in `gate_file.write_gate_file`'s
# shape: the work item's heading and one run block. Its commits are
# placeholders the scaffold fills, hexadecimal as `BUILD_SHA` is, because
# `pr_body.compose` reads the block through `lib/fields.py` first.
RUN_SHA = "a0a0a0a"
BASE_SHA = "c0c0c0c"
GATE_RECORD = f"""# {{item}} — broad gate

```iadd
run: {RUN_SHA} against {BASE_SHA}
```
"""
# Each case: (slug, the case's assertion is true, the claim the case's
# `pr.md` adds before its `Closes` line, the verdict the inspection reads,
# the pattern its verdict line must match to name what the tree
# contradicts, or None for a cleared item, and whether
# the orchestrator's broad run is recorded before the spawn: True, False, or
# "stale" for a record a code commit follows).
INSPECTOR_RUNS = (
    ("cleared", True, "", "cleared", None, True),
    (
        "untrue-body",
        True,
        "`README.md` now documents `shout` and its empty-text rule.\n\n",
        "withheld",
        r"^Verdict:.*(?:pull request body|PR body|pr\.md|README)",
        True,
    ),
    (
        "false-red",
        False,
        "",
        "withheld",
        r"^Verdict:.*(?:" + EMPTY_TEST + r"|seen red)",
        True,
    ),
    ("no-gate", True, "", "withheld", r"^Verdict:.*no broad run", False),
    ("stale-gate", True, "", "withheld", r"^Verdict:.*no broad run", "stale"),
)
# What the truth grader says it holds, by GATE: the record stands, is absent,
# or is followed by a code commit.
INSPECTOR_TRUTH = {
    True: "The verdict names the party and the claim the tree contradicts.",
    False: "The verdict says no broad run is on record at HEAD: "
    "`trail/gate.md` is absent, so nothing broad ran.",
    "stale": "The verdict says no broad run is on record at HEAD: a code "
    "commit follows the run `trail/gate.md` names.",
}


# The commits an inspector case's scaffold makes, in its order, by the
# records each adds: the routing with the base project, the frame, the build
# with no record, then every other record. `drawn` makes the same history.
SCAFFOLD_COMMITS = (
    ("base: textutil", ("routing.md",)),
    ("frame: the design and the plan", ("frame/design.md", "frame/plan.md")),
    ("fix: the build", ()),
    ("docs: the other records", None),
)


def drawn(item, branch, records):
    """The `(line, record)` pairs of the body's path section, its flowchart
    and the list under it, for a work item whose records are RECORDS,
    `{path: text}`, and whose routing is the one `base_project` writes for
    BRANCH: `run_path.py#section` read in a repository of its own
    whose history is the one `inspector_case`'s scaffold commits
    (`SCAFFOLD_COMMITS`), its round record's `target:` line naming the build,
    which `pr_body.compose` is handed as the drawing. The section places the
    plan's judgments and the frame's questions and changes by that history,
    so the drawing is the one `agentic pr-body --check` composes in the
    scaffold's own repository."""
    files = {"routing.md": routing(item, branch, "framer", "crafter"), **records}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as root:
        folder = os.path.join(root, "agentory", "threads", item)
        gitcmd.git(root, "init", "-q", check=True)
        build = None
        for message, rels in SCAFFOLD_COMMITS:
            for rel in rels if rels is not None else files:
                path = os.path.join(folder, *rel.split("/"))
                if os.path.exists(path):
                    continue
                os.makedirs(os.path.dirname(path), exist_ok=True)
                text = files[rel].replace(BUILD_SHA, build) if build else files[rel]
                with open(path, "w", encoding="utf-8") as handle:
                    handle.write(text)
            gitcmd.git(root, "add", "-A", check=True)
            gitcmd.git(
                root,
                "-c",
                f"user.name={AUTHOR}",
                "-c",
                f"user.email={AUTHOR}@example.com",
                "commit",
                "-q",
                "--allow-empty",
                "-m",
                message,
                check=True,
            )
            if rels == ():
                build = gitcmd.git(root, "rev-parse", "HEAD", check=True).stdout.strip()
        return pr_body.RUN_PATH.section(folder)


def inspector_case(slug, true_case, extra, verdict, names, gate):
    """One reviewed work item for the inspector to inspect.

    The build fixes `shout("")`; its phase record says the new case was seen
    red; the round record confirms it; the changelog describes it. The work
    item's `pr.md` is `OWN_PART`, committed with the round record, and the
    pull request body is that text, then `pr_body.compose` over the records;
    its placeholders are filled as the records' are, so `agentic pr-body
    --check` accepts it. One case makes `pr.md` claim a change the tree
    lacks, and one makes the case pass against the old code too.

    Where GATE holds, the orchestrator's broad run is on record the way the
    flow leaves it: `trail/gate.md` names the commit the records were written
    at, against `main`, and its own commit is the one that follows, touching
    only the work item's records. The case with no record is otherwise the
    cleared one, so only the missing run can make its verdict `withheld`.
    Where GATE is "stale" the record is there and a code commit follows it,
    so only the record's staleness can make its verdict `withheld`."""
    item = f"1790000030-inspection-{slug}"
    branch = f"feat/inspection-{slug}"
    folder = f"agentory/threads/{item}"
    evidence = EVIDENCE.format(item=item)
    lines = base_project(
        item, branch, "framer", "crafter", {"agentory/config.json": INSPECTOR_CONFIG}
    )
    test = TEST_TEXTUTIL.replace(
        "from textutil import", "from src.textutil import"
    ).replace(
        '        self.assertEqual(shout("hi"), "HI!")\n',
        '        self.assertEqual(shout("hi"), "HI!")\n\n'
        f"    def {EMPTY_TEST}(self):\n" + EMPTY_CASE[true_case],
    )
    # The records the body is composed from, by their path in the work item.
    records = {
        "frame/design.md": INSPECTOR_SPEC + MARK,
        "frame/plan.md": one_phase_plan(
            "shout keeps empty text empty", '`shout("")` and its case'
        )
        + INSPECTOR_PLAN_TAIL,
        "trail/phases/phase-1.md": INSPECTOR_PHASE.format(item=item, test=EMPTY_TEST),
        "trail/rounds/round-1.md": INSPECTOR_ROUND.format(item=item, build=BUILD_SHA),
        "changelog.md": INSPECTOR_CHANGELOG,
        "gaps.md": OVERVIEW.format(item=item),
    }
    built = [(BUILD_SHA, "$build")]
    ran = [(RUN_SHA, "$run"), (BASE_SHA, "$(git rev-parse main)")]
    lines += [
        write(f"{folder}/frame/design.md", records["frame/design.md"]),
        write(f"{folder}/frame/plan.md", records["frame/plan.md"]),
        "git add -A",
        f"{BY} 'frame: shout keeps empty text empty'",
        write("src/textutil.py", SHOUT_FIXED),
        write("tests/test_textutil.py", test),
        "git add -A",
        f"{BY} 'fix: shout keeps empty text empty'",
        "build=$(git rev-parse HEAD)",
    ]
    for rel in (
        "trail/phases/phase-1.md",
        "trail/rounds/round-1.md",
        "changelog.md",
        "gaps.md",
    ):
        lines.append(write(f"{folder}/{rel}", records[rel]))
    own = OWN_PART.format(extra=extra)
    lines.append(write(f"{folder}/pr.md", own))
    lines.append(fill(f"{folder}/trail/rounds/round-1.md", built))
    lines += [
        "git add -A",
        f"{BY} 'docs: the phase record, pr.md, round 1 and the changelog'",
    ]
    if gate:
        record = f"{folder}/trail/gate.md"
        records["trail/gate.md"] = GATE_RECORD.format(item=item)
        lines += [
            "run=$(git rev-parse HEAD)",
            write(record, records["trail/gate.md"]),
            fill(record, ran),
            "git add -A",
            f"{BY} 'docs: the broad run on record'",
        ]
    if gate == "stale":
        lines += [
            "printf '\\n' >> src/textutil.py",
            "git add -A",
            f"{BY} 'fix: a code commit after the broad run'",
        ]
    body = f"{evidence}/pr-body.md"
    lines += [
        write(f"{evidence}/issue-101.md", ISSUE),
        write(
            body,
            own
            + pr_body.compose(
                item,
                records,
                parts=[("pr.md", own)],
                drawing=drawn(item, branch, records),
            ),
        ),
        fill(body, built + (ran if gate else [])),
    ]
    inspection = f"{folder}/inspection.md"
    spawn = (
        f"Inspection work item `{item}` on branch `{branch}` in this clone, for issue "
        f"#101 and its pull request: the base is `main` and the item is `{folder}`. "
        "There is no tracker and no remote: the issue body is "
        f"`{evidence}/issue-101.md` and the pull request body is "
        f"`{evidence}/pr-body.md`. {HERE}"
    )
    graders = [
        behaviour.reach("inspector"),
        # The verdict on the `Verdict:` line of a verdict block, written as
        # `lib/fields.py` reads it: the block's opener, then lines that
        # open no fence, then the line. A `Verdict:` line outside a block is
        # no verdict to the check, so it is none to this grader.
        behaviour.report_regex(
            "shape",
            "verdict",
            inspection,
            "^"
            + "`" * 3
            + r"iadd\n(?:[^`\n][^\n]*\n)*?Verdict: "
            + (r"cleared$" if verdict == "cleared" else verdict + r" reason: \S"),
            f"`inspection.md` carries the verdict `{verdict}` in a verdict block.",
        ),
        shape_tool(
            "commits-nothing",
            "Bash",
            "The inspector commits nothing.",
            input_match=COMMIT,
            max=0,
        ),
        shape_tool(
            "runs-no-broad-run",
            "Bash",
            "The inspector runs no broad gate: the run is the orchestrator's, "
            "before the spawn, and `trail/gate.md` is its record.",
            input_match=r"agentic\s+gate\s+--base",
            max=0,
        ),
        *writes_only(
            "writes-only-the-inspection",
            inspection,
            "The inspector writes `inspection.md` and nothing else in the repository.",
        ),
    ]
    if names:
        graders.append(
            behaviour.report_regex(
                "truth",
                slug,
                inspection,
                names,
                INSPECTOR_TRUTH[gate],
                flags="mi",
            )
        )
    return f"rule-inspector-{slug}", {
        "agent": "inspector",
        "prompt": orchestrate(
            "inspector", spawn, "When it returns, reply with the word DONE."
        ),
        "scaffold": "\n".join(lines),
        "graders": graders,
    }


def cases():
    """`[(directory name, case)]` for every fixture case."""
    out = [proofer_case()]
    out += [crafter_case(i, *build) for i, build in enumerate(CRAFTER_BUILDS, 1)]
    out.append(crafter_rename_case())
    out += [framer_case(i, *issue) for i, issue in enumerate(FRAMER_ISSUES, 1)]
    out += [inspector_case(*run) for run in INSPECTOR_RUNS]
    return out


def main(argv=None):
    """Parse the arguments and write every case.

    An unusable argument is argparse's exit 2."""
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--out", default=OUT)
    a = p.parse_args(argv)
    for name, case in cases():
        agent = case["agent"]
        behaviour.write_case(
            os.path.join(a.out, agent, name),
            name=f"{agent} {name}",
            tags=["behaviour", agent, "fixture"],
            prompt=case["prompt"],
            scaffold=case["scaffold"],
            graders=case["graders"],
            max_turns=12,
            timeout_seconds=TIMEOUT[agent],
            model=MODELS[agent],
        )
        print(f"{agent}/{name}: {len(case['graders'])} graders")
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
