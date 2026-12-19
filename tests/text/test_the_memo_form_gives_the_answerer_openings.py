"""The closing memo's form states the openings of the `Who must answer` cell
as `lib/answerer.py` reads them (#2050, `frame/design.md` S12): the form's
home, `skills/implement/SKILL.md` *4. The closing memo holds only what the
diff cannot show*, spells each opening, and the template's placeholder for
the cell cites that section."""

import os
import re

from conftest import ROOT, load_lib_module

# No TARGET: its cases hold the text of skills/implement/SKILL.md and of templates/records/sdd-gaps.md against the openings lib/answerer.py reads.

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
