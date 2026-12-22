"""A frame states each fact a build has had to fill, or leaves it in so many
words.

Issue #1750. Builders of this plugin and of a repository that runs it filled
the same kinds of gap in a frame again and again, and each fill cost the
orchestrator a spawn of the framer to fold it: a member a frame's own list
did not name, another place that states what the work changes, a spelling a
phase matches across a phase boundary, and what a check of the tree holds a
phase's commit to. `skills/implement/framing.md` *Rules* holds the rule that
states them, `Each fact of the checklist is stated, or left to the build in
so many words`, since #1772 moved a first frame's rules there from
`agents/framer.md`; `agents/framer.md` *Job* and the plan template give a
`left to the build` row the two grounds a fact a later phase stands on needs.

Each case reads the file in the tree and pins a sentence of it. A sentence
can be dropped without another case going red, and a frame written by a
framer that never read the sentence is the cost. What the cases cannot pin
is a framer acting on the rule: the orchestrator's run of a framer in a
scratch clone reads that (`frame/design.md` S13 of the work item).
"""

import os

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences across the framer's definition, the file of a first frame's method and the plan template.

FRAMER = os.path.join(ROOT, "agents", "framer.md")
# The file of a first frame's order and rules, which holds the checklist
# rule and the step that judges each question since #1772.
FRAMING = os.path.join(ROOT, "skills", "implement", "framing.md")
PLAN_TEMPLATE = os.path.join(ROOT, "templates", "records", "sdd-plan.md")

LEAD = (
    "**Each fact of the checklist is stated, or left to the build in so many words.**"
)
GUIDE_LEAD = "**A frame states the plan and leaves the code to the build.**"
RESIDUE_LEAD = "**`questions.md` is the residue, not a collection.**"


def _paragraph(text, lead):
    """The blocks of TEXT from the one block that opens with LEAD up to the
    next block that opens with a bold lead, a heading or a table, flattened to one line."""
    blocks = text.split("\n\n")
    starts = [i for i, block in enumerate(blocks) if block.startswith(lead)]
    assert len(starts) == 1, f"the text holds {len(starts)} blocks opening {lead!r}"
    taken = [blocks[starts[0]]]
    for block in blocks[starts[0] + 1 :]:
        if block.startswith(("**", "#", "|")):
            break
        taken.append(block)
    return flattened("\n\n".join(taken))


def _rule():
    return _paragraph(section(read(FRAMING), "## Rules"), LEAD)


def _item(lead):
    """The list item of the checklist rule that opens with the bold LEAD."""
    rule = section(read(FRAMING), "## Rules")
    at = rule.index(LEAD)
    body = rule[at:]
    marker = f"- **{lead}**"
    assert body.count(marker) == 1, f"the rule holds no item {lead!r}"
    rest = body[body.index(marker) + len(marker) :]
    end = min(
        (rest.index(stop) for stop in ("\n- **", "\n\n**") if stop in rest),
        default=len(rest),
    )
    return flattened(rest[:end])


def _job_table():
    return flattened(section(read(FRAMER), "## Job").split("\n| A frame states")[1])


def _step(number):
    """Step NUMBER of `skills/implement/framing.md` *Order of work*."""
    steps = section(read(FRAMING), "## Order of work")
    at = steps.index(f"\n{number}. ")
    nxt = steps.index(f"\n{number + 1}. ")
    return flattened(steps[at:nxt])


def test_the_rule_stands_under_its_lead_and_step_5_cites_it():
    """H1. The lead is spelled as the handover spells it, because phase 2's
    text and the citation check read it by spelling, and the step that
    judges each question, step 5 of `skills/implement/framing.md` since
    #1772, sends the judging framer to it."""
    assert _rule().startswith(LEAD)
    assert (
        "*Each fact of the checklist is stated, or left to the build in so many words*"
        in _step(5)
    )


def test_a_list_the_frame_states_is_built_from_what_produces_its_members():
    """S1. A member a frame's own list did not name was the kind of gap with
    the most rows. The first method of contract rule 12 makes the list, the
    two inputs the rule names are among its cases, each member is placed and
    what the list cannot reach is left in one row."""
    item = _item("A list the frame states, and the member it does not name.")
    assert "from what produces its members" in item
    assert "contract rule 12" in item
    assert "a field that is absent" in item
    assert "in the form an older build wrote" in item
    assert "two stated cases that hold at once" in item
    assert "an input that is empty or unreadable" in item
    assert "a source that gives its members in no order" in item
    assert "a tool or a ref that refuses or answers nothing" in item
    assert "an acceptance row" in item
    assert "a placement in a *Scope* item" in item
    assert "its part of a handover" in item
    assert "Where the list cannot be made whole before the build" in item
    assert "a result or a placement by a list" in item
    assert "the cases of an input" in item
    assert "the units of a file the work splits or moves" in item
    assert "the members of a class a rule names" in item
    assert "and not from the members in view" in item
    assert (
        "one `left to the build` row leaves each member the list does not name" in item
    )


def test_another_place_that_states_what_the_work_changes_is_named_or_left():
    """S2. The search is a sample, so the rule has the frame name each place
    the search prints and leave the places it did not reach in one row, and
    keeps a document of the policy root out of that row because only a row
    of `## Rule changes` has the build write it."""
    item = _item("Another place that states, cites or reads what the work changes.")
    assert "at the commit `frame/design.md` names" in item
    assert "a docstring, a comment, a message, a test or an import" in item
    assert "as a row of `## Statements of a rewritten fact`" in item
    assert "also stands as a row of `## Rule changes`" in item
    assert "also stands as a row of `## Removes`" in item
    assert "`frame/grounding.md` holds no copy of them" in item
    assert (
        "one `left to the build` row that names a reader leaves each further place outside the policy root"
        in item
    )
    assert "The search is a sample" in item
    assert "changes, moves or removes a rule's sentence" in item
    assert "a unit that another file imports or cites" in item
    assert "and name each place the search prints" in item
    assert "A further place in a document of the policy root is not left" in item
    assert "because only a row of `## Rule changes` has the build write it" in item
    assert "it reaches you as a gap" in item
    assert "the frame cannot name each further place before the build" in item


def test_a_test_the_work_takes_out_names_what_holds_its_behaviour_or_stays():
    """#1923 S1 and S2. A frame that sorted the wiring cases of owlery#1044 as
    a cut left every build given it without them, and the review chain
    cleared it; the item has the frame say, for each test the work removes,
    moves or narrows, what behaviour it held and what holds it after, and
    keep the test where nothing would."""
    item = _item("A test the work removes, moves or narrows.")
    assert "reading the tests of each file the work changes, splits or moves" in item
    assert "a `## Removes` row" in item
    assert "the behaviour the test held" in item
    assert "the wiring between modules and an effect on git or on files" in item
    assert "the case that holds that behaviour after the change" in item
    assert "does not hold the call that wires it in" in item
    assert "the frame keeps the test" in item


def test_a_spelling_a_phase_matches_is_a_handover_or_names_its_reader():
    """S3. A later phase's code, cases or text that match an earlier phase's
    spelling stand on it, so it is a handover, or a row that names the later
    phase as its reader, and the phase that re-points an import or a
    citation says so in its own *Delivers* cell."""
    item = _item("A spelling a phase matches across a phase boundary.")
    assert "a plan of more than one phase" in item
    assert "in a handover" in item
    assert "match by spelling or cite" in item
    assert "that one phase's build writes and another phase's code" in item
    assert "names the later phase as its reader" in item
    assert "Where the frame cannot state one before the build" in item
    assert "in the *Delivers* cell of the phase that re-points it" in item


def test_what_a_check_of_the_tree_holds_a_phases_commit_to_is_read_and_stated():
    """S4. The checks that read the whole tree are read from where the
    repository names them, the limit and its measure go into `frame/grounding.md`,
    the content past a limit has a place or a row, and a check that refuses
    a phase while a later phase's part is missing is answered by the earlier
    phase's *Delivers* cell or by the order of the phases."""
    item = _item("What a check of the tree holds a phase's commit to.")
    assert "`agentory/config.json`" in item
    assert "its check and the measure at the commit read" in item
    assert "as the contribution guide" in item
    assert "found by reading the checks that read the whole tree" in item
    assert "where the build can pass the limit" in item
    assert "such as a citation of a section a later phase writes" in item
    assert "where the content past it goes" in item
    assert "or a `left to the build` row leaves the cut" in item
    assert "the earlier phase's *Delivers* cell states what it writes" in item
    assert "a later phase's part is missing" in item
    assert "or the order of the phases changes" in item


def test_a_number_set_from_runs_names_the_limits_outside_the_repository():
    """#1905 S15. A frame that sets a count of shards, a count of parallel
    jobs or a timeout from runs names in `frame/grounding.md` each limit outside
    the repository that bounds it, with the read that gave it or the label
    `unverified` and who answers it. The item gives no definition of what
    stands outside the repository: it cites the rule of `agents/framer.md`
    that states it, so the definition has one home."""
    item = _item("A number set from runs, and the limits outside the repository.")
    assert "sets a number from runs or measurements" in item
    assert "found by reading each number the frame states" in item
    assert "a row of *Alternatives considered*" in item
    assert "a count of shards, a count of parallel jobs or a timeout" in item
    assert (
        "`frame/grounding.md` names each limit outside the repository that bounds the number"
        in item
    )
    assert "a hosted runner's jobs at once or a service's quota" in item
    assert "with the read that gave the limit" in item
    assert "or labels the limit `unverified` and names who answers it" in item
    assert (
        "`agents/framer.md` *A fix of a symptom is framed only after what produces the symptom is named*"
        in item
    )
    assert "gives no definition of its own" in item


def test_a_commit_the_branch_does_not_hold_is_named_only_where_a_main_or_release_ref_holds_it():
    """#1905 S17. A frame names a commit its own work item's branch does not
    hold only where a `main` or release ref holds it, which
    `git for-each-ref --contains` shows; otherwise it states what its reader
    needs with the date of the read, or cites the issue, and names no
    commit. The commits of the work item's own branch stay named, in
    `frame/design.md` and in a Status cell. The check of
    `tests/text/test_a_cited_commit_outlives_the_squash.py` reads no commit
    named bare under `agentory/`, so this sentence is what covers them."""
    item = _item("A commit the work item's own branch does not hold.")
    assert "such as the commit at which another work item's frame was read" in item
    assert "only where a `main` or release ref holds it" in item
    assert (
        "`git for-each-ref --format='%(refname)' --contains <commit>` shows by the refs it lists"
        in item
    )
    assert "you run it before you hand the frame back" in item
    assert "states what its reader needs, with the date of the read" in item
    assert "or cites the issue that holds it, and names no commit" in item
    assert "`frame/design.md` names the commit the tree was read at" in item
    assert "a Status cell names a phase's commit" in item


def test_the_plan_templates_overlap_cell_offers_a_commit_only_as_the_checklist_item_allows():
    """#1905 S18. The framer fills *Overlap with the release* from the cell,
    so the cell states the date of a read, names a commit beside it only as
    the checklist item of S17 allows, and cites that item by a lead the
    checklist holds. The old offer of the commit as the date's equal is
    absent."""
    overlap = flattened(section(read(PLAN_TEMPLATE), "## Overlap with the release"))
    assert (
        "is stated with the date it was read at, as contract rule 19 states" in overlap
    )
    assert "or the commit it was read at" not in overlap
    lead = "A commit the work item's own branch does not hold."
    assert (
        f"only as the item **{lead}** of `skills/implement/framing.md` "
        "*Each fact of the checklist is stated, or left to the build in so many words*"
        in overlap
    )
    # The cited lead is an item of the checklist, so a changed lead fails here.
    assert _item(lead)


def test_the_rule_names_where_a_row_that_names_a_reader_points():
    """H3. A row that names a reader names the record that reader reads, and
    the rule cites the guide of `agents/framer.md` *Job* for which record it
    is. The guide owns the phase record of the phase that takes the choice,
    which `test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader`
    holds, so the rule states it no second time."""
    rule = _rule()
    assert "A row that names a reader also names the record that reader reads" in rule
    assert (
        "the one the guide of `agents/framer.md` *A frame states the plan and "
        "leaves the code to the build* gives" in rule
    )
    assert "`trail/phases/phase-N.md`" not in rule
    assert "writes nothing for a fact the work does not meet" in rule
    assert "so a reader finds no row to mistake for a forgotten one" in rule
    assert "A fact applies where the work meets it" in rule
    assert "says what meeting it is and how you find out" in rule
    assert "stated in the place its item names" in rule
    assert "left by a `left to the build` row in the verdict's opening" in rule
    # The guide stands in `agents/framer.md` *Job*, so the rule names its
    # file and lead since #1772 moved the rule out of that file.
    assert (
        "on the first ground of the guide of `agents/framer.md` *A frame states "
        "the plan and leaves the code to the build*, or on its second" in rule
    )
    # #2065: a gap is decided by the orchestrator's rewrite in place, and by a
    # framer's fold only where it leaves a design choice open.
    assert (
        "A gap of a kind not listed here is still filled by the builder and "
        "decided by the orchestrator's rewrite in place, or by your fold where it "
        "leaves a design choice open" in rule
    )
    assert (
        "or on its second for a fact that a later phase or a party of the run stands on and that the frame cannot state before the build"
        in rule
    )


def test_the_guides_table_leaves_a_count_and_a_placement_to_every_build():
    """S5. Left to every build, so that no frame names it: a count of what
    the build produces, outside a limit a check holds, and the file a case,
    a fixture or a helper stands in, outside the module of a new subject."""
    table = _job_table().lower()
    assert "a count of what the build produces" in table
    assert "the lines a file comes out at" in table
    assert "the cases a test file holds" in table
    assert "outside a limit" in table
    assert "the file a test case, a fixture or a helper stands in" in table
    assert "outside the module of a new subject" in table


def test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader():
    """S6, the guide's paragraph, which is the home of both grounds (H2)."""
    guide = _paragraph(section(read(FRAMER), "## Job"), GUIDE_LEAD)
    assert "why no other person, no other program and no later phase breaks" in guide
    assert "the reader that stands on what the build takes" in guide
    assert "the orchestrator, the proofer and the inspector" in guide
    assert "never another program or a person outside the run" in guide
    assert "a `left to the build` row that names a reader" in guide
    assert "that the frame cannot state before the build" in guide
    assert (
        "that the frame does not state, and that the table's second column does not already leave"
        in guide
    )
    assert "which the second ground below leaves" in guide
    assert "A choice or a fact that the framing met" in guide
    assert "is named as left to the build" in guide
    assert "row of `plan.md` that gives one of two grounds" in guide
    assert "and the record where that reader reads it" in guide
    assert "The reader is a later phase of the work or a party of the run" in guide
    assert "and no row leaves it" in guide
    assert "What such an outside reader stands on is stated" in guide
    assert "The record is the phase record of the phase that takes the choice" in guide
    assert "A fix pass writes no phase record, so it writes what it took where" in guide
    assert "gives a gap a fix pass fills" in guide
    assert "except a fact the frame cannot state before the build" in guide
    assert "`trail/phases/phase-N.md`" in guide
    assert "`## What this phase found`" in guide
    assert "as a result, a handover or a decision" in guide, (
        "what an outside reader stands on is stated, not left"
    )


def test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds():
    """S6, the first column's row of the guide's table, which also never
    names a reader outside the run."""
    rows = [
        line
        for line in section(read(FRAMER), "## Job").splitlines()
        if line.startswith("| The choices the framing met")
    ]
    assert len(rows) == 1, rows
    row = rows[0]
    assert (
        "why no reader breaks on either way, or the reader that stands on what the build takes"
        in row
    )
    assert "never another program or a person outside the run" in row


def test_step_5_and_the_residue_rule_deny_neither_ground():
    """S6. Both texts said a left choice was one of format or structure,
    which a fact a later phase stands on is not. The step that judges each
    question is step 5 of `skills/implement/framing.md` since #1772; the
    residue rule stays in `agents/framer.md`."""
    assert "of format or structure" not in _step(5)
    assert "of format or structure" not in _paragraph(
        section(read(FRAMER), "## Rules"), RESIDUE_LEAD
    )
    assert "`left to the build` row" in _step(5)


def test_the_plan_template_gives_both_grounds_of_the_verdict():
    """S6, the plan template's placeholder. The opening stays, in lower case,
    which the framer eval's grader reads, and the template cites the guide
    for the grounds."""
    placeholder = flattened(
        section(read(PLAN_TEMPLATE), "## Alternatives considered").split(
            "\n| Approach"
        )[0]
    )
    assert "`left to the build` for a choice or a fact the build takes" in placeholder
    assert (
        "why no other person, program or later phase breaks on either way"
        in placeholder
    )
    assert "the reader that stands on what the build takes" in placeholder
    assert "never another program or a person outside the run" in placeholder
    assert "No choice is left to the build." in placeholder
