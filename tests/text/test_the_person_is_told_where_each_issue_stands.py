"""What the person is told during a run has one home, and each text that
reports to the person cites it (#1869).

The home is `skills/implement/reports-and-lessons.md` *Orchestrator: what the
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

# No TARGET: its cases hold one section of `skills/implement/reports-and-lessons.md` and the openings of three files that cite it.

HOME_FILE = "skills/implement/reports-and-lessons.md"
# The order of the parties, and the opening that lists what each file cut from
# it holds.
ORDER_FILE = "skills/implement/orchestration.md"
HOME = "## Orchestrator: what the person is told during a run"
CITATION = (
    "`skills/implement/reports-and-lessons.md` *Orchestrator: what the person is told "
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
    "trying the change as it will be used",
    "fixing what that try found",
    "getting ready for the final check",
    "fixing what the full test run found",
    "fixing what the final check found",
    "fixing what the pull request's checks found",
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
    "a run on the real path",
    "an agent's name",
]

# The patterns an example must not hold: a record's file name, a row or item
# number, a field, a verdict, severity or close word, a check, a name of the
# plugin's for a record or an act, and an agent's name.
LEAKS = [
    # a record's file name or path
    r"\.(?:md|json|py|txt|toml|ya?ml)\b",
    r"\b(?:skills|agentory|docs|templates|tests|agents|hooks|lib)/",
    # a record's field, cell or section name
    r"\bverdict\b",
    r"\btarget:",
    r"\bstatus\b",
    r"\bjudgments of the run\b",
    r"\bwho must answer\b",
    r"\bverified by\b",
    r"\bnot (?:verified|done)\b",
    r"\bwhat this phase found\b",
    r"\balternatives considered\b",
    # a record's row, item or finding number
    r"\b[A-Z]\d+\b",
    r"\bfindings?\b",
    r"\b(?:row|item) #?\d",
    # a verdict, severity or close word
    r"\bcleared\b",
    r"\bwithheld\b",
    r"\bundecided\b",
    r"\bmust\b",
    r"\bshould\b",
    r"\bfixed\b",
    r"\bdeferred\b",
    r"\brejected\b",
    r"\bunverified\b",
    r"\bnits?\b",
    # a check, its arm or its script
    r"\bchain_check",
    r"\brecords arm\b",
    r"\bgate\b",
    r"\bpreflight\b",
    r"\bdry run\b",
    r"\bscript\b",
    r"\bcensus\b",
    # the plugin's names for its records' kinds and acts
    r"\bfolds?\b",
    r"\breframe",
    r"\bclose blocks?\b",
    r"\brun on the real path\b",
    r"\bround\b",
    r"\bphase\b",
    r"\binspection\b",
    r"\bbroad run\b",
    r"\bframe\b",
    r"\bhandover\b",
    r"\bsettle\b",
    r"\bclosing memo\b",
    r"\bdrain\b",
    r"\bkeep file\b",
    # an agent's name
    r"\b(?:framer|crafter|proofer|inspector|orchestrator|builder)\b",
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
    head = flattened(
        opening_of(read(ORDER_FILE), "# implement, the orchestrator's half")
    )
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
    text = read(ORDER_FILE)
    ticket = flattened(section(text, "## Orchestrator: the order inside a ticket"))
    assert (
        "**Where a work item stands is read from `plan.md`'s Status column," in ticket
    )
    agentic = flattened(
        section(read("skills/implement/agentic-route.md"), "## Under agentic")
    )
    assert (
        "**After the batch, no question for the person holds an `agentic` run.**"
        in agentic
    )
    line = paragraph(home(), "**A status line holds four things")
    # By its opening words: the lead whole is a run of 15 words that the
    # paste check would count as a copy across the two files.
    assert "**Where a work item stands**" in line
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
    # Its step in progress is a row of the table, the repair after the
    # final check.
    assert "fixing what the final check found" in shown
    assert not leaks(shown), leaks(shown)
    # The example ends on a status line, after the report, of the form the
    # home states.
    status = flattened(shown.split("\n\n")[-1])
    assert status.startswith("#1869,"), status
    assert "waiting on you" in status, status


# One sentence for each pattern of LEAKS, by the kind of word the home leaves
# out, so a pattern dropped or broken leaves its sentence unrefused. Each kind
# is an open set of words, so the patterns reach the kind by the words the
# home and its table name and are a sample of it.
BAD = {
    "a file name or path": [
        "See inspection.md for it.",
        "See the config.json key.",
        "See check.py for it.",
        "See skills/verify for it.",
    ],
    "a field, cell or section name": [
        "The verdict is in.",
        "The record's target: line moved.",
        "The Status cell is empty.",
        "A row of Judgments of the run says so.",
        "The Who must answer cell names you.",
        "The Verified by cell names it.",
        "Not verified lists it.",
        "What this phase found lists it.",
        "Alternatives considered lists it.",
    ],
    "a row, item or finding number": [
        "Row Q1 is open.",
        "The first finding names it.",
        "Item 3 names it.",
    ],
    "a verdict, severity or close word": [
        "It is cleared.",
        "It was withheld.",
        "It is undecided.",
        "It must hold.",
        "It should hold.",
        "It is fixed.",
        "It is deferred.",
        "It was rejected.",
        "It is unverified.",
        "That is a nit.",
    ],
    "a check, its arm or its script": [
        "chain_check refused it.",
        "The records arm refused it.",
        "The gate refused it.",
        "The preflight refused it.",
        "The dry run refused it.",
        "The script refused it.",
        "The census refused it.",
    ],
    "the plugin's names for its records' kinds and acts": [
        "A fold took it in.",
        "The plan was reframed.",
        "A close block answers it.",
        "A run on the real path found it.",
        "Round 2 found it.",
        "Phase 1 built it.",
        "The inspection held it back.",
        "The broad run failed.",
        "The frame says so.",
        "The handover differs.",
        "The settle removes it.",
        "The closing memo lists it.",
        "The drain wrote it.",
        "The keep file lists it.",
    ],
    "an agent's name": [
        "The crafter built it.",
        "The inspector read it.",
        "The builder wrote it.",
    ],
}
BAD_SENTENCES = [b for kind in BAD.values() for b in kind]


@pytest.mark.parametrize("sentence", BAD_SENTENCES)
def test_a_sentence_with_a_word_left_out_is_refused(sentence):
    """The check that reads the example refuses each kind of word it is
    written against, so a clean example is no pass of an empty list."""
    assert leaks(sentence), sentence


@pytest.mark.parametrize("pattern", LEAKS)
def test_each_pattern_of_the_words_left_out_has_a_sentence(pattern):
    """A pattern no sentence reaches could be broken with nothing noticing."""
    assert any(re.search(pattern, b, flags=re.I) for b in BAD_SENTENCES), pattern


def test_the_words_of_the_table_pass_the_check():
    """The words the home gives each step are no word it leaves out."""
    rows = [
        [c.strip() for c in line.strip().strip("|").split("|")]
        for line in home().splitlines()
        if line.startswith("|") and not line.startswith("|---")
    ]
    words = [row[1] for row in rows[1:]]
    assert len(words) >= len(STEP_WORDS)
    for word in words:
        assert not leaks(word), (word, leaks(word))


@pytest.mark.parametrize(("path", "title"), CITING)
def test_each_text_that_reports_to_the_person_cites_the_home(path, title):
    """S7 and Scope item 3 of #1869."""
    head = flattened(opening_of(read(path), title))
    assert CITATION in head, path
