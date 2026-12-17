"""`skills/code-review/scripts/checks_release.py`, one class per function.

Written by #1584's phase 2. The reading of a record runs in the process, on
a repository a case builds under its own directory. The clone runs the
script as a child from a copy of the plugin that is itself a git clone, whose
`origin` is a local repository holding the tag `v1.2.3`: only GitHub's
network is replaced. Each release a case names is `1.2.3`, the version the
tree's tests keep for an example, and the clone the script runs from is
`9.9.9`.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    declare_routing,
    git_out,
    iadd_block,
    load_module,
    write,
)

TARGET = "skills/code-review/scripts/checks_release.py"

CHECKS = load_module(
    os.path.join(ROOT, *TARGET.split("/")), "checks_release_under_test"
)

ITEM = "1799000000-an-item"
RECORD = f"agentory/threads/{ITEM}/trail/gate.md"
BRANCH = "feat/x"

PINNED = "9.9.9"
NAMED = "1.2.3"


def gate(*blocks):
    """A gate record holding BLOCKS, each a closed `iadd` block."""
    return "# Broad gate\n\n" + "\n".join(blocks)


def run_block(*lines):
    """A run block of the commits `1111111` and `2222222`, with LINES under
    it."""
    return iadd_block("run: 1111111 against 2222222", *lines)


def plugin_tree(dest, version, wrapper=True):
    """The files a clone of the plugin runs the script from, at DEST: `lib/`,
    the script and a manifest that names VERSION."""
    shutil.copytree(
        os.path.join(ROOT, "lib"),
        os.path.join(dest, "lib"),
        ignore=shutil.ignore_patterns("__pycache__"),
        dirs_exist_ok=True,
    )
    script = os.path.join(dest, *TARGET.split("/"))
    os.makedirs(os.path.dirname(script), exist_ok=True)
    shutil.copy2(os.path.join(ROOT, *TARGET.split("/")), script)
    stop = os.path.join(dest, "lib", "stop_commands.py")
    if wrapper:
        shutil.copy2(os.path.join(ROOT, "lib", "stop_commands.py"), stop)
    elif os.path.exists(stop):
        os.remove(stop)
    write(dest, ".claude-plugin/plugin.json", json.dumps({"version": version}))


def init(path):
    """A git repository at PATH, with an identity."""
    os.makedirs(path, exist_ok=True)
    git_out(path, "init", "-q")
    git_out(path, "config", "user.email", "t@t.example")
    git_out(path, "config", "user.name", "t")
    return path


def commit(path, message="m"):
    git_out(path, "add", "-A")
    git_out(path, "commit", "-qm", message)
    return git_out(path, "rev-parse", "HEAD")


def make_origin(path, wrapper=True):
    """A repository whose tag `v1.2.3` holds the plugin at `1.2.3`, with
    `lib/stop_commands.py` where WRAPPER, and whose head holds it at
    `9.9.9`."""
    init(path)
    plugin_tree(path, NAMED, wrapper=wrapper)
    commit(path, "the release")
    git_out(path, "tag", f"v{NAMED}")
    plugin_tree(path, PINNED)
    commit(path, "the head")
    return path


class Checks:
    """A repository a pull request is checked in, the plugin clone its
    workflow pins, and the file `GITHUB_ENV` names."""

    def __init__(self, tmp_path, wrapper=True):
        self.tmp = tmp_path
        self.origin = make_origin(str(tmp_path / "origin"), wrapper)
        self.pin = str(tmp_path / "pin")
        git_out(tmp_path, "clone", "-q", self.origin, self.pin)
        self.repo = pathlib.Path(init(str(tmp_path / "repo")))
        write(self.repo, "f.txt", "one\n")
        commit(self.repo, "base")
        git_out(self.repo, "checkout", "-q", "-b", BRANCH)
        self.env = str(tmp_path / "github_env")
        self.into = str(tmp_path / "composed")

    def declare(self, record=None, item=ITEM):
        """The branch declared by a work item, with RECORD as its gate
        record where it is not None, committed."""
        declare_routing(self.repo, item=item)
        if record is not None:
            write(self.repo, f"agentory/threads/{item}/trail/gate.md", record)
        commit(self.repo, "declare")

    def run(self, into=None, branch=BRANCH, env=None, script=None):
        """The script run from the pin, in the repository, as a workflow
        step runs it: the completed process."""
        given = {**os.environ, "GITHUB_ENV": self.env}
        given.pop("GITHUB_HEAD_REF", None)
        if branch is not None:
            given["GITHUB_HEAD_REF"] = branch
        given.update(env or {})
        for name in [n for n, v in given.items() if v is None]:
            del given[name]
        return subprocess.run(
            [
                sys.executable,
                script or os.path.join(self.pin, *TARGET.split("/")),
                "--into",
                into or self.into,
            ],
            cwd=self.repo,
            env=given,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )

    def appended(self):
        """What the file `GITHUB_ENV` names holds, "" where it was never
        made."""
        if not os.path.exists(self.env):
            return ""
        with open(self.env, encoding="utf-8") as handle:
            return handle.read()


@pytest.fixture
def checks(tmp_path):
    return Checks(tmp_path)


def pin_line(why, own=PINNED):
    return f"checks-release: the checks run from the pin, release {own}: {why}\n"


class Test__plugin_line:
    """Each case reads one text; none stands in a repository."""

    def read(self, text):
        return CHECKS._plugin_line(RECORD, text)

    def test_accepts_the_release_of_the_last_run_block(self):
        got = self.read(gate(run_block(f"plugin: {NAMED}")))
        assert (got.version, got.why) == (NAMED, "")

    def test_accepts_the_release_of_a_last_block_opened_with_aicd(self):
        """H1, S4: the `plugin:` line is read from an `aicd` block."""
        block = iadd_block(
            "run: 1111111 against 2222222", f"plugin: {NAMED}", opener="`" * 3 + "aicd"
        )
        got = self.read(gate(run_block(), block))
        assert (got.version, got.why) == (NAMED, "")

    def test_accepts_a_line_beside_a_key_a_later_release_wrote(self):
        # Row S10: the script reads the one line and no other.
        got = self.read(gate(run_block("made-up: anything", f"plugin: {NAMED}")))
        assert got.version == NAMED

    def test_accepts_the_last_block_when_an_earlier_one_names_a_release(self):
        # Row S11, the first direction.
        got = self.read(gate(run_block(f"plugin: {NAMED}"), run_block()))
        assert got.version is None
        assert got.why == (f"the last run block of `{RECORD}` holds no `plugin:` line")

    def test_accepts_the_release_of_a_last_block_below_one_that_names_none(self):
        # Row S11, the reverse.
        got = self.read(gate(run_block(), run_block(f"plugin: {NAMED}")))
        assert got.version == NAMED

    def test_accepts_a_record_with_no_plugin_line_as_naming_no_release(self):
        got = self.read(gate(run_block()))
        assert got.version is None
        assert got.why == f"the last run block of `{RECORD}` holds no `plugin:` line"

    def test_refuses_a_record_with_no_block(self):
        got = self.read("# Broad gate\n\nplugin: 1.2.3\n")
        assert (got.version, got.why) == (
            None,
            f"`{RECORD}` holds no `aicd` block",
        )

    def test_refuses_a_last_block_that_opens_with_another_key(self):
        text = gate(run_block(), iadd_block("original: x", f"plugin: {NAMED}"))
        got = self.read(text)
        assert (got.version, got.why) == (
            None,
            f"the last `aicd` block of `{RECORD}` does not open with `run:`",
        )

    def test_refuses_a_plugin_line_below_the_block_as_no_line_of_it(self):
        got = self.read(gate(run_block()) + f"\nplugin: {NAMED}\n")
        assert got.version is None
        assert "holds no `plugin:` line" in got.why

    @pytest.mark.parametrize(
        "line",
        [
            "plugin: v1.2.3",
            "plugin: 1.2",
            "plugin: 1.2.3-rc1",
            "plugin: 01.2.3",
            "plugin:1.2.3",
            "plugin:x1.2.3",
            "plugin: 1.2.3 ",
        ],
    )
    def test_refuses_a_line_of_another_shape_at_its_number(self, line):
        # The line is the record's fifth: the heading, a blank line, the opener,
        # `run:`, then the line.
        got = self.read(gate(run_block(line)))
        assert got.version is None
        assert got.why == (
            f"`{RECORD}` line 5 is not read: it is a `plugin:` line that is "
            "not `plugin: ` and three whole numbers joined by `.`, or a "
            "second one in the block"
        )

    def test_refuses_a_second_line_at_its_number(self):
        got = self.read(gate(run_block(f"plugin: {NAMED}", "plugin: 1.2.4")))
        assert got.version is None
        assert "line 6 is not read" in got.why

    def test_refuses_a_fence_that_never_closes_at_its_line(self):
        text = gate(run_block(f"plugin: {NAMED}")) + "\n" + "`" * 3 + "iadd\nrun: x\n"
        got = self.read(text)
        assert (got.version, got.why) == (
            None,
            f"`{RECORD}` holds a fence that never closes at line 8",
        )


class Test__last_run_block:
    def test_accepts_the_last_of_two_blocks(self):
        lines = CHECKS.BLOCKS.gfm_lines(gate(run_block("a"), run_block("b")))
        first, body = CHECKS._last_run_block(lines, CHECKS.BLOCKS.walk(lines))
        assert [lines[i] for i in body] == ["run: 1111111 against 2222222", "b"]
        assert lines[first] == "`" * 3 + "iadd"

    def test_accepts_a_last_block_opened_with_aicd(self):
        """H1, S4: the last run block is the last block of either opener."""
        aicd = iadd_block("run: 1111111 against 2222222", "b", opener="`" * 3 + "aicd")
        lines = CHECKS.BLOCKS.gfm_lines(gate(run_block("a"), aicd))
        first, body = CHECKS._last_run_block(lines, CHECKS.BLOCKS.walk(lines))
        assert [lines[i] for i in body] == ["run: 1111111 against 2222222", "b"]
        assert lines[first] == "`" * 3 + "aicd"
        both = gate(aicd, run_block("c"))
        lines = CHECKS.BLOCKS.gfm_lines(both)
        _first, body = CHECKS._last_run_block(lines, CHECKS.BLOCKS.walk(lines))
        assert lines[body[-1]] == "c"

    def test_refuses_a_fence_of_another_info_string(self):
        text = (
            "# x\n\n"
            + "`" * 3
            + "text\nrun: 1111111 against 2222222\n"
            + "`" * 3
            + "\n"
        )
        lines = CHECKS.BLOCKS.gfm_lines(text)
        got = CHECKS._last_run_block(lines, CHECKS.BLOCKS.walk(lines))
        assert got == (None, [])


class Test_named_release:
    """The reading runs in a repository the case builds. The branch is the
    one `GITHUB_HEAD_REF` names, or the checked-out one."""

    @pytest.fixture(autouse=True)
    def _branch(self, monkeypatch):
        monkeypatch.setenv("GITHUB_HEAD_REF", BRANCH)

    def test_accepts_the_release_of_the_work_item_that_names_the_branch(self, checks):
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        got = CHECKS.named_release(checks.repo)
        assert (got.version, got.record) == (NAMED, RECORD)

    def test_accepts_the_checked_out_branch_where_no_head_ref_is_set(
        self, checks, monkeypatch
    ):
        monkeypatch.delenv("GITHUB_HEAD_REF")
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        assert CHECKS.named_release(checks.repo).version == NAMED

    def test_accepts_the_branch_beside_a_tag_of_the_same_name(
        self, checks, monkeypatch
    ):
        """#1886, S3. With a tag that shares the branch's name and no head
        ref, the checked-out branch is read by its own name, so the work item
        that names it is read and the sentence for no declaration is not the
        answer."""
        monkeypatch.delenv("GITHUB_HEAD_REF")
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        git_out(checks.repo, "tag", BRANCH)
        got = CHECKS.named_release(checks.repo)
        assert (got.version, got.record) == (NAMED, RECORD)

    def test_refuses_a_pull_request_no_declaration_names(self, checks, monkeypatch):
        # Row S9 (a).
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        monkeypatch.setenv("GITHUB_HEAD_REF", "other/branch")
        got = CHECKS.named_release(checks.repo)
        assert got.version is None
        assert got.why == (
            "no routing declaration at HEAD names `other/branch`, so the pull "
            "request has no work item"
        )

    def test_refuses_a_branch_that_cannot_be_read(self, checks, monkeypatch):
        # Row S9 (a): no head ref and a detached HEAD.
        monkeypatch.delenv("GITHUB_HEAD_REF")
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        git_out(checks.repo, "checkout", "-q", "--detach")
        got = CHECKS.named_release(checks.repo)
        assert got.why == (
            "the branch cannot be read, GITHUB_HEAD_REF is unset and HEAD is detached"
        )

    def test_refuses_two_declarations_of_one_branch(self, checks):
        # Row S9 (b).
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        declare_routing(checks.repo, item="1799000001-another")
        commit(checks.repo, "second")
        got = CHECKS.named_release(checks.repo)
        assert got.version is None
        assert got.why == (
            f"2 routing declarations at HEAD name `{BRANCH}`, which is not one answer"
        )

    def test_refuses_a_tree_with_no_records_root(self, checks):
        # Row S9 (c): the tree holds no root, as in local mode.
        got = CHECKS.named_release(checks.repo)
        assert (
            got.why
            == "the tree at HEAD holds no `agentory/` root, so no record is read"
        )

    def test_refuses_a_file_that_is_not_named_routing_md(self, checks):
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        old = checks.repo / "agentory" / "threads" / ITEM / "routing.md"
        old.rename(old.with_name("notes.md"))
        commit(checks.repo, "renamed")
        got = CHECKS.named_release(checks.repo)
        assert got.why.startswith("no routing declaration at HEAD names")

    def test_refuses_a_repository_whose_tree_git_cannot_read(self, tmp_path):
        # A repository with no commit has no tree at HEAD.
        bare = init(str(tmp_path / "unborn"))
        got = CHECKS.named_release(bare)
        assert got.version is None
        assert got.why.startswith("git did not read the tree at HEAD (")

    def test_refuses_a_work_item_with_no_gate_record(self, checks):
        # Row S9 (d).
        checks.declare(None)
        got = CHECKS.named_release(checks.repo)
        assert got.version is None
        assert got.why == f"`agentory/threads/{ITEM}` holds no `trail/gate.md` at HEAD"

    def test_refuses_a_working_tree_record_that_HEAD_does_not_hold(self, checks):
        # The reading is of HEAD, not of what stands in the working tree.
        checks.declare(gate(run_block()))
        write(checks.repo, RECORD, gate(run_block(f"plugin: {NAMED}")))
        assert CHECKS.named_release(checks.repo).version is None


class Test_own_version:
    def test_accepts_the_version_the_manifest_names(self):
        with open(
            os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8"
        ) as handle:
            assert CHECKS.own_version() == json.load(handle)["version"]

    def test_refuses_a_manifest_that_names_no_version(self, monkeypatch, tmp_path):
        monkeypatch.setattr(CHECKS.sibling, "ROOT", str(tmp_path))
        assert CHECKS.own_version() is None


class Test_clone_address:
    def test_accepts_the_origin_of_a_clone(self, monkeypatch, checks):
        monkeypatch.setattr(CHECKS.sibling, "ROOT", checks.pin)
        assert CHECKS.clone_address() == (checks.origin, "")

    def test_refuses_files_that_are_no_clone_of_their_own(self, monkeypatch, tmp_path):
        # A directory inside another repository does not read that
        # repository's `origin`.
        outer = init(str(tmp_path / "outer"))
        git_out(outer, "remote", "add", "origin", "/somewhere")
        inner = os.path.join(outer, "plugin")
        os.makedirs(inner)
        monkeypatch.setattr(CHECKS.sibling, "ROOT", inner)
        url, why = CHECKS.clone_address()
        assert url == ""
        assert why == f"{inner} is no clone of its own"

    def test_refuses_a_clone_with_no_origin(self, monkeypatch, tmp_path):
        bare = init(str(tmp_path / "plain"))
        monkeypatch.setattr(CHECKS.sibling, "ROOT", bare)
        url, why = CHECKS.clone_address()
        assert url == ""
        assert why


class Test_clone_release:
    def reading(self, version=NAMED):
        return CHECKS.Reading(version=version, record=RECORD)

    def test_accepts_the_tag_of_the_release(self, monkeypatch, checks):
        monkeypatch.setattr(CHECKS.sibling, "ROOT", checks.pin)
        monkeypatch.chdir(checks.repo)
        root, refused = CHECKS.clone_release(self.reading(), checks.into)
        assert (root, refused) == (checks.into, "")
        assert git_out(checks.into, "describe", "--tags") == f"v{NAMED}"

    def test_refuses_a_tag_the_origin_does_not_hold(self, monkeypatch, checks):
        monkeypatch.setattr(CHECKS.sibling, "ROOT", checks.pin)
        monkeypatch.chdir(checks.repo)
        root, refused = CHECKS.clone_release(self.reading("1.2.4"), checks.into)
        assert root == ""
        assert refused.startswith(
            f"checks-release: `{RECORD}` names release 1.2.4; cloning `v1.2.4` from "
            f"{checks.origin} into {checks.into} failed ("
        )


class Test_settle:
    def test_accepts_the_pin_where_no_record_names_a_release(self, monkeypatch, checks):
        monkeypatch.setenv("GITHUB_HEAD_REF", BRANCH)
        checks.declare(gate(run_block()))
        got = CHECKS.settle(checks.repo, checks.into)
        assert got[0] == CHECKS.sibling.ROOT
        assert got[2] == ""

    def test_refuses_a_destination_with_a_line_break(self, monkeypatch, checks):
        monkeypatch.setenv("GITHUB_HEAD_REF", BRANCH)
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        monkeypatch.setattr(CHECKS, "own_version", lambda: PINNED)
        got = CHECKS.settle(checks.repo, "a\nb")
        assert got[:2] == ("", "")
        assert got[2] == (
            "checks-release: a\nb holds a line break, which a file GITHUB_ENV "
            "names reads as two lines"
        )


class Test_main:
    """The script as a workflow step runs it, from a clone of the plugin."""

    def test_accepts_a_record_that_names_the_release_of_its_own_clone(self, checks):
        # Row S7.
        checks.declare(gate(run_block(f"plugin: {PINNED}")))
        done = checks.run()
        assert done.returncode == 0, done.stderr
        assert done.stdout == (
            f"checks-release: `{RECORD}` names release {PINNED}, the one this "
            "clone is; the checks run from it\n"
        )
        assert checks.appended() == f"AGENTIC_CHECKS={checks.pin}\n"
        assert not os.path.exists(checks.into)

    def test_accepts_a_record_that_names_another_release_by_cloning_its_tag(
        self, checks
    ):
        # Row S8.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run()
        assert done.returncode == 0, done.stderr
        assert done.stdout == (
            f"checks-release: `{RECORD}` names release {NAMED}; `v{NAMED}` is "
            f"cloned into {checks.into} and the checks run from it\n"
        )
        assert checks.appended() == f"AGENTIC_CHECKS={checks.into}\n"
        assert git_out(checks.into, "describe", "--tags") == f"v{NAMED}"
        with open(
            os.path.join(checks.into, ".claude-plugin", "plugin.json"), encoding="utf-8"
        ) as h:
            assert json.load(h)["version"] == NAMED

    def test_accepts_a_relative_destination_as_an_absolute_path(self, checks):
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(into="composed")
        assert done.returncode == 0, done.stderr
        held = checks.appended()
        assert held.startswith("AGENTIC_CHECKS=")
        path = held[len("AGENTIC_CHECKS=") :].rstrip("\n")
        assert os.path.isabs(path)
        assert path.endswith(os.sep + "composed")
        assert os.path.isdir(os.path.join(path, "lib"))

    def test_accepts_the_pin_where_the_record_holds_no_plugin_line(self, checks):
        # Row S9 (f): the one state of the lettered ones a run of the
        # script reaches through a record; the others are the cases of
        # `Test_named_release` and `Test__plugin_line`.
        checks.declare(gate(run_block()))
        done = checks.run()
        assert done.returncode == 0, done.stderr
        assert done.stdout == pin_line(
            f"the last run block of `{RECORD}` holds no `plugin:` line"
        )
        assert checks.appended() == f"AGENTIC_CHECKS={checks.pin}\n"
        assert not os.path.exists(checks.into)

    def test_accepts_the_pin_on_a_branch_no_declaration_names(self, checks):
        # Row S9 (a), the run on the real path's second branch.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(branch="other/branch")
        assert done.returncode == 0, done.stderr
        assert done.stdout == pin_line(
            "no routing declaration at HEAD names `other/branch`, so the pull "
            "request has no work item"
        )
        assert checks.appended() == f"AGENTIC_CHECKS={checks.pin}\n"

    def test_accepts_the_pin_and_names_a_line_that_is_not_read(self, checks):
        # Row S9 (g): the record and the line's number are named, the
        # release is not cloned.
        checks.declare(gate(run_block("plugin: v1.2.3")))
        done = checks.run()
        assert done.returncode == 0, done.stderr
        assert done.stdout == pin_line(
            f"`{RECORD}` line 5 is not read: it is a `plugin:` line that is not "
            "`plugin: ` and three whole numbers joined by `.`, or a second one "
            "in the block"
        )
        assert checks.appended() == f"AGENTIC_CHECKS={checks.pin}\n"
        assert not os.path.exists(checks.into)

    def test_accepts_a_block_a_later_release_wrote(self, checks):
        # Row S10, through the run.
        checks.declare(gate(run_block("made-up: x", f"plugin: {NAMED}")))
        done = checks.run()
        assert done.returncode == 0, done.stderr
        assert checks.appended() == f"AGENTIC_CHECKS={checks.into}\n"

    def test_refuses_a_tag_the_origin_does_not_hold(self, checks):
        # Row S12: a release that is no tag, and nothing is appended and
        # the pin is not the answer.
        checks.declare(gate(run_block("plugin: 1.2.4")))
        done = checks.run()
        assert done.returncode == 1
        assert done.stdout == ""
        assert done.stderr.startswith(
            f"checks-release: `{RECORD}` names release 1.2.4; cloning `v1.2.4` "
            f"from {checks.origin} into {checks.into} failed ("
        )
        assert checks.appended() == ""

    def test_refuses_an_origin_that_does_not_answer(self, checks):
        # Row S12. The pin's `origin` names a path that holds no repository.
        # Deleting the origin itself would meet git's read-only object
        # files, which Windows does not unlink.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        gone = str(checks.tmp / "gone")
        git_out(checks.pin, "remote", "set-url", "origin", gone)
        done = checks.run()
        assert done.returncode == 1
        assert done.stderr.startswith(
            f"checks-release: `{RECORD}` names release {NAMED}; cloning `v{NAMED}` "
            f"from {gone} into {checks.into} failed ("
        )
        assert checks.appended() == ""

    def test_refuses_files_that_have_no_origin(self, checks):
        # Row S12: the plugin's files are a copy and no clone.
        copy = str(checks.tmp / "copy")
        plugin_tree(copy, PINNED)
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(script=os.path.join(copy, *TARGET.split("/")))
        assert done.returncode == 1
        assert done.stderr == (
            f"checks-release: `{RECORD}` names release {NAMED}, and this clone "
            f"of the plugin has no `origin` to clone `v{NAMED}` from "
            f"({copy} is no clone of its own)\n"
        )
        assert checks.appended() == ""

    def test_refuses_a_directory_git_will_not_clone_into(self, checks):
        # Row S12: `--into` holds a file.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        write(checks.tmp, "composed/in-the-way", "x\n")
        done = checks.run()
        assert done.returncode == 1
        assert "failed (" in done.stderr
        assert checks.appended() == ""

    def test_refuses_a_destination_with_a_line_break(self, checks):
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(into="a\nb")
        assert done.returncode == 1
        assert "holds a line break" in done.stderr
        assert checks.appended() == ""

    def test_refuses_a_release_whose_clone_holds_no_wrapper(self, tmp_path):
        # Row S13.
        checks = Checks(tmp_path, wrapper=False)
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run()
        assert done.returncode == 1
        assert done.stderr == (
            f"checks-release: `{RECORD}` names release {NAMED}, and the clone of "
            f"`v{NAMED}` holds no `lib/stop_commands.py`. No gate of a release "
            "without it writes the `plugin:` line, so the line was written by hand\n"
        )
        assert checks.appended() == ""

    def test_refuses_a_run_where_github_env_is_unset(self, checks):
        # Row S14.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(env={"GITHUB_ENV": None})
        assert done.returncode == 2
        assert done.stderr == (
            "checks-release: GITHUB_ENV is not set. This script is a step of a "
            "workflow, which names the file the checks' root is appended to\n"
        )
        assert not os.path.exists(checks.into)

    def test_refuses_a_run_where_github_env_cannot_be_appended_to(self, checks):
        # Row S14: it names a directory.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        done = checks.run(env={"GITHUB_ENV": str(checks.tmp)})
        assert done.returncode == 2
        assert done.stderr.startswith(
            f"checks-release: GITHUB_ENV names {checks.tmp}, which cannot be "
            "appended to ("
        )
        assert not os.path.exists(checks.into)

    def test_refuses_a_run_outside_a_repository(self, checks, tmp_path):
        outside = tmp_path / "outside"
        outside.mkdir()
        done = subprocess.run(
            [
                sys.executable,
                os.path.join(checks.pin, *TARGET.split("/")),
                "--into",
                checks.into,
            ],
            cwd=outside,
            env={**os.environ, "GITHUB_ENV": checks.env},
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 2
        assert done.stderr == (f"checks-release: {outside} is in no git repository\n")
        assert checks.appended() == ""


test_census = census_case(TARGET)
