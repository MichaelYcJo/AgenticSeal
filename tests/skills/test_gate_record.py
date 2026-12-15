"""`skills/verify/scripts/gate_record.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 3 moved the
units with them. The cases about what the recorder writes for a session an act
ended run a real pytest with the recorder in a directory with no git, and read
the record back through `read_record`. `a_record`, `jsonl`, `session`,
`a_test` and `end` build a record or its lines, and `a_stop` and `recorded`
run one; the gate's other test files import them."""

import json
import os
import pathlib

import conftest
import pytest
from conftest import (
    census_case,
    load_module,
    symlink_or_skip,
    write,
)
from test_gate_key import SUITE_ROW

TARGET = "skills/verify/scripts/gate_record.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_record_under_test")

gate_check = load_module(
    ROOT / "skills/verify/scripts/gate_check.py", "gate_check_beside_gate_record"
)

PASSING_TEST = "def test_one():\n    assert True\n"
FAILING_TEST = "def test_two():\n    assert False, 'planted'\n"


def a_record(**fields):
    """A `RunRecord` with FIELDS set and every other field empty."""
    record = gate.RunRecord()
    for name, value in fields.items():
        setattr(record, name, value)
    return record


def jsonl(directory, name, *lines, mtime=None):
    """One record file of NAME under DIRECTORY, a JSON object or raw text per
    line; MTIME, where given, is its modification time in nanoseconds."""
    path = pathlib.Path(directory) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(
        (line if isinstance(line, str) else json.dumps(line)) + "\n" for line in lines
    )
    path.write_text(text, encoding="utf-8")
    if mtime is not None:
        os.utime(path, ns=(mtime, mtime))
    return path


def session(key):
    return {"kind": "session", "key": key}


def a_test(path, outcome="passed", category="passed", when="call"):
    return {
        "kind": "test",
        "nodeid": f"{path}::t",
        "when": when,
        "outcome": outcome,
        "path": path,
        "category": category,
    }


def end(exitstatus=0, stopped=(), unplaced=0):
    return {
        "kind": "end",
        "exitstatus": exitstatus,
        "stopped": None if stopped is None else list(stopped),
        "unplaced": unplaced,
    }


class Test_record_key:
    def test_accepts_the_kind_before_sixteen_hex_digits(self):
        kind, digits = gate.record_key("head").split("-")
        assert kind == "head" and len(digits) == 16 and int(digits, 16) >= 0

    def test_refuses_to_give_two_runs_one_key(self):
        assert len({gate.record_key("base") for _ in range(8)}) == 8


class Test_recording_env:
    def test_accepts_what_the_caller_set_and_adds_the_recorder(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.chdir(tmp_path)
        monkeypatch.setenv("PYTHONPATH", "/theirs")
        monkeypatch.setenv("PYTEST_ADDOPTS", "-q")
        env = gate.recording_env("kept", "head-1")
        assert env["PYTHONPATH"] == os.pathsep.join([gate.RECORDER_DIR, "/theirs"])
        assert env["PYTEST_ADDOPTS"] == f"-q -p {gate.RECORDER}"
        assert env[gate.RECORD_KEY_VARIABLE] == "head-1"
        assert env[gate.RECORD_DIR_VARIABLE] == str(tmp_path / "kept" / "records")
        assert os.path.isdir(env[gate.RECORD_DIR_VARIABLE])

    def test_refuses_to_leave_an_empty_part_where_nothing_was_set(
        self, tmp_path, monkeypatch
    ):
        monkeypatch.delenv("PYTHONPATH", raising=False)
        monkeypatch.delenv("PYTEST_ADDOPTS", raising=False)
        env = gate.recording_env(str(tmp_path), "k")
        assert env["PYTHONPATH"] == gate.RECORDER_DIR
        assert env["PYTEST_ADDOPTS"] == f"-p {gate.RECORDER}"


class Test_record_path:
    def test_accepts_a_path_under_the_worktree_as_relative(self, tmp_path):
        assert gate.record_path(str(tmp_path / "t" / "a.py"), str(tmp_path)) == "t/a.py"

    def test_accepts_a_worktree_spelled_through_a_link(self, tmp_path):
        (tmp_path / "real").mkdir()
        symlink_or_skip(tmp_path / "real", tmp_path / "link")
        path = str(tmp_path / "real" / "t.py")
        assert gate.record_path(path, str(tmp_path / "link")) == "t.py"

    def test_refuses_to_name_a_path_outside_relatively(self, tmp_path):
        outside = tmp_path / "other" / "t.py"
        assert gate.record_path(str(outside), str(tmp_path / "w")) == os.path.realpath(
            outside
        )


# The acts after pytest's run loop that turn a red session's row exit into 0
# (#1301, G1 of its frame), each a `tests/conftest.py`. The fourth, a part of
# the row after pytest, is the row's own composition, and `Test_gate` runs it
# through the gate as `ROW_OR_INTERPRETER`.
LATE_ACTS = {
    "late-pytest-exit-0": (
        "import pytest\n\n\n@pytest.hookimpl(trylast=True)\n"
        "def pytest_sessionfinish(session):\n"
        "    pytest.exit('late', returncode=0)\n"
    ),
    "early-exitstatus-0": (
        "import pytest\n\n\n@pytest.hookimpl(tryfirst=True)\n"
        "def pytest_sessionfinish(session):\n"
        "    session.exitstatus = 0\n"
    ),
    "unconfigure-os-exit-0": (
        "import os\n\n\ndef pytest_unconfigure(config):\n    os._exit(0)\n"
    ),
}


def a_stop(stop):
    """A test file whose first test runs STOP and whose second would fail."""
    return (
        "import os\n\nimport pytest\n\n\n"
        f"def test_a():\n    {stop}\n\n\n"
        "def test_b():\n    assert False, 'never reached'\n"
    )


def recorded(tmp_path, files, row=SUITE_ROW):
    """ROW run in a directory holding FILES and no repository, through `run`
    with the recorder loaded, as `gate` runs its row; the check and the
    record `read_record` reads back."""
    root = tmp_path / "root"
    for rel, text in files.items():
        write(root, rel, text)
    keep = tmp_path / "keep"
    keep.mkdir()
    key = gate.record_key("head")
    check = gate_check.run(
        gate_check.SUITE,
        row,
        str(root),
        str(keep),
        shell=True,
        env=gate.recording_env(str(keep), key),
    )
    return check, gate.read_record(gate.records_dir(str(keep)), key, str(root))


class Test_read_record:
    @pytest.mark.parametrize("act", list(LATE_ACTS), ids=list(LATE_ACTS))
    def test_refuses_a_red_session_an_act_after_the_run_loop_turned_to_exit_0(
        self, tmp_path, act
    ):
        """S1 and S2 of #1301, over a real pytest. A test fails, and a hook
        after the recorder's raises `pytest.exit(returncode=0)`, a hook before
        it sets the session's exit status, or a `pytest_unconfigure` ends the
        process. The row exits 0, and the record still reads a session that
        ran to its end at exit 1: it did not pass, it stopped nothing, and it
        names the file that failed. `failure_lines` reads such a record as
        `NOT_PASSED_AT_EXIT_0` with no `UNENDED_HERE`, and `Test_gate` runs
        the gate over a red session the row's own composition ends at 0."""
        check, record = recorded(
            tmp_path,
            {
                "tests/test_one.py": PASSING_TEST,
                "tests/test_two.py": FAILING_TEST,
                "tests/conftest.py": LATE_ACTS[act],
            },
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 1, 0)
        assert list(record.failing) == ["tests/test_two.py"]
        assert record.counts == {"failed": 1, "passed": 1}

    def test_refuses_a_session_a_test_ended_with_os_exit_0(self, tmp_path):
        """S2 of #883, over a real pytest. `os._exit(0)` in a test leaves the
        row at 0 with a later test never run, and writes no `end` line: the
        session stopped part-way and did not pass, and no file failed, so
        the gate has nothing to compare at the base."""
        check, record = recorded(
            tmp_path, {"tests/test_stop.py": a_stop("os._exit(0)")}
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 1, 1)
        assert record.failing == {}

    def test_accepts_a_green_session_a_late_hook_exits_with_0(self, tmp_path):
        """S3 of #1301, over a real pytest. A late `pytest_sessionfinish`
        hook runs after the run loop and cannot skip a test, so over a green
        session the record reads a session that passed and stopped
        nothing, and the gate passes it as it passes `a_recorded_run`."""
        check, record = recorded(
            tmp_path,
            {
                "tests/test_one.py": PASSING_TEST,
                "tests/conftest.py": LATE_ACTS["late-pytest-exit-0"],
            },
        )
        assert check.code == 0, check.text
        assert (record.sessions, record.unpassed, record.unended) == (1, 0, 0)
        assert record.counts == {"passed": 1}

    def test_accepts_the_node_ids_of_each_files_failed_lines(self, tmp_path):
        """S21 of #1985: `failing_cases` maps each failing file to the part after
        the first `::` of the node ids of its failed lines, whichever phase of
        the test failed, so a case reads the same under a rootdir that spells
        its file another way; a failed collection reads `""`, and a failed line
        with no node id `None`; a passing line adds none. Seen red with the
        whole node id kept."""
        one = a_test("/w/t/a.py", "failed", "failed", when="setup")
        two = dict(a_test("/w/t/a.py", "failed", "failed"), nodeid="t/a.py::u[x, y]")
        # The same case under another rootdir's spelling of its file, and a
        # case in a class.
        three = dict(a_test("/w/t/a.py", "failed", "failed"), nodeid="a.py::u[x, y]")
        nested = dict(a_test("/w/t/a.py", "failed", "failed"), nodeid="t/a.py::K::m")
        bare = {k: v for k, v in two.items() if k != "nodeid"}
        empty = dict(two, nodeid="")
        odd = dict(two, nodeid=5)
        passed = dict(a_test("/w/t/a.py"), nodeid="t/a.py::p")
        collect = {
            "kind": "collect",
            "nodeid": "t/c.py",
            "outcome": "failed",
            "path": "/w/t/c.py",
        }
        jsonl(
            tmp_path,
            "a.jsonl",
            session("k"),
            one,
            two,
            three,
            nested,
            bare,
            empty,
            odd,
            passed,
            collect,
            end(1),
        )
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert record.failing_cases == {
            "t/a.py": {"t", "u[x, y]", "K::m", None},
            "t/c.py": {""},
        }
        assert list(record.failing) == ["t/a.py", "t/c.py"]

    def test_accepts_its_keys_files_in_the_order_they_were_written(self, tmp_path):
        # Written b, c, a, last modified c, a, b, and named a, b, c: the order
        # read is the third, whatever the directory lists first.
        for name, at in (("b", 3), ("c", 1), ("a", 2)):
            jsonl(
                tmp_path,
                f"{name}.jsonl",
                session("k"),
                a_test(f"/w/{name}.py", "failed", "failed"),
                end(1),
                mtime=at * 1_000_000_000,
            )
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert record.sessions == 3
        assert list(record.failing) == ["c.py", "a.py", "b.py"]
        assert record.counts == {"failed": 3}
        assert record.unended == 0

    def test_accepts_one_collection_per_session_however_often_written(self, tmp_path):
        collect = {
            "kind": "collect",
            "nodeid": "t/c.py",
            "outcome": "failed",
            "path": "/w/t/c.py",
        }
        skipped = dict(collect, nodeid="t/s.py", outcome="skipped", path="/w/t/s.py")
        jsonl(tmp_path, "a.jsonl", session("k"), collect, collect, skipped, end(2))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert record.counts == {"error": 1, "skipped": 1}
        assert list(record.failing) == ["t/c.py"]
        assert record.collected == {"t/c.py", "t/s.py"}

    def test_refuses_another_runs_file_and_counts_none_of_it(self, tmp_path):
        jsonl(tmp_path, "a.jsonl", session("other"), a_test("/w/a.py", "failed"), "x")
        jsonl(tmp_path, "b.txt", session("k"))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.sessions, record.unread, record.failing) == (0, 0, {})
        assert gate.read_record(str(tmp_path / "missing"), "k", "/w").sessions == 0

    def test_refuses_to_trust_a_line_that_is_no_object(self, tmp_path):
        jsonl(tmp_path, "a.jsonl", session("k"), "not json", "[1]", "", end(0))
        assert gate.read_record(str(tmp_path), "k", "/w").unread == 2

    @pytest.mark.parametrize(
        "ending",
        [[], [end(0, stopped=["exit"])], [end(2)], [end(0, stopped=None)]],
        ids=["no-end", "stopped", "interrupted", "stopped-unknown"],
    )
    def test_refuses_to_call_a_session_that_stopped_part_way_ended(
        self, tmp_path, ending
    ):
        jsonl(tmp_path, "a.jsonl", session("k"), a_test("/w/a.py"), *ending)
        record = gate.read_record(str(tmp_path), "k", "/w")
        # A session that stopped part-way did not pass either (#1301).
        assert (record.unended, record.unpassed) == (1, 1)

    def test_refuses_to_call_a_session_that_ended_with_exit_1_passed(self, tmp_path):
        """S5 of #1301. An `end` line with `stopped` `[]` passed at exit 0 or
        5 alone: exit 1 adds one to `unpassed` and nothing to `unended`, and a
        stopped session adds one to each."""
        for name, ending in (
            ("a", end(0)),
            ("b", end(5)),
            ("c", end(1)),
            ("d", end(0, stopped=["exit"])),
        ):
            jsonl(tmp_path, f"{name}.jsonl", session("k"), a_test("/w/a.py"), ending)
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.sessions, record.unpassed, record.unended) == (4, 2, 1)

    def test_refuses_to_count_unplaced_reports_of_a_session_that_passed_as_red(
        self, tmp_path
    ):
        jsonl(tmp_path, "a.jsonl", session("k"), end(0, unplaced=2))
        jsonl(tmp_path, "b.jsonl", session("k"), end(1, unplaced=3))
        jsonl(tmp_path, "c.jsonl", session("k"), end(1, unplaced="3"))
        record = gate.read_record(str(tmp_path), "k", "/w")
        assert (record.unplaced, record.unplaced_red) == (5, 3)


test_census = census_case(TARGET)
