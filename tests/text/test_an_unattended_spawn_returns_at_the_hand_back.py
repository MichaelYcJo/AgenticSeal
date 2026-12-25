"""Where nobody attends the session, the orchestrator spawns the plugin's
agents in a foreground call, waits for a background one with the `Stop`
hook's call, and stops no inspector beside a failed gate (#2148 S1 and S7).
The texts and the hook say the same thing.
"""

from conftest import flat, read, section

# No TARGET: its cases hold one rule across a policy document, two skill files and the hook's text.

RUN = ("docs", "running", "the-run.md")
ORDER = ("skills", "implement", "orchestration.md")
GATE = ("skills", "code-review", "preflight.md")
BROAD_RUN = ("skills", "code-review", "broad-run.md")


def paragraph(parts, opening):
    """The one paragraph of the file PARTS that opens with OPENING, as one
    line."""
    (found,) = [
        " ".join(p.split())
        for p in read(*parts).split("\n\n")
        if " ".join(p.split()).startswith(opening)
    ]
    return found


def test_the_handoff_spawns_in_a_foreground_call():
    """S1."""
    text = paragraph(
        RUN,
        "**Where nobody attends the session, the orchestrator spawns each",
    )
    for fact in (
        "the framer, the crafter, the proofer and the inspector",
        "in a foreground call",
        "`run_in_background` set to `false`",
        '`echo "$CLAUDE_CODE_SESSION_ATTENDED"` prints `0`',
        "a step of its own to take",
        "The gate's run is no such step, and nor is a wait on a dispatched run "
        "of the repository's CI.",
    ):
        assert fact in text, fact


def test_the_wait_in_the_handoff_is_the_hooks():
    """S1. The wait of a minute stands only for an unreadable transcript, and
    the reading every 30 minutes only for a background agent."""
    text = flat(*RUN)
    assert (
        "waits with the one foreground call the `Stop` hook's refusal gives, "
        "which ends at the hand-back or after 540 seconds" in text
    )
    assert "While an agent runs in the background, the orchestrator reads" in text


def test_the_order_inside_a_ticket_sends_the_orchestrator_there():
    """S1."""
    text = paragraph(ORDER, "**Where nobody attends the session, spawn each")
    for fact in (
        "in a foreground call",
        "`run_in_background` set to `false`",
        "`docs/running/the-run.md` *The handoff*",
    ):
        assert fact in text, fact


def test_the_gate_section_and_the_hook_agree():
    """S1, S7 and the issue's first *Done when* line."""
    gate = section(
        read(*GATE),
        "## Orchestrator: from the preflight to the inspector's spawn",
    )
    gate = " ".join(gate.split())
    broad = section(
        read(*BROAD_RUN),
        "## Orchestrator: the broad run beside the inspector's spawn",
    )
    broad = " ".join(broad.split())
    for fact in (
        "the inspector's spawn is a foreground call",
        "a resumed inspector is waited for with the call the `Stop` hook gives",
        "no call of the orchestrator waits on the gate or on the dispatched run "
        "while the inspector works",
    ):
        assert fact in gate, fact
    for fact in (
        "the orchestrator stops no inspector, on exit 1 or on exit 2",
        "reads `gate.exit` once the inspector has handed back",
    ):
        assert fact in broad, fact
    hook = read("hooks", "wait-for-spawned-agents.py")
    for fact in ("run_in_background set to false", "this one foreground Bash call"):
        assert fact in " ".join(hook.replace('"', "").split()), fact
