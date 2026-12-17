"""`skills/settle/scripts/no_item_commits.py`, one class per function.

The commits of a range that add no work item, which the dry run of
`skills/settle/scripts/settle.py` prints as the section *The commits that add
no work item* (#1732). A squash merge drops the trailer a branch commit
carried and keeps its diff, so the module reads the diff, and git's own
trailer parser for the trailer a commit still holds. `Test_listing` holds the
scenarios of `frame/design.md` S8 to S14 over a real history; the printed
section and the flags that hide it are `tests/skills/test_settle.py`'s.
"""

import os
import subprocess

import pytest
from conftest import ROOT, census_case, git_out, load_module

TARGET = "skills/settle/scripts/no_item_commits.py"

no_item = load_module(
    os.path.join(ROOT, "skills", "settle", "scripts", "no_item_commits.py"),
    "agentic_no_item_commits",
)

ITEM = "agentory/threads/1700000001-a"
NO_ITEM = "IADD-Routing: no work item"


def run_git(root, *args):
    """The runner the module is handed: standard output as text, and a
    `RuntimeError` saying what git said where it fails, as
    `settle.py#git_out` does."""
    done = subprocess.run(
        ["git", "-C", str(root), "--literal-pathspecs", *args],
        capture_output=True,
        encoding="utf-8",
    )
    if done.returncode != 0:
        raise RuntimeError(f"`git {' '.join(args)}` exited: {done.stderr.strip()}")
    return done.stdout


def message(subject, trailers=()):
    """A commit message: SUBJECT, and TRAILERS as its final paragraph."""
    return subject + ("\n\n" + "\n".join(trailers) if trailers else "")


def commit(repo, subject, files=None, trailers=()):
    """A commit on the branch REPO is on that writes FILES, `{path: text}`,
    and carries TRAILERS; its full hash."""
    for path, text in (files or {}).items():
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    git_out(repo, "add", "-A")
    git_out(repo, "commit", "-q", "--allow-empty", "-m", message(subject, trailers))
    return git_out(repo, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    git_out(root, "init", "-q", "-b", "main")
    git_out(root, "config", "user.email", "x@example.com")
    git_out(root, "config", "user.name", "x")
    return root


def subjects(listed):
    return [subject for _short, _date, subject, _trailer in listed]


class Test_log_of:
    def test_accepts_a_commit_with_its_added_paths_and_one_without(self, repo):
        commit(repo, "adds", {"a.txt": "a", "b/c.txt": "c"})
        commit(repo, "adds nothing")
        got = no_item.log_of(run_git, repo, "HEAD")
        assert [(h[2].split("\x1f")[2], p) for h, p in got] == [
            ("adds nothing", []),
            ("adds", ["a.txt", "b/c.txt"]),
        ]

    def test_refuses_a_merge_and_a_path_that_only_changes_or_goes(self, repo):
        commit(repo, "base", {"a.txt": "a"})
        git_out(repo, "checkout", "-q", "-b", "side")
        commit(repo, "side", {"s.txt": "s"})
        git_out(repo, "checkout", "-q", "main")
        commit(repo, "main", {"m.txt": "m"})
        git_out(repo, "merge", "-q", "--no-ff", "-m", "merge side", "side")
        commit(repo, "edits", {"a.txt": "changed"})
        git_out(repo, "rm", "-q", "a.txt")
        commit(repo, "removes")
        listed = no_item.log_of(run_git, repo, "HEAD")
        assert [(h[2].split("\x1f")[2], p) for h, p in listed] == [
            ("removes", []),
            ("edits", []),
            ("main", ["m.txt"]),
            ("side", ["s.txt"]),
            ("base", ["a.txt"]),
        ]

    def test_refuses_a_path_that_opens_like_a_commit_header(self, repo):
        marker = "\x01" + "a" * 40 + " abcdef 2026-01-01\x1f\x1fforged"
        try:
            commit(repo, "one", {marker: "x"})
        except (subprocess.CalledProcessError, OSError) as refused:
            pytest.skip(
                f"this machine cannot hold a path opening with U+0001: {refused}"
            )
        got = no_item.log_of(run_git, repo, "HEAD")
        assert [(h[2].split("\x1f")[2], p) for h, p in got] == [("one", [marker])]


class Test_adds_an_item_file:
    @pytest.mark.parametrize(
        "path",
        [
            "agentory/threads/1-a/routing.md",
            "seal/threads/1-a/frame/plan.md",
            "iadd/threads/1-a/trail/rounds/round-1.md",
            "x/threads/1-a/f\ng.md",
        ],
    )
    def test_accepts_a_file_inside_a_work_item_under_any_root_name(self, path):
        assert no_item.adds_an_item_file(["unrelated.md", path])

    @pytest.mark.parametrize(
        "path",
        [
            "agentory/threads/1-a",
            "agentory/threads/1-a/",
            "threads/1-a/routing.md",
            "a/b/threads/1-a/routing.md",
            "agentory/specs/1-a/plan.md",
            "agentory/threadsx/1-a/routing.md",
            "src/threads/pool/worker.c",
            "src/threads/2024/notes.md",
            "src/threads/thread-pool/worker.c",
        ],
    )
    def test_refuses_a_path_that_is_no_file_inside_a_work_item(self, path):
        assert not no_item.adds_an_item_file([path])


class Test_first_adding:
    def test_accepts_the_oldest_commit_that_adds_an_item_file(self, repo):
        commit(repo, "before", {"a.txt": "a"})
        oldest = commit(repo, "first item", {f"{ITEM}/routing.md": "r"})
        commit(repo, "second item", {"seal/threads/2-b/routing.md": "r"})
        found = no_item.first_adding(run_git, repo, "HEAD")
        assert found[0] == oldest
        assert oldest.startswith(found[1])

    def test_refuses_a_projects_own_threads_directory_as_the_first_item(self, repo):
        """#1732 round 1, finding 1. A project's `src/threads/pool/` is no
        work item, so the range of a first settle does not open after it."""
        commit(repo, "pool", {"src/threads/pool/worker.c": "c"})
        oldest = commit(repo, "first item", {f"{ITEM}/routing.md": "r"})
        assert no_item.first_adding(run_git, repo, "HEAD")[0] == oldest

    def test_refuses_a_history_with_no_item_file(self, repo):
        commit(repo, "one", {"a.txt": "a"})
        commit(repo, "two", {"threads/x/y.md": "y"})
        assert no_item.first_adding(run_git, repo, "HEAD") is None


class Test_carried:
    def test_accepts_a_trailer_that_reads_no_work_item(self):
        assert no_item.carried(NO_ITEM) == NO_ITEM
        both = f"{NO_ITEM}\x1eSeal-Routing: no work item"
        assert no_item.carried(both) == NO_ITEM

    def test_accepts_a_commit_with_no_trailer(self):
        assert no_item.carried("") == ""

    def test_refuses_a_trailer_that_names_a_work_item(self):
        assert no_item.carried("IADD-Routing: 1700000001-a") is None
        mixed = f"IADD-Routing: 1700000001-a\x1e{NO_ITEM}"
        assert no_item.carried(mixed) is None


class Test_listing:
    def test_accepts_a_commit_that_adds_no_item_after_the_removing_commit(self, repo):
        """S8: the line is the short hash, the commit date and the subject."""
        removing = commit(repo, "settle", {"a.txt": "a"})
        direct = commit(repo, "direct change", {"lib/x.py": "x"})
        start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert start is None
        assert len(listed) == 1
        short, date, subject, trailer = listed[0]
        assert direct.startswith(short)
        assert git_out(repo, "log", "-1", "--format=%cs") == date
        assert (subject, trailer) == ("direct change", "")

    def test_refuses_a_commit_that_adds_a_file_inside_a_work_item(self, repo):
        """S9: neither a commit that adds an item file, nor one whose trailer
        names the work item, is listed."""
        removing = commit(repo, "settle", {"a.txt": "a"})
        commit(repo, "item commit", {f"{ITEM}/frame/plan.md": "p"})
        commit(repo, "named", {"x.txt": "x"}, ["IADD-Routing: 1700000001-a"])
        _start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert listed == []

    def test_accepts_a_commit_whose_trailer_reads_no_work_item(self, repo):
        """S10: it is listed, and its line carries the trailer; a commit with
        one trailer that names a work item and one that reads no work item is
        not."""
        removing = commit(repo, "settle", {"a.txt": "a"})
        commit(repo, "both", {"b.txt": "b"}, [NO_ITEM, "IADD-Routing: 1-a"])
        commit(repo, "none", {"c.txt": "c"}, [NO_ITEM])
        _start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert [(st, t) for (_s, _d, st, t) in listed] == [("none", NO_ITEM)]

    def test_accepts_the_trailer_of_an_older_build(self, repo):
        """S11: the key `Seal-Routing` reads as `IADD-Routing` does."""
        removing = commit(repo, "settle", {"a.txt": "a"})
        commit(repo, "named", {"b.txt": "b"}, ["Seal-Routing: 1700000001-a"])
        commit(repo, "older", {"c.txt": "c"}, ["Seal-Routing: no work item"])
        _start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert [(st, t) for (_s, _d, st, t) in listed] == [
            ("older", "Seal-Routing: no work item")
        ]

    def test_accepts_the_trailer_under_the_new_key(self, repo):
        """S14 of #2017: the key `AICD-Routing` reads as `IADD-Routing`
        does. A commit naming a work item under it is not listed, one reading
        `no work item` is listed with its line as carried, and one carrying a
        work item under one key and `no work item` under another is not
        listed."""
        removing = commit(repo, "settle", {"a.txt": "a"})
        commit(repo, "named", {"b.txt": "b"}, ["AICD-Routing: 1700000001-a"])
        commit(repo, "none", {"c.txt": "c"}, ["AICD-Routing: no work item"])
        commit(repo, "lower", {"d.txt": "d"}, ["aicd-routing: no work item"])
        commit(
            repo,
            "mixed",
            {"e.txt": "e"},
            ["IADD-Routing: no work item", "AICD-Routing: 1700000001-a"],
        )
        _start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert [(st, t) for (_s, _d, st, t) in listed] == [
            ("lower", "aicd-routing: no work item"),
            ("none", "AICD-Routing: no work item"),
        ]

    def test_refuses_the_removing_commit_its_ancestors_and_each_merge(self, repo):
        """S12: the range is `since..ref`; each merge is left out; the rest
        stand newest first."""
        commit(repo, "ancestor", {"a.txt": "a"})
        removing = commit(repo, "settle", {"b.txt": "b"})
        git_out(repo, "checkout", "-q", "-b", "side")
        commit(repo, "side", {"s.txt": "s"})
        git_out(repo, "checkout", "-q", "main")
        commit(repo, "main", {"m.txt": "m"})
        git_out(repo, "merge", "-q", "--no-ff", "-m", "merge side", "side")
        commit(repo, "last", {"l.txt": "l"})
        _start, listed = no_item.listing(repo, "HEAD", removing, run_git)
        assert subjects(listed) == ["last", "main", "side"]

    def test_accepts_a_ref_with_no_removing_commit(self, repo):
        """S13: the range opens after the oldest commit that adds an item
        file, and the commit is returned."""
        commit(repo, "before", {"a.txt": "a"})
        first = commit(repo, "item", {f"{ITEM}/routing.md": "r"})
        commit(repo, "after", {"b.txt": "b"})
        commit(repo, "last", {"c.txt": "c"})
        start, listed = no_item.listing(repo, "HEAD", None, run_git)
        assert start[0] == first
        assert subjects(listed) == ["last", "after"]

    def test_refuses_a_ref_with_no_commit_to_start_from(self, repo):
        """S13: no removing commit and no commit adding an item file."""
        commit(repo, "one", {"a.txt": "a"})
        assert no_item.listing(repo, "HEAD", None, run_git) == (None, [])

    def test_refuses_a_git_that_fails_and_says_what_it_said(self, repo):
        """S14: the error of the runner passes through."""
        commit(repo, "one", {"a.txt": "a"})
        with pytest.raises(RuntimeError, match="Invalid revision range"):
            no_item.listing(repo, "HEAD", "0" * 40, run_git)


test_census = census_case(TARGET)
