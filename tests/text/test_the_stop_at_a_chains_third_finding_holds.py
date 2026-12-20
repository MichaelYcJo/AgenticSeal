"""The stop at a chain's third finding is held by `agentic close`, and the
texts that state it say so, with the openings of the two rows the command
reads spelt as `lib/chain_stop.py` holds them (#2056, S14).

The orchestrator's paragraph names the command, the stop row and the row
that starts the count again, that the stop binds a fix whoever makes it,
and that a commit made for a refused finding is reverted; the plan's
template gives both openings. Whether the orchestrator acts on them is no
text's to show.
"""

from conftest import load_lib_module, read
from test_review_axes import led

# No TARGET: its cases hold sentences of the orchestrator's half of the review skill and of the plan's template against the openings of `lib/chain_stop.py`.

stop = load_lib_module("chain_stop.py", "chain_stop_for_its_texts")

ORCH = "skills/code-review/orchestration.md"
PLAN_TEMPLATE = "templates/records/sdd-plan.md"
LEAD = "A chain of findings that reaches its third finding"


def folded(text):
    return " ".join(text.split())


def test_the_stop_paragraph_names_the_command_and_the_two_rows_it_reads():
    """S14: the paragraph names `agentic close` as what holds the stop, the
    stop row's opening and when it is written, and the restart row's
    opening and when it is written. Seen red with each sentence removed."""
    paragraph = led(ORCH, LEAD)
    for fact in (
        "`agentic close` holds the stop",
        "refuses with exit 1 a `fixed` close of a `should` finding",
        f"opens with `{stop.STOP_OPEN}`",
        "before any finding of that round is closed",
        f"opens with `{stop.RESTART_OPEN}`",
        "at the first finding round that reviews a new design, of either kind",
    ):
        assert fact in paragraph, f"{ORCH} *{LEAD}* lost {fact!r}"


def test_the_stop_paragraph_binds_a_fix_whoever_makes_it():
    """S14, G8: the stop binds the orchestrator's own fix and its edits,
    the inspector's fix is no exception, a commit the stop then refuses is
    reverted by a new commit, and the read before the fix is what spares
    it. Seen red with each sentence removed."""
    paragraph = led(ORCH, LEAD)
    for fact in (
        "The stop binds a fix whoever makes it",
        "one it makes itself, and an edit it makes outside a fix pass",
        "gives to the inspector is no exception",
        "is taken out by a new commit that reverts it",
        "That read, before the fix, is what spares a commit",
    ):
        assert fact in paragraph, f"{ORCH} *{LEAD}* lost {fact!r}"


def test_the_plan_template_gives_both_openings():
    """S14: the template's description of *Judgments of the run* gives the
    two rows `agentic close` reads, each spelt so. Seen red with each
    opening removed."""
    text = folded(read(PLAN_TEMPLATE))
    for opening in (stop.STOP_OPEN, stop.RESTART_OPEN):
        assert f'"{opening}", spelt so' in text, f"{PLAN_TEMPLATE} lost {opening!r}"
