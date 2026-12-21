"""The teammate flow: a pull request that declares nothing passes every step
of `templates/setup/hygiene.yml` (#952).

A consuming repository that installed the pull-request checks runs them on
every pull request, a teammate's who never used the plugin among them. Each
case builds such a repository on one of four bases, puts a teammate's branch
on it that changes `README.md` alone, and runs every `run:` block of the
template under `bash`, its text unchanged apart from GitHub's expression for
the base branch. A second case runs the same steps on the pull request that
moves the root to local mode with the checks kept. The plugin's clone is the
one step not run: the tree under test stands where the clone puts it,
`$RUNNER_TEMP/agentic`. Each step is given the variables the steps before it
appended to the file `GITHUB_ENV` names, as the runner gives them, so the
checks run from the root the step that settles the release named (#1584). The
oracle is each step's exit code, never what a step printed.
"""

import json
import os
import shutil
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    commit_everything_as_e,
    config_json,
    git,
    mark_root,
    symlink_or_skip,
    write,
)
from workflows import load

TARGET = "templates/setup/hygiene.yml"

BASH = shutil.which("bash")
pytestmark = [pytest.mark.skipif(BASH is None, reason="no bash to run the steps in")]

BASE = "main"
BRANCH = "teammate"
SWITCH = "to-local"
AGENTIC = os.path.join(ROOT, "skills", "implement", "scripts", "agentic.py")
# The one expression the template's `run:` blocks carry, and what GitHub
# puts in its place for a pull request into BASE.
BASE_REF = "${{ github.base_ref }}"
CLONE = "git clone"
RELEASE_STEP = "the release the checks run from"

WORK = "1790000000-work"
CONFIG = config_json(("Mode", "shared"))
ROUTING = f"""# Routing: {WORK}

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | no |
| Branch | feat/work |

Answered 2026-01-01 by the owner, before the first edit.
"""
SPEC = "# Feature Specification: a work item\n\nA rule.\n"
OVERVIEW = """# Overview: a work item

One line of purpose.

## Not verified

```aicd
unverified: 1
item: how the gate renders in a TUI
answerer: the repository owner
state: open
```
"""
# A round record in the labelled lines of the releases before #1198, as a
# work item released before it leaves one on a base. The teammate's pull
# request declares and changes no work item, so the check reads no record of
# the base, in either shape.
ROUND = f"""# Review round 1: {WORK}

target: 1a2b3c4 against main

## Findings

none
"""

ITEM = f"agentory/threads/{WORK}"
OPEN_ROW_AND_ROUND = "a work item with an open row and a round record"
BASES = {
    "no root": {},
    "a root holding only its config": {"agentory/config.json": CONFIG},
    "a work item with no overview": {
        "agentory/config.json": CONFIG,
        f"{ITEM}/routing.md": ROUTING,
        f"{ITEM}/frame/design.md": SPEC,
    },
    OPEN_ROW_AND_ROUND: {
        "agentory/config.json": CONFIG,
        f"{ITEM}/routing.md": ROUTING,
        f"{ITEM}/frame/design.md": SPEC,
        f"{ITEM}/gaps.md": OVERVIEW,
        f"{ITEM}/trail/rounds/round-1.md": ROUND,
    },
}


def run_blocks(workflow):
    """`(step name, script)` for every step of the loaded WORKFLOW that runs
    a script, the script as the parser returns it and the runner hands it
    to the shell."""
    return [
        (step.get("name"), step["run"])
        for job in workflow["jobs"].values()
        for step in job["steps"]
        if "run" in step
    ]


def without_this_run(environ):
    """ENVIRON less the git and runner variables of the run this suite is
    in."""
    return {k: v for k, v in environ.items() if not k.startswith(("GIT_", "RUNNER_"))}


def agentic(repo, *argv):
    """`agentic <argv>` from the tree under test, run in REPO; it has to exit 0."""
    ran = subprocess.run(
        [sys.executable, AGENTIC, *argv],
        cwd=repo,
        env=without_this_run(os.environ),
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    assert ran.returncode == 0, f"agentic {' '.join(argv)}: {ran.stdout}{ran.stderr}"


def base_repository(tmp_path, files, checks=False):
    """A repository whose `main` holds FILES and a README, reachable as
    `origin/main`; where CHECKS, `agentic pr-checks install` wrote the plugin's
    workflow into the same commit."""
    d = tmp_path / "repo"
    d.mkdir()
    git(d, "init", "-q", "-b", BASE)
    write(d, "README.md", "# a project\n")
    for rel, text in files.items():
        write(d, rel, text)
    if (d / "agentory").is_dir():
        mark_root(d / "agentory")
    if checks:
        agentic(d, "pr-checks", "install")
    commit_everything_as_e(d, "the base")
    git(d, "update-ref", f"refs/remotes/origin/{BASE}", BASE)
    return d


def teammate_repository(tmp_path, files):
    """`base_repository` on FILES, with the teammate's branch on it changing
    the README."""
    d = base_repository(tmp_path, files)
    git(d, "switch", "-qc", BRANCH)
    write(d, "README.md", "# a project\n\nA sentence a teammate added.\n")
    commit_everything_as_e(d, "a teammate edits the README")
    return d


def switching_repository(tmp_path):
    """`base_repository` on the base with an open row and a round record and
    the plugin's workflow, with a branch whose one commit is what
    `agentic mode local` staged. The local root is moved aside afterwards, as a
    checkout in CI holds none."""
    d = base_repository(tmp_path, BASES[OPEN_ROW_AND_ROUND], checks=True)
    git(d, "switch", "-qc", SWITCH)
    agentic(d, "mode", "local")
    commit_everything_as_e(d, "the switch to local")
    common = git(d, "rev-parse", "--path-format=absolute", "--git-common-dir")
    os.rename(os.path.join(common.stdout.strip(), "agentory"), tmp_path / "local-root")
    return d


def runner_env(tmp_path, branch=BRANCH):
    """The variables GitHub sets for a pull request from BRANCH into BASE
    that is not a draft, with `$RUNNER_TEMP/agentic` resolving to the tree
    under test, and none of the variables of the run this suite is in."""
    runner = tmp_path / "runner"
    runner.mkdir()
    symlink_or_skip(ROOT, runner / "agentic")
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"draft": False}}), encoding="utf-8")
    env = without_this_run(os.environ)
    env.update(
        RUNNER_TEMP=str(runner),
        GITHUB_ACTIONS="true",
        GITHUB_ENV=str(tmp_path / "github-env"),
        GITHUB_BASE_REF=BASE,
        GITHUB_HEAD_REF=branch,
        GITHUB_EVENT_NAME="pull_request",
        GITHUB_EVENT_PATH=str(event),
    )
    # The steps name `python3`, which `ubuntu-latest`, the runner the
    # template pins, always has. Asked by trying, as `symlink_or_skip` asks.
    found = subprocess.run(
        [BASH, "-c", "command -v python3"], env=env, capture_output=True
    )
    if found.returncode != 0:
        pytest.skip("bash finds no `python3` here, and every step names it")
    return env


def template():
    """The template, loaded."""
    return load(os.path.join(*TARGET.split("/")))


def steps_to_run(workflow):
    """Every `run:` script of WORKFLOW but the clone, which has to be the one
    step holding `git clone`: a second such step cannot run offline, and it
    fails the case rather than being skipped."""
    blocks = run_blocks(workflow)
    clones = [name for name, script in blocks if CLONE in script]
    assert len(clones) == 1, f"{len(clones)} steps hold {CLONE!r}: {clones}"
    return [(name, script) for name, script in blocks if CLONE not in script]


def failed_steps(repo, env, workflow=None):
    """Every step of WORKFLOW, the template unless given, that exited
    non-zero in REPO under ENV, with what it printed."""
    steps = steps_to_run(workflow or template())
    assert steps, "the template has no step to run"
    failed = []
    env = dict(env)
    for name, script in steps:
        ran = subprocess.run(
            [BASH, "-e", "-c", script.replace(BASE_REF, BASE)],
            cwd=repo,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
        )
        if ran.returncode != 0:
            failed.append(f"{name}: exit {ran.returncode}\n{ran.stdout}{ran.stderr}")
        env.update(appended(env["GITHUB_ENV"]))
    return failed


def appended(path):
    """`{name: value}` for each `NAME=value` line the steps so far appended
    to the file at PATH, a later line replacing an earlier one of its name.
    The runner reads the file after each step and gives the next step what
    it holds; a file no step wrote to holds nothing."""
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as handle:
        pairs = (line.rstrip("\n").partition("=") for line in handle)
        return {name: value for name, _, value in pairs if name}


class Test_a_pull_request_that_declares_nothing_owes_nothing:
    """S1: on each of the four bases, a pull request changing `README.md`
    alone passes every step the template runs, and so does the pull request
    that moves the root to local mode with the checks kept."""

    @pytest.mark.rule("nothing-declared-nothing-owed")
    @pytest.mark.parametrize("base", sorted(BASES))
    def test_accepts_a_teammates_pull_request_on_every_base(self, tmp_path, base):
        repo = teammate_repository(tmp_path, BASES[base])
        failed = failed_steps(repo, runner_env(tmp_path))
        assert not failed, "\n\n".join(failed)

    @pytest.mark.rule("nothing-declared-nothing-owed")
    def test_accepts_the_pull_request_that_moves_the_root_to_local_mode(self, tmp_path):
        """Round 1 of #952, finding 1: the switch deletes every `routing.md`
        with the root, and with no root at HEAD nothing is declared."""
        repo = switching_repository(tmp_path)
        assert not (repo / "agentory").exists()
        failed = failed_steps(repo, runner_env(tmp_path, SWITCH))
        assert not failed, "\n\n".join(failed)

    def test_refuses_a_template_whose_checks_name_a_root_no_step_wrote(self, tmp_path):
        """S16. The two check steps read `$AGENTIC_CHECKS`, which only the
        step that settles the release appends to the file `GITHUB_ENV` names,
        so a template without that step fails them and the handover between
        steps is no decoration of the case."""
        repo = teammate_repository(tmp_path, BASES["no root"])
        env = runner_env(tmp_path)
        without = template()
        (job,) = without["jobs"].values()
        kept = [s for s in job["steps"] if s.get("name") != RELEASE_STEP]
        assert len(kept) < len(job["steps"]), "the template has no such step"
        job["steps"] = kept
        failed = failed_steps(repo, env, without)
        assert len(failed) == 2, failed

    def test_refuses_a_template_whose_second_step_needs_the_network(self):
        """A step holding `git clone` beside the plugin's own is refused by
        the count, not skipped."""
        doubled = template()
        (job,) = doubled["jobs"].values()
        job["steps"].append(
            {
                "name": "a second clone",
                "shell": "bash",
                "run": "git clone https://example.com/x.git x\n",
            }
        )
        with pytest.raises(AssertionError, match="2 steps hold 'git clone'"):
            steps_to_run(doubled)


test_census = census_case(TARGET)
