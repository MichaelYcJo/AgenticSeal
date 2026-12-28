"""Contract rule 25 bounds the calls of one message so that an agent's cache is
still there at its next request, and the texts that let an agent wait cite
that rule (#2192). An agent whose cache has expired is resumed as before.

The cases hold the sentences in the files the tree holds. Whether an agent
follows the rule is no text's to show: a run on the real path reads that from
its transcript.
"""

from conftest import flat, flattened, read, section
from test_review_axes import led

# No TARGET: its cases hold sentences of the agent contract, the verify skill and the review skill's orchestrator half.

CONTRACT = "skills/agent-contract/SKILL.md"
VERIFY = "skills/verify/SKILL.md"
ORCH = "skills/code-review/orchestration.md"

RULE = "## 25 End the calls of each message within the life of your cache"
RUN = "**A suite's command runs to its exit code in one call.**"  # the paragraph's lead


def rule(heading):
    return flattened(section(read(CONTRACT), heading))


def test_the_contract_states_each_part_of_the_bound():
    """H1 (a) to (h), one spelling each."""
    text = rule(RULE)
    for fact in (
        "The calls of one message end within 120 seconds together. A wait is the "
        "one exception: it goes out alone and ends within 180.",
        "keeps an agent's conversation in a cache for five minutes from one "
        "model request to the next, and a request after that pays 25 times as "
        "much for the whole conversation.",
        "`docs/running/the-agent-set.md`",
        "A call that waits is the only call of its message.",
        "may run the calls of a message one after another, and it answers them "
        "together, so their lengths count as a sum",
        "A run that may last over the 120 seconds goes in the background",
        "so the message that starts it ends at once",
        f"that opens {RUN}, which you open before your first such run",
        "A foreground run that is no wait carries a `timeout` of at most 120000.",
        "A wait runs until its run ends or until the 180 seconds",
        "you take no shorter wait to look at the run",
        "Text you write at length, such as a script, an edit or a record, and a "
        "call that may last over a minute go out in two messages, the text first",
        "the five minutes also run while you write a message",
        "The bounds are an agent's.",
        "A session waits on a run of its own, also where it builds, with the "
        "bound that the same paragraph of `skills/verify/SKILL.md` gives the "
        "session, and on an agent as `docs/running/the-run.md` *The handoff* "
        "gives.",
    ):
        assert fact in text, f"{CONTRACT} rule 25 lost {fact!r}"


def test_the_batching_rule_sends_a_long_call_to_the_bound():
    assert "A call that waits or runs long is rule 25's." in rule(
        "## 10 Batch independent reads and runs"
    )


def test_the_waiting_command_takes_the_bound_from_the_contract():
    """H2: the command writes `<bound>`, the agent's seconds are cited and not
    written, and the session keeps 540."""
    text = flat(VERIFY)
    for fact in (
        "A run goes in the background where it may last longer than contract "
        "rule 25 lets an agent's run take in the foreground, or 540 seconds for "
        "the session",
        '[ "$i" -ge <bound> ]',
        "`<bound>` is, for an agent, the seconds contract rule 25 gives a wait, "
        "and 540 for the session, below the 600,000 ms that one call may run.",
        "Contract rule 25 sends each agent to the paragraph there opening " + RUN,
    ):
        assert fact in text, f"{VERIFY} lost {fact!r}"


def test_an_agent_whose_cache_expired_is_still_resumed():
    """S5."""
    paragraph = led(
        ORCH,
        "A verifying round and an inspection after the work item's first each resume one agent",
    )
    assert (
        "An agent whose cache has expired since it handed back is resumed too, "
        "for the grounds `docs/running/the-agent-set.md` *What a spawn costs* gives."
    ) in paragraph
