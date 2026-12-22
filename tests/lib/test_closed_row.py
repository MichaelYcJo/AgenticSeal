"""`lib/closed_row.py`, one class per function.

The reader of the `closure:` value of a closed row of a closing memo (#2053,
`frame/design.md` H1): which of the two openings a value holds, with its
coordinates, and the opening `ran` composed from a command and a commit. The
members of S4 are each a value `read` answers None for; the records arm's
refusal of a value, and its resolution of each coordinate, stand in
`tests/skills/test_gate_records.py`.
"""

import pytest
from conftest import census_case, load_lib_module

TARGET = "lib/closed_row.py"

CLOSED = load_lib_module("closed_row.py", "closed_row_under_test")

COMMIT = "0123456789abcdef0123456789abcdef01234567"


class Test_read:
    """The two cases read one input kind, the `closure:` value of a closed row,
    and differ by its text: an opening as `OPENINGS` spells it, with its
    coordinates and with or without a colon and words after it, or a text
    that opens with neither."""

    @pytest.mark.parametrize(
        ("cell", "found"),
        [
            (
                "ran `bin/test tests/x.py -q` at `abc1234`",
                (CLOSED.RAN, "bin/test tests/x.py -q", "abc1234", None),
            ),
            (
                f"ran `bin/test` at `{COMMIT}`: 12 passed, exit 0",
                (CLOSED.RAN, "bin/test", COMMIT, None),
            ),
            (
                "ran `sh -c 'a | b'` at `abc1234`: exit 0, in `<scratch>/clone`",
                (CLOSED.RAN, "sh -c 'a | b'", "abc1234", None),
            ),
            (
                "ran `x` at `abc1234`: a colon: and `code`",
                (CLOSED.RAN, "x", "abc1234", None),
            ),
            (
                "recorded in `trail/gate.md`",
                (CLOSED.RECORDED, None, None, "trail/gate.md"),
            ),
            (
                "recorded in `frame/plan.md`: the row of 2026-12-20 moves it to #1",
                (CLOSED.RECORDED, None, None, "frame/plan.md"),
            ),
            (
                "  recorded in `trail/rounds/round 1.md`:  ",
                (CLOSED.RECORDED, None, None, "trail/rounds/round 1.md"),
            ),
            ("ran `x` at `abc1234`:", (CLOSED.RAN, "x", "abc1234", None)),
        ],
    )
    def test_accepts_each_opening_with_its_coordinates(self, cell, found):
        """H1, S4: each opening, alone or followed by a colon and the
        writer's words, with the blanks at the value's ends dropped, gives
        its opening and the text of each hole; nothing after the colon
        changes the result."""
        assert CLOSED.read(cell) == found

    @pytest.mark.parametrize(
        "cell",
        [
            # prose, as the cells of G2 and every memo written before the
            # openings hold them
            "Answered by the case of `tests/x.py` that opens it",
            "the orchestrator",
            "`bin/test` at abc1234 passed",
            # an opening in another case
            "Ran `x` at `abc1234`",
            "Recorded in `trail/gate.md`",
            "ran `x` at `ABC1234`",
            # a commit of another length or shape
            "ran `x` at `abc123`",
            f"ran `x` at `{COMMIT}0`",
            "ran `x` at `abc123g`",
            # no backticks, or no commit
            "ran x at `abc1234`",
            "ran `x` at abc1234",
            "ran `x`",
            "ran `x` at ``",
            "ran `` at `abc1234`",
            "recorded in trail/gate.md",
            "recorded in ``",
            "recorded in",
            # a command or a path that holds a backtick
            "ran `echo `date`` at `abc1234`",
            "recorded in `a`b.md`",
            # words before the opening, or a character other than a colon
            # after it
            "the orchestrator ran `x` at `abc1234`",
            "closed: ran `x` at `abc1234`",
            "ran `x` at `abc1234`, on Windows",
            "recorded in `trail/gate.md`.",
            # spaces other than single ones
            "ran  `x` at `abc1234`",
            "ran `x`  at `abc1234`",
            "recorded  in `trail/gate.md`",
        ],
    )
    def test_refuses_a_value_that_opens_with_no_opening(self, cell):
        """S4's members that hold none: prose, `Ran`, a commit in upper
        case, a commit of 6 digits or of 41, a command or a commit with no
        backticks, `ran` with no commit, words before the opening, a
        character other than a colon after it, and other spacing."""
        assert CLOSED.read(cell) is None


class Test_spelt:
    def test_accepts_each_opening_read_back_as_it_was_spelt(self):
        """H1: the opening `read` gives is spelt back as the value held it
        before its colon, the text the arm names a refused row's opening
        by."""
        for cell in ("ran `a b` at `abc1234`", "recorded in `trail/gate.md`"):
            assert CLOSED.spelt(CLOSED.read(cell + ": words")) == cell

    def test_refuses_a_run_whose_coordinates_a_value_cannot_hold(self):
        """A `Closing` no value `read` reads could give, a command with a
        backtick, is refused as `ran` refuses it, never spelt."""
        with pytest.raises(ValueError):
            CLOSED.spelt(CLOSED.Closing(CLOSED.RAN, "a`b", "abc1234", None))


class Test_recorded:
    def test_accepts_a_path_read_back_as_it_was_spelt(self):
        """#2065, H4: the opening `agentic close-row --record` writes."""
        cell = CLOSED.recorded("trail/gate.md")
        assert cell == "recorded in `trail/gate.md`"
        assert CLOSED.read(cell) == (CLOSED.RECORDED, None, None, "trail/gate.md")

    @pytest.mark.parametrize("path", ["", "a`b", "a\nb", "a\rb"])
    def test_refuses_what_a_value_cannot_hold(self, path):
        with pytest.raises(ValueError):
            CLOSED.recorded(path)


class Test_ran:
    @pytest.mark.parametrize(
        ("command", "commit"),
        [
            ("bin/test tests/x.py -q", "abc1234"),
            ("sh -c 'a | b'", COMMIT),
            ("python3 -c \"print('x')\"", "0000000"),
        ],
    )
    def test_accepts_a_command_and_a_commit_read_back_as_both(self, command, commit):
        """*Scope* item 1: the opening composed from a command and a commit
        is the one `read` reads them back from, so the writer and the arm
        share one spelling."""
        cell = CLOSED.ran(command, commit)
        assert cell == f"ran `{command}` at `{commit}`"
        assert CLOSED.read(cell) == (CLOSED.RAN, command, commit, None)

    @pytest.mark.parametrize(
        ("command", "commit"),
        [
            ("", "abc1234"),
            ("echo `date`", "abc1234"),
            ("a\nb", "abc1234"),
            ("a\rb", "abc1234"),
            ("x", "abc123"),
            ("x", "ABC1234"),
            ("x", COMMIT + "0"),
        ],
    )
    def test_refuses_what_a_value_cannot_hold(self, command, commit):
        """A command that is empty or holds a backtick or a line break, and
        a commit that is not 7 to 40 hexadecimal digits in lower case, are
        refused rather than written as a value `read` would refuse."""
        with pytest.raises(ValueError):
            CLOSED.ran(command, commit)


class Test_module:
    def test_the_refusal_names_each_opening(self):
        """S1: the sentence the arm refuses an unspelt value with names both
        openings, in double backticks, and the paragraph that gives them."""
        for opening in CLOSED.OPENINGS:
            assert f"`` {opening} ``" in CLOSED.UNSPELT, opening
        assert len(CLOSED.OPENINGS) == 2
        assert CLOSED.SECTION in CLOSED.UNSPELT


test_census = census_case(TARGET)
