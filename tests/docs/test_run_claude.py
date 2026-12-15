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
  S9  a folder under a directory named `scratchpad`, reached by its own path
      or through a symbolic link, is refused before any session starts
  S10 a folder under a directory whose name only holds the word is not
"""

import os
import shutil
import stat
import subprocess
import tempfile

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

    def __init__(self, base, under=""):
        self.base = str(base)
        self.folder = os.path.join(self.base, under, "E")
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

    def start(self, script, *args, via=None, **env):
        """The script run from `E`'s parent, as a person types it, through
        the folder's path or through `via`, a path that names the folder."""
        environment = dict(self.env, **env)
        return subprocess.run(
            ["bash", os.path.join(via or self.folder, script), *args],
            cwd=os.path.dirname(self.folder),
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


def _outside_every_scratchpad(path, request):
    """`path`, or where a component of it is named `scratchpad`, as the
    environment's temp directory is in a session, a directory made outside."""
    if "scratchpad" not in os.path.realpath(path).split(os.sep):
        return str(path)
    made = tempfile.mkdtemp(dir="/tmp")
    request.addfinalizer(lambda: shutil.rmtree(made, ignore_errors=True))
    return made


@pytest.fixture
def world(tmp_path, request):
    return World(_outside_every_scratchpad(tmp_path, request))


@pytest.fixture
def pad(tmp_path, request):
    """A world whose folder stands under a directory named `scratchpad`."""
    return World(_outside_every_scratchpad(tmp_path, request), under="scratchpad")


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


REFUSAL = "refusing to start a session in"


class Test_refusal:
    """S9 and S10: H3 of the frame, the refusal of `run-claude.sh`."""

    def test_refuses_a_run_directory_in_a_scratchpad_and_makes_nothing(self, pad):
        run = os.path.join(pad.folder, "a")
        os.makedirs(run)
        done = pad.start("run-claude.sh", run, "-p", "x")
        assert done.returncode == 2
        assert REFUSAL in done.stderr
        assert os.path.realpath(os.path.dirname(pad.folder)) in done.stderr
        assert pad.starts() == []
        assert not os.path.exists(os.path.join(run, "tmp"))

    def test_refuses_run_sh_writes_exit_2_and_leaves_no_run_json_content(self, pad):
        pad.run_dir("a")
        with open(pad.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        done = pad.start("run.sh", "a", "vanilla", PROMPT="t")
        assert done.returncode == 0, done.stderr
        assert read(pad.path("a", "exit")).strip() == "exit 2"
        assert REFUSAL in read(pad.path("a", "run.err"))
        assert read(pad.path("a", "run.json")) == ""
        assert not os.path.exists(pad.path("a", "tmp"))
        assert pad.starts() == []

    def test_refuses_each_step_of_lean_sh_and_each_turn_of_resume_sh(self, pad):
        run = pad.run_dir("a")
        with open(pad.path("issue.md"), "w", encoding="utf-8") as handle:
            handle.write("an issue")
        pad.start("lean.sh", "a", pad.path("issue.md"), "")
        for step in ("design", "build", "review", "fix"):
            assert REFUSAL in read(os.path.join(run, step + ".err"))
        with open(os.path.join(run, "run.json"), "w", encoding="utf-8") as handle:
            handle.write('{"session_id": "s-first"}')
        with open(os.path.join(run, "base"), "w", encoding="utf-8") as handle:
            handle.write("HEAD")
        pad.start("resume.sh", "a")
        assert REFUSAL in read(os.path.join(run, "run.err"))
        assert pad.starts() == []
        assert not os.path.exists(os.path.join(run, "tmp"))

    def test_refuses_the_reviewer_of_review_sh(self, pad):
        blind = pad.path("blind-cr-1")
        os.makedirs(blind)
        done = pad.start("review.sh", "cr", "2", "1")
        assert REFUSAL in read(os.path.join(blind, "review.err"))
        assert "review cr 1 exit 2" in done.stdout
        assert pad.starts() == []
        assert not os.path.exists(os.path.join(blind, "tmp"))

    def test_refuses_a_folder_reached_through_a_link_into_a_scratchpad(self, pad):
        pad.run_dir("a")
        with open(pad.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        link = os.path.join(pad.base, "link")
        os.symlink(pad.folder, link)
        pad.start("run.sh", "a", "vanilla", via=link, PROMPT="t")
        assert read(pad.path("a", "exit")).strip() == "exit 2"
        assert pad.starts() == []

    def test_refuses_a_folder_reached_through_a_link_that_lies_in_a_scratchpad(
        self, world
    ):
        world.run_dir("a")
        with open(world.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        inside = os.path.join(world.base, "scratchpad")
        os.makedirs(inside)
        link = os.path.join(inside, "link")
        os.symlink(world.folder, link)
        world.start("run.sh", "a", "vanilla", via=link, PROMPT="t")
        assert read(world.path("a", "exit")).strip() == "exit 2"
        assert world.starts() == []

    @pytest.mark.parametrize("name", ["scratchpads", "my-scratchpad", "scratchpad.d"])
    def test_starts_a_session_in_a_folder_whose_directory_only_holds_the_word(
        self, tmp_path, request, name
    ):
        world = World(_outside_every_scratchpad(tmp_path, request), under=name)
        world.run_dir("a")
        with open(world.path("prompt-t.txt"), "w", encoding="utf-8") as handle:
            handle.write("do it")
        done = world.start("run.sh", "a", "vanilla", PROMPT="t")
        assert done.returncode == 0, done.stderr
        assert read(world.path("a", "exit")).strip() == "exit 0"
        (call,) = world.starts()
        assert call["root"] == os.path.join(os.path.realpath(world.path("a")), "tmp")


test_census = census_case(TARGET)
