"""The settle's documents: the cases read the skill, both editions of the
README and of the `agentory/` README, the framer's definition, the release
checklist and the core's paragraph on judgments. #458, closing #83.

The cases that run the command or call
`skills/settle/scripts/settle.py`'s functions stand in `tests/skills/test_settle.py`,
and the `tree` fixture in `tests/conftest.py`. `docs/checks/the-fold.md` names
this file on the `check:` line of *A settle is not a work item*, whose rule
`test_the_skill_names_how_a_settle_commits` holds. Since
#1033 the skill states the settling session's procedure, and the cases that
read it are its S11.
"""

import os
import re

import pytest
from conftest import ROOT, load_module, section
from conftest import flattened as flat

# No TARGET: its cases hold the settle across its skill, both editions of the README and of the `agentory/` README, the framer's definition, the release checklist and the core's paragraph on judgments.

# The chain check, whose `TRAILER` and `NO_WORK_ITEM` spell the trailer a
# settle's commits carry.
chain = load_module(
    os.path.join(ROOT, "skills", "code-review", "scripts", "chain_check.py"),
    "agentic_chain_check_for_the_settle",
)


def test_the_cheat_sheets_name_the_commits_the_settle_reads():
    """Contract rule 14's half of D3. Each README edition's `agentic settle`
    row names what the settle reads, the commits of the released work items,
    and no design file. Whether a released work item with no design leaves
    like any other is the proofer's to read. Seen red against the row before
    #2069, which named `frame/design.md`."""
    for edition, word in (("README.md", "commits"), ("README.ko.md", "커밋")):
        with open(os.path.join(ROOT, edition), encoding="utf-8") as f:
            # The row is one line of the table: the cell, then up to its end.
            row = f.read().split("`agentic settle [--apply]`")[1].split("\n", 1)[0]
        # The word a person running `agentic settle` resolves to what it reads.
        assert word in row, f"{edition}'s cheat-sheet row does not name the commits"
        assert "`frame/design.md`" not in row, f"{edition}'s row names the design file"


SKILL = os.path.join(ROOT, "skills", "settle", "SKILL.md")
LOCAL_MODE = os.path.join(ROOT, "skills", "settle", "local-mode.md")
# The lead of the paragraph of the memo's home that states the rewrite.
OLD_FORM_LEAD = "**A memo of the old form is rewritten"


def skill(path=SKILL):
    with open(path, encoding="utf-8") as f:
        return f.read()


def test_the_skill_states_the_settling_sessions_procedure():
    """S11 and S13, #1033's *In* item 3. The settling session's procedure
    names the file a measurement nobody has taken is re-homed in. The
    steps, their order, the row kinds and their order are the proofer's to
    read."""
    procedure = flat(section(skill(), "## The settling session's procedure"))
    # The path `agentory/follow-up.md`, where the settling session writes the
    # row for a measurement nobody has taken (`questions.md` Q1's default).
    assert "`agentory/follow-up.md` row" in procedure


def test_the_skill_names_how_a_settle_commits():
    """#517's D1. A settle has no work item, so the skill names the trailer
    its commits carry. Why a settle is no work item is the proofer's to
    read."""
    text = flat(skill())
    # The commit trailer `skills/code-review/scripts/chain_check.py#TRAILER`
    # matches with its value `#NO_WORK_ITEM`, which the settling session
    # writes.
    assert f"`{chain.TRAILER}: {chain.NO_WORK_ITEM}`" in text, (
        "the skill does not say how a settle commits"
    )


def document(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return flat(f.read())


@pytest.mark.parametrize(
    "parts", [("agentory", "README.md"), ("templates", "setup", "agentory-README.md")]
)
def test_the_agentory_readme_says_the_step_exists(parts):
    """Both editions of the same file, which
    `tests/behaviour/test_first_setup_asks_once.py` holds byte for byte. Each
    names the step's command and the skill it is read from, so a reader who
    goes looking for the step finds it."""
    text = document(*parts)
    # The command a reader types, and the path of the skill a reader opens.
    assert "settle --apply" in text and "skills/settle/SKILL.md" in text


@pytest.mark.parametrize(
    "parts", [("agents", "framer.md"), ("README.md",), ("README.ko.md",)]
)
def test_every_other_carrier_points_to_the_model(parts):
    """S15. The model has one home, and every other carrier links to it."""
    text = document(*parts)
    # The citation each carrier's reader resolves to reach the model's home.
    assert "`skills/implement/SKILL.md` *Document layout*" in text, "/".join(parts)


def test_the_release_checklist_carries_the_by_hand_step():
    """G5. `settle` is invoked and never triggered, so the only thing that
    makes it happen is a line in the list somebody works down on the day:
    the command, and the skill the step is read from."""
    text = document("docs", "releasing", "release-checklist.md")
    # The command the person working down the checklist types.
    assert "settle --apply" in text, "the checklist never names the step"
    # The path that person opens for the procedure.
    assert "skills/settle/SKILL.md" in text
    # Round 1, finding 10: a document past the ceiling is a report (Q6). The
    # citation that person resolves for what to do with one.
    assert (
        "`skills/settle/SKILL.md` *A document past its ceiling is split, never "
        "trimmed*" in " ".join(text.split())
    )


@pytest.mark.parametrize("edition", ["README.md", "README.ko.md"])
def test_both_cheat_sheets_carry_the_command(edition):
    """The count and the name are derived by
    `tests/behaviour/test_chain_hooks_hardening.py`; what nothing derives is the row a
    reader actually types from. `CONTRIBUTING.md` requires the two editions to
    move together and the hygiene workflow only warns about it. The row
    names the command, the commits the settle reads, and the procedure's
    section, which it links rather than restates (round 1 of #1033, finding
    2); what the dry run prints is the proofer's to read."""
    text = document(edition)
    # The command the README's reader types.
    assert "`agentic settle [--apply]`" in text, (
        f"{edition}'s cheat sheet has no row for the command"
    )
    # The raw file is read, so the row is the row.
    with open(os.path.join(ROOT, edition), encoding="utf-8") as f:
        row = f.read().split("`agentic settle [--apply]`")[1].split("\n")[0]
    # The word the row's reader resolves to what the settle reads.
    assert ("commits" in row) or ("커밋" in row), row
    # The citation the README's reader resolves for the procedure.
    assert "`skills/settle/SKILL.md` *The settling session's procedure*" in row, row


def test_the_local_mode_section_names_what_a_local_settle_reads():
    """S10 of #955. Since #955 `settle` reads a local root, and the skill's
    local-mode file states where a work item's directory stands there, the
    flag and the two commands the release is read with, the module that
    reads the declaration and the command that takes a copy."""
    local = flat(section(skill(LOCAL_MODE), "## In local mode"))
    for fact in (
        # The path a work item's directory has in local mode, which the
        # settling session opens.
        "`<git-common-dir>/agentory/threads/<id>/`",
        # The flag the settling session passes the release on.
        "`--released-at`",
        # The two commands the release is read with.
        "`gh pr list --head <branch> --state merged --json number,mergeCommit`",
        "`git rev-list --topo-order --reverse`",
        # The module that reads `routing.md` as a declaration.
        "`lib/routing.py`",
        # The command a person runs for a copy of the records.
        "`agentic export`",
    ):
        assert fact in local, fact


def test_step_5_sends_the_session_to_the_section_for_the_released_routes():
    """S17 of #1732. Step 5 of the settling session's procedure names the dry
    run's section *The commits that add no work item* as where the released
    routes no work item holds are read, says that a settle's commit and a
    commit that moves the version stand in it and are no route, and no longer
    has the session compose `git log --grep` on the trailer, which finds no
    `direct` route a squash merge took. Seen red against step 5 before #1732,
    which asked for the grep."""
    procedure = flat(section(skill(), "## The settling session's procedure"))
    step = procedure.split(" 5. ")[1].split(" 6. ")[0]
    # The section's name, which the dry run prints and the bullet of *What the
    # dry run shows* describes.
    assert "*The commits that add no work item*" in step, step
    # The sentence that keeps a settle's commit from being read as a route.
    assert (
        "A settle's commit and a commit that moves the version stand in it "
        "and are no route"
    ) in step, step
    # The instruction `## Removes` of #1732's design takes out.
    assert "which `git log --grep` lists" not in step, step
    assert "`Seal-Routing: no work item`, and `git log --grep`" not in step, step


def test_step_6_closes_a_block_and_opens_each_fence_and_old_memo():
    """#2038, design *Scope* item 11 and A5. Step 6 closes a row by its
    `state:` and `closure:` lines, has a memo of the old form rewritten first
    by the paragraph of the memo's home, and has the session decide each
    item of a fence like a block that the dry run names."""
    procedure = flat(section(skill(), "## The settling session's procedure"))
    step = procedure.split(" 6. ")[1].split(" 7. ")[0]
    for said in (
        "`state: closed` and a `closure:` line saying what closed it",
        f"in the paragraph opening {OLD_FORM_LEAD}",
        "each fence like a block that the dry run names in a memo",
    ):
        assert said in step, said


def test_the_memos_home_states_the_rewrite_step_6_cites():
    """#2038, design *Scope* item 11. The paragraph step 6 cites stands in the
    memo's home and says where each key of a rewritten row comes from."""
    text = flat(
        section(
            skill(os.path.join(ROOT, "skills", "implement", "SKILL.md")),
            "### 4. The closing memo holds only what the diff cannot show",
        )
    )
    paragraph = text.split(OLD_FORM_LEAD.strip("*"), 1)[1]
    for said in (
        "An open row takes its `item:` from the first cell",
        "`answerer:` from the second",
        "its `closure:` from the second cell",
        "`git log -p -- <memo>`",
        "The ids count from 1 in the table's order, and the head and the table go",
        "the `unverified: none` block, its `grounds:` from that reason",
    ):
        assert said in paragraph, said


def test_step_4_keeps_what_each_design_of_a_group_adds():
    """#1916 and #2069, design *Scope* item 9. Step 4 of the settling
    session's procedure says that where two designs of a group quote one text
    the section keeps what each adds, the code deciding where the two cannot
    both stand. The settle after the release is the run on the real path."""
    procedure = flat(section(skill(), "## The settling session's procedure"))
    step = procedure.split(" 4. ")[1].split(" 5. ")[0]
    assert "Where two designs of a group quote one text" in step, step
    assert "the section keeps what each adds" in step, step
    assert "where the two cannot both stand, the code decides" in step, step


IMPLEMENT = os.path.join(ROOT, "skills", "implement", "SKILL.md")
RULE_CHANGES = os.path.join(ROOT, "skills", "settle", "rule-changes.md")


def test_the_build_writes_its_rules_into_the_policy_root():
    """#1970, rows A1 to A3, as #2069 states them for every work item. The
    `docs/` row of *Document layout* says that the build of every work item
    writes each rule of its design's `## Rule changes` into the policy root in
    its own pull request, both editions where the index names one, that the
    build is not finished while a row's document does not state the decision,
    that a round reads a row the diff does not hold as a departure from the
    frame, what two work items open at one time do, and that the policy in
    force is the root as the tree holds it. Seen red against the row before
    #2069, which split two kinds of work item and kept an operation's `to` for
    the settle."""
    layout = flat(section(skill(IMPLEMENT), "## Document layout"))
    # The sentences of rows A1 to A3, each the rule a builder acts on.
    for sentence in (
        "Every work item's build writes the policy root in its own pull request",
        "the build writes the document, both editions where the index names a "
        "`.ko.md` edition",
        "The build is not finished while a row's document does not state the decision",
        "a round reads a row the diff does not hold as a departure from the frame",
        "the one that merges later merges the release branch and keeps in the "
        "section what each adds",
        "the two meet in their plans' *Overlap with the release*",
        "The policy in force is the policy root as the tree holds it",
    ):
        assert sentence in layout, sentence
    assert "operation" not in layout, "the row states a grammar no reader has"


def test_a_build_writes_the_korean_edition_too():
    """#1970, row A4, as #2069 states it. `rule-changes.md` says a rule on a
    document whose index row names a `.ko.md` edition has its row name both
    editions, and that the build writes both. Seen red against the paragraph
    before #2069, which asked an operation of the edition."""
    rules = flat(section(skill(RULE_CHANGES), "## Rule changes"))
    assert "has its row name both editions, and the build writes both" in rules
    assert "build writes each into the policy root in its own pull request" in rules


def test_step_4_reads_each_section_before_it_writes_it():
    """#1970, rows A5 and A6. Step 4 of the settling session's procedure has the
    session leave a section that states the group's latest decision as the
    code bears it out, write one where a design states a rule no build wrote,
    names a commit that changed a section for no rule as one to leave, and the
    skill's opening says who writes each rule. Seen red against step 4 before #1970, which
    had the session write each section."""
    text = skill()
    step = flat(section(text, "## The settling session's procedure"))
    step = step.split(" 4. ")[1].split(" 5. ")[0]
    # The sentences of rows A5 and A6.
    for sentence in (
        "so the section is read before it is written",
        "leave it as it stands",
        "as in a design built before builds wrote them",
        "A commit can change a section for a reason that is no rule",
    ):
        assert sentence in step, sentence
    # Round 1 of #1970, finding 4: the code having moved past a decision is the
    # one case with its own instruction, so the first clause leaves it out.
    assert "or the code has moved past the decision, write the section" not in step
    assert "where the code has moved past that decision, write what the code does" in (
        step
    )
    # The opening paragraph's account of who writes each rule first.
    opening = flat(text.split("## When it runs")[0])
    assert "The work item's build writes each rule into the policy root" in opening


def test_step_5_opens_the_rule_changes_of_each_design_listed_to_read_whole():
    """S6 of #2069. A released design whose work item's commits changed no
    section is in no group, and step 5 of the settling session's procedure
    has the session open its `## Rule changes` and write by hand a rule it
    states that the policy root does not hold, an operation in the form
    designs took before builds wrote their rules among them. Seen red against
    step 5 before #2069, which read the designs the reader could not group."""
    procedure = flat(section(skill(), "## The settling session's procedure"))
    step = procedure.split(" 5. ")[1].split(" 6. ")[0]
    for sentence in (
        "Open `## Rule changes` of each work item listed to read whole",
        "write by hand a rule it states that the policy root does not hold",
        "an operation in the form designs took before builds wrote their rules",
    ):
        assert sentence in step, sentence


def _procedure_step(n):
    """The one step of the settling session's procedure numbered `n`, flattened,
    from its own first line to the next step's."""
    steps = section(skill(), "## The settling session's procedure")
    starts = list(re.finditer(r"(?m)^(\d+)\. ", steps))
    index = [int(m.group(1)) for m in starts].index(n)
    end = starts[index + 1].start() if index + 1 < len(starts) else len(steps)
    return flat(steps[starts[index].start() : end])


def test_step_5_states_how_the_guidance_improves_from_the_judgments():
    """#2134, scenarios S2 and S3. The core keeps the principle that a judgment
    is recorded and that the guidance improves from the record, and ends there.
    Step 5 of the settling session's procedure states how: each kind of judgment
    read against what it cost and caught, a section rewritten where a kind keeps
    costing more than it returns, a source written where none stood, and the
    same done by an owner's command outside a settle. Seen red against the two
    files before #2134."""
    core = skill(os.path.join(ROOT, "skills", "core", "SKILL.md"))
    lead = "**A judgment stands on a source document, and is written down with both.**"
    paragraph = flat(core.split(lead)[1].split("\n\n")[0])
    # The sentence every party reads, and nothing after it.
    assert paragraph.endswith(
        "The guidance improves from that record, not from memory."
    ), paragraph
    step = _procedure_step(5)
    for sentence in (
        "read each kind of judgment there against what it cost and what it caught",
        "or keeps costing more than it returns, rewrite the section",
        "Where the judgments of a kind had no source document to stand on, write "
        "one, into the section of the policy root that answers their question, "
        "or, where no section does, into a new section or a new document that "
        "the index names",
        "A command run by the owner of the repository whose release made the "
        "judgments may read, rewrite and write the same way outside a settle",
    ):
        assert sentence in step, sentence
    # The owner reads the new rule in the pull request before the merge.
    assert (
        "each source step 5 wrote for a kind of judgment that had none, with its "
        "place and the judgments it was written from"
    ) in _procedure_step(12)


def test_step_8_turns_a_second_statement_into_a_citation():
    """#2112, rows A1 to A4. Step 8 reads the facts steps 4 and 5 read, searches
    each by contract rule 19, keeps it in its home and cites the home elsewhere.
    The home is a rule file that states the fact, so no citation points to a file
    that does not. Which of those files it is and which line is rewritten are the
    proofer's to read."""
    step = _procedure_step(8)
    for sentence in (
        "Read the facts steps 4 and 5 read for a fact that more than one rule "
        "file states",
        "keep each such fact in its home, and turn each other statement into a "
        "citation of the home",
        "The facts are the decisions steps 4 and 5 read",
        "run the search contract rule 19 states, from the repository's top",
        "The home is one of the rule files in which the search printed a line "
        "that states the fact",
        "the heading the home's statement stands under",
    ):
        assert sentence in step, sentence


def test_the_pull_request_step_lists_what_step_8_found():
    """#2112, row A6 and handover H1. The pull request's step asks for the list
    of the facts stated in more than one rule file, and for one sentence where
    there is none. The next settle's pull request is the run on the real path."""
    step = _procedure_step(12)
    assert step.startswith("12. Open the pull request."), step
    for sentence in (
        "It lists each fact step 8 found stated in more than one rule file",
        "the file kept as its home, with the heading",
        "each statement turned into a citation, by its path and heading",
        "each statement found and left standing, by its path, with why it stands",
        "the released work items' decisions and those of each promoted "
        "document, so a copy of any other fact was not read",
        "Where step 8 found no fact stated twice, or steps 4 and 5 read no "
        "decision, one sentence says which",
    ):
        assert sentence in step, sentence


def test_step_5_says_when_the_earlier_rows_are_printed():
    """S11 of #2159. The dry run prints counts of the judgments earlier settles
    removed and no row, so step 5 of the settling session's procedure says for
    which kinds of judgment the session prints the rows, with which document or
    none, and when it reads every removing commit. The next settle after the
    release is the act that first applies it."""
    step = _procedure_step(5)
    for sentence in (
        # The condition the command is run on.
        "print the earlier rows of each kind of judgment in *The judgments* "
        "whose section this step rewrites, or would rewrite if the kind also "
        "stood in an earlier release, before deciding it",
        # The command, and the documents it takes.
        "Run `agentic settle --earlier-rows <document>` with the document the "
        "kind stands on, where the counts list it, and with the file the rule "
        "stood in before, where it moved",
        "Where the kind's earlier rows may name no document, run "
        "`agentic settle --earlier-rows` with no value",
        "Where the kind may have come before them, add `--all-earlier`",
    ):
        assert sentence in step, sentence
