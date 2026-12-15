"""`skills/verify/scripts/gate_report.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 3 moved the
units with them. The report's words are pinned verbatim where a person reads
them to decide what to do (contract rule 14), and `a_round` builds a round
record for the rows beneath `rounds`; the gate's own test file imports both."""

import pathlib

import conftest
import pytest
from conftest import (
    census_case,
    config_json,
    load_module,
    write,
)
from conftest import commit_everything_as_e as commit
from test_gate_file import a_reading
from test_gate_record import a_record

TARGET = "skills/verify/scripts/gate_report.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_report_under_test")
gate_base = load_module(
    ROOT / "skills/verify/scripts/gate_base.py", "gate_base_beside_gate_report"
)
gate_record = load_module(
    ROOT / "skills/verify/scripts/gate_record.py", "gate_record_beside_gate_report"
)
gate_compare = load_module(
    ROOT / "skills/verify/scripts/gate_compare.py", "gate_compare_beside_gate_report"
)
stamp = gate.gate_pieces.stamp_module()


def gate_module():
    """A fresh load of the report, for the cases that load their own."""
    return load_module(ROOT / TARGET, "gate_report_for_a_fresh_load")


class Test_suite_counts:
    def test_accepts_the_counts_in_pytests_order_and_words(self):
        record = a_record(
            sessions=1, counts={"weird": 1, "error": 2, "passed": 3, "failed": 1}
        )
        assert gate.suite_counts(record) == "1 failed, 3 passed, 2 errors, 1 weird"

    @pytest.mark.parametrize(
        "fields",
        [{}, {"unread": 1}, {"unplaced": 1}, {"counts": {}}],
        ids=["no-session", "unread", "unplaced", "nothing-counted"],
    )
    def test_refuses_a_count_nobody_can_vouch_for(self, fields):
        values = {"sessions": 1, "counts": {"passed": 1}}
        values.update(fields)
        if not fields:
            values["sessions"] = 0
        assert gate.suite_counts(a_record(**values)) is None


def a_round(*verdicts):
    """A round record in `templates/records/sdd-round.md`'s shape, one finding per
    `verdict:` value, each closed by a close block reading it, none where it
    is `open`."""
    fence = "`" * 3
    found = "".join(
        f"### {n}. x\n\n{fence}iadd\nseverity: should\nlocation: `a:{n}`\n"
        f"evidence: read `a:{n}`\n{fence}\n\nwhy\n\n"
        + (
            ""
            if verdict == "open"
            else f"{fence}iadd\nverdict: {verdict}\nanswer:\n{fence}\n\n"
        )
        for n, verdict in enumerate(verdicts, 1)
    )
    return (
        "# r — review round 1\n\n"
        f"{fence}iadd\ntarget: abc1234 against base\n{fence}\n\n## Findings\n\n{found}"
        "## Probes\n\n| Command | Result |\n|---|---|\n"
    )


class Test_grown:
    """`grown` reads the files the change grew past the guide against the
    merge base of HEAD and the base it is handed; the `repo` fixture's
    `feature/x` is a branch at the commit HEAD starts from."""

    def test_accepts_a_file_the_branch_grew_past_the_guide(self, repo):
        value = {"guide": 2, "paths": ["src/**"]}
        write(repo, "agentory/config.json", config_json(("File length", value)))
        write(repo, "src/long.py", "a\nb\nc\nd\n")
        commit(repo, "a file the branch grew past the guide")
        reading = gate.grown(str(repo), str(repo / "agentory"), "feature/x")
        assert reading.grew == [("src/long.py", 4, 0)], reading
        assert reading.guide == 2

    def test_refuses_to_name_a_file_where_the_base_shares_no_commit_with_head(
        self, repo
    ):
        value = {"guide": 2, "paths": ["src/**"]}
        write(repo, "agentory/config.json", config_json(("File length", value)))
        write(repo, "src/long.py", "a\nb\nc\nd\n")
        commit(repo, "a file the branch grew past the guide")
        reading = gate.grown(str(repo), str(repo / "agentory"), "0" * 40)
        assert reading.grew == [], reading


class Test_once_rows:
    def test_accepts_the_heading_and_one_row_per_file_after_a_blank_line(self):
        assert gate.once_rows(["a.py", "b c.py"]) == [
            "",
            gate.ONCE_HEADING,
            f"  a.py  {gate_compare.ONE_OF_TWO}",
            f"  b c.py  {gate_compare.ONE_OF_TWO}",
        ]

    def test_refuses_to_print_a_heading_over_no_file(self):
        assert gate.once_rows([]) == []


class Test_recorded_rows:
    def test_accepts_a_heading_and_a_row_for_each_file_of_each_list(self):
        """#1985, S1 and S5: the files the base's record holds failing and the
        files named by hand, each under its own heading after a blank line."""
        assert gate.recorded_rows(["a.py"], ["b c.py"]) == [
            "",
            gate.ON_BASE_HEADING,
            f"  a.py  {gate_compare.ON_BASE}",
            "",
            gate.BY_HAND_HEADING,
            "  b c.py  named by hand",
        ]

    def test_refuses_to_print_a_heading_over_no_file(self):
        assert gate.recorded_rows([], []) == []
        assert gate.recorded_rows(["a.py"], []) == gate.recorded_rows(["a.py"], [])[:3]
        assert gate.BY_HAND_HEADING not in gate.recorded_rows(["a.py"], [])


class Test_grew_lines:
    def test_accepts_one_line_per_grown_file_with_its_count_and_the_guide(self):
        """A5 of #1727: one report line per grown file, in the reading's
        order, naming the file in backticks, its count and the guide, and
        none for a reading that names no file."""
        found = a_reading(("src/b.py", 4, 0), ("src/a b.py", 5, 1))
        assert gate.grew_lines(found) == [
            gate.GREW_LINE.format(guide=3, path="`src/b.py`", count=4),
            gate.GREW_LINE.format(guide=3, path="`src/a b.py`", count=5),
        ]
        assert gate.grew_lines(a_reading()) == []

    def test_refuses_a_path_the_grew_line_cannot_hold_naming_it_left_out(self):
        """H4 of #1727: a file whose path holds a backtick or a line break
        keeps its report line, with the path written as JSON writes a
        string so the line stays one line, and the line says the recorded
        run leaves it out. Seen red with the JSON spelling taken out, and
        with `LEFT_OUT` taken out, each where the line named the path as
        any other."""
        found = a_reading(("src/a`b.py", 5, 1), ("src/a\nb", 6, 0))
        assert gate.grew_lines(found) == [
            gate.GREW_LINE.format(guide=3, path='"src/a`b.py"', count=5)
            + gate.gate_file.LEFT_OUT,
            gate.GREW_LINE.format(guide=3, path='"src/a\\nb"', count=6)
            + gate.gate_file.LEFT_OUT,
        ]


# The table the old generator's records carried, which the check's reader
# refuses.
OLD_RECORD = (
    "# r — review round 1\n\n## Verdicts\n\n"
    "| # | Finding | Location | Verdict | Grounds |\n|---|---|---|---|---|\n"
    "| 1 | x | `a:1` | deferred #9 | g |\n"
)


class Test_rounds_rows:
    def test_accepts_the_count_and_every_records_deferred_homes(self, tmp_path):
        """`deferred` is counted through the check's reader, so a record it
        refuses adds nothing beneath `rounds`, and the records it reads add
        every home they name."""
        item = tmp_path / "1799000002-x"
        write(item, "trail/rounds/round-1.md", a_round("deferred #7", "fixed abc1234"))
        write(item, "trail/rounds/round-2.md", a_round("deferred #8"))
        write(item, "trail/rounds/round-3.md", a_round("deferred #9", "deferred"))
        write(item, "trail/rounds/round-4.md", a_round("**deferred** #9"))
        write(item, "trail/rounds/round-5.md", OLD_RECORD)
        write(
            item,
            "trail/rounds/round-6.md",
            a_round("deferred #9").replace("verdict:", "V:"),
        )
        rows = gate.rounds_rows(str(item))
        assert rows == [("rounds", "6"), ("", "2 deferred → #7, #8")], rows

    def test_refuses_a_deferral_row_where_nothing_was_deferred(self, tmp_path):
        item = tmp_path / "1799000003-y"
        assert gate.rounds_rows(str(item)) == [("rounds", "0")]
        write(item, "trail/rounds/round-1.md", a_round("fixed abc1234"))
        assert gate.rounds_rows(str(item)) == [("rounds", "1")]


def checks(suite=0, chain_code=0):
    return {
        gate.gate_check.SUITE: gate.gate_check.Check(
            gate.gate_check.SUITE, suite, "", "/k/suite.txt"
        ),
        gate.gate_check.CHAIN_NAME: gate.gate_check.Check(
            gate.gate_check.CHAIN_NAME, chain_code, "", "/k/chain.txt"
        ),
    }


class Test_panel:
    def test_accepts_a_run_with_counts_a_branch_and_a_ref(self, tmp_path):
        base = gate_base.Base("base", "aaa1111", "origin/base", "bbb2222")
        run = a_record(sessions=1, counts={"passed": 3, "skipped": 1})
        rows = gate.panel("ccc3333", base, checks(), None, branch="feature", run=run)
        assert rows == [
            ("tree", "ccc3333"),
            ("", "feature"),
            ("base", "bbb2222  origin/base"),
            None,
            ("suite", "✓ 3 passed · 1 skipped"),
            ("chain", "✓ exit 0"),
        ]

    def test_accepts_the_item_and_the_gate_row(self, tmp_path):
        base = gate_base.Base("main", "aaa1111", "main", "aaa1111")
        item = tmp_path / "1799000005-z"
        item.mkdir()
        rows = gate.panel("c", base, checks(), str(item), "tree 1.0")
        assert ("item", "1799000005") in rows
        assert ("gate", "tree 1.0") in rows
        assert rows[-1] == ("rounds", "0")

    def test_refuses_to_print_a_ref_that_is_the_commit_or_counts_it_has_not(self):
        base = gate_base.Base("aaa1111", "aaa1111", "aaa1111", "aaa1111")
        rows = gate.panel("c", base, checks(suite=0), None, run=None)
        assert ("base", "aaa1111") in rows
        assert ("suite", "exit 0") in rows
        assert not any(row and row[0] in ("", "item", "gate") for row in rows)

    def test_refuses_a_value_wider_than_the_frame_and_continues_a_list(self):
        width = stamp.PANEL_VALUE_WIDTH
        long_ref = "origin/" + "r" * 60
        base = gate_base.Base("x", "aaa1111", long_ref, "bbb2222")
        counts = {name: 1000 for name in ("failed", "passed", "skipped", "xfailed")}
        rows = gate.panel(
            "t" * 50,
            base,
            checks(),
            None,
            branch="b" * 60,
            run=a_record(sessions=1, counts=counts),
        )
        assert all(row is None or len(row[1]) <= width for row in rows), rows
        assert ("", "b" * (width - 3) + "...") in rows
        ((_, based),) = [row for row in rows if row and row[0] == "base"]
        assert based.startswith("bbb2222  ...") and based.endswith("rrr")
        suite = [row for row in rows if row and row[0] in ("suite", "")][1:]
        assert suite[0][1].startswith("✓ 1000 failed")
        assert suite[1][0] == "" and suite[1][1].endswith("1000 xfailed")
        assert long_ref.startswith("origin/") and len(based) == width

    def test_the_panel_prints_the_ref_on_the_base_row(self):
        """The ref beside the base commit is the half of the stamp a reader uses
        to tell a fresh base from a stale one. Since #832's S5a it is the `base`
        row itself, beside the commit, and the panel has no `from` row."""
        mod = gate_module()
        base = gate_base.Base("base", "aaaaaaa", "origin/base", "bbbbbbb")
        checks = {
            name: mod.gate_check.Check(name, 0, "1 passed in 0.1s", "out.txt")
            for name in (mod.gate_check.SUITE, mod.gate_check.CHAIN_NAME)
        }
        rows = mod.panel("ccccccc", base, checks, None)
        labels = [row[0] for row in rows if row]
        assert "from" not in labels, f"the panel still has a `from` row: {labels}"
        assert ("base", "bbbbbbb  origin/base") in rows, rows


# Pinned verbatim, because a person reads it on the failure form and decides
# from it whether to open the kept file (contract rule 14). It names every
# cause of a missing record, never one as the only one (#825, #869).
NO_RECORD_HERE = (
    "no pytest the command ran here left a record of the gate's recorder (the "
    "command started no pytest, because a part before its runner failed or it has none; "
    "none it started loaded the recorder; or the one that did could not write "
    "its record and warned 'agentic_pytest_record: no record written' in "
    "suite.txt), so this exit code is not a count of failing tests"
)

# Pinned verbatim for the same reason (contract rule 14): it is the one line
# that says why a suite whose command exited 0 failed (#883, #1301).
NOT_PASSED_AT_EXIT_0 = (
    "the command exited 0, and the gate fails the suite all the same because a "
    "pytest session it ran did not pass by its own record: either it stopped "
    "part-way, and a stop such as pytest.exit() or os._exit() chooses the exit "
    "code itself, or it ended with exit 1, and a later hook or a part of the "
    "command after pytest chose the command's exit; so an exit of 0 says "
    "neither that "
    "the session ran every test it collected nor that nothing it ran failed"
)

# Pinned verbatim for the same reason (contract rule 14): the heading over a
# failing suite's files, the line naming the second run's output, and the
# heading over the files a run that passed on its second run names, each of
# which a person reads to tell which run a word came from (#1716).
COMPARED_AT_BASE = (
    "failing test files, run a second time here, then compared at the base "
    "unless they read `failing in one run of two`:"
)
AGAIN_LINE = (
    "the command's second run here: exit 1, 1 failed, 1 passed; full output: "
    "/k/suite-again.txt"
)
ONCE_HEADING = (
    "failing test files of the command's first run here, which its second run "
    "here passed:"
)


def a_counted_record(sessions=1, **counts):
    """A `RunRecord` of SESSIONS sessions whose counts are COUNTS."""
    return a_record(sessions=sessions, counts=dict(counts))


class Test_failure_lines:
    @pytest.mark.parametrize(
        "name, text, record, said",
        [
            # #448's case: the shell never reached the suite. The wording is
            # the machine's own language, which is why the line does not read it.
            (
                "suite",
                "'bin' is not recognized as an internal or external command,\n",
                None,
                True,
            ),
            ("suite", "", a_counted_record(sessions=0), True),
            # A printed summary is no record (#869): the form says no record.
            ("suite", "F\n1 failed in 0.01s\n", None, True),
            # A record's counts are what the form shows instead.
            ("suite", "", a_counted_record(failed=1), False),
            ("suite", "", a_counted_record(error=1), False),
            # Any other check's output was never a pytest run.
            ("ledger", "BROKEN a#b@c\n", None, False),
        ],
    )
    def test_a_failing_suite_with_no_record_says_it_is_not_a_count(
        self, name, text, record, said
    ):
        """A5. The line is keyed on what is missing, a record of the row's own
        pytest, and not on an exit code: `cmd.exe` exits 1 for a command it
        cannot find, which is pytest's own 1; nor on a summary the row printed,
        which anything the row runs can print (#869)."""
        gate = gate_module()
        lines = gate.failure_lines(
            gate.gate_check.Check(name, 1, text, "/x/out.txt"), None, record
        )
        assert (NO_RECORD_HERE in lines) is said, lines
        assert lines[0] == "exit 1", lines
        assert lines[-1] == "full output: /x/out.txt", lines
        if name == "suite" and not said:
            assert gate.suite_counts(record) in lines, lines
        assert not hasattr(gate, "NO_SUMMARY")

    def test_names_each_case_of_a_file_the_base_does_not_fail(self):
        """S21 of #1985: under the files' rows, a line for each case a run at
        `HEAD` failed that the base's record does not hold failing, in the
        order given. Seen red with the lines left out."""
        check = gate.gate_check.Check(gate.gate_check.SUITE, 1, "", "/k/suite.txt")
        lines = gate.failure_lines(
            check,
            {"t/a.py": gate.gate_compare.NEW},
            a_counted_record(failed=1),
            None,
            {"t/a.py": ["t/a.py::x", "t/a.py::y[1]"]},
        )
        at = lines.index("  t/a.py  new")
        assert lines[at + 1 : at + 3] == [
            gate.NOT_AT_BASE.format(path="t/a.py", case="t/a.py::x"),
            gate.NOT_AT_BASE.format(path="t/a.py", case="t/a.py::y[1]"),
        ]

    def test_accepts_a_failing_suite_compared_at_the_base_with_its_counts(self):
        check = gate.gate_check.Check(
            gate.gate_check.SUITE, 1, "first\nsecond\n", "/k/suite.txt"
        )
        record = a_record(sessions=1, counts={"failed": 1}, unended=2, unpassed=2)
        lines = gate.failure_lines(check, {"t/a.py": gate.gate_compare.NEW}, record)
        assert lines[:4] == ["exit 1", "first", "second", gate.COMPARED_AT_BASE]
        assert lines[4] == "  t/a.py  new"
        assert lines[5] == gate.UNENDED_HERE.format(count=2)
        assert lines[-2:] == ["1 failed", "full output: /k/suite.txt"]
        assert NOT_PASSED_AT_EXIT_0 not in lines

    def test_accepts_a_suite_that_exited_0_and_says_why_it_failed(self):
        """S4 of #883 and #1301: the line comes for an exit of 0 alone, after
        the check's first lines and ahead of the count of stopped sessions,
        and a red session that stopped nothing gets it with no such count."""
        check = gate.gate_check.Check(
            gate.gate_check.SUITE, 0, "first\n", "/k/suite.txt"
        )
        record = a_record(sessions=1, counts={"passed": 1}, unended=1, unpassed=1)
        lines = gate.failure_lines(check, None, record)
        assert lines == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            gate.UNENDED_HERE.format(count=1),
            "1 passed",
            "full output: /k/suite.txt",
        ]
        red = a_record(sessions=1, counts={"failed": 1}, unpassed=1)
        assert gate.failure_lines(check, None, red) == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            "1 failed",
            "full output: /k/suite.txt",
        ]
        finished = a_record(sessions=1, counts={"passed": 1})
        assert NOT_PASSED_AT_EXIT_0 not in gate.failure_lines(check, None, finished)

    def test_accepts_the_exit_0_line_above_the_files_and_at_no_other_exit(self):
        """#883 round 1: a test failed before the stop, so the suite at exit 0
        lists a file, and the line still comes directly under the check's
        first lines. An interrupt, an internal error or a usage error with a
        stopped session exits 2, 3 or 4, and the line is never said there."""
        record = a_record(
            sessions=1, counts={"failed": 1, "passed": 1}, unended=1, unpassed=1
        )
        check = gate.gate_check.Check(
            gate.gate_check.SUITE, 0, "first\n", "/k/suite.txt"
        )
        lines = gate.failure_lines(check, {"t/a.py": gate.gate_compare.NEW}, record)
        assert lines[:5] == [
            "exit 0",
            "first",
            NOT_PASSED_AT_EXIT_0,
            gate.COMPARED_AT_BASE,
            "  t/a.py  new",
        ]
        for code in (2, 3, 4):
            check = gate.gate_check.Check(
                gate.gate_check.SUITE, code, "first\n", "/k/suite.txt"
            )
            assert NOT_PASSED_AT_EXIT_0 not in gate.failure_lines(check, None, record)

    def test_accepts_the_word_of_one_run_of_two_and_names_the_second_runs_output(
        self,
    ):
        """H1 of #1716: a file the two runs here read `failing in one run of
        two` stands in the row shape of every other word, and the form names
        where the second run's output is kept, with that run's exit and
        counts."""
        check = gate.gate_check.Check(gate.gate_check.SUITE, 1, "", "/k/suite.txt")
        again = gate.gate_check.Check(
            gate_record.AGAIN_RUN, 1, "", "/k/suite-again.txt"
        )
        lines = gate.failure_lines(
            check,
            {"t/f.py": gate.gate_compare.ONE_OF_TWO, "t/n.py": gate.gate_compare.NEW},
            a_counted_record(failed=2),
            (again, a_counted_record(failed=1, passed=1)),
        )
        assert lines[1:4] == [
            COMPARED_AT_BASE,
            "  t/f.py  failing in one run of two",
            "  t/n.py  new",
        ]
        assert lines[-2:] == ["full output: /k/suite.txt", AGAIN_LINE]

    def test_refuses_to_call_files_compared_where_no_record_was_left(self):
        check = gate.gate_check.Check(gate.gate_check.SUITE, 1, "", "/k/suite.txt")
        lines = gate.failure_lines(
            check, {"t/a.py": gate.gate_compare.NO_RECORD_AT_HEAD}, None
        )
        assert gate.NAMED_BY_FAILED_LINES in lines
        assert gate.COMPARED_AT_BASE not in lines
        assert lines[-2] == gate.NO_RECORD_HERE
        lost = gate.failure_lines(
            check, {"t/a.py": gate.gate_compare.NOT_CHECKED_OUT}, a_record()
        )
        assert gate.BASE_NOT_CHECKED_OUT in lost

    def test_refuses_counts_for_a_record_that_passed_lines_over(self):
        check = gate.gate_check.Check(gate.gate_check.SUITE, 1, "", "/k/suite.txt")
        record = a_record(sessions=1, counts={"failed": 1}, unread=1, unplaced=2)
        lines = gate.failure_lines(check, None, record)
        assert gate.UNPLACED.format(count=2) in lines
        assert gate.UNREAD_HERE.format(count=1) in lines
        assert "1 failed" not in lines


test_census = census_case(TARGET)
