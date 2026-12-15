"""`skills/verify/scripts/gate_on_base.py`, one class per function. `judge` is
driven with the words and records a run leaves, as `a_record` builds them, so
each of the run's kinds of failure has a case that holds it as the gate reads
it; the gate's own runs over a repository are
`tests/skills/test_broad_gate.py`'s."""

import pathlib

import conftest
import pytest
from conftest import census_case, load_module
from test_gate_record import a_record

TARGET = "skills/verify/scripts/gate_on_base.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_on_base_under_test")
compare = gate.gate_compare

SUITE = "suite"
NEW_Q = f"{compare.NEW}? not measured"


def ran(**fields):
    """The `(Check, RunRecord)` pair of a second run, its record built from
    FIELDS; the check is not read."""
    return (None, a_record(sessions=1, **fields))


def judged(verdicts, again_failing=None, named=(), failed=(SUITE,), **fields):
    """`judge` over a first run that failed every file of VERDICTS and a
    second run that failed AGAIN_FAILING, every file of VERDICTS where None."""
    files = list(verdicts)
    head = a_record(sessions=1, failing=dict.fromkeys(files))
    second = ran(
        failing=dict.fromkeys(files if again_failing is None else again_failing),
        **fields,
    )
    return gate.judge(list(failed), SUITE, head, second, verdicts, list(named))


class Test_left_out:
    def test_accepts_a_path_an_entry_can_hold(self):
        assert not gate.left_out("tests/a b.py")

    @pytest.mark.parametrize("path", ["a`b.py", "a\nb.py", "a\rb.py"], ids=repr)
    def test_refuses_a_backtick_and_a_line_break(self, path):
        """S9 of #1985: the line would end at the backtick or the break, and
        leave the file out. Seen red with the check taken out."""
        assert gate.left_out(path)


class Test_named_new:
    def test_accepts_each_new_question_word(self):
        assert gate.named_new(compare.NO_RECORD_AT_HEAD)
        assert gate.named_new(compare.NOT_CHECKED_OUT)

    def test_refuses_the_words_that_measured_a_file(self):
        assert not gate.named_new(compare.NEW)
        assert not gate.named_new(compare.ON_BASE)


class Test_judge:
    def test_accepts_files_the_base_fails_too_on_the_base_line(self):
        """S1: each file the second run failed reads `failing on base too`."""
        found = judged({"a.py": compare.ON_BASE, "b.py": compare.ON_BASE})
        assert found == gate.Recorded(["a.py", "b.py"], [], [])

    def test_accepts_a_file_of_one_run_of_two_beside_them(self):
        """S2: the first run also failed a file the second run holds passing."""
        verdicts = {"a.py": compare.ON_BASE, "o.py": compare.ONE_OF_TWO}
        found = judged(verdicts, again_failing=["a.py"])
        assert found == gate.Recorded(["a.py"], [], ["o.py"])

    def test_refuses_a_file_the_branch_broke_whatever_is_named(self):
        """S3: `new` fails the run, named or not. Seen red with the word
        read as one that passes."""
        verdicts = {"a.py": compare.ON_BASE, "n.py": compare.NEW}
        assert judged(verdicts, named=["n.py"]) is None

    def test_refuses_a_file_nothing_measured_unless_it_is_named(self):
        """S4 and S5."""
        verdicts = {"a.py": compare.ON_BASE, "q.py": NEW_Q}
        assert judged(verdicts) is None
        found = judged(verdicts, named=["q.py"])
        assert found == gate.Recorded(["a.py"], ["q.py"], [])

    def test_refuses_to_name_a_file_the_gates_own_reading_places(self):
        """S7: a file named by hand that the base fails too stays on the
        base's line, and one the run holds passing is on neither."""
        verdicts = {"a.py": compare.ON_BASE, "o.py": compare.ONE_OF_TWO}
        found = judged(verdicts, again_failing=["a.py"], named=["a.py", "o.py"])
        assert found == gate.Recorded(["a.py"], [], ["o.py"])

    @pytest.mark.parametrize(
        "word", [compare.NEW, compare.ON_BASE, NEW_Q], ids=["new", "base", "new?"]
    )
    def test_refuses_a_file_only_the_first_run_failed_that_reads_no_one_of_two(
        self, word
    ):
        """The first run failed a file the second run's record cannot show
        passing, so the base read it. Each other file the first run failed
        reads `failing in one run of two` and no other word. Seen red with the
        word left unread."""
        verdicts = {"a.py": compare.ON_BASE, "f.py": word}
        assert judged(verdicts, again_failing=["a.py"], named=["f.py"]) is None

    def test_refuses_a_file_only_the_second_run_failed(self):
        """The file the second run failed reads `failing in one run of two`
        where the first run holds it passing: it is no file of either line."""
        verdicts = {"a.py": compare.ON_BASE, "o.py": compare.ONE_OF_TWO}
        assert judged(verdicts, again_failing=["a.py", "o.py"]) is None

    def test_refuses_a_run_where_another_check_failed(self):
        """S8."""
        verdicts = {"a.py": compare.ON_BASE}
        assert judged(verdicts, failed=[SUITE, "chain"]) is None
        assert judged(verdicts, failed=["chain"]) is None

    @pytest.mark.parametrize("field", ["unended", "unplaced_red", "unread"], ids=str)
    def test_refuses_a_second_run_that_left_something_out(self, field):
        """S8: a session that stopped part-way, a report left out of every
        list and a line that did not parse each hide a failure from the
        record. Seen red with the one field's guard taken out."""
        verdicts = {"a.py": compare.ON_BASE}
        assert judged(verdicts, **{field: 1}) is None

    def test_refuses_a_second_run_that_failed_no_file(self):
        verdicts = {"o.py": compare.ONE_OF_TWO}
        assert judged(verdicts, again_failing=[]) is None

    def test_refuses_a_path_a_line_cannot_hold(self):
        """S9."""
        assert judged({"a`b.py": compare.ON_BASE}) is None
        assert judged({"a.py": NEW_Q}, named=["a.py"]) is not None
        assert judged({"a\nb.py": NEW_Q}, named=["a\nb.py"]) is None

    def test_refuses_a_run_with_no_failing_file_read(self):
        head = a_record(sessions=1)
        assert gate.judge([SUITE], SUITE, head, None, None, ["a.py"]) is None
        assert gate.judge([SUITE], SUITE, head, None, {}, []) is None

    def test_refuses_a_failed_first_run_with_no_second_run(self):
        head = a_record(sessions=1, failing={"a.py": None})
        verdicts = {"a.py": compare.ON_BASE}
        assert gate.judge([SUITE], SUITE, head, None, verdicts, []) is None

    def test_accepts_the_files_named_by_hand_where_the_command_started_no_pytest(self):
        head = a_record()
        found = gate.judge([SUITE], SUITE, head, None, None, ["a.py", "b.py", "a.py"])
        assert found == gate.Recorded([], ["a.py", "b.py"], [])

    def test_refuses_a_failure_nobody_named(self):
        head = a_record()
        assert gate.judge([SUITE], SUITE, head, None, None, []) is None

    def test_reads_each_file_a_failed_line_names_as_a_file_to_name(self):
        head = a_record()
        words = {"a.py": compare.NO_RECORD_AT_HEAD, "b.py": compare.NO_RECORD_AT_HEAD}
        assert gate.judge([SUITE], SUITE, head, None, words, ["a.py"]) is None
        found = gate.judge([SUITE], SUITE, head, None, words, ["a.py", "b.py"])
        assert found == gate.Recorded([], ["a.py", "b.py"], [])

    def test_refuses_a_named_path_a_line_cannot_hold(self):
        assert gate.judge([SUITE], SUITE, a_record(), None, None, ["a`b.py"]) is None

    def test_refuses_another_check_that_failed(self):
        failed = [SUITE, "mode"]
        assert gate.judge(failed, SUITE, a_record(), None, None, ["a.py"]) is None


test_census = census_case(TARGET)
