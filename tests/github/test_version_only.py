"""`.github/scripts/version_only.py`, one class per function.

#1822: a pull request into a branch under `release/` that changes
`.claude-plugin/plugin.json` and no other path runs no `pytest` leg, because
the release pull request into `main` runs every leg on the same tree. The
`tests` workflow's first job runs this script on the checkout of the pull
request's merge ref and passes its answer to the jobs after it:

  S1  the diff changes the version file alone: `skip=true`
  S2  the diff changes the version file and another path: `skip=false`
  S3  the diff changes one path other than the version file: `skip=false`
  S6  the list cannot be read: exit 2, no output written
  S7  a diff of more paths than the payload's count of one: `skip=false`
  S9  the diff changes no path: `skip=false`
  S10 a rename to or from the version file lists both paths: `skip=false`;
      the version file's deletion alone: `skip=true`

Each case but the last drives `main` over a real `git` repository in
`tmp_path`, a base commit and a head commit, and reads what the script wrote to the file
`$GITHUB_OUTPUT` names.

**Shown red before it was committed (contract rule 15).** Against an
`is_version_only` that answers `True` for any list holding the version file,
the cases of S2 and S10 (both renames) failed on their `skip=false` lines;
against one that answers `True` for an empty list, the case of S9 failed;
against a `main` that writes `skip=true` before it exits 2, the case of S6
failed; against a `git diff` without `--no-renames`, the case of the rename
to the version file failed; against a default base of `HEAD`, the two cases
on a merge ref failed. S1, S3 and the deletion of S10 pass against old code
that skips on the version file alone, and pin the `skip=true` and
`skip=false` lines the other cases share.
"""

import importlib.util
import os

import pytest
from conftest import ROOT, census_case, commit_everything, git, git_repo, write

TARGET = ".github/scripts/version_only.py"

SCRIPT = os.path.join(ROOT, ".github", "scripts", "version_only.py")

VERSION_FILE = ".claude-plugin/plugin.json"

_spec = importlib.util.spec_from_file_location("version_only_for_tests", SCRIPT)
vo = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vo)


def drive(repo, monkeypatch, tmp_path, *extra):
    """`main` run over REPO with `$GITHUB_OUTPUT` set to a file of its own;
    `(exit code, the file's lines)`, the lines `[]` where nothing was
    written."""
    out = tmp_path / "github_output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(out))
    code = vo.main(["--root", str(repo), *extra])
    lines = out.read_text(encoding="utf-8").splitlines() if out.exists() else []
    return code, lines


def base_repo(tmp_path):
    """A repository whose base commit holds the version file, `a.txt` and
    `b.txt`; `(repo, base commit)`."""
    repo = git_repo(tmp_path / "repo")
    write(repo, VERSION_FILE, '{"version": "1.2.2"}\n')
    write(repo, "a.txt", "a\n")
    write(repo, "b.txt", "b\n")
    return repo, commit_everything(repo, "base")


def test_the_version_file_alone_is_a_skip(tmp_path, monkeypatch):
    """S1."""
    repo, base = base_repo(tmp_path)
    write(repo, VERSION_FILE, '{"version": "1.2.3"}\n')
    commit_everything(repo, "move")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=true"])


def test_the_version_file_with_another_path_is_no_skip(tmp_path, monkeypatch):
    """S2 and S7: a payload that counted one changed file while the diff
    holds two is judged on the list, which is two paths."""
    repo, base = base_repo(tmp_path)
    write(repo, VERSION_FILE, '{"version": "1.2.3"}\n')
    write(repo, "a.txt", "changed\n")
    commit_everything(repo, "move and more")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=false"])


def test_one_other_path_is_no_skip(tmp_path, monkeypatch):
    """S3."""
    repo, base = base_repo(tmp_path)
    write(repo, "a.txt", "changed\n")
    commit_everything(repo, "other")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=false"])


def test_an_empty_diff_is_no_skip(tmp_path, monkeypatch):
    """S9."""
    repo, base = base_repo(tmp_path)
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=false"])


def test_a_rename_from_the_version_file_is_no_skip(tmp_path, monkeypatch):
    """S10: with renames off the list is the old path and the new one."""
    repo, base = base_repo(tmp_path)
    git(repo, "mv", VERSION_FILE, "moved.json")
    commit_everything(repo, "rename away")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=false"])


def test_a_rename_to_the_version_file_is_no_skip(tmp_path, monkeypatch):
    """S10: the base holds no version file, and a file renamed to it lists
    the old path and the new one."""
    repo, _ = base_repo(tmp_path)
    git(repo, "rm", "-q", VERSION_FILE)
    base = commit_everything(repo, "no version file")
    os.makedirs(repo / ".claude-plugin", exist_ok=True)
    git(repo, "mv", "a.txt", VERSION_FILE)
    commit_everything(repo, "rename in")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=false"])


def merged(repo, branch, monkeypatch, tmp_path):
    """`drive` over a merge of BRANCH into BASE's branch with no option, as
    the workflow runs it on the checkout of a pull request's merge ref: the
    base is `HEAD^1`."""
    git(repo, "merge", "-q", "--no-ff", "-m", "merge", branch)
    return drive(repo, monkeypatch, tmp_path)


def test_the_default_base_is_the_first_parent_of_the_merge_ref(tmp_path, monkeypatch):
    """The workflow passes no option: on the merge ref `HEAD^1` is the base's
    tip, and the diff to `HEAD` is the pull request's changes. A commit on the
    base after the branch left it is not among them."""
    repo, _ = base_repo(tmp_path)
    git(repo, "checkout", "-q", "-b", "move")
    write(repo, VERSION_FILE, '{"version": "1.2.3"}\n')
    commit_everything(repo, "move")
    git(repo, "checkout", "-q", "-")
    write(repo, "b.txt", "later on the base\n")
    commit_everything(repo, "the base moves on")
    assert merged(repo, "move", monkeypatch, tmp_path) == (0, ["skip=true"])


def test_a_merge_ref_whose_branch_holds_more_is_no_skip(tmp_path, monkeypatch):
    """S2 on the merge ref."""
    repo, _ = base_repo(tmp_path)
    git(repo, "checkout", "-q", "-b", "move")
    write(repo, VERSION_FILE, '{"version": "1.2.3"}\n')
    commit_everything(repo, "move")
    write(repo, "a.txt", "and more\n")
    commit_everything(repo, "more")
    git(repo, "checkout", "-q", "-")
    write(repo, "b.txt", "later on the base\n")
    commit_everything(repo, "the base moves on")
    assert merged(repo, "move", monkeypatch, tmp_path) == (0, ["skip=false"])


def test_the_version_files_deletion_alone_is_a_skip(tmp_path, monkeypatch):
    """S10: the release pull request runs every leg on that tree."""
    repo, base = base_repo(tmp_path)
    git(repo, "rm", "-q", VERSION_FILE)
    commit_everything(repo, "delete")
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", base)
    assert (code, lines) == (0, ["skip=true"])


def test_a_base_git_cannot_read_is_exit_2_and_no_output(tmp_path, monkeypatch, capsys):
    """S6: a red job, never a skip."""
    repo, _ = base_repo(tmp_path)
    code, lines = drive(repo, monkeypatch, tmp_path, "--base", "no-such-ref")
    assert (code, lines) == (2, [])
    assert "could not be read" in capsys.readouterr().err


@pytest.mark.parametrize(
    "paths, skip",
    [
        ([VERSION_FILE], True),
        ([], False),
        (["a.txt"], False),
        ([VERSION_FILE, "a.txt"], False),
        ([VERSION_FILE, VERSION_FILE], False),
        ([VERSION_FILE.upper()], False),
    ],
)
def test_only_the_one_path_list_is_a_skip(paths, skip):
    """The judgment on a list, with no repository."""
    assert vo.is_version_only(paths) is skip


test_census = census_case(TARGET)
