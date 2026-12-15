"""`docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh`, and the
four scripts of that folder that start a Claude Code session through it
(#1980).

A stand-in `claude` on `PATH` logs the temp root it was started with, its
arguments and one variable of the caller's environment, and answers with the
JSON the scripts read. The scripts are copied into a folder of the case, since
each takes the folder it stands in as `E`.

  S1  two runs of `run.sh` start their sessions with two roots, each the
      absolute path of the run's own `tmp` directory
  S2  `lean.sh`, `resume.sh` and `review.sh` start each of their sessions with
      the root of their run, and with the arguments they had before
  S4  a step of `lean.sh` cut off by a usage limit and a turn of `resume.sh`
      start again with the root the run's first session had
  S5  a `claude` that exits non-zero gives the script its exit status
  S6  a run directory with no `tmp` gets one, and no file an earlier session
      left moves
"""

import os
import shutil
import stat
import subprocess

import pytest
from conftest import ROOT, census_case, read

TARGET = "docs/experiments/2026-12-10-iadd-against-vanilla/run-claude.sh"

FOLDER = os.path.join(ROOT, "docs", "experiments", "2026-12-10-iadd-against-vanilla")
SCRIPTS = ["run-claude.sh", "run.sh", "lean.sh", "resume.sh", "review.sh"]

pytestmark = pytest.mark.skipif(
    os.name == "nt" or shutil.which("bash") is None,
    reason="the folder's scripts are bash, and the stand-in `claude` is one too",
)

# The stand-in: one block per start, `ROOT` the temp root as a path and as a
# directory, `ARG` each argument, `MARK` the caller's variable, `END` closing
# the block. A first start answers a usage limit where STUB_CUT names a file
# that does not stand yet, and every start answers as STUB_EXIT says.
STUB = """#!/bin/bash
{
  echo "ROOT=${CLAUDE_CODE_TMPDIR-unset}"
  [ -d "${CLAUDE_CODE_TMPDIR-/nonexistent}" ] && echo "ISDIR=yes"
  echo "MARK=${STUB_MARK-unset}"
  for a in "$@"; do echo "ARG=$a"; done
  echo "END"
} >> "$STUB_LOG"
if [ -n "${STUB_CUT-}" ] && [ ! -f "$STUB_CUT" ]; then
  touch "$STUB_CUT"
  echo '{"result":"you hit your limit","session_id":"s-cut","total_cost_usd":1}'
else
  echo '{"result":"ok","session_id":"s-ok","total_cost_usd":1}'
fi
exit "${STUB_EXIT-0}"
"""


class World:
    """The folder `E` of a case, with the stand-in `claude` first on `PATH`."""

    def __init__(self, base):
        self.base = str(base)
        self.folder = os.path.join(self.base, "E")
        self.log = os.path.join(self.base, "stub.log")
        os.makedirs(self.folder)
        for name in SCRIPTS:
            shutil.copy(os.path.join(FOLDER, name), self.folder)
        bin_dir = os.path.join(self.base, "bin")
        os.makedirs(bin_dir)
        stub = os.path.join(bin_dir, "claude")
        with open(stub, "w", encoding="utf-8") as handle:
            handle.write(STUB)
        os.chmod(stub, os.stat(stub).st_mode | stat.S_IEXEC)
        self.env = dict(os.environ)
        self.env.pop("CLAUDE_CODE_TMPDIR", None)
        self.env.update(
            PATH=bin_dir + os.pathsep + os.environ["PATH"],
            STUB_LOG=self.log,
            STUB_MARK="kept",
            GIT_AUTHOR_NAME="x",
            GIT_AUTHOR_EMAIL="x@example.com",
            GIT_COMMITTER_NAME="x",
            GIT_COMMITTER_EMAIL="x@example.com",
        )

    def path(self, *parts):
        return os.path.join(self.folder, *parts)

    def run_dir(self, name, repository="owlery"):
        """A run directory `E/<name>` holding a git repository `repository`
        with one commit."""
        run = self.path(name)
        os.makedirs(os.path.join(run, repository))
        subprocess.run(["git", "init", "-q", os.path.join(run, repository)], check=True)
        repo = os.path.join(run, repository)
        subprocess.run(
            ["git", "-C", repo, "commit", "-q", "--allow-empty", "-m", "base"],
            check=True,
            env=self.env,
        )
        return run

    def start(self, script, *args, **env):
        """The script run from `E`'s parent, as a person types it."""
        environment = dict(self.env, **env)
        return subprocess.run(
            ["bash", self.path(script), *args],
            cwd=self.base,
            env=environment,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )

    def starts(self):
        """Each start the stand-in logged: `{"root", "isdir", "mark", "args"}`."""
        if not os.path.exists(self.log):
            return []
        calls, call = [], None
        with open(self.log, encoding="utf-8") as handle:
            for line in handle.read().splitlines():
                key, _, value = line.partition("=")
                if call is None:
                    call = {"root": None, "isdir": False, "mark": None, "args": []}
                if key == "ROOT":
                    call["root"] = value
                elif key == "ISDIR":
                    call["isdir"] = True
                elif key == "MARK":
                    call["mark"] = value
                elif key == "ARG":
                    call["args"].append(value)
                elif key == "END":
                    calls.append(call)
                    call = None
        return calls


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


class Test_run_claude_sh:
    def test_accepts_a_run_directory_and_starts_claude_with_its_root(self, world):
        run = os.path.join(world.folder, "a")
        os.makedirs(run)
        done = world.start("run-claude.sh", run, "-p", "two words", "--model", "m")
        assert done.returncode == 0, done.stderr
        assert world.starts() == [
            {
                "root": os.path.join(os.path.realpath(run), "tmp"),
                "isdir": True,
                "mark": "kept",
                "args": ["-p", "two words", "--model", "m"],
            }
        ]

    def test_accepts_a_relative_run_directory_and_gives_the_absolute_root(self, world):
        os.makedirs(world.path("a"))
        done = subprocess.run(
            ["bash", world.path("run-claude.sh"), "E/a", "-p", "x"],
            cwd=world.base,
            env=world.env,
            capture_output=True,
            encoding="utf-8",
            check=False,
        )
        assert done.returncode == 0, done.stderr
        (call,) = world.starts()
        assert call["root"] == os.path.join(os.path.realpath(world.path("a")), "tmp")

    def test_accepts_a_run_directory_that_holds_a_root_and_moves_no_file(self, world):
        run = world.path("a")
        os.makedirs(os.path.join(run, "tmp", "claude"))
        left = os.path.join(run, "tmp", "claude", "left.txt")
        with open(left, "w", encoding="utf-8") as handle:
            handle.write("an earlier session's file")
        assert world.start("run-claude.sh", run, "-p", "x").returncode == 0
        assert read(left) == "an earlier session's file"

    def test_accepts_the_exit_status_of_claude(self, world):
        os.makedirs(world.path("a"))
        done = world.start("run-claude.sh", world.path("a"), "-p", "x", STUB_EXIT="7")
        assert done.returncode == 7

    def test_refuses_a_call_with_no_run_directory(self, world):
        done = world.start("run-claude.sh")
        assert done.returncode != 0
        assert world.starts() == []


class Test_module:
    def test_two_runs_of_run_sh_start_their_sessions_with_two_roots(self, world):
        for name in ("a", "b"):
            world.run_dir(name)
        with open(world.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        for name, side in (("a", "vanilla"), ("b", "iadd")):
            done = world.start("run.sh", name, side, PROMPT="t")
            assert done.returncode == 0, done.stderr
        first, second = world.starts()
        assert first["root"] == os.path.join(os.path.realpath(world.path("a")), "tmp")
        assert second["root"] == os.path.join(os.path.realpath(world.path("b")), "tmp")
        assert first["isdir"] and second["isdir"]
        assert first["mark"] == second["mark"] == "kept"
        assert first["args"][:2] == ["-p", "do it"]
        assert "--plugin-dir" not in first["args"]
        assert "--plugin-dir" in second["args"]

    def test_run_sh_writes_the_exit_status_of_a_failed_session(self, world):
        world.run_dir("a")
        with open(world.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        done = world.start("run.sh", "a", "vanilla", PROMPT="t", STUB_EXIT="3")
        assert done.returncode == 0, done.stderr
        assert read(world.path("a", "exit")).strip() == "exit 3"

    def test_lean_sh_starts_every_step_with_the_root_of_its_run(self, world):
        world.run_dir("a")
        with open(world.path("issue.md"), "w", encoding="utf-8") as handle:
            handle.write("an issue")
        done = world.start("lean.sh", "a", world.path("issue.md"), "")
        assert done.returncode == 0, done.stderr
        calls = world.starts()
        assert len(calls) == 4
        root = os.path.join(os.path.realpath(world.path("a")), "tmp")
        assert [call["root"] for call in calls] == [root] * 4
        assert all(
            call["args"][0] == "-p" and "--resume" not in call["args"] for call in calls
        )

    def test_lean_sh_resumes_a_cut_step_with_the_root_of_the_first_start(self, world):
        world.run_dir("a")
        with open(world.path("issue.md"), "w", encoding="utf-8") as handle:
            handle.write("an issue")
        cut = world.path("cut-once")
        for _ in range(2):
            done = world.start("lean.sh", "a", world.path("issue.md"), "", STUB_CUT=cut)
            assert done.returncode == 0, done.stderr
        calls = world.starts()
        assert len(calls) == 5
        assert all("--resume" not in call["args"] for call in calls[:4])
        assert calls[4]["args"][calls[4]["args"].index("--resume") + 1] == "s-cut"
        assert len({call["root"] for call in calls}) == 1

    def test_resume_sh_resumes_in_the_root_of_a_run_with_no_root(self, world):
        run = world.run_dir("a")
        with open(os.path.join(run, "run.json"), "w", encoding="utf-8") as handle:
            handle.write('{"session_id": "s-first"}')
        with open(os.path.join(run, "base"), "w", encoding="utf-8") as handle:
            handle.write(
                subprocess.run(
                    ["git", "-C", os.path.join(run, "owlery"), "rev-parse", "HEAD"],
                    capture_output=True,
                    encoding="utf-8",
                    check=True,
                ).stdout.strip()
            )
        earlier = os.path.join(run, "owlery", "earlier.txt")
        with open(earlier, "w", encoding="utf-8") as handle:
            handle.write("left by the first session")
        assert not os.path.exists(os.path.join(run, "tmp"))
        done = world.start("resume.sh", "a")
        assert done.returncode == 0, done.stderr
        calls = world.starts()
        assert len(calls) == 12
        root = os.path.join(os.path.realpath(run), "tmp")
        assert [call["root"] for call in calls] == [root] * 12
        assert calls[0]["args"][calls[0]["args"].index("--resume") + 1] == "s-first"
        assert os.path.isdir(root)
        assert read(earlier) == "left by the first session"

    def test_review_sh_starts_its_reviewer_with_the_root_of_the_blind_run(self, world):
        blind = world.path("blind-cr-1")
        os.makedirs(blind)
        done = world.start("review.sh", "cr", "2", "1")
        assert done.returncode == 0, done.stderr
        (call,) = world.starts()
        assert call["root"] == os.path.join(os.path.realpath(blind), "tmp")
        assert call["args"][0] == "-p" and call["args"][2:4] == [
            "--model",
            "claude-opus-5-5",
        ]
        assert "review cr 1 exit 0" in done.stdout


test_census = census_case(TARGET)
