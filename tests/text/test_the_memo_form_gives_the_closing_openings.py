"""The closing memo's form states the openings of the `closure:` value of a
closed row as `lib/closed_row.py` reads them (#2053, `frame/design.md` S14):
the form's home, the paragraph of `skills/implement/SKILL.md` *4. The
closing memo holds only what the diff cannot show* that opens with `LEAD`,
spells each opening, and each example of a closed row in the section holds
one. The texts that tell another party what the arm reads of a closed row
cite the home, and the orchestrator's rule takes a run's row through
`agentic close-row`; the inspector's step 4 is
`tests/behaviour/test_the_inspector_inspects.py`'s."""

import re

from conftest import load_lib_module, read

# No TARGET: its cases hold the text of skills/implement/SKILL.md and of the texts that cite it against the openings lib/closed_row.py reads.

CLOSED = load_lib_module("closed_row.py", "closed_row_for_the_form")
HEADING = "### 4. The closing memo holds only what the diff cannot show"
LEAD = "**A closed row's `closure:` line names exactly what closed the item.**"
# A value for each hole of an opening, of the shape the hole reads.
FILLED = {"<command>": "bin/test x.py -q", "<commit>": "abc1234", "<path>": "a/b.md"}


def section():
    """The text of the memo's section, from its heading to the next heading
    of its level or the file's end."""
    text = read("skills", "implement", "SKILL.md")
    head = text.index(HEADING + "\n")
    tail = text.find("\n### ", head + len(HEADING))
    return text[head:] if tail == -1 else text[head:tail]


def home():
    """The section's text from `LEAD` to its end."""
    text = section()
    return text[text.index(LEAD) :]


def test_the_homes_openings_are_the_ones_the_module_reads():
    """S14: each bullet of the home that opens with a code span is an
    opening; filled in with a value for each hole, the module reads it as
    that opening, and the home spells every opening the module reads. The
    module's sentence names the home by its lead."""
    spans = re.findall(r"^- `` (.+?) ``: ", home(), re.MULTILINE)
    assert sorted(spans) == sorted(CLOSED.OPENINGS), spans
    for opening in spans:
        cell = opening
        for hole, value in FILLED.items():
            cell = cell.replace(hole, value)
        found = CLOSED.read(cell + ": the writer's words")
        assert found is not None and found.opening == opening, (opening, found)
    assert f"*{LEAD.strip('*').rstrip('.')}*" in CLOSED.SECTION


def test_each_closed_row_the_section_shows_holds_an_opening():
    """S14: the example blocks of closed rows in the section, the one under
    the sentence that closes a row among them, each open their `closure:`
    value with an opening the module reads."""
    closures = re.findall(r"^closure: (.+)$", section(), re.MULTILINE)
    for value in closures:
        assert CLOSED.read(value) is not None, value
    assert len(closures) >= 2, closures


def test_the_home_says_what_the_arm_reads_and_what_stays_a_readers():
    """S14, *Scope* item 4: the home says the arm reads each closed row's
    `closure:` value through the module and nothing after the colon, that the
    readers of the memo do not read the opening, and that what the line claims
    stays a reader's; it no longer says no check judges the line."""
    text = " ".join(home().split())
    for said in (
        "reads the `closure:` value of each closed row through `lib/closed_row.py`",
        "It reads nothing after the colon.",
        "and none of them reads the opening",
        "whether the line says more than its run or its record showed, stay a reader's",
        "A row the settling session closes takes no opening",
    ):
        assert said in text, said
    assert "No check judges the line" not in text
    memo = " ".join(section().split())
    assert (
        "A closed row's `closure:` value takes none of the openings of those kinds: "
        f"it opens with one of the openings the paragraph below that opens {LEAD} gives"
    ) in memo


# The usage `agentic close-row` states in its own docstring, which the
# orchestrator's rule spells as the command it takes a run through.
USAGE = (
    "agentic close-row <item> --row <text> [--scratch <directory>] -- "
    "<command> [<argument> ...]"
)


def test_the_orchestrator_closes_a_runs_row_through_the_command():
    """S14, *Scope* items 4 and 6: the opening `ran` names `agentic
    close-row` as its writer; the orchestrator's rule takes each run it
    closes a row on through the command, in the usage the command states,
    and writes no opening by hand: a run taken before closes through
    `--taken-at` and a record through `--record` (#2065, H4); a dispatched
    run's row closes through the command on the command that read the run."""
    words = " ".join
    bullet = words(home().split())
    assert (
        "The party that closes the row on the run writes it, through `agentic close-row`"
        in bullet
    )
    rule = words(read("skills", "implement", "before-the-preflight.md").split())
    assert (
        f"The orchestrator takes each run it closes a row on through `{USAGE}`" in rule
    )
    assert "It writes an opening by hand" not in rule
    assert (
        "Two forms run nothing and write the opening with no hand: `agentic "
        "close-row <item> --row <text> --record <path> [--words <text>]`, on a "
        "record of the work item that holds what closed the item, and `agentic "
        "close-row <item> --row <text> --taken-at <commit> [--scratch "
        "<directory>] [--words <text>] -- <command> [<argument> ...]`, for a run "
        "taken before"
    ) in rule
    assert "--row <text> --record <path>`, which runs nothing" in bullet
    assert "--row <text> --taken-at <commit> -- <command>" in bullet
    command = read("skills", "implement", "scripts", "close_row.py")
    assert f"  {USAGE}\n" in command
    dispatched = words(read("skills", "code-review", "dispatch-and-opening.md").split())
    assert (
        "each `gaps.md` row the run answered closes through `agentic close-row` "
        "on the command that read the run's result"
    ) in dispatched
    assert "closes, naming the run," not in dispatched
