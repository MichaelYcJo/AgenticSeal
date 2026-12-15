#!/usr/bin/env python3
"""Whether a run that failed is one `agentic gate` records: `judge` reads the
words of a failed suite's files and the files the caller named by hand
(`--on-base-by-hand`), and says which files a run block's `on-base:` and
`on-base-by-hand:` lines name.

**A run that failed only in test files that fail at the base's code is
recorded** (`docs/running/the-broad-gate.md` *What the gate runs*). A file
that fails at the base cannot pass at any commit of the work item, so a gate
that records no run over it leaves a repository with one such file unable to
clear an inspection. The gate records the run where

  - the suite is the only check that failed;
  - the command's second run at `HEAD` is the run read, and it counts no
    session that stopped part-way, no report left out of every list at a
    non-zero exit and no line that did not parse;
  - each file that second run failed reads `failing on base too`, from the
    record of the gate's own run at the base, which holds failing each case a
    run at `HEAD` failed in the file (`gate_compare.base_word`), or reads
    `new?` and is named by hand;
  - each other file the first run failed reads `failing in one run of two`.

Where the command's run at `HEAD` left no record, the files are those of the
`FAILED` lines, which no run measured, and the run is recorded only where each
of them is named by hand.

It judges nothing about whether a file's failure is the base's for the
base's reasons: the lines keep what a record showed apart from what a party
named, and the inspector reads both. A file that reads `new`, a file that
reads `new?` and is not named, another check that failed, and a second run
with a stopped session each fail the run: `judge` returns None.
"""

import collections
import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")
)
import sibling

gate_compare = sibling.load("skills/verify/scripts/gate_compare.py")

# What `judge` hands the gate: the files the `on-base:` line names, the files
# the `on-base-by-hand:` line names, and the files the run failed once of two
# (`gate_compare.ONE_OF_TWO`), each in the order the words list them.
Recorded = collections.namedtuple("Recorded", "on_base by_hand once")


def left_out(path):
    """Whether PATH holds what a run block's line cannot: a backtick, which
    ends an entry, or a line break, which ends the line."""
    return any(char in path for char in "`\r\n")


def named_new(word):
    """Whether WORD is a `new?` word, a file no run measured."""
    return word.startswith(gate_compare.NEW + "?")


def judge(failed, suite, head, again, verdicts, named):
    """`Recorded` for a run the gate records over its failures, or None.

    `failed` is the list of names of the checks that failed, `suite` the
    suite's name, `head` the `RunRecord` of the command's first run at `HEAD`,
    `again` the `(Check, RunRecord)` of its second run or None, `verdicts`
    the `{file: word}` of the suite's failing files as the gate read them
    (None where none were read), and `named` the paths the caller named by
    hand."""
    if failed != [suite] or (not verdicts and not named):
        return None
    if not head.sessions:
        # No pytest left a record at `HEAD`: no run measured the files, so
        # each the `FAILED` lines name is recorded only where it is named.
        held = list(dict.fromkeys(named))
        if not held or any(path not in held for path in verdicts or {}):
            return None
        return None if any(left_out(path) for path in held) else Recorded([], held, [])
    if again is None or not verdicts:
        return None
    second = again[1]
    if not second.failing or second.unended or second.unplaced_red or second.unread:
        return None
    on_base, by_hand, once = [], [], []
    for path, word in verdicts.items():
        if path in second.failing:
            if word == gate_compare.ON_BASE:
                on_base.append(path)
            elif named_new(word) and path in named:
                by_hand.append(path)
            else:
                return None
        elif word == gate_compare.ONE_OF_TWO:
            once.append(path)
        else:
            return None
    if any(left_out(path) for path in on_base + by_hand):
        return None
    return Recorded(on_base, by_hand, once)
