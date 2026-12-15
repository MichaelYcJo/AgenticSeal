"""`skills/verify/scripts/gate_compare.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 3 moved the
units with them. `_repo_template` is the fixture repository the comparison
runs over and the gate's own runs copy: a repository on `feature`, one commit
ahead of `base`, with two more branches that hold a red suite; the gate's own
test file imports it with `ITEM` and `OVERVIEW`."""

import pathlib
import shutil

import conftest
import pytest
from conftest import (
    census_case,
    git,
    git_out,
    load_module,
)
from test_gate_base import history
from test_gate_key import SUITE_ROW, config_of
from test_gate_record import FAILING_TEST, PASSING_TEST, a_record
from test_settle import past_the_bound, unanswered

TARGET = "skills/verify/scripts/gate_compare.py"

ROOT = pathlib.Path(conftest.ROOT)
ITEM = "agentory/threads/1799000001-a-gated-work-item"
OVERVIEW = (
    "# overview\n\n## Not verified\n\n- nothing\n  why: the fixture verifies nothing\n"
)

gate = load_module(ROOT / TARGET, "gate_compare_under_test")


class Test_module:
    def test_the_words_a_failing_file_reads_are_these(self):
        """A person reads each of the three on the failure form and decides
        from it whether the file is theirs to fix (contract rule 14)."""
        assert (gate.NEW, gate.ON_BASE, gate.ONE_OF_TWO) == (
            "new",
            "failing on base too",
            "failing in one run of two",
        )


class Test_failing_files:
    def test_accepts_each_file_once_in_first_seen_order(self):
        text = (
            "FAILED tests/b c.py::t - x\nFAILED tests/a.py::t\n"
            "FAILED tests/b c.py::u - y\n  FAILED not/at/the/start.py::t\n"
        )
        assert gate.failing_files(text) == ["tests/b c.py", "tests/a.py"]

    def test_refuses_a_line_that_is_not_a_failure(self):
        assert gate.failing_files("PASSED tests/a.py::t\nERROR tests/b.py\n") == []


# The base's record of a file `f.py` that failed there, for the cases that give
# `base_word` the cases a run at `HEAD` failed (S21 of #1985).
BY_CASE = {"sessions": 1, "collected": {"f.py"}, "failing": {"f.py": None}}


class Test_base_word:
    def test_accepts_a_file_the_base_fails_or_passes(self):
        record = a_record(
            sessions=1, failing={"a.py": None}, collected={"a.py", "b.py"}
        )
        assert gate.base_word(record, 1, "a.py") == gate.ON_BASE
        assert gate.base_word(record, 1, "b.py") == gate.NEW
        assert gate.base_word(a_record(sessions=1), 0, "c.py") == gate.NEW

    def test_refuses_new_where_the_base_did_not_measure_the_file(self):
        assert gate.base_word(a_record(), 0, "a.py") == gate.NO_RECORD
        assert gate.base_word(a_record(sessions=1), 4, "a.py") == (
            gate.NOT_REACHED.format(code=4)
        )

    @pytest.mark.parametrize(
        ("fields", "word"),
        [
            ({"unplaced_red": 2, "unended": 1, "unread": 1}, "UNPLACED_AT_BASE"),
            ({"unended": 3, "unread": 1}, "UNENDED_AT_BASE"),
            ({"unread": 4}, "UNREAD_AT_BASE"),
        ],
    )
    def test_refuses_new_from_a_record_that_left_something_out(self, fields, word):
        record = a_record(sessions=1, collected={"a.py"}, **fields)
        count = next(iter(fields.values()))
        assert gate.base_word(record, 1, "a.py") == getattr(gate, word).format(
            count=count
        )

    def test_accepts_a_file_whose_every_case_the_base_fails(self):
        record = a_record(failing_cases={"f.py": {"a", "b"}}, **BY_CASE)
        assert gate.base_word(record, 1, "f.py", {"a"}) == gate.ON_BASE
        assert gate.base_word(record, 1, "f.py", {"a", "b"}) == gate.ON_BASE

    def test_refuses_a_file_where_a_case_is_one_the_base_does_not_fail(self):
        """The base fails `a` and not `c`, so the file reads as one the base
        failed nothing of. Seen red with the comparison taken out, where the
        word stays `failing on base too`."""
        record = a_record(failing_cases={"f.py": {"a"}}, **BY_CASE)
        assert gate.base_word(record, 1, "f.py", {"a", "c"}) == gate.NEW

    def test_refuses_a_case_with_no_node_id(self):
        record = a_record(failing_cases={"f.py": {"a", None}}, **BY_CASE)
        assert gate.base_word(record, 1, "f.py", {None}) == gate.NEW

    def test_compares_a_failed_collection_of_the_file_as_a_case(self):
        """S21 of #1985: a failed collection of the file reads `""` as its case
        name. The base holding it failing is the base failing that collection;
        a base that fails other cases of the file and not its collection reads
        the file `new`. Seen red with the empty name taken for no case."""
        held = a_record(failing_cases={"f.py": {""}}, **BY_CASE)
        assert gate.base_word(held, 1, "f.py", {""}) == gate.ON_BASE
        other = a_record(failing_cases={"f.py": {"a"}}, **BY_CASE)
        assert gate.base_word(other, 1, "f.py", {""}) == gate.NEW
        assert gate.base_word(held, 1, "f.py", {"a"}) == gate.NEW

    def test_reads_a_base_that_left_something_out_as_unmeasured(self):
        """The file's other cases failed at the base and the record left a
        report out of every list, so one of them may be the case: the word is
        the one that names the count."""
        record = a_record(failing_cases={"f.py": {"a"}}, unplaced_red=2, **BY_CASE)
        word = gate.base_word(record, 1, "f.py", {"c"})
        assert word == gate.UNPLACED_AT_BASE.format(count=2)

    def test_compares_the_file_alone_where_no_cases_are_given(self):
        record = a_record(failing_cases={"f.py": {"a"}}, **BY_CASE)
        assert gate.base_word(record, 1, "f.py") == gate.ON_BASE


class Test_words_of_two_runs:
    def test_accepts_a_file_one_run_fails_and_the_other_holds_passing(self):
        """S1 and S4 of #1716: a file the first run fails and the second
        holds passing with nothing left out reads `failing in one run of
        two`, and so does a file the second run alone fails that the first
        holds passing, or never collected in a run that exited 0."""
        first = a_record(sessions=1, failing={"f.py": None}, collected={"f.py", "g.py"})
        second = a_record(
            sessions=1, failing={"g.py": None}, collected={"f.py", "g.py"}
        )
        assert gate.words_of_two_runs(first, 1, second, 1) == {
            "f.py": gate.ONE_OF_TWO,
            "g.py": gate.ONE_OF_TWO,
        }
        late = a_record(sessions=1, failing={"h.py": None}, collected={"h.py"})
        assert gate.words_of_two_runs(a_record(sessions=1), 0, late, 1) == {
            "h.py": gate.ONE_OF_TWO
        }

    @pytest.mark.parametrize(
        ("fields", "code"),
        [
            ({"sessions": 0}, 1),
            ({"collected": set()}, 2),
            ({"unended": 1}, 1),
            ({"unplaced_red": 1}, 1),
            ({"unread": 1}, 0),
            ({"failing": {"f.py": None}}, 1),
        ],
        ids=[
            "no-record",
            "not-collected-at-a-non-zero-exit",
            "stopped-part-way",
            "left-reports-out",
            "unread-line",
            "failed-in-both",
        ],
    )
    def test_refuses_the_word_where_the_other_run_cannot_show_the_file_passing(
        self, fields, code
    ):
        """S2 and S5 of #1716: a file both runs fail, or that the other
        run's record cannot show passing, is sent to the base, which the
        words give as None; the same test holds a file the second run alone
        fails against the first run's record."""
        values = {"sessions": 1, "collected": {"f.py"}}
        values.update(fields)
        other = a_record(**values)
        failing = a_record(sessions=1, failing={"f.py": None}, collected={"f.py"})
        assert gate.words_of_two_runs(failing, 1, other, code) == {"f.py": None}
        if "failing" not in fields:
            assert gate.words_of_two_runs(other, code, failing, 1) == {"f.py": None}


@pytest.fixture(scope="module")
def _repo_template(tmp_path_factory):
    """A repository on `feature`, one commit ahead of `base`, which holds a
    one-test suite, the config key and an overview. Two branches start from
    `base` beside it and are never checked out: `red-base` adds a failing
    `tests/test_two.py`, and `red-elsewhere` a failing `tests/test_red.py`,
    the bases a comparison asks about. Built once, and copied for each case
    by `tests/conftest.py#repo`."""
    d = tmp_path_factory.mktemp("gate-template") / "repo"
    history(
        d,
        (
            "base",
            None,
            {
                "tests/test_one.py": PASSING_TEST,
                "agentory/config.json": config_of(),
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{ITEM}/gaps.md": OVERVIEW,
            },
        ),
        ("red-base", "base", {"tests/test_two.py": FAILING_TEST}),
        ("red-elsewhere", "base", {"tests/test_red.py": FAILING_TEST}),
        ("feature", "base", {"README.md": "# a fixture\n"}),
        head="feature",
    )
    return d


class Test_compare_at_base:
    """`compare_at_base` reads the base's commit and never `HEAD`'s, so a
    case gives it the base it asks about: `base`, which lacks
    `tests/test_two.py`, or `red-base` or `red-elsewhere` of
    `_repo_template`."""

    def test_accepts_a_file_the_base_never_had_as_new(self, repo, tmp_path):
        words = gate.compare_at_base(
            str(repo), "base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NEW}
        assert (tmp_path / "suite-at-base.txt").is_file()
        assert len(git_out(repo, "worktree", "list").splitlines()) == 1

    def test_accepts_a_file_the_base_fails_too(self, repo, tmp_path):
        words = gate.compare_at_base(
            str(repo), "red-base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.ON_BASE}

    def test_refuses_new_for_a_file_a_red_base_never_collected(self, repo, tmp_path):
        """The base's run exited non-zero and never collected the file, so it
        may have stopped before reaching it, and the word carries the exit."""
        words = gate.compare_at_base(
            str(repo), "red-elsewhere", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NOT_REACHED.format(code=1)}

    def test_names_the_cases_a_file_the_base_fails_does_not_fail_there(
        self, repo, tmp_path
    ):
        """S21 of #1985, over a real run at `red-base`, which fails
        `tests/test_two.py::test_two`: a case of the file the base does not
        fail reads the file `new` and is named in UNHELD, and a case it does
        fail reads `failing on base too` and is named nowhere."""
        unheld = {}
        words = gate.compare_at_base(
            str(repo),
            "red-base",
            SUITE_ROW,
            ["tests/test_two.py"],
            str(tmp_path),
            {"tests/test_two.py": {"test_two", "x"}},
            unheld,
        )
        assert words == {"tests/test_two.py": gate.NEW}
        assert unheld == {"tests/test_two.py": ["tests/test_two.py::x"]}
        unheld = {}
        words = gate.compare_at_base(
            str(repo),
            "red-base",
            SUITE_ROW,
            ["tests/test_two.py"],
            str(tmp_path / "again"),
            {"tests/test_two.py": {"test_two"}},
            unheld,
        )
        assert words == {"tests/test_two.py": gate.ON_BASE}
        assert unheld == {}

    def test_names_a_failed_line_with_no_node_id_even_where_the_base_holds_one(
        self, repo, tmp_path, monkeypatch
    ):
        """S21 of #1985: a case with no node id is one the base's record does
        not hold, whether or not that record holds a line of its own with
        none. Seen red with the name left to the base's set."""
        held = a_record(
            sessions=1,
            collected={"f.py"},
            failing={"f.py": None},
            failing_cases={"f.py": {None, "a"}},
        )
        monkeypatch.setattr(gate.gate_record, "read_record", lambda *a: held)
        unheld = {}
        words = gate.compare_at_base(
            str(repo),
            "base",
            SUITE_ROW,
            ["f.py"],
            str(tmp_path),
            {"f.py": {None, "a"}},
            unheld,
        )
        assert words == {"f.py": gate.NEW}
        assert unheld == {"f.py": [gate.NO_NODE_ID]}

    def test_names_a_failed_collection_by_its_file_alone(
        self, repo, tmp_path, monkeypatch
    ):
        """S21 of #1985, the nit of round 2: a collection of the file the base
        does not fail is named by the file, and a case by `<file>::<case>`."""
        held = a_record(
            sessions=1,
            collected={"f.py"},
            failing={"f.py": None},
            failing_cases={"f.py": {"a"}},
        )
        monkeypatch.setattr(gate.gate_record, "read_record", lambda *a: held)
        unheld = {}
        words = gate.compare_at_base(
            str(repo),
            "base",
            SUITE_ROW,
            ["f.py"],
            str(tmp_path),
            {"f.py": {"", "a", "K::m"}},
            unheld,
        )
        assert words == {"f.py": gate.NEW}
        assert unheld == {"f.py": ["f.py", "f.py::K::m"]}

    def test_refuses_to_compare_at_a_base_that_cannot_be_checked_out(
        self, repo, tmp_path
    ):
        words = gate.compare_at_base(
            str(repo), "0" * 40, SUITE_ROW, ["a.py", "b.py"], str(tmp_path)
        )
        assert words == {"a.py": gate.NOT_CHECKED_OUT, "b.py": gate.NOT_CHECKED_OUT}

    def test_refuses_to_let_a_removal_git_did_not_answer_replace_the_words(
        self, repo, tmp_path, monkeypatch, capsys
    ):
        """#1573: the scratch worktree is removed in a `finally`, and a
        removal past `lib/gitcmd.py#TIMEOUT` names the worktree it left on
        stderr while the words the run gave stand. Seen red against
        `broad_gate.py` before #1573, where `subprocess.TimeoutExpired`
        replaced them."""
        asked = unanswered(monkeypatch, "worktree", "remove")
        words = gate.compare_at_base(
            str(repo), "base", SUITE_ROW, ["tests/test_two.py"], str(tmp_path)
        )
        assert words == {"tests/test_two.py": gate.NEW}
        (held,) = asked
        scratch = held[-1]
        assert capsys.readouterr().err == (
            f"agentic gate: the scratch worktree {scratch} was not removed: "
            f"{past_the_bound(held)}\n"
        )
        shutil.rmtree(scratch, ignore_errors=True)
        git(repo, "worktree", "prune")


test_census = census_case(TARGET)
