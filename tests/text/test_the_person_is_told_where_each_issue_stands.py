"""What the person is told during a run has one home, and each text that
reports to the person cites it (#1869).

The home is `skills/implement/orchestration.md` *Orchestrator: what the
person is told during a run*. The cases read the tree: the home and each of
its parts, the example holding none of the words the home leaves out, and the
sentence each other text of the orchestrator's carries to cite the home. A
report an orchestrator writes against the text is read in a run on the real
path, which no case here takes.
"""

import re

import pytest
from conftest import flattened, read, section
from conftest import opening as opening_of

# No TARGET: its cases hold one section of `skills/implement/orchestration.md` and the openings of three files that cite it.

HOME_FILE = "skills/implement/orchestration.md"
HOME = "## Orchestrator: what the person is told during a run"
CITATION = (
    "`skills/implement/orchestration.md` *Orchestrator: what the person is told "
    "during a run*"
)

# The files that report to the person during a run, each with the heading its
# opening stands under (frame/design.md *Scope* item 3).
CITING = [
    ("skills/code-review/orchestration.md", "# code-review, the orchestrator's half"),
    (
        "skills/code-review/gate-to-pull-request.md",
        "# code-review, from the preflight to the open pull request",
    ),
    ("skills/verify/orchestration.md", "# verify, the orchestrator's half"),
]

# The words the home gives each step of a run (the table of the home).
STEP_WORDS = [
    "deciding how the issue is run",
    "planning",
    "revising the plan",
    "building, part N of M",
    "review N",
    "fixing what review N found",
    "the full test run",
    "the final check",
    "opening the pull request",
    "the pull request's checks",
    "bringing in the release branch's newer changes",
    "merging into the release branch",
]

# The words a report leaves out, as the home spells each in its paragraph.
LEFT_OUT_AS_SPELT = [
    "`Verdict`",
    "`target:`",
    "`Status`",
    "*Judgments of the run*",
    "`Q1`",
    "`H2`",
    "`cleared`",
    "`withheld`",
    "`undecided`",
    "`must`",
    "`should`",
    "`fixed`",
    "`deferred`",
    "`chain_check.py`",
    "the records arm",
    "a fold",
    "a close block",
    "a correction row",
    "a run on the real path",
    "an agent's name",
]

# The patterns an example must not hold: a record's file name, a row or item
# number, a field, a verdict, severity or close word, a check, a name of the
# plugin's for a record or an act, and an agent's name.
LEAKS = [
    r"\.md\b",
    r"\b[A-Z]\d+\b",
    r"\bverdict\b",
    r"\btarget:",
    r"\bstatus\b",
    r"\bjudgments of the run\b",
    r"\bcleared\b",
    r"\bwithheld\b",
    r"\bundecided\b",
    r"\bmust\b",
    r"\bshould\b",
    r"\bfixed\b",
    r"\bdeferred\b",
    r"\bchain_check",
    r"\brecords arm\b",
    r"\bfolds?\b",
    r"\bclose blocks?\b",
    r"\bcorrection rows?\b",
    r"\brun on the real path\b",
    r"\b(?:framer|crafter|proofer|inspector|orchestrator)\b",
]


def home():
    return section(read(HOME_FILE), HOME)


def paragraph(body, opening):
    """The paragraph of BODY, a fenced block left out, that starts with
    OPENING, as one line."""
    unfenced = re.sub(r"```.*?```", "", body, flags=re.S)
    found = [p for p in unfenced.split("\n\n") if flattened(p).startswith(opening)]
    assert len(found) == 1, f"{len(found)} paragraphs open {opening!r}"
    return flattened(found[0])


def example(body):
    """The fenced block of the home's example paragraph."""
    blocks = re.findall(r"```\n(.*?)```", body, flags=re.S)
    assert len(blocks) == 1, f"the home holds {len(blocks)} fenced blocks"
    return blocks[0]


def leaks(text):
    """The patterns of LEAKS that TEXT holds, case folded."""
    return [p for p in LEAKS if re.search(p, text, flags=re.I)]


def test_the_home_stands_once_and_the_file_opening_names_it():
    """Scope items 1 and 2 of #1869."""
    text = read(HOME_FILE)
    assert text.count(HOME + "\n") == 1
    head = flattened(opening_of(text, "# implement, the orchestrator's half"))
    assert "what the person is told during a run" in head, (
        "the opening of the file lists what the file holds, and leaves the home out"
    )


def test_every_reply_ends_with_a_line_for_each_issue():
    """S1 of #1869, H2 part 1."""
    first = paragraph(home(), "**Every reply of a run ends with")
    assert "one status line for each issue of the request" in first
    assert "under `agentic` and under `manual` alike" in first
    for end in ("its pull request has merged", "handed over to the person", "stopped"):
        assert end in first, end


def test_a_status_line_holds_four_things_in_order():
    """S1, S4 and S6 of #1869, H2 part 2."""
    line = paragraph(home(), "**A status line holds four things, in this order:**")
    ordered = [
        "the issue's number and a few words of what it asks",
        "the step that ended last",
        "the step in progress, or that none is",
        "what waits on the person, or that nothing does",
    ]
    places = [line.index(part) for part in ordered]
    assert places == sorted(places)
    # A session that takes a run over reads where each work item stands.
    assert "reads its lines from where each work item stands" in line
    # What waits on the person is cited, not listed again.
    assert "cited here and not listed again" in line
    assert "overturn" in line


def test_the_status_line_cites_paragraphs_that_stand_where_it_says():
    """The two paragraphs the status line cites stand in the sections it
    names, with the opening it quotes."""
    text = read(HOME_FILE)
    ticket = flattened(section(text, "## Orchestrator: the order inside a ticket"))
    assert (
        "**Where a work item stands is read from `plan.md`'s Status column," in ticket
    )
    agentic = flattened(section(text, "### Under agentic"))
    assert (
        "**After the batch, no question for the person holds an `agentic` run.**"
        in agentic
    )
    line = paragraph(home(), "**A status line holds four things")
    assert "**Where a work item stands is read from `plan.md`'s Status column," in line
    assert (
        "**After the batch, no question for the person holds an `agentic` run.**"
        in line
    )


@pytest.mark.parametrize("words", STEP_WORDS)
def test_each_step_has_its_words_in_the_table(words):
    """S1 of #1869, H2 part 3."""
    table = paragraph(home(), "**The words for the steps** are these")
    rows = [
        flattened(line)
        for line in home().splitlines()
        if line.startswith("|") and not line.startswith("|---")
    ]
    assert any(row.endswith(f"| {words} |") for row in rows), words
    assert "no other name" in table


@pytest.mark.parametrize("spelt", LEFT_OUT_AS_SPELT)
def test_each_kind_of_word_a_report_leaves_out_is_named(spelt):
    """S2 of #1869, H2 part 4."""
    left = paragraph(home(), "**The words a report leaves out**")
    assert spelt in left, spelt


def test_the_words_left_out_apply_the_rule_that_stands_in_the_style_section():
    """H2 part 4 cites the section of the writing style and does not restate it."""
    left = paragraph(home(), "**The words a report leaves out**")
    assert (
        "`skills/writing-style/outside-the-review.md` *사용자와의 대화에만 해당하는 것*"
        in left
    )
    assert "## 사용자와의 대화에만 해당하는 것\n" in read(
        "skills/writing-style/outside-the-review.md"
    )


def test_a_failed_step_is_said_once_for_the_step():
    """S3 of #1869, H2 part 5."""
    failed = paragraph(home(), "**A step that failed is said once for the step")
    assert "never once for each finding" in failed
    for step in (
        "a review that found something to fix",
        "a full test run that failed",
        "a final check that held the work back or could not decide",
        "a pull request check that failed",
        "a merge that was refused",
    ):
        assert step in failed, step
    assert "what failed, in terms of what the change does or gets wrong" in failed
    assert "what comes next and who takes it" in failed


def test_a_quoted_line_follows_a_plain_sentence_and_leaves_the_status_lines():
    """S5 of #1869, H2 part 6."""
    quoted = paragraph(home(), "**A quoted line follows one plain sentence.**")
    assert "says what the line means" in quoted
    assert "outside the status lines" in quoted


def test_the_example_holds_none_of_the_words_the_home_leaves_out():
    """S2 of #1869, H2 part 7: the second done-when line."""
    body = home()
    shown = example(body)
    assert "final check held the work back" in shown
    assert not leaks(shown), leaks(shown)
    # The example ends on a status line, after the report, of the form the
    # home states.
    status = flattened(shown.split("\n\n")[-1])
    assert status.startswith("#1869,"), status
    assert "waiting on you" in status, status


# One sentence for each pattern of LEAKS, so a pattern dropped or broken
# leaves its sentence unrefused.
BAD = [
    "See inspection.md for it.",
    "Row Q1 is open.",
    "The verdict is in.",
    "The record's target: line moved.",
    "The Status cell is empty.",
    "A row of Judgments of the run says so.",
    "It is cleared.",
    "It was withheld.",
    "It is undecided.",
    "It must hold.",
    "It should hold.",
    "It is fixed.",
    "It is deferred.",
    "chain_check refused it.",
    "The records arm refused it.",
    "A fold took it in.",
    "A close block answers it.",
    "A correction row says so.",
    "A run on the real path found it.",
    "The crafter built it.",
]


@pytest.mark.parametrize("pattern", LEAKS)
def test_each_pattern_of_the_words_left_out_refuses_a_sentence(pattern):
    """The check that reads the example refuses each kind of word it is
    written against, so a clean example is no pass of an empty list."""
    refused = [b for b in BAD if re.search(pattern, b, flags=re.I)]
    assert refused, pattern
    assert all(leaks(b) for b in refused)


@pytest.mark.parametrize(("path", "title"), CITING)
def test_each_text_that_reports_to_the_person_cites_the_home(path, title):
    """S7 and Scope item 3 of #1869."""
    head = flattened(opening_of(read(path), title))
    assert CITATION in head, path
