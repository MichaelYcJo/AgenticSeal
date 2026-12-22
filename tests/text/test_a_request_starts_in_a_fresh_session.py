"""`docs/running/the-run.md` *The run* holds the rule on the session a
request starts in (#2118 S15): the clear comes before the request, the hook's
figure asks nothing, and a clear after the batch is a hand-over."""

from conftest import flattened, read, section

# No TARGET: its case holds one rule of docs/running/the-run.md.


def test_the_run_says_a_request_starts_in_a_fresh_or_cleared_session():
    body = section(read("docs", "running", "the-run.md"), "## The run")
    rule = flattened(body)
    for words in (
        "A request's run starts in a fresh or a cleared session, and the clear "
        "comes before the request and its batch",
        "`hooks/spawn-marks-orchestrator.py`, reports the session's context once",
        "asks the person nothing about the figure",
        "A clear after the batch is not this rule's clear",
        "so it is a hand-over",
    ):
        assert words in rule, words
