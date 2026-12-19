"""The closing memo's form states the openings of the `Who must answer` cell
as `lib/answerer.py` reads them (#2050, `frame/design.md` S12): the form's
home, `skills/implement/SKILL.md` *4. The closing memo holds only what the
diff cannot show*, spells each opening, and the template's placeholder for
the cell cites that section. The parties' texts that tell a party what to
write in the cell or how to read an open row name the openings as the
module spells them (S13, *Scope* items 6 to 8); the inspector's step 4 is
`tests/behaviour/test_the_inspector_inspects.py`'s."""

import os
import re

import pytest
from conftest import ROOT, load_lib_module

# No TARGET: its cases hold the text of skills/implement/SKILL.md, of templates/records/sdd-gaps.md and of the builder's, the orchestrator's and the round's texts against the openings lib/answerer.py reads.

ANSWERER = load_lib_module("answerer.py", "answerer_for_the_form")
HEADING = "### 4. The closing memo holds only what the diff cannot show"


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
        return handle.read()


def section():
    """The text of the form's home, from its heading to the next heading of
    its level."""
    text = read("skills", "implement", "SKILL.md")
    start = text.index(HEADING + "\n")
    end = text.find("\n### ", start + len(HEADING))
    return text[start : end if end != -1 else len(text)]


def test_the_forms_home_spells_each_opening_the_module_reads():
    """S12: each opening stands in the section as a code span, in double
    backticks where it holds one, and the module's sentence names that
    section by its heading."""
    home = section()
    for opening in ANSWERER.OPENINGS:
        span = f"`` {opening} ``" if "`" in opening else f"`{opening}`"
        assert f"- {span}: " in home, opening
    assert HEADING[len("### ") :] in ANSWERER.SECTION


def test_the_templates_placeholder_cites_the_forms_home():
    """S12: the second cell of the template's row cites the section, and
    stays a placeholder the memo's reader refuses."""
    template = read("templates", "records", "sdd-gaps.md")
    row = next(line for line in template.splitlines() if line.startswith("| <what"))
    cell = row.strip().strip("|").split(" | ")[1].strip()
    assert re.fullmatch(r"<[^>]*>", cell), cell
    assert f"*{HEADING[len('### ') :]}*" in cell, cell
    assert "`skills/implement/SKILL.md`" in cell, cell


# Each text that tells a party what to write in the cell or how to read an
# open row: its file, the words that open and close the passage, and the
# openings the passage names, as `frame/design.md` *Scope* items 6 to 8 give
# them.
PARTIES = (
    # Item 6: the builder writes each kind's opening.
    (
        ("agents", "crafter.md"),
        "7. Run the set the *Phase boundary* row",
        "8. Close the phase",
        ANSWERER.OPENINGS,
    ),
    (
        ("skills", "implement", "fix-pass.md"),
        "Where a cell gives the run of such a promise",
        "After the narrow set and before it hands back",
        ANSWERER.OPENINGS,
    ),
    # Item 7: the orchestrator closes the rows spelt `before the preflight`,
    # and respells one only with what the kind owes.
    (
        ("skills", "implement", "before-the-preflight.md"),
        "## Orchestrator: the runs on the real path",
        "## Orchestrator: drain the rows",
        ANSWERER.OPENINGS,
    ),
    (
        ("skills", "code-review", "gate-to-pull-request.md"),
        "Each row the command prints as open",
        "The command decides nothing",
        (ANSWERER.BEFORE, ANSWERER.BROAD_RUN, ANSWERER.CHECKS),
    ),
    (
        ("skills", "code-review", "gate-to-pull-request.md"),
        "**The preflight is the orchestrator's, and it is not the broad gate.**",
        "On any other refusal",
        (ANSWERER.BEFORE,),
    ),
    # Item 8: the round reads the promise's row by its opening.
    (
        ("skills", "code-review", "SKILL.md"),
        "**A promise is read four ways.**",
        "**A handover and a fixed decision",
        (ANSWERER.BEFORE, ANSWERER.PERSON, ANSWERER.LATER_ACT),
    ),
)


@pytest.mark.parametrize(
    "parts, start, end, openings",
    PARTIES,
    ids=[f"{'/'.join(p[0])}:{p[1][:24]}" for p in PARTIES],
)
def test_each_partys_text_names_the_openings_it_writes_or_reads(
    parts, start, end, openings
):
    """S13: the passage cites the form's home and spells each opening its
    party writes or reads as the module spells it, in double backticks
    where the opening holds one."""
    text = " ".join(read(*parts).split())
    head = text.index(start)
    passage = text[head : text.index(end, head)]
    assert ANSWERER.SECTION in passage, f"{start!r} does not cite the form's home"
    for opening in openings:
        span = f"`` {opening} ``" if "`" in opening else f"`{opening}`"
        assert span in passage, f"{start!r} does not spell {span}"
