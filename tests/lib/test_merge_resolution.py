"""`lib/merge_resolution.py`, what a merge commit's resolution changed, one
class per function (#1709).

Each case runs `read` over a repository git built in the case: `main`, then
`feature/x` cut from it, each changing what the case needs, and a merge
committed on `feature/x`. `tests/skills/test_chain_check.py` runs the same
reading through the inspection arm and the check's entry point.
"""

import pytest
from conftest import (
    census_case,
    commit_everything,
    git,
    git_out,
    load_lib_module,
    write,
)

TARGET = "lib/merge_resolution.py"

resolution = load_lib_module("merge_resolution.py", "merge_resolution_under_test")


@pytest.fixture
def forked(tmp_path):
    """A repository whose `main` holds `f.txt` and whose `feature/x`,
    checked out, changes it; its root."""
    d = tmp_path / "r"
    d.mkdir()
    git_out(d, "init", "-q", "-b", "main")
    git_out(d, "config", "user.email", "t@t")
    git_out(d, "config", "user.name", "t")
    write(d, "f.txt", "one\n")
    commit_everything(d, "base")
    git_out(d, "switch", "-q", "-c", "feature/x")
    write(d, "f.txt", "the branch's\n")
    commit_everything(d, "the branch")
    return d


def on_main(root, files):
    """FILES, `{path: text}`, committed on `main`, and `feature/x` checked
    out again."""
    git_out(root, "switch", "-q", "main")
    for rel, text in files.items():
        write(root, rel, text)
    commit_everything(root, "the base moves")
    git_out(root, "switch", "-q", "feature/x")


def by_hand(root):
    """`main` changes `f.txt`, which `feature/x` changed too, and
    `feature/x` merges it with the conflict resolved by hand; the merge."""
    on_main(root, {"f.txt": "the base's\n"})
    assert git(root, "merge", "-q", "main", check=False).returncode == 1
    write(root, "f.txt", "resolved by hand\n")
    return commit_everything(root, "merge the base, resolved by hand")


class Test_read:
    def test_accepts_a_merge_git_made_on_its_own_as_changing_nothing(self, forked):
        """S2: the base moved in another file, and git merged it on its own,
        so the command prints nothing and the reading names no path."""
        on_main(forked, {"g.txt": "the base's own\n"})
        git_out(forked, "merge", "-q", "--no-edit", "main")
        merge = git_out(forked, "rev-parse", "HEAD")
        assert resolution.read(str(forked), merge) == resolution.Reading((), None)

    def test_accepts_a_resolution_by_hand_as_its_paths(self, forked):
        """S1: each path the merge resolved by hand, and one edited before
        the merge was committed, is named, unquoted where git would quote it.
        Seen red with `SEPARATED` dropped from the command, where the
        quoted name stood in place of the path."""
        name = "caf\u00e9 a.txt"
        on_main(forked, {"f.txt": "the base's\n"})
        assert git(forked, "merge", "-q", "main", check=False).returncode == 1
        write(forked, "f.txt", "resolved by hand\n")
        write(forked, name, "added in the merge\n")
        merge = commit_everything(forked, "merge the base, resolved by hand")
        found = resolution.read(str(forked), merge)
        assert found.why is None, found
        assert sorted(found.paths) == sorted(["f.txt", name]), found

    def test_refuses_a_merge_of_three_parents_by_its_parents(self, forked):
        """S4: git exits 0 for a merge of three parents and prints a warning
        in place of a listing. The reading takes the count from git's listing
        of the commit, names it, and reads no word of the warning. Seen red
        with the parent count left unread, where the warning's line stood as
        a path."""
        for side in ("one", "two"):
            git_out(forked, "switch", "-q", "-c", side, "main")
            write(forked, f"{side}.txt", f"{side}\n")
            commit_everything(forked, side)
        git_out(forked, "switch", "-q", "feature/x")
        git_out(forked, "merge", "-q", "--no-edit", "one", "two")
        merge = git_out(forked, "rev-parse", "HEAD")
        assert resolution.read(str(forked), merge) == resolution.Reading(
            (),
            "it has 3 parents, and git reads the resolution of a merge of two "
            "parents alone",
        )

    def test_refuses_a_commit_of_one_parent_as_no_merge(self, forked):
        """A commit of one parent is no merge, and the command would print
        its own paths, so it is not run. Seen red with the count read as
        more than two, where `f.txt` stood as a path."""
        head = git_out(forked, "rev-parse", "HEAD")
        assert resolution.read(str(forked), head) == resolution.Reading(
            (),
            "it has 1 parent, and git reads the resolution of a merge of two "
            "parents alone",
        )

    def test_refuses_a_command_git_refuses_with_its_first_line(
        self, forked, monkeypatch
    ):
        """S5: the command exits non-zero, as a git older than 2.36 does for
        `--remerge-diff`, here an option no git knows in its place. The
        reading names the first line git wrote to stderr. Seen red with the
        exit code unread, where the reading named no path and no why."""
        merge = by_hand(forked)
        command = tuple(
            "--no-such-option" if word == "--remerge-diff" else word
            for word in resolution.COMMAND
        )
        monkeypatch.setattr(resolution, "COMMAND", command)
        found = resolution.read(str(forked), merge)
        assert found.paths == (), found
        said = git(forked, *command, merge, check=False).stderr.split("\n")[0]
        assert said and found.why == said, (found, said)

    def test_refuses_a_commit_git_cannot_list_with_its_first_line(self, forked):
        """A commit the listing of parents cannot resolve is read as git
        answered it: no path, and git's first line. Seen red with the
        listing's exit code unread, where the empty listing read as a
        commit of no parents."""
        unseen = "0" * 40
        found = resolution.read(str(forked), unseen)
        said = git(forked, *resolution.PARENTS, unseen, check=False).stderr
        assert said and found == resolution.Reading((), said.split("\n")[0]), found


class Test__failed:
    def test_accepts_the_first_line_git_wrote(self):
        done = type(
            "Done", (), {"stderr": "fatal: one\nusage: two\n", "returncode": 128}
        )
        assert resolution._failed(done, ("show",)) == "fatal: one"

    def test_refuses_an_empty_stderr_as_the_command_and_its_code(self):
        done = type("Done", (), {"stderr": "", "returncode": 1})
        assert resolution._failed(done, resolution.COMMAND) == (
            "`git show --remerge-diff --ignore-submodules=none --format= "
            "--name-only` exited 1"
        )


test_census = census_case(TARGET)
