"""`skills/verify/scripts/gate_base.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 2 moved the
units with them. `history` builds a repository by one `git fast-import`,
and `short` abbreviates a revision; the gate's own test file imports both."""

import pathlib
import subprocess

import conftest
import pytest
from conftest import (
    census_case,
    git,
    git_out,
    load_module,
)

TARGET = "skills/verify/scripts/gate_base.py"

ROOT = pathlib.Path(conftest.ROOT)

gate = load_module(ROOT / TARGET, "gate_base_under_test")


def history(repo, *commits, head, refs=(), checkout=True):
    """REPO made a repository whose history one `git fast-import` writes;
    the commits' ids, in order.

    Each of COMMITS is `(ref, start, files)`: a commit on REF, a branch name
    or a full ref, whose tree is REF's last commit with FILES, path to text,
    written over it; where REF has no commit yet, its first starts from
    START's last, or is a root where START is None. REFS maps each further
    ref to the number of the commit it names, from 1. HEAD is the branch
    the repository is on, checked out where CHECKOUT. Every commit is e's at
    one fixed time, so a world built on two workers is one history, and the
    whole build is three git processes where a commit made through the
    working tree takes three of its own."""
    repo = pathlib.Path(repo)
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", head)

    def full(ref):
        return ref if ref.startswith("refs/") else f"refs/heads/{ref}"

    def blob(text):
        data = text.encode("utf-8")
        return b"data %d\n%s\n" % (len(data), data)

    stream, started = [], set()
    for n, (ref, start, files) in enumerate(commits, 1):
        stream.append(
            b"commit %s\nmark :%d\n" % (full(ref).encode(), n)
            + b"author e <e@example.com> 1700000000 +0000\n"
            + b"committer e <e@example.com> 1700000000 +0000\n"
            + blob(f"commit {n}")
        )
        if ref not in started and start is not None:
            stream.append(b"from %s\n" % full(start).encode())
        started.add(ref)
        for path, text in files.items():
            stream.append(b"M 100644 inline %s\n" % path.encode() + blob(text))
    for ref, n in dict(refs).items():
        stream.append(b"reset %s\nfrom :%d\n\n" % (ref.encode(), n))
    marks = repo / ".git" / "marks"
    subprocess.run(
        ["git", "-C", str(repo), "fast-import", "--quiet", f"--export-marks={marks}"],
        input=b"".join(stream),
        check=True,
        capture_output=True,
    )
    ids = dict(line.split() for line in marks.read_text(encoding="utf-8").splitlines())
    marks.unlink()
    if checkout:
        git(repo, "reset", "-q", "--hard")
    return [ids[f":{n}"] for n in range(1, len(commits) + 1)]


@pytest.fixture(scope="module")
def refs(tmp_path_factory):
    """One repository, read and never written by the cases that take it:
    `base` tracks `other/base`, a remote's copy one commit ahead; `solo` has
    no upstream and `origin/solo` stands one commit ahead of it; `gone`
    exists only as `origin/gone`; and `origin/HEAD` points at `solo`."""
    d = tmp_path_factory.mktemp("refs") / "repo"
    first, second = history(
        d,
        ("base", None, {"a.txt": "1\n"}),
        ("refs/remotes/origin/base", "base", {"a.txt": "2\n"}),
        head="base",
        refs={
            "refs/heads/solo": 1,
            "refs/remotes/other/base": 2,
            "refs/remotes/origin/solo": 2,
            "refs/remotes/origin/gone": 2,
        },
        checkout=False,
    )
    git(d, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/solo")
    # The upstream and the remote written into the config file git reads, as
    # `git config` writes them.
    with open(d / ".git" / "config", "a", encoding="utf-8") as config:
        config.write(
            '[branch "base"]\n\tremote = other\n\tmerge = refs/heads/base\n'
            '[remote "other"]\n\turl = .\n'
            "\tfetch = +refs/heads/*:refs/remotes/other/*\n"
        )
    return str(d), first[:7], second[:7]


def short(repo, rev):
    return git_out(repo, "rev-parse", "--short", rev)


class Test_Base:
    def test_accepts_two_commits_apart_as_moved(self):
        assert gate.Base("base", "aaa1111", "origin/base", "bbb2222").moved
        assert gate.Base("gone", None, "origin/gone", "bbb2222").moved

    def test_refuses_one_commit_as_moved(self):
        assert not gate.Base("base", "aaa1111", "base", "aaa1111").moved


class Test_moved_line:
    def test_accepts_a_base_the_runner_reads_ahead_of_the_local_one(self, refs):
        root = refs[0]
        base = gate.Base(
            "solo", short(root, "solo"), "origin/solo", short(root, "origin/solo")
        )
        line = gate.moved_line(root, base)
        assert line == (
            f"agentic gate: --base solo is {base.given_commit} in this checkout; CI "
            f"reads origin/solo, which is {base.commit} — origin/solo is 1 ahead "
            "and 0 behind solo. Every check below was asked about origin/solo."
        )

    def test_accepts_an_upstream_that_is_not_the_runners_and_names_both(self, refs):
        root = refs[0]
        base = gate.Base(
            "base", short(root, "base"), "other/base", short(root, "other/base")
        )
        line = gate.moved_line(root, base)
        assert "this checkout says base tracks other/base" in line
        assert "not the origin/base a runner reads" in line

    def test_accepts_a_spelling_that_names_no_commit_here(self, refs):
        root, _first, _second = refs
        base = gate.Base("gone", None, "origin/gone", short(root, "origin/gone"))
        assert gate.moved_line(root, base).startswith(
            "agentic gate: --base gone names no commit in this checkout; CI reads"
        )

    def test_accepts_a_spelling_no_runner_could_hold_without_naming_one(self, refs):
        root, _first, _second = refs
        base = gate.Base("@{-1}", None, "other/base", "abc1234")
        line = gate.moved_line(root, base)
        assert "a runner's checkout has no counterpart for @{-1}" in line
        assert "origin/@{-1}" not in line

    def test_refuses_to_print_where_nothing_moved(self, refs):
        root, _first, _second = refs
        commit_of = short(root, "base")
        assert (
            gate.moved_line(root, gate.Base("base", commit_of, "base", commit_of))
            is None
        )


class Test_short_commit:
    def test_accepts_a_revision_naming_a_commit(self, refs):
        root, first, _second = refs
        assert gate.short_commit(root, "base") == short(root, first)

    def test_refuses_a_revision_naming_nothing(self, refs):
        root, _first, _second = refs
        assert gate.short_commit(root, "no-such-ref") is None


class Test_names_a_branch:
    @pytest.mark.parametrize("given", ["base", "release/v1.2.3", "abc1234"])
    def test_accepts_a_spelling_a_branch_could_have(self, refs, given):
        assert gate.names_a_branch(refs[0], given)

    @pytest.mark.parametrize("given", ["HEAD", "HEAD~1", "base@{u}"])
    def test_refuses_a_revision_expression(self, refs, given):
        assert not gate.names_a_branch(refs[0], given)


class Test_a_runner_could_hold:
    def test_accepts_a_remote_ref_name(self, refs):
        assert gate.a_runner_could_hold(refs[0], "origin/base")

    def test_refuses_a_name_no_ref_can_have(self, refs):
        assert not gate.a_runner_could_hold(refs[0], "origin/@{-1}")


class Test_resolve_base:
    def test_accepts_the_upstream_this_checkout_declares(self, refs):
        root, first, second = refs
        base = gate.resolve_base(root, "base")
        assert (base.given, base.ref) == ("base", "other/base")
        assert (base.given_commit, base.commit) == (
            short(root, first),
            short(root, second),
        )

    def test_accepts_origins_ref_where_no_upstream_is_declared(self, refs):
        root, _first, second = refs
        base = gate.resolve_base(root, "solo")
        assert (base.ref, base.commit) == ("origin/solo", short(root, second))

    def test_refuses_to_read_a_revision_expression_through_a_remote(self, refs):
        root, first, _second = refs
        base = gate.resolve_base(root, "HEAD")
        assert (base.ref, base.commit) == ("HEAD", short(root, first))
        assert not base.moved

    def test_refuses_a_base_that_resolves_nowhere(self, refs):
        base = gate.resolve_base(refs[0], "nowhere")
        assert (base.ref, base.commit) == ("nowhere", None)


test_census = census_case(TARGET)
