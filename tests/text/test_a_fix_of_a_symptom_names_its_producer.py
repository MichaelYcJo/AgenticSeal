"""A framer names what produces a symptom before it weighs a fix of it.

Issue #1875. A frame fixed a symptom the issue reported, a delay or a failure,
with a wait, a retry or a longer limit, and left what produced it standing.
`agents/framer.md` *Rules* holds the rule, `A fix of a symptom is framed only
after what produces the symptom is named`, there because every framer spawn
reads it, a fold's among them, and `skills/implement/framing.md` *Order of
work* step 4 asks for the producer and cites the rule by that sentence.

Each case reads the files in the tree and pins a sentence of the rule. A
sentence can be dropped without another case going red, and a frame written by
a framer that never read it is the cost. What the cases cannot pin is a framer
acting on the rule: the orchestrator's run of a framer in a scratch clone reads
that (`frame/plan.md` *Phases* of the work item).
"""

import os

import pytest
from conftest import ROOT, flattened, read, section

# No TARGET: its cases hold sentences across the framer's definition and the file of a first frame's method.

FRAMER = os.path.join(ROOT, "agents", "framer.md")
FRAMING = os.path.join(ROOT, "skills", "implement", "framing.md")

LEAD = "**A fix of a symptom is framed only after what produces the symptom is named.**"
CITATION = (
    "`agents/framer.md` *A fix of a symptom is framed only after what produces "
    "the symptom is named*"
)


def _rule():
    """The blocks of the framer's *Rules* from the one that opens with LEAD up
    to the next block that opens with another bold lead, flattened to one
    line."""
    blocks = section(read(FRAMER), "## Rules").split("\n\n")
    starts = [i for i, block in enumerate(blocks) if block.startswith(LEAD)]
    assert len(starts) == 1, f"the rules hold {len(starts)} blocks opening {LEAD!r}"
    taken = [blocks[starts[0]]]
    for block in blocks[starts[0] + 1 :]:
        if block.startswith(("**", "#", "|")):
            break
        taken.append(block)
    return flattened("\n\n".join(taken))


def _step_4():
    """Step 4 of the framing guide's *Order of work*, flattened."""
    body = section(read(FRAMING), "## Order of work")
    at = body.index("\n4. ")
    end = body.index("\n5. ")
    return flattened(body[at:end])


# One entry per sentence of the rule, named by the scenario of
# `frame/design.md` it pins.
RULE_SENTENCES = {
    "S2 the producer is named first, read or measured": (
        "Before `plan.md` *Alternatives considered* weighs a fix, `## Facts` "
        "of `frame/grounding.md` names what produces the symptom, read from the "
        "tree or measured by a probe and labelled as every row there is"
    ),
    "S2 a producer neither read nor measured is named as none": (
        "a producer neither read nor measured is named nowhere as one"
    ),
    "S3 the repository's producer is framed as a change": (
        "Where the producer stands in the repository, or a run of the "
        "repository's own adds to it whatever else adds to it from outside, and "
        "it is not what the issue asks to change, you frame the change of the "
        "producer"
    ),
    "S3 the fix of the symptom alone is rejected": (
        "the fix of the symptom alone is a row of `## Alternatives dropped` of "
        "`frame/grounding.md`"
    ),
    "S4 a producer outside the repository is placed and the symptom fixed": (
        "no run of the repository's own adds to it, `frame/grounding.md` says "
        "where it stands and you frame the fix of the symptom"
    ),
    "H2 what stands outside the repository is stated here once": (
        "a host, a service or a platform the repository does not run"
    ),
    "H2 the sentence before is the one statement in the framer's texts": (
        "The sentence before is the one statement, in the framer's texts, of "
        "what stands outside the repository"
    ),
    "H2 a later rule cites this one and states no second definition": (
        "a rule of this file or of `skills/implement/framing.md` that splits on "
        "what stands outside the repository cites this rule by its opening "
        "sentence and states no second definition"
    ),
    "S5 the issue asks to change the producer": (
        "Where the producer is what the issue asks to change, you frame that "
        "change as the issue asks, and this rule asks for no row of "
        "`## Alternatives dropped` for the symptom's fix and no narrowing row"
    ),
    "S6 no read and no probe shows the producer": (
        "Where no read of the tree and no probe you can run in your environment "
        "shows it, the question goes to *A question a command answers is "
        "answered by running it*, whose row of `questions.md` says why no probe "
        "could run, and `## Facts` says that the producer was not shown"
    ),
    "S6 the rule states no second path": (
        "this rule states no second path for that case"
    ),
    "S7 a wait, a retry, a longer limit or a rerun names its producer": (
        "A fix that is a wait, a retry, a longer limit or a rerun has a row of "
        "*Alternatives considered* that names what produces the delay or the "
        "failure and cites its row of `frame/grounding.md`"
    ),
    "S7 it is chosen only where the producer is outside or the person took the narrowing": (
        "It is `chosen` in place of the change of the producer only where the "
        "producer stands outside the repository, as the second item says, or the "
        "person's answer to the narrowing row took the narrowing, and its row "
        "says which"
    ),
    "S7 no keeping to the symptom on the framer's judgment": (
        "Your own judgment keeps the frame to the symptom in no other case"
    ),
    "S8 the narrowing is a row a person answers": (
        "Where you judge that the person may want the work kept to the symptom, a "
        "row of `questions.md` whose `Who can answer` cell reads `a person` "
        "offers that narrowing"
    ),
    "S8 its default is the frame as written": (
        "its `Default until answered` is the frame as written, so a run that "
        "builds on the default and a run that waits for the answer build the "
        "same plan"
    ),
    "S9 the narrowing is taken only by the person's answer": (
        "The work keeps to the symptom only where the person's answer to that row "
        "takes the narrowing"
    ),
    # #2065: the owner's answer is the orchestrator's rewrite in place, and a
    # fold only where it leaves a design choice open.
    "S9 the answer is a rewrite in place and no reframe": (
        "It reaches the frame as the orchestrator's rewrite in place of a "
        "decision the owner made (`skills/implement/decisions-after-the-frame.md` "
        "*Orchestrator: a decision made after the frame is committed*), and as a "
        "fold only where "
        "it leaves a design choice open (`skills/implement/fold-and-reframe.md` "
        "*You have two routes back: a decision's fold, and the review chain's "
        "regression.*), and it is no reframe"
    ),
    "S10 a fold or a routed regression is bound": (
        "This rule binds a framer spawned for a fold or a routed `regression:` "
        "whose decision weighs a fix of a symptom, as it binds a first frame"
    ),
}


def test_the_rule_opens_with_its_sentence_in_the_framers_rules():
    """S1 and H1: the rule's lead is held by exactly one block of *Rules*."""
    assert _rule().startswith(LEAD)


@pytest.mark.parametrize("name", sorted(RULE_SENTENCES))
def test_the_rule_states(name):
    assert RULE_SENTENCES[name] in _rule(), f"the rule does not state: {name}"


def test_step_4_asks_for_the_producer_and_cites_the_rule_by_its_sentence():
    """S11: step 4 asks what produces a symptom the issue reports and cites the
    rule by H1; the clause on a bug's cause is gone."""
    step = _step_4()
    assert CITATION in step
    assert "what produces it" in step
    assert "a bug's failure among them" in step
    assert "shown by the code read or by a probe that reproduces the bug" not in step


def test_the_steps_after_step_4_keep_their_numbers():
    """S11 and G3: step 5 judges each question, step 6 writes, step 7 reports."""
    body = flattened(section(read(FRAMING), "## Order of work"))
    assert " 5. Judge each question the plan turns on" in body
    assert " 6. Write `frame/design.md`" in body
    assert " 7. A first frame's report" in body
