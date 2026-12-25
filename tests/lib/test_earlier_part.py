"""`lib/earlier_part.py`, what the base already holds of an earlier part's
records, one class per function (#2145).

Each case runs over a repository git built in the case: `main` holds the
record at `r.md`, `feature/y` is cut from it, and the base moves as the case
needs. The reader handed to the judgments here is a small one of this file's
own: the records arm's reader is judged through the check, in
`tests/skills/test_chain_check.py`.
"""

import collections
import subprocess

import pytest
from conftest import (
    census_case,
    commit_everything,
    git_out,
    git_repo,
    load_lib_module,
    write,
)

TARGET = "lib/earlier_part.py"

held = load_lib_module("earlier_part.py", "earlier_part_under_test")

Record = collections.namedtuple("Record", "target findings")
Finding = collections.namedtuple("Finding", "number verdict located paths")
Memo = collections.namedtuple("Memo", "rows")
Row = collections.namedtuple("Row", "item closure")

REL = "r.md"


def read(text):
    """A record of one line, `<target> <number> <commit> <path>`, and a
    refusal for a line that opens with `refused`."""
    if text.startswith("refused"):
        return Record(None, []), ["refused"]
    target, number, commit, path = text.split()
    finding = Finding(int(number), ("fixed", commit), [path], [path])
    return Record(target, [finding]), []


def closed(number=1, commit="abc", path="f.txt"):
    return Finding(number, ("fixed", commit), [path], [path])


@pytest.fixture
def world(tmp_path):
    """`main` holds `r.md` naming the target `t1` and finding 1 fixed by
    `abc`, and `feature/y`, checked out, holds a commit of its own."""
    d = git_repo(tmp_path / "r")
    git_out(d, "branch", "-m", "main")
    write(d, REL, "t1 1 abc f.txt\n")
    commit_everything(d, "the earlier part")
    git_out(d, "switch", "-q", "-c", "feature/y")
    write(d, "own.txt", "the branch's\n")
    commit_everything(d, "the later part")
    return d


def base_moves(root, text):
    git_out(root, "switch", "-q", "main")
    write(root, REL, text)
    moved = commit_everything(root, "the base moves")
    git_out(root, "switch", "-q", "feature/y")
    return moved


class Test_texts:
    def test_accepts_the_copy_of_the_shared_commit(self, world):
        """H1: the file as the newest commit shared with the base holds it,
        not as the base's tip does."""
        shared = git_out(world, "merge-base", "HEAD", "main")
        base_moves(world, "t9 9 zzz g.txt\n")
        assert held.texts(str(world), "main", REL) == [(shared, "t1 1 abc f.txt\n")]

    def test_accepts_the_commits_in_gits_order_where_several_are_shared(self, tmp_path):
        """H1, S14: a criss-cross history gives two shared commits, and only
        those that hold the file are listed."""
        d = git_repo(tmp_path / "r")
        git_out(d, "branch", "-m", "main")
        old = git_out(d, "rev-parse", "HEAD")
        write(d, REL, "t1 1 abc f.txt\n")
        with_file = commit_everything(d, "holds the file")
        git_out(d, "switch", "-q", "-c", "beside", old)
        write(d, "o.txt", "o\n")
        without = commit_everything(d, "holds no file")
        git_out(d, "switch", "-q", "main")
        git_out(d, "merge", "-q", "--no-edit", "beside")
        git_out(d, "switch", "-q", "-c", "feature/y", without)
        git_out(d, "merge", "-q", "--no-edit", with_file)
        shared = git_out(d, "merge-base", "--all", "HEAD", "main").split()
        assert sorted(shared) == sorted([with_file, without])
        assert [c for c, _ in held.texts(str(d), "main", REL)] == [with_file]

    def test_refuses_a_directory_at_the_path(self, world):
        """H1: a directory is no file."""
        assert held.texts(str(world), "main", ".") == []
        write(world, "dir/x", "x\n")
        commit_everything(world, "dir")
        git_out(world, "switch", "-q", "main")
        git_out(world, "merge", "-q", "--no-edit", "feature/y")
        git_out(world, "switch", "-q", "feature/y")
        assert held.texts(str(world), "main", "dir") == []

    def test_refuses_where_git_prints_no_commit_or_exits_non_zero(
        self, world, tmp_path
    ):
        """H1, S15: no shared history, an unknown base and no repository give
        an empty list."""
        git_out(world, "switch", "-q", "--orphan", "alone")
        write(world, "a.txt", "a\n")
        commit_everything(world, "no history shared")
        assert held.texts(str(world), "main", REL) == []
        git_out(world, "switch", "-q", "feature/y")
        assert held.texts(str(world), "no-such-ref", REL) == []
        plain = tmp_path / "plain"
        plain.mkdir()
        assert held.texts(str(plain), "main", REL) == []

    def test_refuses_what_a_command_that_exits_non_zero_printed(
        self, world, monkeypatch
    ):
        """H1, S15: a `merge-base` that exits non-zero names no commit, though
        it printed one."""
        shared = git_out(world, "merge-base", "HEAD", "main")

        real = held.gitcmd.git

        def failing(where, *args, **kwargs):
            if args[0] == "merge-base":
                return subprocess.CompletedProcess(["git"], 128, shared + "\n", "")
            return real(where, *args, **kwargs)

        monkeypatch.setattr(held.gitcmd, "git", failing)
        assert held.texts(str(world), "main", REL) == []

    def test_refuses_to_answer_where_git_does_not(self, world, monkeypatch):
        """S15: `lib/gitcmd.py#Failed` reaches the caller."""

        def none(*_args, **_kw):
            raise held.gitcmd.Unrun(["git"], "planted: no answer")

        monkeypatch.setattr(held.gitcmd, "git", none)
        with pytest.raises(held.gitcmd.Failed):
            held.texts(str(world), "main", REL)


class Test_held_target:
    def test_accepts_the_target_the_shared_record_names(self, world):
        """H2: the shared commit, where its record names the same commit."""
        shared = git_out(world, "merge-base", "HEAD", "main")
        assert held.held_target(str(world), "main", REL, read, "t1") == shared

    def test_refuses_another_target_and_a_record_that_does_not_read(self, world):
        """S6, S7: a target the record does not name, and a record the reader
        refuses, hold none."""
        assert held.held_target(str(world), "main", REL, read, "t2") is None

        def refusing(text):
            return read(text)[0], ["refused"]

        assert held.held_target(str(world), "main", REL, refusing, "t1") is None


class Test_holds_close:
    def test_accepts_the_close_the_shared_record_holds(self, world):
        """H2: same number, verdict and paths."""
        assert held.holds_close(str(world), "main", REL, read, closed())

    @pytest.mark.parametrize(
        "finding",
        [
            closed(number=2),
            closed(commit="def"),
            closed(path="g.txt"),
            Finding(1, ("fixed", "abc"), ["f.txt"], ["f.txt", "g.txt"]),
            Finding(1, ("fixed", "abc"), ["f.txt", "g.txt"], ["f.txt"]),
        ],
        ids=["number", "commit", "path", "a close path", "the finding's paths"],
    )
    def test_refuses_a_close_that_differs(self, world, finding):
        """S5: each part of a close is compared."""
        assert not held.holds_close(str(world), "main", REL, read, finding)

    def test_refuses_a_close_of_a_record_the_reader_refuses(self, world):
        """S7: a refused record holds no close."""

        def refusing(text):
            return read(text)[0], ["refused"]

        assert not held.holds_close(str(world), "main", REL, refusing, closed())


def read_memo(text):
    """A memo of one row, `<item> <closure>`, a `-` for an open row's absent
    closure, and a refusal for a line that opens with `refused`."""
    item, closure = text.split()[-2:]
    errors = ["refused"] if text.startswith("refused") else []
    return Memo([Row(item, None if closure == "-" else closure)]), errors


def memo_repo(where, text):
    """`main` holding `m.md` with TEXT, checked out."""
    d = git_repo(where)
    git_out(d, "branch", "-m", "main")
    write(d, "m.md", text + "\n")
    commit_everything(d, "memo")
    return str(d)


class Test_holds_closed_row:
    def test_accepts_the_row_the_shared_memo_holds(self, tmp_path):
        """H3: the same `item:` and `closure:` values."""
        d = memo_repo(tmp_path / "r", "t1 done")
        assert held.holds_closed_row(d, "main", "m.md", read_memo, Row("t1", "done"))

    @pytest.mark.parametrize(
        ("text", "row"),
        [
            ("t1 done", Row("t2", "done")),
            ("t1 done", Row("t1", "other")),
            ("t1 -", Row("t1", "done")),
            ("refused t1 done", Row("t1", "done")),
        ],
        ids=["item", "closure", "open in the base", "a refused memo"],
    )
    def test_refuses_a_row_the_shared_memo_does_not_hold(self, tmp_path, text, row):
        """S12: each value is compared, and a refused memo holds no row."""
        d = memo_repo(tmp_path / "r", text)
        assert not held.holds_closed_row(d, "main", "m.md", read_memo, row)


test_census = census_case(TARGET)
