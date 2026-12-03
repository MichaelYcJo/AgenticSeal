"""What the agent files say about a probe, now that no gate reads its commit.

Issue #82. A review agent spawned to run round 1 wrote probes that committed
with shell variables, two of them reached a user who was not driving the
session as permission prompts inside five minutes, and the agent was stopped
to end them. The shapes that avoided the prompt became a contract rule, and
#1027 retired it: no gate reads a commit any more, so a probe's commit
reaches nobody. Its number, 8, is one `docs/running/the-agent-set.md`
lists as retired. What stays is rule 7's: a probe leaves nothing outside the
agent's scratch directory, and its files are edits under rule 9. A commit
a probe makes in its clone writes the clone's path after `git -C`, as rule
6 states and `tests/behaviour/test_a_commit_names_its_repository.py`
holds. The cases below hold that the proofer's and the tracer's
definitions, and the review skill, point a probe at what is left.
"""

from conftest import read

# No TARGET: its cases hold contract rule 7's pointer across agents/proofer.md, skills/code-review/SKILL.md and agents/tracer.md.


def test_the_reviewer_points_a_probe_at_rules_7_and_9():
    """What stayed in `agents/proofer.md` is the application, not the shapes.

    The proofer edits less than the crafter and would read a rule about edits as
    somebody else's, so its own paragraph points at the two rules. What that
    paragraph says a probe file is, is the orchestrator's to read in the
    proofer's report."""
    proofer = " ".join(read("agents", "proofer.md").split())
    # The contract rule numbers 7 and 9, which the proofer resolves for what
    # a probe leaves and how its files are edited.
    assert "rule 7" in proofer and "rule 9" in proofer, (
        "the pointer went, so the probe rules are reachable only by an agent "
        "that already knows to look for them"
    )


def test_the_procedure_a_reviewer_follows_cites_contract_rule_7():
    """Round 1, finding 1 of #120: contract rule 7 was widened and the skill
    a proofer actually loads still stated the named file as the whole obligation.

    That is contract rule 12 applied to this work item's own headline fix --
    the rule was corrected at its coordinate and the class was not closed. The
    class is enumerable by construction rather than by sweeping: `test_tmp_*`
    appears in exactly two shipped documents, contract rule 7 itself and this
    skill, and every other file that mentions probes either points at rule 7
    (`agents/tracer.md`) or does not state the rule at all.

    The skill is the closer document to the act, and rule 7's own story is a
    reviewer who followed the file half to the letter, deleted its probe files,
    said so in its report, and left a git worktree behind. The document that
    reviewer follows is this one, and what the Probe row says beside its
    citation is the proofer's to read; what is pinned is the citation, since
    contract rule 7 states what a probe leaves and where, and the proofer
    preloads the contract."""
    skill = " ".join(read("skills", "code-review", "SKILL.md").split())
    # The citation `contract rule 7` in the Probe row, which the proofer
    # resolves for where a probe is deleted and what a probe's leavings
    # cover.
    assert "contract rule 7 says where it is deleted and where it stays" in skill, (
        "the Probe row cites no rule, so a reviewer who deletes its probe "
        "file has nothing saying what else the probe left"
    )


def test_the_fact_finder_points_a_probe_at_rule_7():
    """`agents/tracer.md` once carried the three shapes verbatim, then a
    pointer at rule 8. Its rule *Constraints, enums and defaults are read,
    not probed* says what reading settles for an original, which the
    orchestrator reads in the tracer's report, and points at rule 7 for a
    probe it does run."""
    tracer = " ".join(read("agents", "tracer.md").split())
    # The citation `(rule 7)`, which the tracer resolves for what a probe it
    # runs may leave, and where.
    assert "outside your scratch directory (rule 7)" in tracer, (
        "the fact-finder can no longer reach the rule for a probe it runs"
    )
