#!/usr/bin/env python3
"""Running one check of `agentic gate`: `run` starts it, reads its exit code
directly, and keeps its output in a file; `Check` is what comes back.
"""

import os
import shlex
import subprocess

# The checks, by the name the report prints for each. The first is the
# repository's own command; the panel reads its `suite` and `lint` from that
# one run, because the command carries both.
#
# There is no count in this comment on purpose: every document that states a
# count has to be found again when an arm is added, and the module
# docstring's numbered list is where the arms are listed.
SUITE, CHAIN_NAME, MODE_NAME, RECORDS_NAME = ("suite", "chain", "mode", "records")

# How many lines of a failing check's output the report quotes before naming
# the file that holds the rest.
QUOTED = 8


# --- running one check ---------------------------------------------------


class Check:
    """One check's name, exit code, output text and where the output is."""

    def __init__(self, name, code, text, path):
        self.name, self.code, self.text, self.path = name, code, text, path

    @property
    def failed(self):
        return self.code != 0

    def first_lines(self, n=QUOTED):
        # exempt from splitlines: a tool's output
        lines = [ln.rstrip() for ln in self.text.splitlines() if ln.strip()]
        return lines[:n]


def run(name, command, root, keep, shell=False, env=None):
    """Run one check from the repository root, keep its output under
    `keep/<name>.txt`, and return it with the exit code read directly.

    A shell string is handed over as the key wrote it, on every platform:
    `gate`'s `SUITE` and `AGAIN_RUN` and `compare_at_base`'s `suite-at-base`
    each arrive here, and `gate` has refused, before any of them runs, a
    value the gate would not run as the command it reads as
    (`not_as_written`).
    """
    r = subprocess.run(
        command,
        cwd=root,
        shell=shell,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        env=env,
    )
    text = r.stdout + ("\n" if r.stdout and r.stderr else "") + r.stderr
    path = os.path.join(keep, f"{name}.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(f"$ {command if shell else shlex.join(command)}\n")
        handle.write(f"exit {r.returncode}\n\n")
        handle.write(text)
    return Check(name, r.returncode, text, path)
