"""`lib/screenshots.py`, one class per function.

#1730: the files a work item committed under `screenshots/`, the commit
that last changed each, and the link line `agentic pr-body` writes for each.
The units run in the process over a repository each case builds under its own
directory, so git is the real one; one case stands in for `newest`, since no
repository gives a listed file no commit.
"""

import os
import subprocess

import pytest
from conftest import census_case, load_lib_module, symlink_or_skip, write

TARGET = "lib/screenshots.py"

SHOTS = load_lib_module("screenshots.py", "screenshots_for_its_own_file")

NAME = "1799000000-a-shot"
ITEM = f"agentory/threads/{NAME}"
IDENTITY = ["-c", "user.email=t@t.example", "-c", "user.name=t"]


def run(repo, *args, stdin=None):
    """`git -C REPO <args>`'s stdout, stripped, with STDIN on its input."""
    return subprocess.run(
        ["git", *IDENTITY, "-C", str(repo), *args],
        check=True,
        capture_output=True,
        encoding="utf-8",
        input=stdin,
    ).stdout.strip()


def commit(repo, message="a commit"):
    """Every change in REPO committed; the new HEAD's full id."""
    run(repo, "add", "-A")
    run(repo, "commit", "-qm", message)
    return run(repo, "rev-parse", "HEAD")


def track(repo, path, text="x\n"):
    """The file PATH, from the repository's top, put into git's index with
    no file on disk, so a name the platform's file system refuses (`?`, `*`
    on Windows) is in the tree `commit_staged` commits, which is all `ls-tree`
    and `git log` read. `commit`'s `add -A` would stage its removal. Git
    for Windows refuses such a name into the index while `core.protectNTFS`
    is on, its default there, so the case's repository turns it off."""
    run(repo, "config", "core.protectNTFS", "false")
    blob = run(repo, "hash-object", "-w", "--stdin", stdin=text)
    run(repo, "update-index", "--add", "--cacheinfo", f"100644,{blob},{path}")
    return path


def commit_staged(repo, message="a commit"):
    """What the index holds committed, the disk not added; the new HEAD's
    full id."""
    run(repo, "commit", "-qm", message)
    return run(repo, "rev-parse", "HEAD")


def born(tmp_path):
    """A repository with one committed file, and its work item's directory,
    which exists on disk with a record and no `screenshots/` yet."""
    repo = tmp_path / "repo"
    repo.mkdir()
    run(repo, "init", "-q", "-b", "main")
    write(repo, "f.txt", "one\n")
    write(repo, f"{ITEM}/gaps.md", "# gaps\n")
    commit(repo, "base")
    return repo, repo / ITEM


def shot(repo, rel, text="x\n"):
    """The file REL under the work item's `screenshots/`, written."""
    write(repo, f"{ITEM}/screenshots/{rel}", text)
    return f"{ITEM}/screenshots/{rel}"


class Test_encoded:
    def test_accepts_the_letters_digits_and_dash_dot_underscore_tilde_slash(self):
        text = "sub/Shot-1_a.b~c.png"
        assert SHOTS.encoded(text) == text

    def test_accepts_the_bytes_of_a_name_no_url_holds_as_it_stands(self):
        """S7: a space, brackets, parentheses, a `?` and a name outside ASCII
        are written as `%` and two uppercase hexadecimal digits, each byte of
        the UTF-8 encoding."""
        assert SHOTS.encoded("sub/two words [x].png") == "sub/two%20words%20%5Bx%5D.png"
        assert SHOTS.encoded("창 (main)?.png") == "%EC%B0%BD%20%28main%29%3F.png"

    @pytest.mark.parametrize("char", list(" []()?#<>&`\"'!*,;:=@+$"))
    def test_refuses_to_leave_a_character_a_line_reads_otherwise(self, char):
        """A character that a link, an HTML tag, a comment or a closing
        keyword reads is no character of the encoded text."""
        assert char not in SHOTS.encoded(f"a{char}b")

    def test_refuses_to_leave_the_escape_itself_as_it_stands(self):
        assert SHOTS.encoded("100%") == "100%25"


class Test_listed:
    def test_accepts_every_blob_at_any_depth_in_gits_order(self, tmp_path):
        """S10: a regular file, an executable and a symbolic link are all
        blobs, whatever the name or extension, and a file in a subdirectory
        has its path from the repository's top."""
        repo, item = born(tmp_path)
        shot(repo, "b.png")
        shot(repo, "a/deep/c")
        shot(repo, "notes.txt")
        exe = repo / ITEM / "screenshots" / "run.sh"
        exe.write_text("#!/bin/sh\n", encoding="utf-8")
        exe.chmod(0o755)
        symlink_or_skip("b.png", repo / ITEM / "screenshots" / "link.png")
        commit(repo)
        paths, why = SHOTS.listed(str(item), str(repo))
        assert why is None
        assert paths == [
            f"{ITEM}/screenshots/{name}"
            for name in ("a/deep/c", "b.png", "link.png", "notes.txt", "run.sh")
        ]

    def test_accepts_a_path_with_a_space_a_bracket_and_a_name_outside_ascii(
        self, tmp_path
    ):
        repo, item = born(tmp_path)
        names = ["sub/two words [x].png", "창 (main)?.png"]
        for name in names:
            track(repo, f"{ITEM}/screenshots/{name}")
        commit_staged(repo)
        paths, _why = SHOTS.listed(str(item), str(repo))
        assert sorted(paths) == sorted(f"{ITEM}/screenshots/{n}" for n in names)

    def test_refuses_a_file_outside_the_work_items_screenshots(self, tmp_path):
        """A sibling directory whose name begins the same, a `screenshots/`
        of another work item and a file of the work item's other records are
        no entry of the listing."""
        repo, item = born(tmp_path)
        shot(repo, "in.png")
        write(repo, f"{ITEM}/screenshots-old/x.png", "x\n")
        write(repo, "agentory/threads/other/screenshots/y.png", "y\n")
        write(repo, f"{ITEM}/trail/z.png", "z\n")
        commit(repo)
        assert SHOTS.listed(str(item), str(repo)) == (
            [f"{ITEM}/screenshots/in.png"],
            None,
        )

    def test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing(self, tmp_path):
        """What stands on disk or in the index and in no commit is no file of
        the listing, and no sentence names it: git's `status` is the
        orchestrator's."""
        repo, item = born(tmp_path)
        shot(repo, "kept.png")
        commit(repo)
        shot(repo, "uncommitted.png")
        run(repo, "add", f"{ITEM}/screenshots/uncommitted.png")
        assert SHOTS.listed(str(item), str(repo)) == (
            [f"{ITEM}/screenshots/kept.png"],
            None,
        )

    def test_refuses_an_entry_that_is_no_blob(self, tmp_path):
        """A submodule's entry, which `ls-tree` lists with a commit's id, is no
        file of the work item's `screenshots/`."""
        repo, item = born(tmp_path)
        shot(repo, "in.png")
        commit(repo)
        run(
            repo,
            "update-index",
            "--add",
            "--cacheinfo",
            f"160000,{run(repo, 'rev-parse', 'HEAD')},{ITEM}/screenshots/sub",
        )
        run(repo, "commit", "-qm", "a gitlink")
        assert SHOTS.listed(str(item), str(repo)) == (
            [f"{ITEM}/screenshots/in.png"],
            None,
        )

    def test_refuses_a_deleted_file(self, tmp_path):
        repo, item = born(tmp_path)
        shot(repo, "gone.png")
        commit(repo)
        os.remove(repo / ITEM / "screenshots" / "gone.png")
        commit(repo, "gone")
        assert SHOTS.listed(str(item), str(repo)) == ([], None)

    def test_accepts_no_screenshots_on_disk_with_nothing_named(self, tmp_path):
        repo, item = born(tmp_path)
        assert SHOTS.listed(str(item), str(repo)) == ([], None)

    def test_refuses_a_work_item_under_the_git_directory_naming_it(self, tmp_path):
        """S8, local mode: the work item stands under `.git/agentory/`, which
        no commit holds, and its `screenshots/` on disk is named."""
        repo, _item = born(tmp_path)
        local = repo / ".git" / "agentory" / "threads" / NAME
        write(local, "screenshots/a.png", "x\n")
        assert SHOTS.listed(str(local), str(repo)) == ([], SHOTS.NOT_LISTED)
        bare = repo / ".git" / "agentory" / "threads" / "no-shots"
        bare.mkdir(parents=True)
        assert SHOTS.listed(str(bare), str(repo)) == ([], None)

    def test_refuses_a_directory_in_no_checkout_naming_it(self, tmp_path):
        """S8: no repository gives an empty root, and a work item outside the
        root's tree is no item of it."""
        lone = tmp_path / "lone"
        write(lone, "screenshots/a.png", "x\n")
        assert SHOTS.listed(str(lone), "") == ([], SHOTS.NOT_LISTED)
        repo, _item = born(tmp_path)
        assert SHOTS.listed(str(lone), str(repo)) == ([], SHOTS.NOT_LISTED)
        empty = tmp_path / "empty"
        empty.mkdir()
        assert SHOTS.listed(str(empty), "") == ([], None)

    def test_refuses_an_empty_root_though_the_working_directory_holds_the_item(
        self, tmp_path, monkeypatch
    ):
        """No root is no listing: git run for an empty root starts in the
        working directory, whose repository holds this very file."""
        repo, item = born(tmp_path)
        shot(repo, "a.png")
        commit(repo)
        monkeypatch.chdir(repo)
        assert SHOTS.listed(str(item), "") == ([], SHOTS.NOT_LISTED)

    def test_refuses_a_repository_with_no_commit_naming_it(self, tmp_path):
        repo = tmp_path / "unborn"
        repo.mkdir()
        run(repo, "init", "-q", "-b", "main")
        write(repo, f"{ITEM}/screenshots/a.png", "x\n")
        assert SHOTS.listed(str(repo / ITEM), str(repo)) == ([], SHOTS.NOT_LISTED)

    def test_refuses_to_read_a_path_as_a_pattern(self, tmp_path):
        repo, item = born(tmp_path)
        track(repo, f"{ITEM}/screenshots/a*.png")
        track(repo, f"{ITEM}/screenshots/a1.png")
        commit_staged(repo)
        paths, _why = SHOTS.listed(str(item), str(repo))
        assert paths == [f"{ITEM}/screenshots/a*.png", f"{ITEM}/screenshots/a1.png"]

    def test_refuses_to_read_the_items_directory_as_a_pattern(self, tmp_path):
        """A work item's directory whose name holds a glob character lists its
        own files, and no other item's."""
        repo, _item = born(tmp_path)
        star = repo / "agentory" / "threads" / "x*"
        track(repo, "agentory/threads/x*/screenshots/in.png")
        track(repo, "agentory/threads/xy/screenshots/other.png", "y\n")
        commit_staged(repo)
        assert SHOTS.listed(str(star), str(repo)) == (
            ["agentory/threads/x*/screenshots/in.png"],
            None,
        )

    def test_accepts_the_checkout_the_item_is_run_from_as_a_subdirectory(
        self, tmp_path
    ):
        """The paths are from the repository's top, whichever directory the
        command runs in."""
        repo, _item = born(tmp_path)
        shot(repo, "a.png")
        commit(repo)
        cwd = os.getcwd()
        os.chdir(repo / ITEM)
        try:
            paths, _why = SHOTS.listed(os.path.join(".", ""), str(repo))
        finally:
            os.chdir(cwd)
        assert paths == [f"{ITEM}/screenshots/a.png"]


class Test_newest:
    def test_accepts_the_commit_that_last_changed_the_file(self, tmp_path):
        """S3: a file taken again and committed names the retake's commit."""
        repo, _item = born(tmp_path)
        path = shot(repo, "one.png", "first\n")
        first = commit(repo, "first")
        assert SHOTS.newest(str(repo), path) == first
        shot(repo, "one.png", "second\n")
        second = commit(repo, "retake")
        assert SHOTS.newest(str(repo), path) == second != first

    def test_accepts_the_commit_after_a_commit_of_the_records_alone(self, tmp_path):
        """S5: the inspection's commit touches only the records, and every
        file keeps its commit."""
        repo, _item = born(tmp_path)
        path = shot(repo, "one.png")
        held = commit(repo)
        write(repo, f"{ITEM}/inspection.md", "# i\n")
        commit(repo, "the inspection")
        assert SHOTS.newest(str(repo), path) == held

    def test_accepts_the_commit_after_a_merge_of_the_base_and_at_the_merge_ref(
        self, tmp_path
    ):
        """S5: a merge of the base into the branch, and the merge commit of
        the branch into a later base, which a check whose checkout names no
        `ref:` takes, name the commit that
        last changed the file on the branch (G5)."""
        repo, _item = born(tmp_path)
        run(repo, "switch", "-q", "-c", "feature")
        path = shot(repo, "one.png")
        held = commit(repo, "the shot")
        run(repo, "switch", "-q", "main")
        write(repo, "other.txt", "another pull request\n")
        commit(repo, "the base moves")
        run(repo, "switch", "-q", "feature")
        run(repo, "merge", "-q", "--no-ff", "main", "-m", "the base into the branch")
        assert SHOTS.newest(str(repo), path) == held
        run(repo, "switch", "-q", "main")
        write(repo, "later.txt", "and again\n")
        commit(repo, "the base moves again")
        run(repo, "switch", "-q", "--detach", "main")
        run(repo, "merge", "-q", "--no-ff", "feature", "-m", "GitHub's merge")
        assert SHOTS.newest(str(repo), path) == held

    def test_refuses_the_branchs_commit_where_the_base_holds_the_same_file(
        self, tmp_path
    ):
        """S11, the shape the flow makes none of (G6): the base already holds
        the same file with the same content through a commit of its own, so
        at the merge commit git follows the first parent and names the base's
        commit, and at the branch's head the branch's. This pins that
        reading as git gives it, so a change of git's simplification shows."""
        repo, _item = born(tmp_path)
        run(repo, "switch", "-q", "-c", "feature")
        path = shot(repo, "one.png", "same\n")
        mine = commit(repo, "the shot on the branch")
        run(repo, "switch", "-q", "main")
        shot(repo, "one.png", "same\n")
        theirs = commit(repo, "the same file, squashed")
        run(repo, "switch", "-q", "--detach", "main")
        run(repo, "merge", "-q", "--no-ff", "feature", "-m", "GitHub's merge")
        assert SHOTS.newest(str(repo), path) == theirs != mine
        run(repo, "switch", "-q", "feature")
        assert SHOTS.newest(str(repo), path) == mine

    def test_refuses_to_read_a_path_as_a_pattern(self, tmp_path):
        """`a*.png` names the one file, not `a1.png`, which a later commit
        changed."""
        repo, _item = born(tmp_path)
        star = track(repo, f"{ITEM}/screenshots/a*.png")
        held = commit_staged(repo)
        track(repo, f"{ITEM}/screenshots/a1.png")
        commit_staged(repo, "a later file")
        assert SHOTS.newest(str(repo), star) == held

    def test_refuses_a_path_no_commit_changed_giving_no_commit(self, tmp_path):
        repo, _item = born(tmp_path)
        assert SHOTS.newest(str(repo), f"{ITEM}/screenshots/none.png") == ""


class Test_links:
    def test_accepts_one_line_for_each_file_in_the_form_owlery_reads(self, tmp_path):
        """S1, S7, S10: the line is `- ![<alt>](../blob/<commit>/<path>?raw=true)`,
        the alt the path under `screenshots/` and both encoded, in git's
        order, which is the paths' bytes'."""
        repo, item = born(tmp_path)
        names = ["one.png", "sub/two words [x].png", "창 (main)?.png"]
        for name in names:
            track(repo, f"{ITEM}/screenshots/{name}")
        head = commit_staged(repo)
        found, why = SHOTS.links(str(item), str(repo))
        assert why is None
        assert found == [
            (
                f"{ITEM}/screenshots/one.png",
                f"- ![one.png](../blob/{head}/{ITEM}/screenshots/one.png?raw=true)",
            ),
            (
                f"{ITEM}/screenshots/sub/two words [x].png",
                f"- ![sub/two%20words%20%5Bx%5D.png](../blob/{head}/"
                f"{ITEM}/screenshots/sub/two%20words%20%5Bx%5D.png?raw=true)",
            ),
            (
                f"{ITEM}/screenshots/창 (main)?.png",
                f"- ![%EC%B0%BD%20%28main%29%3F.png](../blob/{head}/"
                f"{ITEM}/screenshots/%EC%B0%BD%20%28main%29%3F.png?raw=true)",
            ),
        ]

    def test_accepts_the_retaken_files_commit_beside_the_others(self, tmp_path):
        """S3: only the retaken file's line changes."""
        repo, item = born(tmp_path)
        shot(repo, "a.png", "a\n")
        shot(repo, "b.png", "b\n")
        first = commit(repo)
        before = dict(SHOTS.links(str(item), str(repo))[0])
        shot(repo, "b.png", "b again\n")
        second = commit(repo, "retake")
        after = dict(SHOTS.links(str(item), str(repo))[0])
        a, b = f"{ITEM}/screenshots/a.png", f"{ITEM}/screenshots/b.png"
        assert after[a] == before[a] and first in after[a]
        assert after[b] != before[b] and second in after[b]

    def test_accepts_no_screenshots_with_no_line_and_no_sentence(self, tmp_path):
        """S4."""
        repo, item = born(tmp_path)
        assert SHOTS.links(str(item), str(repo)) == ([], None)

    def test_refuses_where_git_cannot_list_naming_it_and_writing_no_line(
        self, tmp_path
    ):
        """S8."""
        repo, _item = born(tmp_path)
        local = repo / ".git" / "agentory" / "threads" / NAME
        write(local, "screenshots/a.png", "x\n")
        assert SHOTS.links(str(local), str(repo)) == ([], SHOTS.NOT_LISTED)

    def test_refuses_a_file_git_names_no_commit_for_writing_no_line(
        self, tmp_path, monkeypatch
    ):
        repo, item = born(tmp_path)
        shot(repo, "a.png")
        shot(repo, "b.png")
        commit(repo)
        monkeypatch.setattr(SHOTS, "newest", lambda root, path: "")
        found, why = SHOTS.links(str(item), str(repo))
        assert found == []
        assert why == SHOTS.NO_COMMIT.format(path=f"{ITEM}/screenshots/a.png")


test_census = census_case(TARGET)
