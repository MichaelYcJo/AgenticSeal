"""`lib/chain_stop.py`, whether the stop at a chain's third finding forbids
a close block, one class per function (#2056).

The cases hand the module rounds shaped as `chain_check.py`'s round reader
returns them, a number and findings, each finding with its number and its
`reopens:` and `recurs:` references as `(round, finding)`, and plans as the
command reads them. `tests/skills/test_close_blocks.py` runs the same
judgment through `agentic close` over records on the disk.
"""

import collections

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/chain_stop.py"

stop_of = load_lib_module("chain_stop.py", "chain_stop_under_test")

Round = collections.namedtuple("Round", "path number findings")
Found = collections.namedtuple("Found", "number reopens recurs", defaults=(None, None))

PLAN = "item/frame/plan.md"
STOP_ROW = f"{stop_of.STOP_OPEN} `round-3#1`, the chain of #2053."


def rounds(*each):
    """The rounds whose findings are EACH, numbered from 1."""
    return [
        Round(f"round-{n}.md", n, list(findings)) for n, findings in enumerate(each, 1)
    ]


def chain_of_three(*more):
    """`round-1#1`, `round-2#1` reopening it and `round-3#1` recurring on
    that, the chain of #2053's records, then MORE rounds."""
    return rounds(
        [Found(1)],
        [Found(1, reopens=(1, 1), recurs=(1, 1))],
        [Found(1, recurs=(2, 1))],
        *more,
    )


def plan(*cells, why=None):
    """A `Plan` whose rows hold CELLS, from line 10."""
    return stop_of.Plan(PLAN, [(10 + k, cell) for k, cell in enumerate(cells)], why)


def judged(read, number, *closes, given=None):
    """`(refusals, notices, asked)` of `judge` over READ for the record
    NUMBER and CLOSES as `(number, severity, verdict)`; ASKED counts the
    calls of the plan, which returns GIVEN."""
    asked = []

    def ask():
        asked.append(1)
        return given

    refusals, notices = stop_of.judge(
        read, number, [stop_of.Close(*c) for c in closes], ask
    )
    return refusals, notices, len(asked)


class Test_start:
    def test_accepts_the_highest_round_the_restart_rows_name(self):
        read = plan(
            f"{stop_of.RESTART_OPEN} `round-4`, after the reframe.",
            "What did the reading propose? `round-9`.",
            f"  {stop_of.RESTART_OPEN} `round-6`, then `round-8`.",
        )
        assert stop_of.start(read) == (6, [])

    def test_refuses_a_restart_row_that_names_no_round(self):
        """A row that opens like the restart row and names no `round-<N>`
        between backticks, a finding's reference among what it names, is
        named as not read and starts no count."""
        read = plan(f"{stop_of.RESTART_OPEN} round 4, `round-4#1`.")
        assert stop_of.start(read) == (
            None,
            [
                f"{PLAN}:10: the row opens with `{stop_of.RESTART_OPEN}` and "
                "holds no `round-<N>` between backticks, so it was not read "
                "and starts no count"
            ],
        )


class Test_stop:
    def test_accepts_the_lowest_round_whose_finding_ends_a_chain_of_three(self):
        read = chain_of_three([Found(1, reopens=(3, 1)), Found(2, recurs=(3, 1))])
        found = stop_of.stop(read)
        assert found == stop_of.Stop(3, [(1, 1), (2, 1), (3, 1)], [(3, 1)])

    def test_accepts_each_finding_of_the_stop_round_that_ends_one(self):
        read = rounds(
            [Found(1), Found(2)],
            [Found(1, reopens=(1, 1)), Found(2, recurs=(1, 2))],
            [Found(1, recurs=(2, 2)), Found(2, recurs=(2, 1))],
        )
        found = stop_of.stop(read)
        assert (found.round, found.ends) == (3, [(3, 1), (3, 2)])
        assert found.chain == [(1, 2), (2, 2), (3, 1)]

    def test_refuses_a_chain_of_two_and_the_findings_before_the_first_round(self):
        """Counted from round 2, the chain of three holds two counted
        findings, and a counted finding joined only to an uncounted one ends
        a chain of one."""
        assert stop_of.stop(rounds([Found(1)], [Found(1, reopens=(1, 1))])) is None
        assert stop_of.stop(chain_of_three(), first=2) is None
        later = chain_of_three([Found(1, reopens=(3, 1))])
        assert stop_of.stop(later, first=2).round == 4


class Test_stands:
    def test_accepts_a_stop_row_naming_a_finding_that_ends_the_chain(self):
        found = stop_of.stop(chain_of_three())
        assert stop_of.stands(plan(STOP_ROW), found)
        assert stop_of.stands(plan("   " + STOP_ROW), found)

    @pytest.mark.parametrize(
        "cell",
        [
            f"{stop_of.STOP_OPEN} `round-2#1`, the chain's second finding.",
            f"{stop_of.STOP_OPEN} round-3#1, written with no backticks.",
            "Is the run stopped? `round-3#1` ends the chain.",
        ],
        ids=["another finding", "no backticks", "another opening"],
    )
    def test_refuses_a_row_that_opens_otherwise_or_names_no_end(self, cell):
        assert not stop_of.stands(plan(cell), stop_of.stop(chain_of_three()))


class Test_judge:
    def test_accepts_a_must_and_a_should_closed_once_the_stop_row_stands(self):
        refusals, notices, asked = judged(
            chain_of_three(),
            3,
            (1, "should", "deferred"),
            (2, "must", "fixed"),
            (3, "should", "rejected"),
            given=plan(STOP_ROW),
        )
        assert (refusals, notices, asked) == ([], [], 1)

    def test_refuses_a_fixed_should_past_the_stop_with_or_without_the_row(self):
        expected = [
            "finding 1: `round-3#1` is a `should` at or after round 3, where a "
            "chain of findings joined by reopens: or recurs: lines reached its "
            "third finding (`round-1#1`, `round-2#1`, `round-3#1`), so it takes "
            "`deferred #<N>` and no fix, and a commit made for it is reverted "
            "by a new commit"
        ]
        for given in (None, plan(), plan(STOP_ROW)):
            refusals, _, _ = judged(
                chain_of_three(), 3, (1, "should", "fixed"), given=given
            )
            assert refusals == expected

    def test_refuses_any_close_of_a_should_while_no_stop_row_stands(self):
        refusals, _, _ = judged(
            chain_of_three([Found(1, reopens=(3, 1))]),
            4,
            (1, "should", "deferred"),
            given=plan("Which prefix the pull request's title takes: `feat:`."),
        )
        assert refusals == [
            "finding 1: `round-4#1` is a `should` at or after round 3, where a "
            "chain of findings joined by reopens: or recurs: lines reached its "
            "third finding (`round-1#1`, `round-2#1`, `round-3#1`), so its "
            f"close waits for the stop row: a row of `{PLAN}` *Judgments of "
            f"the run* whose `Judgment` cell opens with `{stop_of.STOP_OPEN}` "
            "and holds `round-3#1` between backticks"
        ]

    def test_refuses_a_close_whose_plan_section_was_not_read_and_says_why(self):
        refusals, _, _ = judged(
            chain_of_three(),
            3,
            (1, "should", "rejected"),
            given=plan(why="it holds no `## Judgments of the run`"),
        )
        assert len(refusals) == 1
        assert refusals[0].endswith(
            "; the plan's *Judgments of the run* was not read: it holds no "
            "`## Judgments of the run`"
        )

    def test_accepts_every_close_where_the_work_item_holds_no_plan_but_a_fix(self):
        refusals, _, _ = judged(
            chain_of_three(),
            3,
            (1, "should", "deferred"),
            (2, "should", "fixed"),
            given=None,
        )
        assert len(refusals) == 1 and refusals[0].startswith("finding 2: ")

    def test_accepts_a_record_below_the_stop_round_and_reads_no_row(self):
        read = chain_of_three()
        assert judged(read, 2, (1, "should", "fixed"), given=plan()) == ([], [], 0)
        short = rounds([Found(1)], [Found(1, reopens=(1, 1))])
        assert judged(short, 2, (1, "should", "fixed"), given=plan()) == ([], [], 0)

    def test_accepts_a_fix_once_a_restart_row_starts_the_count_past_the_chain(self):
        given = plan(
            f"{stop_of.RESTART_OPEN} `round-2`, after the reframe.",
            f"{stop_of.RESTART_OPEN} `round-3`, after the new phase.",
        )
        refusals, notices, asked = judged(
            chain_of_three(), 3, (1, "should", "fixed"), given=given
        )
        assert (refusals, notices, asked) == ([], [], 1)

    def test_accepts_a_record_the_restart_leaves_below_the_new_stop_round(self):
        """Counted from round 3, the chain of rounds 3 to 5 sets round 5 as
        the stop round, so round 4, at or after the stop round read over
        every round, is not bound."""
        read = chain_of_three([Found(1, reopens=(3, 1))], [Found(1, reopens=(4, 1))])
        given = plan(f"{stop_of.RESTART_OPEN} `round-3`.")
        refusals, notices, asked = judged(read, 4, (1, "should", "fixed"), given=given)
        assert (refusals, notices, asked) == ([], [], 1)

    def test_refuses_a_fix_where_a_chain_reaches_three_after_the_restart(self):
        given = plan(f"{stop_of.RESTART_OPEN} `round-2`.")
        read = chain_of_three([Found(1, reopens=(3, 1))])
        refusals, _, _ = judged(read, 4, (1, "should", "fixed"), given=given)
        assert refusals == [
            "finding 1: `round-4#1` is a `should` at or after round 4, where a "
            "chain of findings joined by reopens: or recurs: lines reached its "
            "third finding (`round-2#1`, `round-3#1`, `round-4#1`), so it takes "
            "`deferred #<N>` and no fix, and a commit made for it is reverted "
            "by a new commit"
        ]

    def test_refuses_to_read_a_severity_word_the_form_does_not_give(self):
        refusals, notices, _ = judged(
            chain_of_three(), 3, (1, "Should", "fixed"), given=plan()
        )
        assert refusals == []
        assert notices == [
            "finding 1: `severity: Should` is neither `must` nor `should`, so "
            "the stop of a chain's third finding did not read it and decides "
            "nothing on it"
        ]

    def test_refuses_a_restart_row_with_no_round_and_keeps_the_count(self):
        given = plan(f"{stop_of.RESTART_OPEN} round 3.")
        refusals, notices, _ = judged(
            chain_of_three(), 3, (1, "should", "fixed"), given=given
        )
        assert len(refusals) == 1 and len(notices) == 1
        assert notices[0].startswith(f"{PLAN}:10: the row opens with ")


test_census = census_case(TARGET)
