#!/usr/bin/env python3
"""Which open milestone names the release, and whether it names the number
the release's subjects read (#1769).

A release milestone is titled `release: X.Y.Z`: the word `release:`, one
space, and three decimal numbers joined by dots, with nothing before or
after. The owner approves the number when the release's run starts, so the
title is the owner's word and not a copy of the number the subjects read
(`docs/releasing/issues-and-milestones.md` *A release milestone names
the release while it is built* holds the rule). The two differ
for part of a release's life, before its `feat:` items have merged, so this
reports and decides nothing: a title is tracker state a person edits, and
no exit code rests on it
(`skills/core/SKILL.md` *The rule a mechanism is kept against*). It reads
the open milestones and writes nothing to the tracker.

Each line it returns opens with one of four openings, and is a plain line
that the release check prints. A title can hold `##[`, which GitHub's runner
reads as a workflow command at any index of a line, so the step's wrapper,
`lib/stop_commands.py`, keeps a value in these lines from being read:

    milestone agrees:      a release title names the number read
    milestone mismatch:    release titles are open and none names it
    milestone absent:      no open milestone has a release title
    milestone not read:    a title that opens with `release:` and is not
                           that form, a major, or a refused read

A major whose minor and patch are 0, above the base's major, is the owner's
word and is not read against the subjects, as the number reading of
`release_completeness_check.py` treats the version it moves to.

**A title cannot forge a line.** A title is a person's text: it can hold a
line break or `::`. Every title and every tracker error is printed through
`json.dumps`, which escapes each line break and every character outside
ASCII, so the text sits inside one line that opens with this module's own
words.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from.
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import sibling  # noqa: E402

# Its `run` reads the tracker, and ends the run with one line where `gh`
# gives no answer.
closer = sibling.load(".github/scripts/close_issues_on_release.py")

# The one spelling a release title has. ASCII digits only, and `fullmatch`,
# so a trailing line break is no part of a title.
TITLE = re.compile(r"release: ([0-9]+)\.([0-9]+)\.([0-9]+)")

# A title that opens with this, in any case, is a release title or a near
# one, and a near one is named as not read.
OPENING = "release:"


def read_titles(repo):
    """The title of every open milestone of REPO, one per milestone.

    `--paginate` follows every page of the answer, and `@json` prints each
    title on one line whatever it holds, so a title with a line break is one
    title."""
    out = closer.run(
        "gh",
        "api",
        "--paginate",
        "--jq",
        ".[].title | @json",
        f"repos/{repo}/milestones?state=open&per_page=100",
    )
    # exempt from splitlines: JSON strings, each on its own line
    return [json.loads(line) for line in out.splitlines() if line.strip()]


def quoted(text):
    """TEXT as one line that holds no line break and no character a runner
    reads."""
    return json.dumps(text)


def judge(titles, base, number):
    """The lines for the open milestones' TITLES against NUMBER, the number
    the subjects read from BASE, the base's version. Pure, so each opening
    is a case."""
    release, major, near = [], [], []
    for title in titles:
        found = TITLE.fullmatch(title)
        if found:
            parts = tuple(int(n) for n in found.groups())
            base_major = int(base.split(".")[0])
            if parts[0] > base_major and parts[1:] == (0, 0):
                major.append(title)
            else:
                release.append(title)
        elif title.casefold().startswith(OPENING):
            near.append(title)

    lines = []
    agreeing = [t for t in release if t == f"release: {number}"]
    others = [t for t in release if t not in agreeing]
    if agreeing:
        line = (
            f"milestone agrees: {quoted(agreeing[0])} names the number read, {number}"
        )
        if others:
            line += "; other open release titles: " + ", ".join(
                quoted(t) for t in others
            )
        lines.append(line)
    elif release:
        lines.append(
            f"milestone mismatch: the subjects read {number} and no open "
            f"release title names it: "
            + ", ".join(quoted(t) for t in release)
            + ". The orchestrator names it in the release pull request's body"
        )
    elif not major:
        lines.append(
            f"milestone absent: no open milestone has a release title, so "
            f"nothing is compared with {number}"
        )
    for title in major:
        lines.append(
            f"milestone not read: {quoted(title)} moves the major, the "
            f"owner's word, and is not read against the subjects"
        )
    for title in near:
        lines.append(
            f"milestone not read: {quoted(title)} opens with `release:` and "
            f"is not `release: X.Y.Z`, so nothing is compared with it"
        )
    return lines


def report(repo, base, number):
    """The lines for REPO's open milestones. A refused read is one line and
    no failure: the comparison did not run, and the readings beside it
    stand."""
    try:
        titles = read_titles(repo)
    except SystemExit as refused:
        return [
            f"milestone not read: the comparison did not run, the tracker "
            f"answered {quoted(str(refused.code))}"
        ]
    return judge(titles, base, number)
