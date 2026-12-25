"""Contract rule 22's forms run another commit's code in place and write nothing
another worktree of the clone reads (#1868).

A crafter that showed a case red against old code ran `git stash push`, which
saved nothing and exited 0, and its `git stash pop` applied and dropped another
work's entry (MichaelYcJo/owlery#523). Rule 22 gives the way that writes no
stash entry, no ref and no worktree entry: a scratch index read from HEAD, the
paths restored from the commit, the run, and the paths restored from HEAD.

The forms are read from `skills/agent-contract/another-commits-code.md` in the
tree, the file rule 22 sends an agent to, so a spelling that file changes is the
spelling these cases run. Each case runs them
with real git in a repository of two linked worktrees, one holding a stash
entry, and a case shows each failure it names by running the forms with the
scratch index taken out (S2 to S4 of the work item). The last cases read the
places that ask for a run of old code and hold that each names rule 22, or,
where the run shows a new case red, `agentic red` (#1926).
"""

import os
import pathlib
import re
import subprocess

import pytest
from conftest import posix_row_shell_or_skip, read
from test_the_agent_contract_holds_the_universal_rules import (
    CONTRACT,
    FORMS_FILE,
    bodies,
)

# No TARGET: its cases hold rule 22 across the contract, rule 15, verify's
# condition 2, the builder's rule of implement's section 2, the crafter's
# paragraph and the orchestrator's broad gate.

VERIFY = ("skills", "verify", "SKILL.md")
IMPLEMENT = ("skills", "implement", "SKILL.md")
BROAD_RUN = ("skills", "code-review", "broad-run.md")
CRAFTER = ("agents", "crafter.md")

SCRATCH_INDEX = "GIT_INDEX_FILE=<scratch>/index "


def git(*args, cwd, env=None):
    """The stdout of one git command run in CWD, under a fixed identity."""
    result = subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args],
        cwd=cwd,
        env={**os.environ, **(env or {})},
        capture_output=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout


def forms():
    """(status, [read-tree, restore from the commit, restore from HEAD]) as
    the file of rule 22's forms spells them, placeholders unfilled."""
    body = read(*FORMS_FILE.split(os.sep))
    status = re.search(r"`(git -C <worktree> status --porcelain)`", body).group(1)
    block = re.search(r"```\n(.*?)```", body, re.S).group(1)
    lines = [line for line in block.splitlines() if line and line[0] != "#"]
    return status, lines


def without_scratch_index(lines):
    return [line.replace(SCRATCH_INDEX, "") for line in lines]


class Clone:
    """A repository `main` of two commits, base and head, with linked
    worktrees a and b, a holding an ignored directory and b a stash entry."""

    def __init__(self, root, run):
        self.run = run
        self.root = str(root)
        self.main = os.path.join(self.root, "main")
        self.a = os.path.join(self.root, "a")
        self.b = os.path.join(self.root, "b")
        self.scratch = os.path.join(self.root, "scratch")
        os.makedirs(self.scratch)
        git("init", "-q", "-b", "main", self.main, cwd=self.root)
        self.write(self.main, ".gitignore", "deps/\n")
        self.write(self.main, "code.py", "v1\n")
        self.write(self.main, "gone.py", "old only\n")
        git("add", "-A", cwd=self.main)
        git("commit", "-qm", "base", cwd=self.main)
        self.base = git("rev-parse", "HEAD", cwd=self.main).strip()
        self.write(self.main, "code.py", "v2\n")
        self.write(self.main, "new.py", "new\n")
        self.write(self.main, "test_case.py", "case\n")
        git("rm", "-q", "gone.py", cwd=self.main)
        git("add", "-A", cwd=self.main)
        git("commit", "-qm", "head", cwd=self.main)
        git("worktree", "add", "-q", "-b", "a", self.a, "main", cwd=self.main)
        git("worktree", "add", "-q", "-b", "b", self.b, "main", cwd=self.main)
        os.makedirs(os.path.join(self.a, "deps"))
        self.write(self.a, os.path.join("deps", "lib.txt"), "installed\n")
        self.write(self.b, "code.py", "b draft\n")
        git("stash", "push", "-q", "-m", "b draft", cwd=self.b)

    @staticmethod
    def write(where, name, text):
        with open(os.path.join(where, name), "w", encoding="utf-8") as handle:
            handle.write(text)

    def has(self, name):
        return os.path.exists(os.path.join(self.a, name))

    def text(self, name):
        with open(os.path.join(self.a, name), encoding="utf-8") as handle:
            return handle.read()

    def shared(self):
        """What every worktree of the clone reads: the stash list, the refs
        and the worktree list."""
        return (
            git("stash", "list", cwd=self.b),
            git("for-each-ref", cwd=self.main),
            git("worktree", "list", cwd=self.main),
        )

    def staged(self):
        return git("ls-files", "--stage", cwd=self.a)

    def sh(self, form, paths):
        """Run FORM with its placeholders filled, in the POSIX shell the probe
        found, as an agent copies it. A path is written with forward slashes,
        as a POSIX shell reads an absolute path: bash removes the backslashes
        of an unquoted `C:\\work\\x`, and Windows git reads `C:/work/x`."""
        filled = (
            form.replace("<worktree>", pathlib.PurePath(self.a).as_posix())
            .replace("<scratch>", pathlib.PurePath(self.scratch).as_posix())
            .replace("<commit>", self.base)
            .replace("<paths>", paths)
        )
        return self.run(
            filled, capture_output=True, encoding="utf-8", check=True
        ).stdout

    def faults(self, lines, paths):
        """[fault] after the forms LINES run in worktree a with PATHS, in the
        order rule 22 gives: what the run read of a, and what a, b and the
        clone read after it."""
        status, _ = forms()
        read_tree, restore, back = lines
        shared, staged = self.shared(), self.staged()
        faults = []
        if self.sh(status, paths):
            faults.append("a was not clean before the run")
        self.sh(read_tree, paths)
        self.sh(restore, paths)
        if self.staged() != staged:
            faults.append("a's own index changed during the run")
        if self.text("code.py") != "v1\n":
            faults.append("code.py does not hold the commit's content")
        if paths != ":/" and not self.has("test_case.py"):
            faults.append("the case's file is gone")
        if not self.has("deps/lib.txt"):
            faults.append("the installed dependency is gone")
        if paths == ":/":
            if (
                not self.has("gone.py")
                or self.has("new.py")
                or self.has("test_case.py")
            ):
                faults.append("a does not hold the commit's whole tree")
        self.sh(back, paths)
        left = self.sh(status, paths)
        if left:
            faults.append(f"a is not clean after the run: {left.strip()}")
        if self.staged() != staged:
            faults.append("a's own index differs after the run")
        if self.shared() != shared:
            faults.append("the stash list, the refs or the worktree list changed")
        return faults


@pytest.fixture
def clone(tmp_path):
    # The forms set an environment variable in front of a command, which a
    # POSIX shell reads and `cmd.exe` does not.
    return Clone(tmp_path, posix_row_shell_or_skip())


CODE = "code.py gone.py new.py"


@pytest.mark.parametrize(
    "paths", [CODE, ":/"], ids=["the code paths", "the whole tree"]
)
def test_the_forms_leave_the_worktree_and_the_clone_as_they_were(clone, paths):
    """S2 and S3: the forms run in order hold the commit's code, keep the
    case and the dependency, and leave a clean, b's stash entry, the refs and
    the worktree list as they were."""
    _, lines = forms()
    assert clone.faults(lines, paths) == []


def test_a_stop_after_the_restore_from_the_commit_is_put_back(clone):
    """S4: a party that stops after the restore from the commit has staged
    nothing, and the restore from HEAD with the same scratch index, then the
    status check, bring a back to a clean status."""
    status, lines = forms()
    read_tree, restore, back = lines
    staged = clone.staged()
    clone.sh(read_tree, ":/")
    clone.sh(restore, ":/")
    assert clone.staged() == staged
    assert clone.sh(status, ":/") != ""
    clone.sh(back, ":/")
    assert clone.sh(status, ":/") == ""


@pytest.mark.parametrize(
    "paths", [CODE, ":/"], ids=["the code paths", "the whole tree"]
)
def test_forms_without_the_scratch_index_are_caught(clone, paths):
    """The case shows red with `GIT_INDEX_FILE=<scratch>/index` taken out of
    the forms: a's own index then holds the commit's code during the run."""
    _, lines = forms()
    assert "a's own index changed during the run" in clone.faults(
        without_scratch_index(lines), paths
    )


# --- the places that ask for a run of old code point to the rule ------------


def paragraph(text, opening):
    """The paragraph of TEXT that starts at OPENING, whitespace folded."""
    start = text.index(opening)
    return " ".join(text[start:].split("\n\n", 1)[0].split())


def test_rule_15_names_the_commands_that_show_a_case_red():
    """#1926: the old code runs through `agentic red`, and a unit the change
    adds is broken by `agentic mutate`, in place of the run by hand."""
    body = " ".join(bodies(read(*CONTRACT.split(os.sep)))[15].split())
    assert "against the old code with `agentic red`" in body
    assert "with `agentic mutate`" in body
    assert "rule 22" not in body


def test_condition_2_of_verify_names_the_commands_that_show_a_case_red():
    text = read(*VERIFY)
    section = text[text.index("### 2. Able to fail") : text.index("#### An absence")]
    folded = " ".join(section.split())
    # The command a party runs for the pre-change code of a new test.
    assert "shown by `agentic red` as contract rule 15 states" in folded
    assert "contract rule 22" not in folded


def test_the_builders_rule_names_agentic_red_in_place_of_the_case_first_sequence():
    """#1926: the builder's rule names the command that shows a case red and
    no longer orders the case before the code."""
    text = read(*IMPLEMENT)
    opening = "### 2. Implement test-first, and let each rule name its test"
    section = " ".join(text[text.index(opening) : text.index("### 3.")].split())
    assert "shown red by `agentic red --from <the commit before the change>" in section
    assert "is shown so by `agentic mutate`" in section
    assert "its case first" not in section
    assert "Which of the case and the code is written first is the builder's" in section


def test_the_crafter_runs_a_new_file_at_the_base_as_rule_22_states():
    text = read(*CRAFTER)
    opening = "**The broad gate is not yours, and its label is.**"
    # The citation for the run of a `new?` file at the base, bare in `agents/`.
    assert "as rule 22 states" in paragraph(text, opening)
    assert "contract rule 22" not in paragraph(text, opening)


def test_the_orchestrator_runs_a_file_at_the_base_as_rule_22_states():
    text = read(*BROAD_RUN)
    opening = "**That comparison is reactive.**"
    # The citation for a file run at the base by hand.
    assert "contract rule 22 states" in paragraph(text, opening)
    gate = text[text.index("## Orchestrator: what the broad run covers") :]
    # The spelling rule 22 bars, which the broad gate no longer prescribes.
    assert "git worktree add" not in gate
