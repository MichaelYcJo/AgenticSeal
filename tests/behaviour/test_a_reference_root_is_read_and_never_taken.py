"""A project's own `specs/` is read as history and never taken (#688).

A person joining a project that kept its own `specs/` before the plugin
arrived used to have it read as the plugin's: moved into the plugin's root at
session start, and searched as a record by the checks. The plugin writes only to its
own root. Every other directory named `specs` is a REFERENCE ROOT — read when
a change touches what it describes, cited where it was read, and never moved,
edited, absorbed or deleted.

`agentory/config.json`'s `Reference specs` key names the reference roots, and with
no key every directory named `specs` outside the plugin's root is one. The key
has one reader, `lib/config.py#reference_roots`, and one predicate,
`lib/config.py#under_reference_root`; every check that would read a
reference root as a record asks that predicate instead of spelling its own
test. The resolver's cases (C1) are in `tests/lib/test_config.py`, since #942's
phase 6; the checks' cases sit beside each check's own (D1, D2, D3), and
this file names every shipped check and what keeps it off a reference root.
"""

import os

from conftest import ROOT, load_module

# No TARGET: its cases list every command under bin/ and agentic.py's subcommands, and hold one citation across the files that read a reference root.

AGENTIC = load_module(
    os.path.join(ROOT, "skills", "implement", "scripts", "agentic.py"),
    "agentic_for_the_reference_root",
)


# --- D3: every shipped check, and what keeps it off a reference root ---------
#
# The failure this file's plan names for six months out: a check added later
# walks the tree without asking the predicate, and the class reopens one
# script at a time. So every command `bin/` ships, and every subcommand
# `agentic.py#TOOLS` hands to a script, is named here with what
# keeps it off a team's `specs/`, and a command nobody classified turns this
# red. A check that walks no `specs/` says so; one pinned to the root names
# what it rests on, which its module's file holds under the root's own
# directory: `settle.py#threads` in `tests/skills/test_settle.py`'s
# `Test_threads`, a case of one module, which #942's round 9 fix pass moved
# there from this file as a constant. The checks that
# walk work items are held off a team's `specs/` in their modules' files:
# `tests/skills/test_unverified_check.py`'s walk from the root over a team's
# unreadable overview, `tests/skills/test_settle.py`'s apply beside a team directory
# of the removed work item's id, and `tests/skills/test_chain_check.py`'s
# `Test_changed_routing`, which takes a declaration only under the directory
# of the work items it is given, and `Test_declared_for_this_branch`, which
# takes the one under `agentory/threads/` beside a team's `specs/`.

PREDICATE = "asks lib/config.py#under_reference_root"
PINNED = "reads the plugin's root under its own directory"
NO_WALK = "walks no specs/ directory"
NOT_A_CHECK = "is not a check of the tree"

SHIPPED = {
    "agentic unverified": (PREDICATE, "the walk, by one rule"),
    "agentic settle": (
        PINNED,
        "settle.py#threads; its citation scan reads as a citer, and --from reads "
        "only a directory a person names and writes nothing there",
    ),
    "agentic pact": (PINNED, "pact_check.py#anchor_files, under each signer's root"),
    "agentic gate": (NO_WALK, "runs the command, chain_check.py and agentic.py mode"),
    "agentic fold": (
        NO_WALK,
        "reads the policy root, each group its index names, and agentory/config.json",
    ),
    "agentic rules": (NO_WALK, "reads the one document it is named and its targets"),
    "agentic mutate": (
        NO_WALK,
        "breaks and restores the one file it is named, and at its start reads "
        "only the copies of ended runs under the git directory it names",
    ),
    "agentic red": (
        NO_WALK,
        "writes the paths it is named as a commit holds them and back, reads "
        "git's history and status of those paths, and asks the disk what "
        "answers to the names of HEAD's files, of the directories holding "
        "them, and of each file the commit holds and HEAD does not, listing "
        "no directory",
    ),
    "agentic layout": (NO_WALK, "reads tests/ and the modules its files name"),
    "agentic deferrals": (NO_WALK, "reads the pull request body and round records"),
    "agentic pr-body": (NO_WALK, "reads the one work item it is named and a body file"),
    "agentic pr-wait": (
        NO_WALK,
        "reads a pull request through gh, HEAD through git, and `Rerun wait` from "
        "the root's config.json",
    ),
    "agentic pr-merge": (
        NO_WALK,
        "reads a pull request through gh, HEAD through git, `Rerun wait` from the "
        "root's config.json, and the work item the checked-out branch declares",
    ),
    "agentic path": (
        NO_WALK,
        "reads the one work item it is named or the checked-out branch declares, "
        "and git's history of its frame",
    ),
    "agentic section": (NO_WALK, "reads the one file it is named"),
    "agentic range": (
        NO_WALK,
        "reads a range through git and the one work item it is named",
    ),
    "agentic close": (
        NO_WALK,
        "reads the one round record and the one closes file it is named, the "
        "other round records of that record's directory, and the plan of the "
        "work item that directory stands in",
    ),
    "agentic close-row": (
        NO_WALK,
        "reads the one work item's gaps.md it is named, git's status and HEAD, "
        "and the worktrees git lists",
    ),
    "agentic status-cell": (
        NO_WALK,
        "reads the one work item's frame/plan.md it is named, and HEAD and the "
        "commit it is given through git",
    ),
    "agentic replace": (
        NO_WALK,
        "reads and writes the one record it is named, and reads the other records "
        "of its work item and the root's README.md",
    ),
    "agentic open-row": (
        NO_WALK,
        "reads the one work item's gaps.md and frame/plan.md it is named, the "
        "workflow file it is given, git's status and HEAD, and the worktrees "
        "git lists",
    ),
    "agentic": (NOT_A_CHECK, "the mode command, writing agentory/config.json"),
    "agentic stamp": (
        NOT_A_CHECK,
        "draws the inspector's stamp from a cleared inspection",
    ),
    "agentic cost": (NOT_A_CHECK, "measures a transcript"),
    "agentic payload": (NOT_A_CHECK, "measures a spawn's payload"),
    "test": (NOT_A_CHECK, "this repository's own suite runner"),
}


def test_every_shipped_command_is_classified():
    shipped = {
        name
        for name in os.listdir(os.path.join(ROOT, "bin"))
        if not name.endswith(".cmd")
    } | {f"agentic {name}" for name in AGENTIC.TOOLS}
    assert shipped == set(SHIPPED), (
        "a command in bin/ or an `agentic` subcommand is not classified here, or "
        "a classified one left: "
        f"{sorted(shipped ^ set(SHIPPED))}. Say what keeps it off a team's "
        "specs/ — the predicate, the root's own directory, or no walk at all"
    )


# --- C2: the readers read a reference root when relevant, and cite it --------
#
# Each party that reads the tree for a decision is told, in a file it opens at
# that step, that a reference root is history: read where the work touches
# what it describes, cited where it was read, and never written. Each names
# the row by pointing at `templates/setup/config.md` *Reference specs* rather
# than restating its grammar, so the grammar has one home. The framer and the
# crafter are told by `skills/implement/SKILL.md` *Document layout*,
# which the framer's *A design states its rule changes* opens (#1313), and
# whose paragraph on a reference root the crafter's step 1 names (#2057).
# How each paragraph says it
# is the proofer's to read; the case below reads the citation and the facts
# a reader acts on in the paragraph that holds it.

# The citation each reader resolves for the row's grammar: the path and the
# heading in italics.
POINTER = "`templates/setup/config.md` *Reference specs*"
READERS = {
    # The stage `stage 2`, which the proofer resolves to the stage of the
    # review skill that reads the frame, where it opens the citation, and
    # the path `frame/design.md`, which holds the citation it opens.
    "agents/proofer.md": ("stage 2", "frame/design.md"),
    # The path `frame/design.md`, where the party cites a reference root it
    # read.
    "skills/settle/SKILL.md": ("frame/design.md",),
    "skills/implement/SKILL.md": ("frame/design.md",),
}


def paragraph_naming(text, phrase):
    """The blank-line-bounded block that holds `phrase`, its breaks folded."""
    at = text.index(phrase)
    start = text.rfind("\n\n", 0, at) + 2
    end = text.find("\n\n", at)
    return " ".join(text[start : end if end >= 0 else None].split())


def test_each_reader_points_at_the_row_and_names_where_it_cites_it():
    for rel, facts in READERS.items():
        text = open(os.path.join(ROOT, rel), encoding="utf-8").read()
        assert POINTER in text, f"{rel} does not point at the row's section"
        said = paragraph_naming(text, POINTER)
        for fact in facts:
            assert fact in said, (rel, said)
