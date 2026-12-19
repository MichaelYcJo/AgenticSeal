"""A work item's branch is never rewritten, and a record names a commit only
after a command read it (#1831).

Two rules, each with one home that the places a fix, a row or a close is
written cite. The first home is the paragraph of `skills/implement/SKILL.md`
*2. Implement test-first, and let each rule name its test* that opens with
`FIRST`. The second rule's first half is the paragraph of *Document layout*
that opens with `SECOND`, and its second half the paragraph of *4. The
closing memo holds only what the diff cannot show* that opens with `THIRD`.

The cases read each home in the tree, and each citation of a home in the
text that has to reach it. Whether the words of a paragraph give a reader
the right act is the proofer's to read: the cases hold that the home states
each act it forbids or requires, and that each text a party reads at the step
where it writes cites the home.
"""

import pytest
from conftest import read

# No TARGET: its cases hold two rules across the files that state or cite them.

IMPLEMENT = ("skills", "implement", "SKILL.md")
ORCHESTRATION = ("skills", "implement", "orchestration.md")
# The runs on the real path, cut from the order of `ORCHESTRATION` in #2032.
BEFORE_PREFLIGHT = ("skills", "implement", "before-the-preflight.md")
FIX_PASS = ("skills", "implement", "fix-pass.md")
CONTRACT = ("skills", "agent-contract", "SKILL.md")
# The merge of the base, cut from `skills/code-review/orchestration.md` in
# #2032.
REVIEW = ("skills", "code-review", "merge-of-the-base.md")
VERIFY = ("skills", "verify", "SKILL.md")
FRAMER = ("agents", "framer.md")

FIRST = "**A work item's branch is never rewritten, and a correction is a new commit.**"
SECOND = (
    "**A record names a commit, a pull request or a workflow's run only after "
    "a command read it.**"
)
THIRD = "**The second cell of a closed row names exactly what closed the item.**"


def cite(lead):
    """The citation of a home in `skills/implement/SKILL.md`, as a party
    resolves it: the path, then the lead in italics, without its period."""
    return f"`{'/'.join(IMPLEMENT)}` *{lead.strip('*').rstrip('.')}*"


def folded(*path):
    return " ".join(read(*path).split())


def home(lead):
    """The paragraph of IMPLEMENT opening with `lead`, whitespace folded; ""
    where no paragraph opens with it."""
    for paragraph in read(*IMPLEMENT).split("\n\n"):
        body = " ".join(paragraph.split())
        if body.startswith(lead):
            return body
    return ""


def test_the_first_home_states_each_act_it_forbids_and_what_it_asks_instead():
    body = home(FIRST)
    assert body, f"`skills/implement/SKILL.md` has no paragraph led by {FIRST}"
    for act in ("amended", "rebased", "reset to an earlier commit", "forced"):
        # Each act that takes a commit out of the branch's history.
        assert act in body, f"the first home no longer forbids a commit {act}"
    # The correction a party makes in place of each.
    assert "A correction is a new commit on top" in body
    # The rule binds a commit nobody has pushed, since the records name one
    # before any push.
    assert "pushed or not" in body
    # The base and the remote come in by a merge.
    assert "merging the remote branch" in body


def test_the_first_home_names_its_edge_and_what_only_a_rewrite_repairs():
    body = home(FIRST)
    assert body, f"`skills/implement/SKILL.md` has no paragraph led by {FIRST}"
    # A probe's clone under its scratch directory is not the branch.
    assert "contract rule 7" in body
    # A commit only a rewrite repairs is left for a person, as a row.
    assert "`frame/questions.md`" in body
    assert "`a person`" in body
    assert "rewrites nothing" in body


def test_the_second_rules_first_home_has_a_command_read_each_kind_of_name():
    body = home(SECOND)
    assert body, f"`skills/implement/SKILL.md` has no paragraph led by {SECOND}"
    # The command that reads each kind of name.
    for command in (
        "`git show`",
        "`git merge-base --is-ancestor <commit> HEAD`",
        "`gh pr view",
        "`gh run view`",
    ):
        assert command in body, f"the second home no longer names {command}"
    # `git show` prints a commit a rewrite took out of the branch, so the
    # sentence says why it does not show that the branch holds one.
    assert "still print a commit a rewrite took out of the branch" in body
    # A name no command can read is a claim, labelled and answered.
    assert "`unverified`" in body
    assert "names who answers it" in body


def test_the_second_rules_other_home_keeps_a_part_the_run_did_not_show_open():
    body = home(THIRD)
    assert body, f"`skills/implement/SKILL.md` has no paragraph led by {THIRD}"
    assert "the command as it ran" in body
    assert "the commit it ran at" in body
    # The part of the item the run did not show stands open in its own row.
    assert "stays open in a row of its own" in body
    # What no check judges stays said.
    assert "No check judges the cell" in body


@pytest.mark.parametrize(
    "path",
    [CONTRACT, ORCHESTRATION, REVIEW, FIX_PASS],
    ids=["contract rule 6", "orchestration step 1", "the base's merge", "fix pass"],
)
def test_each_text_where_a_commit_is_made_cites_the_first_home(path):
    assert cite(FIRST) in folded(*path), (
        f"{'/'.join(path)} no longer cites the paragraph that states the rule"
    )


def test_the_orchestrator_reads_a_commit_by_command_before_a_row_names_it():
    text = folded(*ORCHESTRATION)
    # Step 1 and the paragraph on the rows of *Judgments of the run* each
    # cite the home where the orchestrator writes the text.
    assert text.count(cite(SECOND)) >= 2, (
        "step 1 and the rows of *Judgments of the run* no longer both cite "
        "the rule that a command reads a name first"
    )
    # Step 1 no longer lets a file's mention of a commit, a pull request or a
    # run stand as a reading of it.
    assert "of a commit, a run or the tree is one that" not in text


def test_a_closed_row_cites_the_home_of_what_its_second_cell_names():
    # The runs on the real path, where the orchestrator closes a run's row,
    # and the verify skill's close of an item.
    assert cite(THIRD) in folded(*BEFORE_PREFLIGHT)
    assert cite(THIRD) in folded(*VERIFY)
    # The second cell's rule is stated once, in the home, so the runs no
    # longer list what it names.
    assert "naming the command it ran and the commit it ran at" not in folded(
        *BEFORE_PREFLIGHT
    )


def test_the_rebase_keeps_one_statement_of_its_reason():
    text = folded(*REVIEW)
    # The paragraph on a conflict keeps its merge and cites the home for the
    # rule and its reason, so its own sentence on the reason is gone.
    assert "because a rebase orphans" not in text


def test_contract_rule_6_binds_a_commit_on_the_work_items_branch_alone():
    text = folded(*CONTRACT)
    # The clause names the branch, so a probe's commit in its own clone is
    # outside it.
    assert "A commit you make on the work item's branch is a new commit" in text
    # And it does not hang on the sentence whose subject is every commit,
    # a probe's included.
    assert "It is a new commit and rewrites none" not in text


def test_the_framer_reads_a_name_by_command_before_its_frame_names_it():
    # The framer writes *Overlap with the release* and rows of
    # `frame/questions.md` that name commits and pull requests of other
    # branches, and opens no section of the implement skill that states the
    # rule, so its own rules cite the paragraph.
    assert cite(SECOND) in folded(*FRAMER)
