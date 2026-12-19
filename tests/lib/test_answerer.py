"""`lib/answerer.py`, one class per function.

The reader of the `Who must answer` cell of an open row of a closing memo
(#2050, `frame/design.md` H1): which of the five openings a cell holds, with
its coordinate. The members of S1 are each a cell `read` answers None for;
the records arm's refusal of them, and the cases on the records of the
reading, stand in `tests/skills/test_gate_records.py`.
"""

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/answerer.py"

ANSWERER = load_lib_module("answerer.py", "answerer_under_test")


class Test_read:
    """The two cases read one input kind, the second cell of an open row,
    and differ by its text: an opening as `OPENINGS` spells it, with its
    coordinate and with or without a colon and words after it, or a text
    that opens with none."""

    @pytest.mark.parametrize(
        ("cell", "opening", "coordinate"),
        [
            ("a person, Q1", ANSWERER.PERSON, "Q1"),
            ("a person, Q12: the owner, by the run Q12 states", ANSWERER.PERSON, "Q12"),
            ("a later act, phase 2", ANSWERER.LATER_ACT, "2"),
            ("a later act, phase 10: the settle", ANSWERER.LATER_ACT, "10"),
            ("the broad run", ANSWERER.BROAD_RUN, None),
            ("the broad run: the orchestrator", ANSWERER.BROAD_RUN, None),
            (
                "the pull request checks, `.github/workflows/test.yml`",
                ANSWERER.CHECKS,
                ".github/workflows/test.yml",
            ),
            (
                "the pull request checks, `a b/c.yml`: the job `windows`",
                ANSWERER.CHECKS,
                "a b/c.yml",
            ),
            ("before the preflight", ANSWERER.BEFORE, None),
            ("before the preflight: the proofer, at round 1", ANSWERER.BEFORE, None),
            ("  the broad run:  ", ANSWERER.BROAD_RUN, None),
            ("before the preflight:", ANSWERER.BEFORE, None),
        ],
    )
    def test_accepts_each_opening_with_its_coordinate(self, cell, opening, coordinate):
        """H1, S6: each opening, alone or followed by a colon and the
        writer's words, with the blanks at the cell's ends dropped, gives
        its opening and the text its hole holds."""
        assert ANSWERER.read(cell) == (opening, coordinate)

    @pytest.mark.parametrize(
        "cell",
        [
            # prose, as every memo written before the openings holds
            "the orchestrator, as `skills/implement/orchestration.md` has it",
            "the owner, by the run Q1 of `frame/questions.md` states",
            # an opening in another case
            "The broad run",
            "A person, Q1",
            "Before the preflight",
            # an opening followed by a character other than a colon
            "the broad run, by the orchestrator",
            "before the preflight; the proofer",
            "a person, Q1 the owner",
            "a later act, phase 2.",
            "the pull request checks, `x.yml`, on Windows",
            # no coordinate, or one of another shape
            "a person",
            "a person:",
            "a person, Q",
            "a person, q1",
            "a person, 1",
            "a person, Q1a",
            "a later act",
            "a later act, phase",
            "a later act, phase two",
            "a later act, phase Q2",
            "the pull request checks",
            "the pull request checks, .github/workflows/test.yml",
            "the pull request checks, ``",
            # spaces other than single ones
            "the  broad run",
            "a person,Q1",
        ],
    )
    def test_refuses_a_cell_that_opens_with_no_opening(self, cell):
        """S1's members: a cell of prose, an opening in another case, an
        opening followed by a character other than a colon, an opening with
        no coordinate or one of another shape, and other spacing."""
        assert ANSWERER.read(cell) is None


class Test_module:
    def test_the_refusal_names_each_opening(self):
        """S1: the sentence the arm refuses an unspelt cell with names each
        of the five openings and the section that gives them."""
        for opening in ANSWERER.OPENINGS:
            assert opening in ANSWERER.UNSPELT, opening
        assert len(ANSWERER.OPENINGS) == 5
        assert ANSWERER.SECTION in ANSWERER.UNSPELT


test_census = census_case(TARGET)
