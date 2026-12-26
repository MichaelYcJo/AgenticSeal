"""The statement of a case that drives a window or a process it does not own
(#2181). The builder states in its record what each act and read of such a case
waits for and names each other changed test file, and a round answers the same
from its own reading. Each case reads the texts that ask for it, since a party
reads the line and no script does.
"""

import os

from conftest import flattened as flat
from conftest import read, section

# No TARGET: its cases hold one rule across templates, skills, a definition and policy documents.

LABEL = "Cases that drive another program:"
CASE_FILE = os.path.join("skills", "code-review", "when-a-case-acts.md")
PHASE_TEMPLATE = os.path.join("templates", "records", "sdd-phase.md")
ROUND_TEMPLATE = os.path.join("templates", "records", "sdd-round.md")
GAPS_TEMPLATE = os.path.join("templates", "records", "sdd-gaps.md")
CONFIG = os.path.join("templates", "setup", "config.md")
IMPLEMENT = os.path.join("skills", "implement", "SKILL.md")
FIX_PASS = os.path.join("skills", "implement", "fix-pass.md")
REVIEW = os.path.join("skills", "code-review", "SKILL.md")
ORCHESTRATION = os.path.join("skills", "code-review", "orchestration.md")
PROOFER = os.path.join("agents", "proofer.md")


def statement_section():
    return flat(section(read(CASE_FILE), "## The statement of a case"))


def paragraph(path, lead):
    """The one paragraph of PATH that opens with LEAD, on one line."""
    found = [
        flat(p)
        for p in read(path).split("\n\n")
        if flat(p).lstrip("*").startswith(lead)
    ]
    assert len(found) == 1, f"{path} holds {len(found)} paragraphs opening {lead!r}"
    return found[0]


def line(path, heading):
    """The one line of the section HEADING of PATH that opens with LABEL."""
    found = [
        each
        for each in section(read(path), heading).split("\n")
        if each.startswith(LABEL)
    ]
    assert len(found) == 1, f"{path} {heading} holds {len(found)} lines {LABEL!r}"
    return found[0]


def holds(text, where, *facts):
    for fact in facts:
        assert fact in text, f"{where} does not say {fact!r}"


def test_the_phase_template_ends_what_the_phase_found_with_the_statement():
    """A1 and A2. The line is the section's last paragraph and names the two
    forms, so a phase with no case of the class needs no other file."""
    found = section(read(PHASE_TEMPLATE), "## What this phase found")
    last = found.rstrip().split("\n\n")[-1]
    assert last == line(PHASE_TEMPLATE, "## What this phase found")
    holds(
        last,
        PHASE_TEMPLATE,
        "`none`, where the phase added or changed no test file",
        "one list item for each added or changed case",
        "`skills/code-review/when-a-case-acts.md` *The statement of a case*",
        "`none in` followed by each other such file",
    )


def test_the_round_template_asks_for_the_statement_between_its_two_lines():
    """A3 and A4. H2: a paragraph of `## Confirmations` between the
    `What matched:` line and the `One subject:` line."""
    confirmations = section(read(ROUND_TEMPLATE), "## Confirmations")
    paragraphs = [p for p in confirmations.split("\n\n") if p.strip()]
    opening = [p.split(":", 1)[0] for p in paragraphs]
    at = opening.index(LABEL[:-1])
    assert opening[at - 1 : at + 2] == ["What matched", LABEL[:-1], "One subject"]
    holds(
        line(ROUND_TEMPLATE, "## Confirmations"),
        ROUND_TEMPLATE,
        "`none`, where the diff adds or changes no test file or test helper",
        "read whole at the target",
        "named after `none in`",
    )


def test_the_section_says_which_case_is_changed_and_that_it_is_read_whole():
    """A1 and A5, *Scope* item 2 and D5."""
    text = statement_section()
    holds(
        text,
        CASE_FILE,
        "its title or one assertion alone among them",
        "only a rename or a move is not changed",
        "a changed helper that sends an act or holds a wait is an item of its own",
        "from the case's first line to its last",
        "the act that comes too early can stand outside them",
    )


def test_the_section_gives_the_form_of_an_item_and_of_the_files_without_one():
    """A1, A2 and A10, H3. A file without a case of the class is named also
    where the statement holds items for other files."""
    text = statement_section()
    holds(
        text,
        CASE_FILE,
        "stands on <the state>, shown reached by <the wait, at its line>",
        "`shown reached by nothing: finding <n>`",
        "`` none in `<path>`: <what its changed cases drive, in a few words> ``",
        "the files parted by `;`",
        "also where the statement holds items for other files",
        "A bare `none` stands only where the statement answers for no test file.",
        "stay as spelt in every record language",
        "the builder writes the wait into the case first",
    )


def test_the_round_reaches_its_own_statement_and_a_missing_line_is_no_finding():
    """A3 and A9. A record of an earlier release holds no line, and the round
    opens no finding and no nit for it."""
    holds(
        statement_section(),
        CASE_FILE,
        "A round reaches its own statement from the cases, and never from the builder's.",
        "at step 4 of `agents/proofer.md` *Order of work*",
        "a proofer resumed for a verifying round where it reads the fix diff",
        "before it opens a phase record at this target",
        "compares the builder's with its own at step 5",
        "read the fix pass's line",
        "takes each such line as a claim",
        "as in a record of an earlier release",
        "is no finding and no nit",
    )


def test_the_round_delays_the_program_only_where_reading_does_not_show_the_wait():
    """A6, *Scope* item 3."""
    holds(
        statement_section(),
        CASE_FILE,
        "runs the case in its clone with that state reached late",
        "into the clone's copy of the program",
        "shorter than the harness's own bound",
        "the finding's `executed` evidence",
        "the run shows that the state came after the delay",
        "the reading decides, and the finding's evidence is `read`",
        "An act or read whose wait the reading shows is not run.",
        "a row of the round record's `## Probes`",
    )


def test_the_builders_rule_asks_for_the_statement():
    """A1 and A2, *Scope* item 4: the rule, and the phase record's paragraph
    that names the line."""
    holds(
        paragraph(IMPLEMENT, "A case that drives a window or a process waits"),
        IMPLEMENT,
        "edits only the title or one assertion is a changed case too",
        "reads it whole",
        f"`{LABEL}`",
        "a bare `none` where there is none",
        "`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*",
    )
    record = paragraph(IMPLEMENT, "`trail/phases/phase-N.md` holds one section")
    holds(record, IMPLEMENT, f"`{LABEL}`", "for the round", "beside that line")


def test_a_fix_pass_puts_the_statement_in_its_account():
    """A7."""
    holds(
        flat(section(read(FIX_PASS), "## A fix covers the class, not the coordinate")),
        FIX_PASS,
        "A fix pass that adds or changes a test file writes the line",
        "in the `answer:` of the close block",
        "`none in` included",
        "`gaps.md` `## Not done`",
        "A fix pass that adds or changes no test file writes nothing.",
    )


def test_the_memo_and_the_untranslated_list_name_the_statement():
    """A7 and H3, *Scope* item 5: the closing memo gives the line a place, and
    the list of what stays English holds its words."""
    puts = "`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*"
    memo = "### 4. The closing memo holds only what the diff cannot show"
    for path, heading, *facts in (
        (GAPS_TEMPLATE, "## Not done", f"the line `{LABEL}` where {puts}"),
        (IMPLEMENT, memo, f"`{LABEL}` stands here where {puts}"),
        (CONFIG, "## What no key governs", f"`{LABEL}`", "`none` and `none in`"),
    ):
        holds(flat(section(read(path), heading)), path, *facts)


def test_the_proofer_and_the_review_skill_name_the_rounds_line():
    """A3 and A5: step 4 asks for the case read whole at the target and the
    line, and *The record* lists the line beside the blocks."""
    order = section(read(PROOFER), "## Order of work")
    step_4 = flat(
        order[order.index("4. Review the target") : order.index("5. Then read")]
    )
    holds(
        step_4,
        PROOFER,
        f"`{LABEL}`",
        "each test file the diff adds or changes",
        "read whole at the target",
        "Draft that answer, a `none in` or a bare `none` included, at this step",
        "from the cases, before you open at this target a record of step 5",
        "the record of the round before excepted",
    )
    holds(
        flat(section(read(REVIEW), "## The record")),
        REVIEW,
        f"holds the line `{LABEL}`",
        "a bare `none` included",
    )


def test_the_orchestrator_sends_back_a_record_that_does_not_answer():
    """A8 and A10, *Scope* item 7: the three cases, both diff commands, one
    question, and it comes before the rule on nits."""
    text = read(ORCHESTRATION)
    lead = "A round record that does not answer for the cases"
    holds(
        paragraph(ORCHESTRATION, lead),
        ORCHESTRATION,
        "Before it routes a finding or commits the record",
        "`git diff --name-only --diff-filter=d <base>...<target>`",
        "`git diff --name-only --diff-filter=d <a>..<b>`",
        "the record holds no such line",
        "no item for a case the builder's statement names",
        "leaves out a test file of the list",
        "asks once",
    )
    assert text.index(lead) < text.index("**A nit obtains no fix pass")


def test_the_policy_root_states_the_three_rules():
    """The rows of the frame's `## Rule changes`."""
    for path, facts in (
        (
            os.path.join("docs", "running", "the-agent-set.md"),
            ("The builder states in its phase record", "(#2181)"),
        ),
        (
            os.path.join("docs", "forms", "the-round-record.md"),
            (
                "Every round record holds `## Confirmations`",
                "`chain_check.py` still accepts a record without the section",
            ),
        ),
        (
            os.path.join("docs", "layout", "the-record-layout.md"),
            (
                "The round and the orchestrator read its",
                "reads the round record's line of the same label",
            ),
        ),
    ):
        holds(flat(read(path)), path, *facts)
