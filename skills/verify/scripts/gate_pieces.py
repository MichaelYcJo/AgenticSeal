#!/usr/bin/env python3
"""The parts every module of `agentic gate` shares: where the plugin stands,
the paths of the modules several parts load, the refusal a part raises, and
the two calls that load `stamp.py` and `lib/gitcmd.py` and ask git.

`broad_gate.py` is the root and wires the parts; each other `gate_*.py` file
answers for one subject. This is the one part the others read and that
reads none of them.
"""

import os
import sys

# Resolved relative to this file, never to the caller's cwd, so the parts
# work from the plugin cache and from a clone alike. The plugin root is the
# directory three above the one every gate module stands in.
HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
# The path of `stamp.py`, whose text rules the report reads, and of
# `lib/optin.py`, which finds the repository and the records root. Each is
# read by more than one part, so each is named once, here.
STAMP = "skills/verify/scripts/stamp.py"
OPTIN = "lib/optin.py"
# `chain_check.py`, which the chain arm runs and whose record reader the
# report reads, and `lib/routing.py`, whose `rounds` lists a work item's round
# records and whose `current_branch` names the branch checked out.
CHAIN_CHECK = "skills/code-review/scripts/chain_check.py"
ROUTING = "lib/routing.py"

# `lib/sibling.py` loads every other module a part reads. The root spells
# the refusal for its absence, since the root is what runs first.
sys.path.insert(0, os.path.join(PLUGIN, "lib"))
import sibling  # noqa: E402


class Refused(Exception):
    """A reason nothing ran (exit 2)."""


def stamp_module():
    """`stamp.py`, loaded once per process: `panel` asks it the one
    question both of them answer (`ref_is_commit`), and a case drives
    `panel` without a gate around it to have loaded it."""
    return sibling.load(STAMP)


def gitcmd_module():
    """`lib/gitcmd.py`, loaded once per process: absent, it is the loader's
    sentence and exit 2."""
    return sibling.load("lib/gitcmd.py")


def git(root, *args):
    """stdout of a git call in `root` through `lib/gitcmd.py#git`, or None
    on a non-zero exit. A git that did not answer raises
    `lib/gitcmd.py#Failed`, which `main` reads as the gate's refusal."""
    r = gitcmd_module().git(root, *args)
    return r.stdout if r.returncode == 0 else None
