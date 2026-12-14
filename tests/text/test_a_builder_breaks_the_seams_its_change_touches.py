"""A builder breaks each seam its change touches (#1926, S1, S2 and S4).

A crafter that cut the daemon's cases as the frame sorted them took out an
assertion no other case held, and every `agentic mutate` run it made broke a
unit the change added, never a call the change wired in or a behaviour a
removed case held. The rule is `skills/implement/SKILL.md` *2. Implement
test-first, and let each rule name its test*, the paragraph led by
`BUILDER_LEAD`. The list of the seams is one row of `skills/verify/SKILL.md`
*The narrow command still has to be able to fail*, which the round's paragraph
and the builder's paragraph cite and do not restate
(`tests/text/test_no_passage_is_pasted_into_a_second_file.py` holds that no
run of words is shared).
"""

from conftest import read

# No TARGET: its cases hold the rule across skills/implement/SKILL.md,
# skills/verify/SKILL.md and agents/crafter.md.

IMPLEMENT = ("skills", "implement", "SKILL.md")
VERIFY = ("skills", "verify", "SKILL.md")
CRAFTER = ("agents", "crafter.md")
BUILDER_LEAD = (
    "**Break each seam the change touches, and keep a case that fails on the break.**"
)
SEAM_ROW_START = "| A seam the change touches:"


def flat(text):
    return " ".join(text.split())


def builder_rule():
    """The paragraph from its bold lead through its `check:` line; "" where
    none opens with the lead."""
    folded = flat(read(*IMPLEMENT))
    lead = flat(BUILDER_LEAD)
    if lead not in folded:
        return ""
    start = folded.index(lead)
    return folded[start : folded.index(" check: ", start)]


def seam_row():
    rows = [r for r in read(*VERIFY).splitlines() if r.startswith(SEAM_ROW_START)]
    return flat(rows[0]) if rows else ""


def names_or_places_row():
    rows = [
        r for r in read(*VERIFY).splitlines() if r.startswith("| Names or places only")
    ]
    return flat(rows[0])


def test_the_builder_breaks_each_seam_its_diff_touches():
    body = builder_rule()
    assert body, "`skills/implement/SKILL.md` has no paragraph led by the seams lead"
    for fact in (
        "After its commit the builder lists the seams its diff touches by the row of",
        "breaks each one with `agentic mutate`",
        "the narrow tests of the modules on both sides of the seam",
        "Where no case fails on a break",
        "keeps the case or the assertion that held the seam",
        "writes a case, shown red against that break, that fails on it",
        "`## Removes`, or a sort the frame gave",
        "keeping it is a departure from the frame",
        "Each break is a mutation claim",
        "a case by its test file and the opening words of its title",
        "a call by its `path#unit`",
        "the line of the run that shows it red after",
        "`answer:` of its close block",
    ):
        assert fact in body, f"the builder's seam rule lost {fact!r}"


def test_the_mutation_paragraph_owes_a_moved_unit_no_run_only_where_it_touches_no_seam():
    text = flat(read(*IMPLEMENT))
    assert "owes no run where the move touches no seam" in text


def test_the_crafter_cites_the_seam_rule_by_the_start_of_its_lead():
    """Step 6 names the seams beside the units that add behaviour and cites
    the paragraph by the start of its lead, since the whole lead copied into
    the definition is a run of words two rule documents may not share."""
    crafter = flat(read(*CRAFTER))
    assert "each unit that adds behaviour and each seam your change touches" in crafter
    assert "*Break each seam the change touches*" in crafter
    assert flat(BUILDER_LEAD).startswith("**Break each seam the change touches")


def test_the_seams_have_one_list_in_a_row_of_the_verify_skill():
    row = seam_row()
    assert row, "`skills/verify/SKILL.md` has no row for a seam the change touches"
    for fact in (
        "a call that wires in a unit the change moves out of a module it splits",
        "a behaviour a case held that the change removes, moves or narrows",
        "A break of the seam that a case left after the change fails",
        "a case that holds only the extracted unit does not hold the call",
        "leaves the seam unheld",
        "whether or not a case at the base failed on the same break",
        "No party breaks a seam at the base to decide whether a case is owed.",
    ):
        assert fact in row, f"the seams' row lost {fact!r}"
    for rel in (IMPLEMENT, CRAFTER):
        assert "wires in a unit" not in flat(read(*rel)), (
            f"{'/'.join(rel)} restates the seams' list"
        )


def test_a_rename_with_repointed_cases_touches_no_seam():
    """S4: the *Names or places only* row owes no `agentic mutate` run only
    where the move touches no seam, and a case re-pointed to the new name with
    its assertions unchanged touches none."""
    renamed = names_or_places_row()
    assert (
        "no `agentic mutate` run where the move touches no seam of the next row"
        in renamed
    )
    assert (
        "A case only re-pointed to the new name or path, with its assertions "
        "unchanged, touches no seam."
    ) in renamed


def test_the_reviews_regression_test_row_owes_a_move_no_run_only_where_it_touches_no_seam():
    """#1926, round 1 finding 1: the proofer reads this row to judge whether a
    test is missing, so it says what the *Names or places only* row says."""
    row = next(
        flat(r)
        for r in read("skills", "code-review", "SKILL.md").splitlines()
        if r.startswith("| Regression test")
    )
    assert (
        "a rename or a move that touches no seam that section's seams row names "
        "owes no case written new and no mutation run"
    ) in row
