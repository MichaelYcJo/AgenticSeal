"""`skills/verify/scripts/revert_check.py`, `agentic red`, one class per
function: the paths a change changed written as the commit before it holds
them, the cases run, and the paths put back from HEAD (#1926, design rows A1
to A6).

Every world is one repository built once for the module and copied for each
case, since a run writes the work tree. Its base commit holds `calc.py` with
the defect and `old_only.py`; its head commit fixes `calc.py`, adds
`new_mod.py` and the case scripts, and removes `old_only.py`. Each case
script is a stand-in for a runner: it exits non-zero where what it holds is
not so, and `wait.py` holds a run at the base until the case lets it go.
"""

import json
import os
import pathlib
import py_compile
import shlex
import shutil
import subprocess
import sys
import time

import conftest
import pytest
from conftest import census_case, load_module
from test_mutation_check import bound_only

TARGET = "skills/verify/scripts/revert_check.py"

ROOT = pathlib.Path(conftest.ROOT)
rc = load_module(ROOT / TARGET, "revert_check_under_test")
WRAPPER = os.path.join(ROOT, "bin", "agentic")

BASE = {
    "calc.py": "def add(a, b):\n    return a - b\n",
    "other.py": "X = 1\n",
    "old_only.py": "GONE = 1\n",
    "pkg/inner.py": "Y = 1\n",
}
HEAD = {
    "calc.py": "def add(a, b):\n    return a + b\n",
    "new_mod.py": "Z = 1\n",
    "pkg/inner.py": "Y = 2\n",
    "pkg/added.py": "W = 1\n",
    # Red without the fix: it holds what the change fixed.
    "check_add.py": "import sys\nimport calc\nsys.exit(0 if calc.add(2, 2) == 4 else 1)\n",
    # Green with or without the fix: it holds nothing the change did.
    "check_any.py": "import sys\nimport calc\nsys.exit(0)\n",
    # Red at HEAD already.
    "check_fails.py": "import sys\nsys.exit(1)\n",
    # Loads a module that did not stand at the base.
    "check_new.py": "import sys\nimport new_mod\nsys.exit(0)\n",
    # Never returns within a bound a case sets.
    "hang.py": "import time\ntime.sleep(30)\n",
    # At the base it leaves a file under `pkg`, which no restore takes away.
    "check_leaves.py": (
        "import sys\n"
        "if 'a - b' in open('calc.py', encoding='utf-8').read():\n"
        "    open('pkg/left.txt', 'w', encoding='utf-8').close()\n"
        "    sys.exit(1)\n"
        "sys.exit(0)\n"
    ),
    # At the base it says so in `started`, then waits for `release`, then fails.
    "wait.py": (
        "import os, sys, time\n"
        "text = open('calc.py', encoding='utf-8').read()\n"
        "if 'a - b' not in text:\n"
        "    sys.exit(0)\n"
        "open('started', 'w', encoding='utf-8').close()\n"
        "end = time.monotonic() + 60\n"
        "while not os.path.exists('release') and time.monotonic() < end:\n"
        "    time.sleep(0.05)\n"
        "sys.exit(1)\n"
    ),
    ".gitignore": "started\nrelease\n__pycache__/\n",
}


def git(repo, *args, check=True):
    return subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.name=t",
            "-c",
            "user.email=t@t.example",
            *args,
        ],
        check=check,
        capture_output=True,
        encoding="utf-8",
    )


def out(repo, *args):
    return git(repo, *args).stdout


def write(repo, files):
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        # LF on every platform: a text-mode write on Windows would commit
        # CRLF, and the cases compare the work tree's bytes.
        path.write_text(text, encoding="utf-8", newline="\n")


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """The repository, built once: the base commit and the head commit."""
    repo = tmp_path_factory.mktemp("built") / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    # A Windows git's `core.autocrlf` would write CRLF on each restore, and
    # the cases compare the work tree's bytes.
    git(repo, "config", "core.autocrlf", "false")
    write(repo, BASE)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "base")
    base = out(repo, "rev-parse", "HEAD").strip()
    git(repo, "rm", "-q", "old_only.py")
    write(repo, HEAD)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "head")
    return repo, base


@pytest.fixture
def world(built, tmp_path, monkeypatch):
    """A copy of the repository for one case, the directory the command
    starts in; `(repo, base)`."""
    source, base = built
    repo = tmp_path / "repo"
    shutil.copytree(source, repo)
    monkeypatch.chdir(repo)
    return repo, base


def cases_line(*words):
    """A `--tests` line running a stand-in under this interpreter."""
    return shlex.join([sys.executable, *words])


def tree(repo):
    """Every file of the work tree but git's own, with its bytes."""
    found = {}
    for here, dirs, files in os.walk(repo):
        dirs[:] = [d for d in dirs if d != ".git"]
        for name in files:
            path = os.path.join(here, name)
            with open(path, "rb") as handle:
                found[os.path.relpath(path, repo)] = handle.read()
    return found


def clean(repo):
    return out(repo, "status", "--porcelain", "--untracked-files=all") == ""


def run(capsys, *argv):
    """`main(argv)`'s exit code and what it printed, its last line apart."""
    code = rc.main([str(a) for a in argv])
    printed = capsys.readouterr().out.rstrip("\n").split("\n")
    return code, printed[-1], printed[:-1]


def marker(repo):
    return os.path.join(out(repo, "rev-parse", "--absolute-git-dir").strip(), rc.MARKER)


# One name in its two Unicode spellings: composed (NFC) and decomposed (NFD).
NFC, NFD = "é", "é"


def reads_as_one(where, written, asked):
    """Whether the file system under WHERE answers to ASKED for a file
    written as WRITTEN: whether it reads the two names as one."""
    probe = pathlib.Path(where) / f"probe_{written}"
    probe.write_text("", encoding="utf-8")
    try:
        return os.path.lexists(pathlib.Path(where) / f"probe_{asked}")
    finally:
        probe.unlink()


def folds_case(where):
    return reads_as_one(where, "Fold", "fold")


def folds_spelling(where):
    return reads_as_one(where, NFC, NFD)


def two_commits(repo, before, after, removed, *config):
    """BEFORE's files committed on HEAD, then REMOVED taken out and AFTER's
    files committed; the first commit's hash. CONFIG goes before each git
    command, as `-c` pairs."""
    write(repo, before)
    git(repo, *config, "add", "-A")
    git(repo, *config, "commit", "-qm", "before")
    first = out(repo, "rev-parse", "HEAD").strip()
    git(repo, *config, "rm", "-q", *removed)
    write(repo, after)
    git(repo, *config, "add", "-A")
    git(repo, *config, "commit", "-qm", "after")
    return first


class Test_planned:
    """Each pair reads one repository; the paths and the commit they are
    named with differ."""

    def test_accepts_paths_a_change_changed_and_lists_what_each_commit_holds(
        self, world
    ):
        repo, base = world
        plan = rc.planned(
            str(repo), base, ["calc.py", "pkg", "new_mod.py", "old_only.py"]
        )
        assert plan.commit == base
        assert plan.head == out(repo, "rev-parse", "HEAD").strip()
        assert plan.paths == ["calc.py", "pkg", "new_mod.py", "old_only.py"]
        # `new_mod.py` did not stand at the base; `pkg` did, with one file.
        assert plan.absent == ["new_mod.py"]
        assert plan.at_head == ["calc.py", "pkg", "new_mod.py"]
        assert plan.only_at_commit == ["old_only.py"]
        # `new_mod.py` and `pkg/added.py`.
        assert plan.taken_out == 2

    def test_accepts_a_path_named_from_a_directory_below_the_top(
        self, world, monkeypatch
    ):
        repo, base = world
        monkeypatch.chdir(repo / "pkg")
        plan = rc.planned(str(repo / "pkg"), base, ["inner.py"])
        assert plan.paths == ["pkg/inner.py"]
        assert os.path.samefile(plan.top, repo)

    @pytest.mark.parametrize(
        ("paths", "commit", "says"),
        [
            (["other.py"], None, "the same at"),
            (["new_mod.py"], None, "nothing it was given stood at"),
            (["calc.py"], "no-such-commit", "names no commit"),
            (["../outside.py"], None, "outside the work tree"),
            (["calc.py", "."], None, "the whole work tree"),
        ],
        ids=["alike", "none-stood", "no-commit", "outside", "whole-tree"],
    )
    def test_refuses_paths_that_cannot_show_the_change(
        self, world, paths, commit, says
    ):
        repo, base = world
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), commit or base, paths)
        assert says in str(refused.value)

    def test_refuses_a_path_with_an_uncommitted_change(self, world):
        repo, base = world
        (repo / "calc.py").write_text(
            "def add(a, b):\n    return b + a\n", encoding="utf-8", newline="\n"
        )
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py"])
        assert "uncommitted change" in str(refused.value)
        assert "calc.py" in str(refused.value)

    def test_refuses_an_untracked_file_under_a_named_directory(self, world):
        repo, base = world
        (repo / "pkg" / "draft.py").write_text(
            "D = 1\n", encoding="utf-8", newline="\n"
        )
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["pkg"])
        assert "pkg/draft.py" in str(refused.value)

    @pytest.mark.parametrize(
        "head_path", ["old_only.py/keep.py", "Old_Only.py"], ids=["dir", "case"]
    )
    def test_refuses_a_file_the_commit_held_where_head_tracks_its_name(
        self, world, head_path, capsys
    ):
        """Round 2 finding 1 of #1926, #1948 S4 and S5: HEAD tracks a
        directory at `old_only.py`, or `Old_Only.py`. What answers to
        `old_only.py` on disk is HEAD's own on every file system for the
        directory, and for `Old_Only.py` where the file system folds case:
        the refusal says so and asks for no move. Where it tells the two
        apart, the run measures and puts both names back as HEAD holds
        them."""
        repo, base = world
        write(repo, {head_path: "K = 1\n"})
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "HEAD tracks old_only.py's name")
        if head_path == "Old_Only.py" and not folds_case(repo.parent):
            code, last, _ = run(
                capsys,
                "--from",
                base,
                "--tests",
                cases_line("check_add.py"),
                "calc.py",
                "old_only.py",
            )
            assert code == 0, last
            assert (repo / "Old_Only.py").read_text(encoding="utf-8") == "K = 1\n"
            assert not os.path.lexists(repo / "old_only.py")
            assert clean(repo)
            return
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        assert "is HEAD's own" in str(refused.value)
        assert "Nothing in the work tree needs to move" in str(refused.value)
        assert "old_only.py" in str(refused.value)
        assert "Move it out" not in str(refused.value)
        assert clean(repo)

    def test_refuses_a_file_the_commit_held_where_heads_directory_answers_to_it(
        self, world, capsys
    ):
        """#1948 edge 1, S1 and S2: the commit tracks the file `pkg/Util` and
        HEAD tracks `pkg/util/__init__.py`. Where the file system folds case,
        what answers to `pkg/Util` is HEAD's directory, and the refusal asks
        for no move; where it tells the two apart, the run measures and
        leaves the status empty."""
        repo, _ = world
        first = two_commits(
            repo,
            {"pkg/Util": "U = 1\n"},
            {"pkg/util/__init__.py": "I = 1\n"},
            ["pkg/Util"],
        )
        if not folds_case(repo.parent):
            code, last, _ = run(
                capsys, "--from", first, "--tests", cases_line("check_any.py"), "pkg"
            )
            assert code in (0, 1), last
            assert last.startswith("agentic red: "), last
            assert out(repo, "status", "--porcelain", "--ignored") == ""
            return
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), first, ["pkg"])
        assert "pkg/Util" in str(refused.value)
        assert "is HEAD's own" in str(refused.value)
        assert "Move it out" not in str(refused.value)
        assert clean(repo)

    @staticmethod
    def head_file_where_the_commit_held_a_directory(repo):
        """The commit tracks `pkg/util/__init__.py`, and HEAD the file
        `pkg/util` in its place; the commit's hash."""
        return two_commits(
            repo,
            {"pkg/util/__init__.py": "I = 1\n"},
            {"pkg/util": "U = 1\n"},
            ["pkg/util/__init__.py"],
        )

    def test_refuses_heads_file_in_the_way_under_a_named_path(self, world, capsys):
        """Round 2 of #1948, scenario (a): HEAD's file `pkg/util` stands where
        the commit's file needs a directory, under the named `pkg`. An entry
        of HEAD's in the way is refused wherever it stands, and nothing is
        written."""
        repo, _ = world
        first = self.head_file_where_the_commit_held_a_directory(repo)
        code, last, _ = run(
            capsys, "--from", first, "--tests", cases_line("check_any.py"), "pkg"
        )
        assert code == 2, last
        assert last.startswith("agentic red: refused"), last
        assert "is HEAD's own" in last and "(at pkg/util)" in last, last
        assert "the run writes over no entry of HEAD's" in last, last
        assert "Move it out" not in last, last
        assert out(repo, "status", "--porcelain", "--ignored") == ""
        assert (repo / "pkg" / "util").read_text(encoding="utf-8") == "U = 1\n"

    @pytest.mark.skipif(
        os.name == "nt", reason="a symbolic link needs a privilege Windows withholds"
    )
    @pytest.mark.parametrize("ignored", [False, True], ids=["tracked", "ignored"])
    def test_refuses_heads_link_in_the_way_and_keeps_what_it_points_at(
        self, world, capsys, ignored
    ):
        """Round 2 finding 1 of #1948, scenario (d): HEAD tracks `pkg/util`
        as a link to `../real`, where the commit held `pkg/util/__init__.py`.
        The link is HEAD's entry in the way, so the run is refused and the
        removal never passes through it to `real/__init__.py`."""
        repo, _ = world
        first = two_commits(
            repo, {"pkg/util/__init__.py": "I = 1\n"}, {}, ["pkg/util/__init__.py"]
        )
        if ignored:
            (repo / ".gitignore").write_text(
                HEAD[".gitignore"] + "real/\n", encoding="utf-8", newline="\n"
            )
        write(repo, {"real/__init__.py": "MINE = 1\n"})
        os.symlink(os.path.join("..", "real"), repo / "pkg" / "util")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "HEAD links pkg/util to real")
        code, last, _ = run(
            capsys, "--from", first, "--tests", cases_line("check_any.py"), "pkg"
        )
        assert code == 2, last
        assert "is HEAD's own" in last and "(at pkg/util)" in last, last
        assert (repo / "real" / "__init__.py").read_text(encoding="utf-8") == (
            "MINE = 1\n"
        )
        assert out(repo, "status", "--porcelain") == ""

    def test_refuses_heads_file_in_the_way_spelled_unlike_the_named_path(
        self, world, capsys
    ):
        """Round 2 finding 2 of #1948, scenario (e): on a file system that
        folds case, HEAD tracks `PKG/util` and `pkg/two.py`, and the commit
        held `pkg/util/__init__.py`. HEAD's `PKG/util` is in the way, and
        it is refused whatever the named path's spelling."""
        repo, _ = world
        if not folds_case(repo.parent):
            pytest.skip("this file system tells `PKG` from `pkg`")
        first = two_commits(
            repo,
            {"pkg/util/__init__.py": "I = 1\n"},
            {"pkg/two.py": "T = 1\n"},
            ["pkg/util/__init__.py"],
        )
        # `git add` spells a new name as the directory on disk already does,
        # so HEAD's `PKG/util` goes into the index by its own spelling.
        write(repo, {"pkg/util": "U = 1\n"})
        blob = out(repo, "hash-object", "-w", "pkg/util").strip()
        git(repo, "update-index", "--add", "--cacheinfo", f"100644,{blob},PKG/util")
        git(repo, "commit", "-qm", "HEAD tracks PKG/util")
        # HEAD holds the name in this spelling, or `cat-file` exits non-zero.
        git(repo, "cat-file", "-e", "HEAD:PKG/util")
        assert out(repo, "status", "--porcelain", "--ignored") == ""
        code, last, _ = run(
            capsys, "--from", first, "--tests", cases_line("check_any.py"), "pkg"
        )
        assert code == 2, last
        assert "is HEAD's own" in last, last
        assert out(repo, "status", "--porcelain", "--ignored") == ""

    def test_refuses_heads_file_in_the_way_outside_every_named_path(self, world):
        """Round 1 finding 1 of #1948, scenario (b): the same world named by
        `pkg/util/__init__.py` alone. The restore from HEAD writes back no
        `pkg/util`, so the run would leave HEAD's file removed; the refusal
        names it as HEAD's own and asks for no move."""
        repo, _ = world
        first = self.head_file_where_the_commit_held_a_directory(repo)
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), first, ["pkg/util/__init__.py"])
        assert "is HEAD's own" in str(refused.value)
        assert "pkg/util/__init__.py (at pkg/util)" in str(refused.value)
        assert "Move it out" not in str(refused.value)
        assert (repo / "pkg" / "util").read_text(encoding="utf-8") == "U = 1\n"
        assert clean(repo)

    def test_refuses_an_ignored_file_in_the_way_of_the_commits_directory(self, world):
        """Round 1 finding 1 of #1948, scenario (c): an ignored file `build`
        stands where the commit's `build/x.py` needs a directory. The write
        would replace it and the put-back remove it, so the refusal asks for
        the move, and `build` keeps its bytes."""
        repo, _ = world
        first = two_commits(repo, {"build/x.py": "X = 1\n"}, {}, ["build/x.py"])
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "build\n", encoding="utf-8", newline="\n"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore build")
        (repo / "build").write_text("MINE = 1\n", encoding="utf-8", newline="\n")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), first, ["build"])
        assert "build/x.py (at build)" in str(refused.value)
        assert "Move it out" in str(refused.value)
        assert (repo / "build").read_text(encoding="utf-8") == "MINE = 1\n"

    def test_refuses_a_name_the_file_system_gives_no_answer_for(
        self, world, monkeypatch
    ):
        """#1952, round 3 finding 2 of #1948: an error other than an absent
        entry, met on the walk to a file the commit holds and HEAD does not,
        refuses naming the file and the error, and nothing is written. The
        error is raised by `os.lstat` through the module's `os`, for the
        commit's name alone."""
        repo, base = world
        real = os.lstat

        def lstat(path, *args, **kwargs):
            if os.path.basename(path) == "old_only.py":
                raise PermissionError(13, "Permission denied", path)
            return real(path, *args, **kwargs)

        monkeypatch.setattr(rc.os, "lstat", lstat)
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        monkeypatch.undo()
        assert "the file system gives no answer for old_only.py" in str(refused.value)
        assert "PermissionError" in str(refused.value)
        assert clean(repo)

    @pytest.mark.parametrize(
        ("theirs", "head_name"),
        [
            (f"pkg/{NFD}.py", f"pkg/{NFC}.py"),
            (f"pkg/{NFD}", f"pkg/{NFC}/__init__.py"),
        ],
        ids=["file", "dir"],
    )
    def test_refuses_a_file_the_commit_held_where_head_holds_it_spelled_otherwise(
        self, world, theirs, head_name
    ):
        """#1948 S3: the commit tracks `pkg/é.py`, or `pkg/é`, spelled in
        NFD, and HEAD tracks the name spelled in NFC. A file system that
        reads the two spellings as one answers to the commit's name with
        HEAD's entry, and the refusal asks for no move."""
        repo, _ = world
        if not folds_spelling(repo.parent):
            pytest.skip("this file system tells the two Unicode spellings apart")
        first = two_commits(
            repo,
            {theirs: "N = 1\n"},
            {head_name: "C = 1\n"},
            [theirs],
            "-c",
            "core.precomposeunicode=false",
        )
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), first, ["pkg"])
        assert "is HEAD's own" in str(refused.value)
        assert "Move it out" not in str(refused.value)
        assert clean(repo)

    def test_refuses_an_ignored_file_the_commit_held_that_stands_on_disk(self, world):
        """Round 1 finding 1 of #1926. `old_only.py` stood at the base and
        HEAD neither tracks it nor shows it, since it is ignored, so the
        write from the base would put the base's bytes over the copy on disk
        and the put-back would remove it. `git status` lists no ignored
        file, so the uncommitted change's refusal does not see it; an
        untracked copy is that refusal's, in the case above."""
        repo, base = world
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "old_only.py\n", encoding="utf-8", newline="\n"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore old_only.py")
        (repo / "old_only.py").write_text("MINE = 1\n", encoding="utf-8", newline="\n")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), base, ["calc.py", "old_only.py"])
        assert "stands on disk" in str(refused.value)
        assert "old_only.py" in str(refused.value)
        assert (repo / "old_only.py").read_text(encoding="utf-8") == "MINE = 1\n"

    def test_refuses_an_ignored_file_that_answers_to_the_commits_name_in_another_case(
        self, world
    ):
        """#1948 S6: an ignored `OLD_ONLY.py` that is no entry of HEAD's.
        Where the file system folds case it answers to `old_only.py`, so the
        refusal asks for the move and the file keeps its bytes; where it
        does not, nothing answers and the run may go on."""
        repo, base = world
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "OLD_ONLY.py\n", encoding="utf-8", newline="\n"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore OLD_ONLY.py")
        (repo / "OLD_ONLY.py").write_text("MINE = 1\n", encoding="utf-8", newline="\n")
        if not folds_case(repo.parent):
            plan = rc.planned(str(repo), base, ["calc.py", "old_only.py"])
            assert plan.only_at_commit == ["old_only.py"]
        else:
            with pytest.raises(rc.Refused) as refused:
                rc.planned(str(repo), base, ["calc.py", "old_only.py"])
            assert "stands on disk" in str(refused.value)
            assert "Move it out" in str(refused.value)
        assert (repo / "OLD_ONLY.py").read_text(encoding="utf-8") == "MINE = 1\n"

    def test_refuses_a_commit_that_is_no_ancestor_of_head(self, world):
        repo, base = world
        git(repo, "checkout", "-q", "-b", "side", base)
        (repo / "side.py").write_text("S = 1\n", encoding="utf-8", newline="\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "side")
        side = out(repo, "rev-parse", "HEAD").strip()
        git(repo, "checkout", "-q", "main")
        with pytest.raises(rc.Refused) as refused:
            rc.planned(str(repo), side, ["calc.py"])
        assert "not an ancestor of HEAD" in str(refused.value)


class Test_held:
    """Each pair reads one worktree; what its git directory holds differs."""

    def test_accepts_a_worktree_no_run_holds(self, world):
        repo, _ = world
        assert rc.held(str(repo)) is None

    def test_refuses_a_marker_and_prints_what_puts_its_paths_back(self, world):
        repo, base = world
        with open(marker(repo), "w", encoding="utf-8") as handle:
            json.dump(
                {
                    "format": 1,
                    "pid": 7,
                    "started": "t",
                    "commit": base,
                    "paths": ["calc.py", "old_only.py"],
                    "restore": ["calc.py"],
                    "remove": ["old_only.py"],
                },
                handle,
            )
        refused = rc.held(str(repo))
        assert "pid 7" in str(refused) and marker(repo) in str(refused)
        words = [rc.command_words(line) for line in refused.commands]
        assert [w[3:] for w in words] == [
            ["restore", "--source=HEAD", "--worktree", "--", "calc.py"],
            ["clean", "-f", "-x", "--", "old_only.py"],
        ]

    def test_refuses_a_marker_it_cannot_read_and_names_it(self, world):
        repo, _ = world
        with open(marker(repo), "w", encoding="utf-8") as handle:
            handle.write("{cut")
        refused = rc.held(str(repo))
        assert "cannot be read" in str(refused) and marker(repo) in str(refused)
        assert refused.commands == []


class Test_red_run:
    """Each pair runs one plan; the cases' command, or a run that holds the
    work tree, differ."""

    def test_accepts_bytecode_of_heads_source_and_runs_the_commits(self, world):
        """A `.pyc` the interpreter takes without reading the source, as a
        same-sized source written inside one second is taken, is removed
        after the write, so the second run reads the commit's code."""
        repo, base = world
        py_compile.compile(
            str(repo / "calc.py"),
            doraise=True,
            invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH,
        )
        plan = rc.planned(str(repo), base, ["calc.py"])
        verdict, code, _ = rc.red_run(
            plan,
            rc.command_words(cases_line("check_add.py")),
            cwd=str(repo),
            timeout=60,
        )
        assert (verdict, code) == (rc.RED, 1)
        assert clean(repo)

    def test_accepts_a_case_red_without_the_change_and_puts_every_path_back(
        self, world
    ):
        repo, base = world
        before = tree(repo)
        plan = rc.planned(str(repo), base, ["calc.py", "old_only.py", "pkg"])
        verdict, code, _ = rc.red_run(
            plan,
            rc.command_words(cases_line("check_add.py")),
            cwd=str(repo),
            timeout=60,
        )
        assert (verdict, code) == (rc.RED, 1)
        assert tree(repo) == before, "a path was not put back from HEAD"
        assert clean(repo)
        assert not os.path.exists(marker(repo))

    def test_accepts_a_case_green_without_the_change_as_not_red(self, world):
        repo, base = world
        plan = rc.planned(str(repo), base, ["calc.py"])
        verdict, code, _ = rc.red_run(
            plan,
            rc.command_words(cases_line("check_any.py")),
            cwd=str(repo),
            timeout=60,
        )
        assert (verdict, code) == (rc.NOT_RED, 0)
        assert clean(repo)

    def test_refuses_a_run_while_another_holds_the_work_tree(self, world):
        repo, base = world
        held = marker(repo)
        with open(held, "w", encoding="utf-8") as handle:
            json.dump(
                {
                    "format": 1,
                    "pid": 1,
                    "started": "t",
                    "commit": base,
                    "paths": ["calc.py"],
                    "restore": ["calc.py"],
                    "remove": [],
                },
                handle,
            )
        before = tree(repo)
        plan = rc.planned(str(repo), base, ["calc.py"])
        with pytest.raises(rc.Refused):
            rc.red_run(
                plan,
                rc.command_words(cases_line("check_add.py")),
                cwd=str(repo),
                timeout=60,
            )
        assert tree(repo) == before
        assert os.path.exists(held)


class Test_main:
    """Each pair runs the command line in one repository; the cases' command,
    the paths and what the work tree holds differ."""

    def test_accepts_a_red_case_and_says_red_at_exit_0(self, world, capsys):
        repo, base = world
        head = out(repo, "rev-parse", "--short", "HEAD").strip()
        short = out(repo, "rev-parse", "--short", base).strip()
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 0, last
        assert last.startswith("agentic red: red "), last
        assert "exit 1" in last and short in last and head in last, last
        assert "0 of 1 paths did not stand" in last, last
        assert clean(repo)

    def test_accepts_a_case_that_never_fails_and_says_not_red_at_exit_1(
        self, world, capsys
    ):
        repo, base = world
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_any.py"), "calc.py"
        )
        assert (code, last.startswith("agentic red: not red ")) == (1, True), last
        assert clean(repo)

    def test_accepts_a_path_that_did_not_stand_and_counts_it(self, world, capsys):
        repo, base = world
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_new.py"),
            "calc.py",
            "new_mod.py",
        )
        assert code == 0, last
        assert "1 of 2 paths did not stand" in last, last
        assert "fails at its import whatever the change did" in last, last
        assert (repo / "new_mod.py").read_text(encoding="utf-8") == HEAD["new_mod.py"]
        assert clean(repo)

    @pytest.mark.parametrize(
        ("argv", "says"),
        [
            (["--tests", "check_fails.py", "calc.py"], "fail at HEAD"),
            (["--tests", "check_add.py", "other.py"], "the same at"),
            (
                ["--tests", "check_add.py", "new_mod.py"],
                "nothing it was given stood at",
            ),
        ],
        ids=["fails-at-head", "alike", "none-stood"],
    )
    def test_refuses_a_run_that_measured_nothing_at_exit_2(
        self, world, capsys, argv, says
    ):
        repo, base = world
        before = tree(repo)
        flag, script, *paths = argv
        code, last, _ = run(capsys, "--from", base, flag, cases_line(script), *paths)
        assert code == 2, last
        assert last.startswith("agentic red: ") and says in last, last
        assert tree(repo) == before
        assert not os.path.exists(marker(repo))

    def test_refuses_an_uncommitted_path_and_leaves_it_as_it_stood(self, world, capsys):
        repo, base = world
        draft = "def add(a, b):\n    return b + a\n"
        (repo / "calc.py").write_text(draft, encoding="utf-8", newline="\n")
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 2 and "uncommitted change" in last, last
        assert (repo / "calc.py").read_text(encoding="utf-8") == draft

    def test_refuses_a_commit_that_is_no_ancestor(self, world, capsys):
        repo, _ = world
        tree_id = out(repo, "rev-parse", "HEAD^{tree}").strip()
        orphan = git(repo, "commit-tree", tree_id, "-m", "orphan").stdout.strip()
        code, last, _ = run(
            capsys, "--from", orphan, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 2 and "not an ancestor of HEAD" in last, last
        assert clean(repo)

    def test_refuses_a_tests_line_holding_a_shell_operator(self, world, capsys):
        repo, base = world
        line = cases_line("check_add.py") + " && " + cases_line("check_any.py")
        code, last, _ = run(capsys, "--from", base, "--tests", line, "calc.py")
        assert code == 2, last
        assert last.startswith("agentic red: refused") and "`&&`" in last, last
        assert clean(repo)

    def test_refuses_a_tests_line_that_names_no_command_at_exit_2(self, world, capsys):
        """#1948 phase 1's departure: `--tests` that names no command ends at
        exit 2 under `agentic red: refused` on stdout, and writes nothing."""
        repo, base = world
        before = tree(repo)
        code, last, _ = run(capsys, "--from", base, "--tests", "", "calc.py")
        assert code == 2, last
        assert last == (
            "agentic red: refused: --tests names no command. Nothing was written."
        ), last
        assert tree(repo) == before
        assert not os.path.exists(marker(repo))

    def test_refuses_a_run_at_head_past_its_timeout_and_writes_nothing(
        self, world, capsys
    ):
        repo, base = world
        before = tree(repo)
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("hang.py"),
            "--timeout",
            "1",
            "calc.py",
        )
        assert code == 2, last
        assert last.startswith("agentic red: timed out"), last
        assert "this was the run at HEAD. Nothing was written" in last, last
        assert tree(repo) == before

    def test_refuses_a_run_past_its_timeout_and_puts_the_paths_back(
        self, world, capsys, monkeypatch
    ):
        repo, base = world
        handed = bound_only(
            monkeypatch,
            rc.mutation_check,
            hangs=lambda: "a - b" in (repo / "calc.py").read_text(encoding="utf-8"),
            ready=(repo / "started").exists,
        )
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("wait.py"),
            "--timeout",
            "2",
            "calc.py",
        )
        assert code == 2, last
        assert last.startswith("agentic red: timed out"), last
        assert handed == [2.0] * 2, "a run was not handed the call's bound"
        assert (repo / "calc.py").read_text(encoding="utf-8") == HEAD["calc.py"]
        assert not os.path.exists(marker(repo))

    def test_refuses_a_restore_that_did_not_land_and_keeps_the_marker(
        self, world, capsys
    ):
        """The cases leave a file under a named directory at the commit, so a
        path still differs from HEAD after the restore: no verdict, and the
        marker stays for the next start. The printed commands and the
        marker's name the file the run wrote, so running the commands and
        deleting the marker leave a start that is not refused (round 1
        finding 2 of #1926)."""
        repo, base = world
        code, last, commands = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_leaves.py"),
            "calc.py",
            "pkg",
        )
        assert code == 2, last
        assert last.startswith("agentic red: not restored") and "pkg/left.txt" in last
        assert any("restore --source=HEAD --worktree" in c for c in commands)
        assert os.path.exists(marker(repo))
        assert (repo / "calc.py").read_text(encoding="utf-8") == HEAD["calc.py"]
        with open(marker(repo), encoding="utf-8") as handle:
            assert "pkg/left.txt" in json.load(handle)["remove"]
        for command in commands:
            subprocess.run(
                rc.command_words(command.strip()), check=True, capture_output=True
            )
        os.remove(marker(repo))
        assert clean(repo)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 0, last

    def test_refuses_an_interrupt_inside_the_restore_and_keeps_the_marker(
        self, world, capsys, monkeypatch
    ):
        """Round 1 finding 2 of #1926: an interrupt raised while the paths
        are put back leaves them as the commit holds them. The marker stays,
        the last line says the paths are not back, and the next start
        refuses with the commands that put them back, the file the cases
        left under `pkg` among what they remove."""
        repo, base = world
        real = rc._git

        def interrupted(top, *args):
            if "--source=HEAD" in args:
                raise KeyboardInterrupt
            return real(top, *args)

        monkeypatch.setattr(rc, "_git", interrupted)
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_leaves.py"),
            "calc.py",
            "pkg",
        )
        monkeypatch.setattr(rc, "_git", real)
        assert code == 2, last
        assert last.startswith("agentic red: interrupted"), last
        assert "the paths are not back as HEAD holds them" in last
        assert os.path.exists(marker(repo))
        assert (repo / "calc.py").read_text(encoding="utf-8") == BASE["calc.py"]
        code, last, commands = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 2, last
        assert last.startswith("agentic red: refused"), last
        assert any("restore --source=HEAD --worktree" in c for c in commands)
        assert any("clean" in c and "pkg/left.txt" in c for c in commands), commands

    def test_accepts_an_interrupt_before_the_write_and_removes_the_marker(
        self, world, capsys, monkeypatch
    ):
        """Round 2 finding 2 of #1926: an interrupt at the write from the
        commit, before it wrote anything. The paths are as HEAD holds them,
        so the marker goes and the line says so."""
        repo, base = world
        real = rc._git

        def interrupted(top, *args):
            if f"--source={base}" in args:
                raise KeyboardInterrupt
            return real(top, *args)

        monkeypatch.setattr(rc, "_git", interrupted)
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_add.py"),
            "calc.py",
            "old_only.py",
        )
        monkeypatch.setattr(rc, "_git", real)
        assert code == 2, last
        assert last.startswith("agentic red: interrupted"), last
        assert "the paths hold what HEAD holds" in last
        assert not os.path.exists(marker(repo))
        assert clean(repo)

    def test_refuses_an_interrupt_at_an_ignored_files_removal_and_keeps_the_marker(
        self, world, capsys, monkeypatch
    ):
        """Round 2 finding 2 of #1926: `old_only.py` stood at the base and
        HEAD ignores it, so `git status` does not list the copy the write
        put there. An interrupt at its removal keeps the marker, which the
        next start reads to remove it."""
        repo, base = world
        (repo / ".gitignore").write_text(
            HEAD[".gitignore"] + "old_only.py\n", encoding="utf-8", newline="\n"
        )
        git(repo, "add", ".gitignore")
        git(repo, "commit", "-qm", "ignore old_only.py")
        real = os.remove

        def interrupted(path, *args, **kwargs):
            if str(path).endswith("old_only.py"):
                raise KeyboardInterrupt
            return real(path, *args, **kwargs)

        monkeypatch.setattr(rc.os, "remove", interrupted)
        code, last, _ = run(
            capsys,
            "--from",
            base,
            "--tests",
            cases_line("check_add.py"),
            "calc.py",
            "old_only.py",
        )
        monkeypatch.setattr(rc.os, "remove", real)
        assert code == 2, last
        assert last.startswith("agentic red: interrupted"), last
        assert "the paths are not back as HEAD holds them" in last
        assert os.path.exists(marker(repo))
        assert (repo / "old_only.py").read_text(encoding="utf-8") == BASE["old_only.py"]
        code, last, commands = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert last.startswith("agentic red: refused"), last
        assert any("clean" in c and "old_only.py" in c for c in commands), commands

    def test_refuses_an_error_inside_the_restore_and_says_the_marker_stands(
        self, world, capsys, monkeypatch
    ):
        """Round 2 finding 2 of #1926: an error other than an interrupt
        leaves the restore from HEAD with `calc.py` as the base holds it.
        The marker stays, and the `could not run` line says the paths are
        not back."""
        repo, base = world
        real = rc._git

        def failing(top, *args):
            if "--source=HEAD" in args:
                raise RuntimeError("the restore failed")
            return real(top, *args)

        monkeypatch.setattr(rc, "_git", failing)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.setattr(rc, "_git", real)
        assert code == 2, last
        assert last.startswith("agentic red: could not run"), last
        assert "the paths are not back as HEAD holds them" in last
        assert os.path.exists(marker(repo))
        assert (repo / "calc.py").read_text(encoding="utf-8") == BASE["calc.py"]

    def test_refuses_a_start_after_a_run_that_ended_before_its_restore(
        self, world, capsys
    ):
        """A5: a run killed while the paths hold the base. The next start
        writes nothing, prints the commands that put the paths back, and those
        commands do."""
        repo, base = world
        started = repo / "started"
        proc = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / TARGET),
                "--from",
                base,
                "--tests",
                cases_line("wait.py"),
                "calc.py",
                "old_only.py",
            ],
            cwd=repo,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            end = time.monotonic() + 30
            while not started.exists() and time.monotonic() < end:
                time.sleep(0.05)
            assert started.exists(), "the run never reached the base"
            proc.kill()
            proc.wait()
        finally:
            (repo / "release").touch()
        left = tree(repo)
        assert left["calc.py"] == BASE["calc.py"].encode()
        code, last, commands = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        assert code == 2, last
        assert last.startswith("agentic red: refused"), last
        assert tree(repo) == left, "the refused start wrote the work tree"
        restore = [c for c in commands if "restore --source=HEAD --worktree" in c]
        assert restore, commands
        for command in commands:
            subprocess.run(
                rc.command_words(command.strip()), check=True, capture_output=True
            )
        os.remove(marker(repo))
        assert (repo / "calc.py").read_text(encoding="utf-8") == HEAD["calc.py"]
        assert not (repo / "old_only.py").exists()
        assert clean(repo)

    def test_refuses_a_second_run_while_one_runs_in_the_same_worktree(
        self, world, capsys
    ):
        repo, base = world
        started = repo / "started"
        proc = subprocess.Popen(
            [
                sys.executable,
                str(ROOT / TARGET),
                "--from",
                base,
                "--tests",
                cases_line("wait.py"),
                "calc.py",
            ],
            cwd=repo,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        try:
            end = time.monotonic() + 30
            while not started.exists() and time.monotonic() < end:
                time.sleep(0.05)
            assert started.exists(), "the first run never reached the base"
            during = tree(repo)
            code, last, commands = run(
                capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
            )
            assert code == 2 and last.startswith("agentic red: refused"), last
            assert any("restore --source=HEAD --worktree" in c for c in commands)
            assert tree(repo) == during
        finally:
            (repo / "release").touch()
            first, _ = proc.communicate(timeout=60)
        assert proc.returncode == 0, first
        assert first.rstrip("\n").split("\n")[-1].startswith("agentic red: red ")
        assert (repo / "calc.py").read_text(encoding="utf-8") == HEAD["calc.py"]

    def test_writes_nothing_another_worktree_reads(self, world, capsys, tmp_path):
        """A6: a run of each verdict leaves the stash list, the refs, the
        worktree list and the index's entries as they were."""
        repo, base = world
        git(
            repo,
            "worktree",
            "add",
            "-q",
            "-b",
            "other",
            str(tmp_path / "other"),
            "main",
        )
        (repo / "other.py").write_text("X = 2\n", encoding="utf-8", newline="\n")
        git(repo, "stash", "push", "-q", "-m", "draft")

        def shared():
            return (
                out(repo, "stash", "list"),
                out(repo, "for-each-ref"),
                out(repo, "worktree", "list", "--porcelain"),
                out(repo, "ls-files", "--stage"),
            )

        before = shared()
        for script in ("check_add.py", "check_any.py", "check_fails.py"):
            run(
                capsys,
                "--from",
                base,
                "--tests",
                cases_line(script),
                "calc.py",
                "old_only.py",
            )
            assert shared() == before, script
        assert clean(repo)

    @staticmethod
    def git_dies(monkeypatch, after):
        """Every git `agentic red` asks gives no answer once AFTER, a list,
        holds anything, as where git leaves PATH."""
        real = rc.gitcmd.git

        def git(root, *args, **kwargs):
            if after:
                raise rc.gitcmd.Unrun(
                    ["git", *args], "`git` could not be run: `git` is not on PATH"
                )
            return real(root, *args, **kwargs)

        monkeypatch.setattr(rc.gitcmd, "git", git)

    def test_refuses_at_exit_2_where_git_stops_answering_after_the_run_at_head(
        self, world, capsys, monkeypatch
    ):
        """#1948 edge 2, S7: git stops answering after the run at HEAD, so
        the write, the put-back and every later git command give no answer.
        The last line is `could not run`, says the paths are not back and
        names the marker, which stands; the exit is 2 and never 1."""
        repo, base = world
        path = marker(repo)
        ran = []
        real = rc.mutation_check.run_cases

        def cases(*args, **kwargs):
            done = real(*args, **kwargs)
            ran.append(done)
            return done

        monkeypatch.setattr(rc.mutation_check, "run_cases", cases)
        self.git_dies(monkeypatch, ran)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.undo()
        assert code == 2, last
        assert last.startswith("agentic red: could not run"), last
        assert "the paths are not back as HEAD holds them" in last, last
        assert path in last, last
        assert os.path.exists(path)

    def test_refuses_an_unclosed_quote_in_tests_at_exit_2(self, world, capsys):
        """#1948 S8: `--tests` that cannot be split into words ends at exit 2
        under a line of the command's, and writes nothing."""
        repo, base = world
        before = tree(repo)
        code, last, _ = run(
            capsys, "--from", base, "--tests", f'{sys.executable} "unclosed', "calc.py"
        )
        assert code == 2, last
        assert last.startswith("agentic red: could not run"), last
        assert tree(repo) == before
        assert not os.path.exists(marker(repo))

    def test_accepts_a_verdict_whole_where_git_stops_answering_after_the_put_back(
        self, world, capsys, monkeypatch
    ):
        """#1948 S9: the values the verdict line names were read before the
        write, so a git that stops answering once the paths are back keeps
        neither the line nor the verdict's exit from the reader."""
        repo, base = world
        short = out(repo, "rev-parse", "--short", base).strip()
        back = []
        real = rc._put_back

        def put_back(plan, cwd):
            real(plan, cwd)
            back.append(True)

        monkeypatch.setattr(rc, "_put_back", put_back)
        self.git_dies(monkeypatch, back)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.undo()
        assert code == 0, last
        assert last.startswith("agentic red: red ") and short in last, last
        assert clean(repo)

    class Boom(Exception):
        """An error of a type no arm of `main` names."""

    @pytest.mark.parametrize(
        "error", [SystemExit(3), Boom("boom")], ids=["system-exit", "exception"]
    )
    @pytest.mark.parametrize(
        "where", ["planned", "_verdict_line"], ids=["before-write", "after-write"]
    )
    def test_refuses_any_other_error_at_exit_2_under_its_own_line(
        self, world, capsys, monkeypatch, error, where
    ):
        """#1948 S11 and *Done when* 2: an error of a type no arm names,
        raised in the work of `main` before the first write or after the
        put-back, while the verdict's line is said, ends at exit 2 under
        `could not run`. No path but `not red` exits 1."""
        repo, base = world

        def raises(*args, **kwargs):
            raise error

        monkeypatch.setattr(rc, where, raises)
        code, last, _ = run(
            capsys, "--from", base, "--tests", cases_line("check_add.py"), "calc.py"
        )
        monkeypatch.undo()
        assert code == 2, last
        assert last.startswith("agentic red: could not run"), last
        assert "the paths hold what HEAD holds" in last, last
        assert clean(repo)
        assert not os.path.exists(marker(repo))


class Test_module:
    @pytest.mark.skipif(
        os.name == "nt", reason="the POSIX wrapper; its .cmd twin is read, not run"
    )
    def test_the_command_a_session_types_reaches_the_script(self, world):
        """`bin/agentic red`, as the Bash tool runs it: the last line and the
        exit code arrive unchanged."""
        repo, base = world
        done = subprocess.run(
            [
                WRAPPER,
                "red",
                "--from",
                base,
                "--tests",
                cases_line("check_add.py"),
                "calc.py",
            ],
            cwd=repo,
            capture_output=True,
            encoding="utf-8",
            timeout=120,
        )
        assert done.returncode == 0, done.stdout + done.stderr
        assert done.stdout.rstrip("\n").split("\n")[-1].startswith("agentic red: red ")
        assert clean(repo)


test_census = census_case(TARGET)
