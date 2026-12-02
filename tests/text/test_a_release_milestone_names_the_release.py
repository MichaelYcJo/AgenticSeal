"""The texts that state how a release is named on the tracker agree with each
other (#1769).

A release's run opens one milestone, `release: X.Y.Z`, on the owner's answer
in the batch, and the number in it is the owner's word and no copy of the
number the commit subjects read. The rule stands in
`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*; `skills/implement/orchestration.md` carries one
paragraph that cites it, and the release checklist says what the
orchestrator does at the cut and after the merge. Each case reads the text
in the tree and fails where the sentence it pins goes.
"""

import os
import re
import subprocess

from conftest import ROOT

# No TARGET: its cases read three documents of docs/releasing/ and a section of skills/implement/orchestration.md, which no one module of the plugin holds.

MILESTONES = os.path.join(ROOT, "docs", "releasing", "issues-and-milestones.md")
BRANCH = os.path.join(ROOT, "docs", "releasing", "branch-and-release.md")
CHECKLIST = os.path.join(ROOT, "docs", "releasing", "release-checklist.md")
ORCHESTRATION = os.path.join(ROOT, "skills", "implement", "orchestration.md")

SECTION = "A release milestone names the release while it is built"
BATCH = "Orchestrator: what needs a person is asked in one batch, before the first edit"


def flat(text):
    """TEXT with each run of whitespace one space, so a sentence a line wrap
    splits reads as one."""
    return re.sub(r"\s+", " ", text)


def read(path):
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def section(path, heading):
    """The body of the `## ` section HEADING of PATH, flattened."""
    text = read(path)
    match = re.search(
        r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, re.S | re.M
    )
    assert match, f"{os.path.basename(path)} has no section {heading!r}"
    return flat(match.group(1))


def milestone_section():
    return section(MILESTONES, SECTION)


def test_accepts_a_batch_that_proposes_the_number_with_its_grounds():
    """S9: the number is proposed in the batch, the next minor where a
    `feat:` is among the prefixes and the next patch otherwise, and a major
    is the owner's word alone."""
    body = milestone_section()
    assert "proposes the number" in body, body
    assert "next minor of the version the release branch's `plugin.json` holds" in body
    assert "the next patch otherwise" in body, body
    assert "names each issue's prefix as its grounds" in body, body
    assert "a major, whose minor and patch are 0, is the owner's word alone" in body


def test_refuses_a_batch_paragraph_that_restates_the_rule():
    """The shipped skill's paragraph cites the plugin's own repository's section and
    holds none of the description's parts."""
    body = section(ORCHESTRATION, BATCH)
    assert f"`docs/releasing/issues-and-milestones.md` *{SECTION}*" in body, body
    assert "repository whose policy keeps a release milestone" in body, body
    assert "while no release milestone is open" in body, body
    assert "A request that finds the release milestone open proposes no number" in body
    assert "The plugin's own repository keeps its rule in" in body, body
    assert "this repository" not in body, body
    assert "A repository whose policy keeps no such milestone asks nothing here" in body
    for part in ("`Goal:`", "`Number:`", "`Order:`", "Taken in during the run"):
        assert part not in body, part


def test_accepts_a_batch_that_reaches_no_person_opening_nothing():
    """S10: no milestone and no move, a row of `frame/questions.md`, and the
    release check's `milestone absent:` until the owner answers."""
    body = milestone_section()
    assert (
        "A batch that reaches no person opens no milestone and moves no issue" in body
    )
    assert "a row of `frame/questions.md`" in body, body
    assert "prints `milestone absent:` until the owner answers" in body, body


def test_accepts_a_milestone_opened_on_the_owners_answer():
    """S11: title, move from the goal or `backlog:` milestone, the
    description, and the number in `routing.md`."""
    body = milestone_section()
    assert "opens the milestone on the owner's answer" in body, body
    assert "from its goal or `backlog:` milestone" in body, body
    assert "`routing.md` *Why this way*" in body, body
    for label in ("`Goal:`", "`Number:`", "`Order:`"):
        assert label in body, label
    assert "`Taken in during the run:`" in body, body
    assert "`Left to a later release:`" in body, body
    order = [
        body.index(label)
        for label in (
            "`Goal:`",
            "`Number:`",
            "`Order:`",
            "`Taken in during the run:`",
            "`Left to a later release:`",
        )
    ]
    assert order == sorted(order), order


def test_refuses_a_description_that_holds_a_cut_point():
    """H2 holds no cut point, and says why: the commit is a fact git gives."""
    body = milestone_section()
    assert "The description holds no cut point" in body, body
    assert "git merge-base" in body, body
    assert "`Cut point:`" not in body, body


def test_accepts_a_later_request_that_joins_the_open_milestone():
    """S12: no second milestone and no new number, and an interrupted
    session does the same."""
    body = milestone_section()
    assert "opens no second one" in body, body
    assert "proposes no number" in body, body
    assert "as after an interruption" in body, body


def test_accepts_an_issue_whose_prefix_changes_the_number_held_for_the_owner():
    """S13: the prefix stays, the pull request is not merged into the release
    branch, a row waits for a person, and the owner's answer renames the
    milestone or leaves the issue."""
    body = milestone_section()
    assert "the prefix is never lowered to fit a number" in body, body
    assert "does not merge the pull request into the release branch" in body, body
    assert "writes a row of `frame/questions.md` that a person answers" in body, body
    assert "renames the milestone and writes the reason in its description" in body
    assert "An issue left is named in *Left to a later release*" in body, body


def test_accepts_a_mismatch_named_at_the_cut_and_renamed_after_the_merge():
    """S14: the checklist names the four openings, acts on a mismatch at the
    cut alone and renames after the owner's merge."""
    text = flat(read(CHECKLIST))
    assert (
        "`milestone agrees:`, `milestone mismatch:`, `milestone absent:` or `milestone not read:`"
        in text
    )
    assert "acts on `milestone mismatch:` at this moment alone" in text, text
    assert "with the reason in its description, before it closes it" in text, text


def test_accepts_a_milestone_closed_after_the_release_reaches_main():
    """S15: the act that closed goal milestones also closes the release's,
    and a goal milestone is closed at no earlier moment."""
    text = flat(read(CHECKLIST))
    assert "The release's milestone is closed, and with it each goal milestone" in text
    assert "A goal milestone is not closed at the move" in text, text
    assert "A goal milestone is not closed at the move" in milestone_section()


def test_accepts_the_four_shapes_a_milestone_takes():
    """S16: the table gains the `release:` row, the other three keep theirs,
    and no script reads a goal, a `backlog:` or a `log:` milestone."""
    text = read(MILESTONES)
    assert "## A milestone answers when, and takes four shapes" in text
    table = section(MILESTONES, "A milestone answers when, and takes four shapes")
    for prefix in ("none: the goal", "`release: X.Y.Z`", "`backlog:`", "`log:`"):
        assert prefix in table, prefix
    assert "no script reads a goal, a `backlog:` or a `log:` milestone" in table, table


# The texts #1769's *Scope* items 2 to 8 name, which S17 holds and no other.
OLD_RULE_TEXTS = (
    ".github/scripts/release_completeness_check.py",
    ".github/scripts/publish_release_note.py",
    ".github/workflows/hygiene.yml",
    "tests/github/test_release_completeness_check.py",
    "tests/github/test_publish_release_note.py",
    "docs/releasing/issues-and-milestones.md",
    "docs/releasing/branch-and-release.md",
    "docs/releasing/release-checklist.md",
    "skills/implement/orchestration.md",
)


def test_refuses_a_text_that_states_the_old_rule():
    """S17: the search of `frame/plan.md` *Phases*, over the texts its *Scope*
    items 2 to 8 name, prints nothing."""
    # Each sentence is held as its words, so no line of this file spells an
    # old sentence and the search of `frame/plan.md` *Phases* reads it clean.
    pattern = "|".join(
        "[ ]".join(words)
        for words in (
            ("[Nn]o", "milestone", "names"),
            ("No", "milestone", "and", "no"),
            ("A", "planned", "milestone", "is", "named"),
            ("takes", "three", "shapes"),
            ("no", "issue", "moves", "between"),
            ("no", "milestone", "moves"),
            ("so", "no", "person", "approves"),
            ("It", "reads", "no", "milestone", "and"),
        )
    )
    done = subprocess.run(
        [
            "git",
            "-C",
            ROOT,
            "grep",
            "--no-color",
            "--no-line-number",
            "-P",
            pattern,
            "--",
            *OLD_RULE_TEXTS,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert done.returncode == 1, done.stdout
    assert done.stdout == "", done.stdout


def test_accepts_branch_and_checklist_that_separate_the_two_numbers():
    """*Scope* item 6: the version moves to the number read, the milestone
    names the approved one, and no sentence says no person approves it."""
    text = flat(read(BRANCH))
    assert "the version moves to the number read when the release is cut" in text
    assert "The owner approves the number once, in the batch" in text, text
    assert "milestone mismatch:" in text, text
