"""A rule reaches the copies it names: each sentence of contract rule 19, of
the fold and of the fix pass says what its reader looks for.

Issue #1718. Four work items' records held 11 stale copies, and each rule
those copies broke had stood when they were made: the writers searched the
words of the sentence a finding named, or read the frame for a decision's
words, so a copy that named the fact by an identifier or a row's number, or
stated it in other words, stood. Each sentence below was rewritten in place
to name what its reader looks for.

Each case reads the file in the tree and pins a sentence of it. What the
cases cannot pin is a writer acting on the sentence, which the next settle's
count reads (`frame/questions.md` Q1 of the work item).
"""

import os

from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences of three files, none of them code.

CONTRACT = os.path.join(ROOT, "skills", "agent-contract", "SKILL.md")
FOLD = os.path.join(ROOT, "skills", "implement", "fold-and-reframe.md")
FIX_PASS = os.path.join(ROOT, "skills", "implement", "fix-pass.md")

RULE_19 = "## 19 A change rewrites the text it amends in place, and writes nothing that goes stale"


def _paragraphs(text):
    return [flattened(block) for block in text.split("\n\n") if block.strip()]


def _rule_19():
    """The three paragraphs of rule 19, flattened, in order."""
    paragraphs = _paragraphs(section(read(CONTRACT), RULE_19))
    assert len(paragraphs) == 3, paragraphs
    return paragraphs


def _fold_rule():
    """The one paragraph of the fold file that opens the two routes back."""
    blocks = [
        flattened(b)
        for b in read(FOLD).split("\n\n")
        if b.startswith("**You have two routes back")
    ]
    assert len(blocks) == 1, blocks
    return blocks[0]


def _close_blocks():
    return flattened(section(read(FIX_PASS), "## The close blocks, last"))


def test_the_search_runs_on_each_name_and_word_the_fact_carries():
    """S1. The first paragraph has the search run on each name and word of
    the fact, a row's number among them, and not on the amended wording."""
    first = _rule_19()[0]
    assert (
        "The search runs on each name and word the fact carries, an "
        "identifier, a path, a value, a heading or a row's number as `G9`, "
        "not on the amended wording" in first
    )
    assert "found at least with `git grep` on its words" not in first


def test_the_whole_read_finds_what_no_name_or_word_finds():
    """S2. The first paragraph names the three kinds of sentence a search
    misses, and sends them to the read of the records that state the
    present."""
    first = _rule_19()[0]
    assert (
        "It misses a sentence that states the fact in other words, counts the "
        "list it changes, or says *the same* of the amended one; reading each "
        "sentence of the records that state the present for the fact finds "
        "those" in first
    )


def test_a_count_stands_only_in_the_sentence_that_opens_its_list():
    """S3. The clause that let a count stand beside its list is gone."""
    second = _rule_19()[1]
    assert (
        "A count stands only in the sentence that opens the list it counts, "
        "the one its members follow" in second
    )
    assert "or beside the list" not in second
    assert "where a change to the list meets it" not in second


def test_the_merge_order_and_a_result_that_waits_on_it_are_states_outside_the_branch():
    """S4. The third paragraph lists the order the release's other items
    merge in, even where the run chose it, and a phase's result that waits on
    a state, beside the states it already lists."""
    third = _rule_19()[2]
    assert (
        "the order in which the release's other items merge, even where the "
        "run chose it, are examples of such a state" in third
    )
    assert "or a phase's result that waits on it, is held the same way" in third
    assert "what another work item has branched, framed or been ordered to do" in third


def test_a_fold_searches_the_names_and_words_before_it_reads_the_frame_whole():
    """S5. The fold's first rule has the framer list the fact's names and
    words, run rule 19's search over the work item's directory with
    `grep -rn -i` and one `-e` each, rewrite what the search prints and what
    its read finds under none of the names and words it listed, and quote
    the search in its hand-back."""
    rule = _fold_rule()
    assert (
        "list each name and word the fact of each decision carries, as "
        "contract rule 19 names them, and run its search for them over the "
        "work item's directory, `agentory/threads/<work-item-id>/`, with "
        "`grep -rn -i` and one `-e` for each" in rule
    )
    assert (
        "each the search prints, and each that your read of `frame/design.md`, "
        "`frame/plan.md` and `frame/questions.md` whole, the second method of "
        "contract rule 12, finds stating the fact under none of the names and "
        "words it listed" in rule
    )
    assert "Your hand-back quotes the search as you ran it" in rule


def test_a_fold_reads_the_orchestrators_row_against_the_frame_it_leaves():
    """S6. One sentence has the framer read the *Judgments of the run* row
    against the frame as the fold leaves it and name each statement it
    contradicts in a file it does not write; the two sentences it replaces
    are gone."""
    rule = _fold_rule()
    assert (
        "against the frame as your fold leaves it, and name in your hand-back "
        "each statement the fold contradicts that you do not write, a "
        "*Judgments of the run* row, `routing.md`, `gaps.md` and `changelog.md` "
        "among them, with the fact the frame now states" in rule
    )
    assert "name any defect in it" not in rule
    assert "contradicts in a file you do not write" not in rule


def test_a_phase_record_states_its_commit_and_a_fix_leaves_it():
    """S7. A sentence of a phase record that a fix makes false of HEAD
    stays, and the close block's `answer:` names it; a sentence false of its
    own commit may be repaired. The sentence it replaces is gone."""
    text = _close_blocks()
    assert (
        "A phase record states what its phase found at the commit its Status "
        "cell in `frame/plan.md` names, so a sentence of it that a fix makes "
        "false of HEAD stays as it reads, and the `answer:` of the close "
        "block of the finding whose fix made it false names that sentence "
        "and what HEAD holds" in text
    )
    assert (
        "A sentence that was false of its own commit is no such sentence, and "
        "a repair may correct it" in text
    )
    assert "The build's phases keep their records" not in text
