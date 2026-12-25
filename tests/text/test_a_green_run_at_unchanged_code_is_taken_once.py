"""A green run of test files at code that has not changed is taken by the
builder and by the broad run, and by neither the proofer nor the inspector
(#1968, design rows A1 to A7).

The inspector re-runs the proofs, the `seen red` and mutation claims, and
the `executed` claims no broad run holds. The proofer takes its probes, its
breaks and the re-run of an earlier finding's `evidence: executed` line.
"""

from conftest import flat

# No TARGET: its cases read the inspector's and the proofer's definitions together, for the one rule that stands in both.

INSPECTOR = ("agents", "inspector.md")
PROOFER = ("agents", "proofer.md")


def inspector_step(number):
    """The text of step NUMBER of the inspector's *Order of work*, up to the
    next step."""
    text = flat(*INSPECTOR)
    head = text.index(f" {number}. **")
    return text[head : text.index(f" {number + 1}. **", head)]


def test_the_inspector_takes_the_broad_run_for_a_green_claim():
    """A1: an `executed` claim that named test files pass at the audited
    commit, where the `Broad gate` key's command runs their suite, is
    answered by `trail/gate.md` at that commit and not re-run, and it takes
    no row of `## Claims re-run`, since `gaps.md` holds that suite's row."""
    step = inspector_step(3)
    assert "Re-run no `executed` claim that named test files or cases pass" in step
    assert "the `Broad gate` key's command runs their suite" in step
    assert "the broad run of `trail/gate.md`" in step
    assert "`gaps.md` `## Not verified` holds that suite's row" in step
    assert "takes no row of `## Claims re-run`" in step


def test_the_inspector_still_re_runs_proofs_and_claims_no_broad_run_holds():
    """A2 and A3: a `seen red`, a mutation claim and an `executed` claim the
    broad run does not hold stay in the sample."""
    step = inspector_step(3)
    assert "the `seen red` claims, the mutation claims" in step
    assert "each `executed` claim no broad run holds" in step


def test_the_inspector_runs_nothing_in_the_broad_runs_place():
    """A4: with no broad run at the audited commit the verdict is withheld
    and nothing broad is run in the run's place."""
    assert "you re-run nothing of that suite" in inspector_step(3)
    assert "open `skills/code-review/gate-record.md`" in inspector_step(5)
    step = flat("skills", "code-review", "gate-record.md")
    assert "no broad run at HEAD" in step
    assert "nothing broad is run in its place" in step


def test_the_inspector_reads_a_flaky_line_for_the_claim_it_answers():
    """A5: a claim's file the gate read as failing in one run of two is read
    as `skills/verify/one-run-of-two.md` states, and the claim takes a row
    that cites it."""
    step = inspector_step(3)
    assert (
        "the claim takes a row, which cites `skills/verify/one-run-of-two.md`" in step
    )


def test_a_renamed_unit_follows_the_same_rule():
    """The sentence on a renamed or moved unit sends its existing cases to
    the rule of step 3 and not to a re-run of its own."""
    rule = flat(*INSPECTOR)
    head = rule.index("**A `seen red` is re-run against the code before the change.**")
    rule = rule[head : rule.index("**Name the command before you run it", head)]
    assert "the sample re-runs that as an `executed` claim" not in rule
    assert "answered as step 3 answers an `executed` claim that test files pass" in rule


def test_the_proofer_takes_no_run_to_see_the_builds_cases_pass():
    """A6: a round's runs are its probes, its breaks and the re-run of an
    earlier finding's `evidence: executed` line."""
    rules = flat(*PROOFER)
    head = rules.index("**Runs are narrow, through the repository's runner.**")
    rule = rules[head : rules.index("**A probe runs in the clone", head)]
    assert "takes no run whose only question is whether the build's cases pass" in rule
    assert "its probes, its breaks, and the re-run of an earlier finding's" in rule


def test_the_proofer_writes_a_failing_case_the_broad_run_will_name():
    """A7: a case that fails at the target and that no probe or break reaches
    is the broad run's to name."""
    rules = flat(*PROOFER)
    assert (
        "Where no run of the round shows it, the broad run fails and names its file"
        in rules
    )
