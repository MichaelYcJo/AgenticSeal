"""A builder batches the mutants of one file in one `agentic mutate` call.

The rule stands in `skills/implement/SKILL.md` *2. Implement test-first, and
let each rule name its test*, and `agents/crafter.md` step 6 cites it by the
start of its bold lead. The command already takes `--replace` more than once
(`skills/verify/agentic-mutate.md`), so the rule is the one sentence that
decided how many calls a builder makes for one file.

The cases read the rule's lead, the batch it asks, its example with more
than one `--replace` pair, and the crafter's citation of the lead's start.
`skills/verify/agentic-mutate.md` asks no command for each break above the
batch it states (#1751, row A4).
"""

from conftest import read

# No TARGET: its cases hold the rule across skills/implement/SKILL.md and agents/crafter.md.

IMPLEMENT = ("skills", "implement", "SKILL.md")
CRAFTER = ("agents", "crafter.md")
MUTATE = ("skills", "verify", "agentic-mutate.md")
LEAD = (
    "**Mutation-test every unit that adds behaviour, and batch the mutants of one\n"
    "file in one call.**"
)


def flat(text):
    return " ".join(text.split())


def rule():
    """The rule from its bold lead through its `check:` line, whitespace
    folded; "" where no paragraph opens with the lead."""
    text = read(*IMPLEMENT)
    lead = flat(LEAD)
    folded = flat(text)
    if lead not in folded:
        return ""
    start = folded.index(lead)
    return folded[start : folded.index(" check: ", start)]


def test_the_rule_asks_one_call_for_the_mutants_of_one_file():
    body = rule()
    assert body, "`skills/implement/SKILL.md` has no paragraph led by the batch lead"
    assert "go in one `agentic mutate` call, one `--replace` pair each" in body
    assert "one command each" not in body


def test_its_example_shows_more_than_one_replace_pair():
    assert rule().count("--replace") >= 3, rule()


def test_the_crafter_cites_the_rule_by_the_start_of_its_lead():
    """The citation is the lead's first words, because the whole lead copied
    into the crafter's file is a run of words two rule documents may not share
    (`tests/text/test_no_passage_is_pasted_into_a_second_file.py`)."""
    cited = "*Mutation-test every unit that adds behaviour*"
    assert cited in flat(read(*CRAFTER))
    assert flat(LEAD).startswith("**" + cited.strip("*"))
    assert "one command each" not in flat(read(*CRAFTER))


def test_the_commands_own_document_asks_no_call_for_each_break():
    """Its sentence above the one-pair example once said "so the loop is one
    command per break", over the paragraph that batches them. It now says a
    call takes one break or the batch, and the paragraph stands."""
    text = flat(read(*MUTATE))
    assert "one command per break" not in text
    assert (
        "each break is written, run and restored alone. A call takes one break, "
        "as below, or the batch that **Several mutants of one file go in one "
        "call** states:"
    ) in text
    assert "**Several mutants of one file go in one call.**" in text
