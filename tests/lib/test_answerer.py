"""`lib/answerer.py`, one class per function.

The reader of the `answerer:` value of an open row of a closing memo
(#2050, `frame/design.md` H1): which of the four openings a value holds, with
its coordinate. The members of S1 are each a value `read` answers None for;
the records arm's refusal of them, and the cases on the records of the
reading, stand in `tests/skills/test_gate_records.py`.
"""

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/answerer.py"

ANSWERER = load_lib_module("answerer.py", "answerer_under_test")


class Test_read:
    """The two cases read one input kind, the `answerer:` value of an open row,
    and differ by its text: an opening as `OPENINGS` spells it, with its
    coordinate and with or without a colon and words after it, or a text
    that opens with none."""

    @pytest.mark.parametrize(
        ("cell", "opening", "coordinate"),
        [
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
        writer's words, with the blanks at the value's ends dropped, gives
        its opening and the text its hole holds."""
        assert ANSWERER.read(cell) == (opening, coordinate)

    @pytest.mark.parametrize(
        "cell",
        [
            # prose, as every memo written before the openings holds
            "the orchestrator, as `skills/implement/orchestration.md` has it",
            "the owner, by the run Q1 of `frame/questions.md` states",
            # a person's item stands in `frame/questions.md` alone (S8)
            "a person",
            "a person:",
            "a person, Q1",
            "a person, Q12: the owner, by the run Q12 states",
            "A person, Q1",
            # an opening in another case
            "The broad run",
            "Before the preflight",
            # an opening followed by a character other than a colon
            "the broad run, by the orchestrator",
            "before the preflight; the proofer",
            "a later act, phase 2.",
            "the pull request checks, `x.yml`, on Windows",
            # no coordinate, or one of another shape
            "a later act",
            "a later act, phase",
            "a later act, phase two",
            "a later act, phase Q2",
            "the pull request checks",
            "the pull request checks, .github/workflows/test.yml",
            "the pull request checks, ``",
            # spaces other than single ones
            "the  broad run",
        ],
    )
    def test_refuses_a_value_that_opens_with_no_opening(self, cell):
        """S1's members, and S8's: a value of prose, a value that names a
        person, an opening in another case, an opening followed by a
        character other than a colon, an opening with no coordinate or one
        of another shape, and other spacing."""
        assert ANSWERER.read(cell) is None


class Test_spelt:
    @pytest.mark.parametrize(
        ("opening", "coordinate", "cell"),
        [
            (ANSWERER.LATER_ACT, "2", "a later act, phase 2"),
            (ANSWERER.LATER_ACT, "12", "a later act, phase 12"),
            (ANSWERER.BROAD_RUN, None, "the broad run"),
            (
                ANSWERER.CHECKS,
                ".github/workflows/test.yml",
                "the pull request checks, `.github/workflows/test.yml`",
            ),
            (ANSWERER.BEFORE, None, "before the preflight"),
        ],
    )
    def test_accepts_each_opening_read_back_as_both(self, opening, coordinate, cell):
        """#2065, H3: the value `agentic open-row` writes, which `read` gives
        back as the opening and its coordinate."""
        assert ANSWERER.spelt(opening, coordinate) == cell
        assert ANSWERER.read(cell) == (opening, coordinate)

    @pytest.mark.parametrize(
        ("opening", "coordinate"),
        [
            (ANSWERER.LATER_ACT, None),
            (ANSWERER.LATER_ACT, "two"),
            (ANSWERER.LATER_ACT, ""),
            (ANSWERER.CHECKS, "a`b"),
            (ANSWERER.CHECKS, None),
            (ANSWERER.BROAD_RUN, "1"),
            (ANSWERER.BEFORE, "x"),
            ("a person", None),
        ],
    )
    def test_refuses_a_coordinate_the_hole_cannot_hold_or_an_opening_that_is_none(
        self, opening, coordinate
    ):
        with pytest.raises(ValueError):
            ANSWERER.spelt(opening, coordinate)


class Test_module:
    def test_the_refusal_names_each_opening(self):
        """S1: the sentence the arm refuses an unspelt value with names each
        of the four openings and the section that gives them."""
        for opening in ANSWERER.OPENINGS:
            assert opening in ANSWERER.UNSPELT, opening
        assert len(ANSWERER.OPENINGS) == 4
        assert ANSWERER.SECTION in ANSWERER.UNSPELT
        assert "a person" not in ANSWERER.UNSPELT


test_census = census_case(TARGET)
