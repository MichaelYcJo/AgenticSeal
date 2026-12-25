"""Five workflow settings decide whether the checks below them mean anything,
and how often they are paid for.

None is visible from the checks themselves, and all but the third and the
fifth failed silently.

**Checkout depth.** `actions/checkout@v4` fetches one commit and no tag
unless told otherwise. `tests/behaviour/test_release_hygiene.py` reads this
repository's `v*` tags to tell a shipped version from one being cut, and at
depth 1 it reads none, so
`test_this_checkout_has_tags_to_read_the_shipped_set_from` fails on a tree
with nothing wrong in it.

**Which pull-request events run.** `on: pull_request:` with no `types:` runs
on `opened`, `synchronize` and `reopened` — and on nothing else. On a DRAFT
pull request `chain_check.py` prints its refusals and fails nothing. Pressing
*Ready for review* adds no commit, so `synchronize` never fires, and without
`ready_for_review` the workflow that runs the check never re-runs: the green
the draft earned stays on that SHA through the merge, and every refusal the
check holds for a ready pull request is voided by two clicks and no commit.
A workflow whose steps read no draft state gains nothing from those events
but a second run of the same commit. So the two events are required where a
workflow runs `chain_check.py`, the one script here that reads draft state,
and refused everywhere else. A later step that reads draft state through
another script is not seen by this, and naming the reader once is what keeps
that fix to one string. The same script reads the pull request's body, and an
edited body makes no commit either, so `edited` is required wherever it runs.

**Which runs a newer one cancels.** A push to an open pull request starts
every workflow again, and the runs of the commit before it are spent. Each
workflow that runs on `pull_request` cancels its own runs still in progress
for the same pull request, and touches nothing else: a `push` to `main` is
the run `release-report` reads for a release tag's minutes, and GitHub keeps
one pending run per concurrency group and cancels any older pending one,
whatever `cancel-in-progress` says.

**Which cases a leg names.** A case that skips on one system passes nothing
there, and a leg run with `-q` alone names no skipped case: it prints a count,
and the cases one helper skips fold under that helper's line, so every case
`tests/conftest.py#symlink_or_skip` skips reads as the line of its
`pytest.skip` call.
Rows that deferred a Windows question to the Windows legs met a log that could
not answer them (#1221). Each leg that runs the suite therefore passes
`-rfEs --no-fold-skipped`, which names every skipped case with its reason. `-r`
replaces pytest's default `fE` rather than adding to it, so a leg passing
`-rs` would also stop naming the cases that failed.

**Which commit the check reads.** A checkout that names no `ref:` takes, on a
`pull_request` event, GitHub's merge of the head into the base, and the
chain check's readings of that tree then refused a branch for a file, a test
or a key that only the base changed (#2013). Each workflow that runs the check checks
out the pull request's head commit, as
`docs/checks/the-pull-request-check.md` *What the check reads at the pull
request* states.

**The workflow the plugin ships.** `agentic pr-checks install` writes
`templates/setup/hygiene.yml` into a user's repository, where it runs on
`pull_request` as this repository's own workflows do, so the draft events and
the cancelling are asked of it too. It also states its token's scope, and it
is the one source of the two steps it shares with this repository's
`hygiene.yml`, which runs them from the tree instead of from a clone.

These are assertions about YAML, which is not this repository's usual shape
for a test. They are here because the alternative is a comment in the workflow
asking the next editor to remember. Each case reads a workflow as
`tests/workflows.py#load` parses it, so a setting that stands only in a
comment is no setting. The one comment a case reads, the pointer above each
step the template shares, is read from the file's text, because a parser
drops comments.
"""

import importlib.util
import os
import re

import pytest
from conftest import ROOT, read
from workflows import bare, job_scripts, load, pytest_jobs

# No TARGET: its cases read every workflow under .github/workflows/ and the shipped hygiene template.

WORKFLOWS = ".github/workflows"
TEST = f"{WORKFLOWS}/test.yml"
HYGIENE = f"{WORKFLOWS}/hygiene.yml"

# Events GitHub does NOT include by default, and that a workflow needs where
# it runs the one script that reads draft state: `chain_check.py` excuses a
# draft (`docs/checks/the-pull-request-check.md` *What the check reads at
# the pull request*), so leaving draft state has to re-run it.
DRAFT_EVENTS = ("ready_for_review", "converted_to_draft")
DRAFT_READER = "chain_check.py"
# The event that carries a body edited after the pull request opened, which
# no commit follows: `chain_check.py` reads the body from the payload against
# what `agentic pr-body` composes at HEAD (#1452), so a workflow that runs it
# runs on this event too.
BODY_EVENT = "edited"

# What `cancel-in-progress` reads in a workflow that also runs on an event
# other than `pull_request`: a newer pull-request run cancels, nothing else.
CANCEL_ON_PULL_REQUEST = "${{ github.event_name == 'pull_request' }}"

# The workflow the plugin ships, by its repository path, and the prefix its
# checks put before a script of the plugin's clone: the root the step that
# settles the release appended to the file `GITHUB_ENV` names. PIN is the
# prefix of the clone the workflow pins, which the step that settles the
# release runs its script from.
TEMPLATE = "templates/setup/hygiene.yml"
CLONE = '"$AGENTIC_CHECKS/'
PIN = '"$RUNNER_TEMP/agentic/'
RELEASE_STEP = "the release the checks run from"
RELEASE_SCRIPT = "skills/code-review/scripts/checks_release.py"


def loaded():
    """{repository path: the loaded workflow} for every workflow under
    `.github/workflows/`, and for the shipped template under TEMPLATE."""
    names = sorted(
        n
        for n in os.listdir(os.path.join(ROOT, *WORKFLOWS.split("/")))
        if n.endswith((".yml", ".yaml"))
    )
    paths = [f"{WORKFLOWS}/{n}" for n in names] + [TEMPLATE]
    return {path: load(path) for path in paths}


def scripts(workflow):
    """Each `run:` script of every job of WORKFLOW, comments off."""
    return [script for job in workflow["jobs"].values() for script in job_scripts(job)]


def pull_request_types(workflow):
    """The `types:` WORKFLOW lists under `on.pull_request`, or `[]` where it
    lists none: an empty `pull_request:` loads as `''`."""
    pull_request = workflow["on"].get("pull_request") or {}
    return pull_request.get("types", [])


def checkouts(job):
    """JOB's steps that use `actions/checkout`."""
    return [
        step
        for step in job.get("steps", [])
        if step.get("uses", "").startswith("actions/checkout")
    ]


def shallow_pytest_jobs(workflow):
    """The jobs of a loaded WORKFLOW that run pytest on a checkout without
    the whole history."""
    found = []
    for name, job in pytest_jobs(workflow).items():
        if not checkouts(job):
            continue
        if not any(
            step.get("with", {}).get("fetch-depth") == "0" for step in checkouts(job)
        ):
            found.append(name)
    return found


# Every way a job here has been seen to call pytest, each on a shallow
# checkout, one that only names the job, and one whose script names it only
# in a shell comment: round 1's 🟡 3 of work item 1791876667 found the first
# four unselected. Neutral values only
# (`CONTRIBUTING.md` *House rules*, *No real identifiers*).
SHALLOW_RUNNERS = {
    "uvx-pytest": "uvx --with pytest pytest tests/ -q",
    "uv-run-pytest": "uv run pytest tests/ -q",
    "env-prefixed": "PYTHONPATH=x pytest tests/ -q",
    "cd-and-pytest": "cd sub && pytest -q",
    "plain-pytest": "pytest tests/ -q",
    "python-m-pytest": "python -m pytest tests/ -q",
}


@pytest.mark.parametrize("job", sorted(SHALLOW_RUNNERS))
def test_a_job_that_calls_pytest_any_way_is_held_to_the_whole_history(job, tmp_path):
    workflow = tmp_path / "workflow.yml"
    workflow.write_text(
        "on: push\n"
        "jobs:\n"
        f"  {job}:\n"
        "    runs-on: example-os\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        f"      - run: {SHALLOW_RUNNERS[job]}\n"
        "  reads-a-part:\n"
        "    needs: pytest\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        "      - run: echo needs-names-a-job\n"
        "  comments-on-it:\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        "      - run: |\n"
        "          # pytest tests/ -q\n"
        "          echo a-shell-comment-runs-nothing  # pytest -q\n",
        encoding="utf-8",
    )
    assert shallow_pytest_jobs(load(str(workflow))) == [job]


def test_every_job_that_runs_pytest_has_the_whole_history():
    """A case that reads the release tags is not excused from reading them."""
    offenders = [
        f"{path}:{job}"
        for path, workflow in loaded().items()
        for job in shallow_pytest_jobs(workflow)
    ]
    assert not offenders, (
        f"jobs that run pytest on a shallow checkout: {offenders}. "
        "At depth 1 no `v*` tag is fetched, so "
        "`tests/behaviour/test_release_hygiene.py#"
        "test_this_checkout_has_tags_to_read_the_shipped_set_from` fails and "
        "the timer sweep cannot tell a shipped version from one being cut"
    )


def test_the_draft_events_run_where_draft_state_is_read_and_nowhere_else():
    """Otherwise the draft excuse is permanent, or a ready press re-runs a
    suite on the commit it already ran.

    `chain_check.py` lets a draft pull request through with an open finding.
    That excuse is meant to end when the pull request stops being a draft,
    and without these two event types it never does — no commit is needed to
    leave draft state, and no commit means no `synchronize`. A workflow that
    does not run the check reads nothing a ready press changes, so the two
    events there buy one more run of the same commit and nothing else.
    """
    for path, workflow in loaded().items():
        types = pull_request_types(workflow)
        reads = any(DRAFT_READER in script for script in scripts(workflow))
        for event in DRAFT_EVENTS:
            if reads:
                assert event in types, (
                    f"{path}: runs `{DRAFT_READER}` and `on.pull_request` "
                    f"does not list `{event}`. The default set is "
                    "opened/synchronize/reopened, so leaving draft state "
                    "re-runs nothing and the draft's green is what merges"
                )
            else:
                assert event not in types, (
                    f"{path}: `on.pull_request` lists `{event}` and nothing "
                    f"in the workflow runs `{DRAFT_READER}`, the one script "
                    "that reads draft state, so a ready press re-runs every "
                    "job on a commit they already ran"
                )


def test_the_edited_event_runs_wherever_the_body_is_read():
    """Otherwise a body sent after the pull request opened is read only on
    the next push.

    `chain_check.py` refuses a ready pull request whose body is not what
    `agentic pr-body` composes at HEAD, reading the body from the event payload.
    Rewriting the body makes no commit, so no `synchronize` fires, and the
    `edited` payload is the one that carries the new body. Another step may
    read the body too, as this repository's issue-claims step does, so the
    event is not refused where `chain_check.py` does not run. Seen red
    against `templates/setup/hygiene.yml` before #1452, which did not list
    the event.
    """
    for path, workflow in loaded().items():
        if not any(DRAFT_READER in script for script in scripts(workflow)):
            continue
        assert BODY_EVENT in pull_request_types(workflow), (
            f"{path}: runs `{DRAFT_READER}` and `on.pull_request` does not "
            f"list `{BODY_EVENT}`. A body edit makes no commit, so the body "
            "the check reads stays the one the pull request had at its last "
            "push"
        )


def test_a_newer_pull_request_run_cancels_the_older_and_no_other_run_waits():
    """A push to an open pull request spends the runs of the commit before
    it, and nothing outside that pull request is held or cancelled.

    Concurrency groups are the repository's, not the workflow's, so a group
    without the workflow's name makes one pull request's `tests` and
    `hygiene` cancel each other. And GitHub keeps one pending run per group,
    cancelling any older pending one whatever `cancel-in-progress` says: a
    `push` run grouped by its ref waits behind the run before it, and a third
    push to `main` cancels it while it waits. That run is the one
    `release-report` reads for a release tag, so a run that is not a pull
    request's takes a group of its own, `github.run_id`.
    """
    workflows = loaded()
    assert TEMPLATE in workflows, "the shipped workflow is not among those read"
    for path, workflow in workflows.items():
        on = workflow["on"]
        if "pull_request" not in on:
            continue
        block = workflow.get("concurrency")
        assert block is not None, (
            f"{path}: runs on `pull_request` and declares no `concurrency:`, "
            "so every push to an open pull request leaves the last commit's "
            "runs to finish"
        )
        group = block.get("group", "")
        for part in ("github.workflow", "github.event.pull_request.number"):
            assert part in group, (
                f"{path}: the concurrency group {group!r} does not name "
                f"`{part}`; it has to be one workflow's runs of one pull "
                "request"
            )
        cancel = block.get("cancel-in-progress")
        if set(on) == {"pull_request"}:
            assert cancel in ("true", CANCEL_ON_PULL_REQUEST), (
                f"{path}: `cancel-in-progress` reads {cancel!r}, so a newer "
                "push leaves the older run to finish"
            )
            continue
        assert "|| github.run_id }}" in group, (
            f"{path}: the concurrency group {group!r} does not fall back to "
            "`github.run_id`, so a run that is not a pull request's shares a "
            "group with the next one on its ref, waits behind it, and is "
            "cancelled while pending by the one after"
        )
        assert cancel == CANCEL_ON_PULL_REQUEST, (
            f"{path}: also runs on {sorted(set(on) - {'pull_request'})} and "
            f"`cancel-in-progress` reads {cancel!r}; only "
            f"`{CANCEL_ON_PULL_REQUEST}` cancels a pull request's run and "
            "no other"
        )


def test_every_pytest_leg_has_a_timeout_and_the_job_reads_it():
    """Each leg of every job of `test.yml` that runs the suite carries a
    `timeout-minutes` past which GitHub fails the job (#841). The legs stand
    in two jobs (#1516), so each job that runs pytest is read. Seen red with
    the `timeout` taken off `pytest-wide`'s macOS entry."""
    jobs = pytest_jobs(load(TEST))
    assert jobs, "no job of test.yml runs pytest"
    for name, job in jobs.items():
        entries = job["strategy"]["matrix"]["include"]
        assert entries, name
        budgets = [e.get("timeout", "") for e in entries]
        assert all(b.isdigit() for b in budgets), (
            f"`{name}` has a leg with no timeout: {entries}"
        )
        assert all(int(b) > 0 for b in budgets), (name, entries)
        assert job.get("timeout-minutes") == "${{ matrix.timeout }}", (
            f"`{name}` does not read the matrix's timeout"
        )


# What every `pytest` leg hands pytest so that its short summary names each
# skipped case and still names each failed one (#1221).
REPORT_FLAGS = ("-rfEs", "--no-fold-skipped")


def test_every_pytest_leg_names_each_case_it_skipped_and_each_it_failed():
    """#1221. A row that defers a platform question to a leg is answered by
    that leg's log, and only where the log names the case. Every job that
    runs the suite is read (#1516). Seen red with `--no-fold-skipped` deleted
    from the line, with `-rfEs` written `-rs`, and with `pytest-wide`'s
    steps a copy whose pytest line drops `--no-fold-skipped`."""
    jobs = pytest_jobs(load(TEST))
    assert jobs, "no job of test.yml runs pytest"
    for name, job in jobs.items():
        runs = [
            bare(step["run"])
            for step in job["steps"]
            if bare(step.get("run", "")).startswith("pytest ")
        ]
        assert len(runs) == 1, (name, runs)
        words = runs[0].split()
        missing = [flag for flag in REPORT_FLAGS if flag not in words]
        assert not missing, (
            f"`{name}`'s pytest line does not pass {missing}: {runs[0]}. `-r` "
            "replaces pytest's default `fE`, so a leg passing `-rs` drops its "
            "FAILED lines, and without `--no-fold-skipped` the cases one helper "
            "skips fold under the helper's line and no case is named"
        )


# The shell the Windows legs run the cases that need a POSIX shell through
# (#1880): Git Bash of the runner's Git for Windows, handed to the suite as
# this variable by the pytest step, which reads the runner's operating system.
# No matrix entry carries it, because a key of an entry lengthens the name
# GitHub gives the leg (`test_every_leg_has_a_job_name_the_release_report_reads`).
POSIX_SHELL_VARIABLE = "AGENTIC_TEST_POSIX_SHELL"
POSIX_SHELL_VALUE = (
    "${{ runner.os == 'Windows' && 'C:\\Program Files\\Git\\bin\\bash.exe' || '' }}"
)


def test_every_windows_leg_that_runs_the_suite_names_its_posix_shell():
    """#1880. Without the variable the cases that need a POSIX shell skip on
    Windows, where `shell=True` is `cmd.exe`, and nothing in the log says the
    leg meant to run them. Every job that runs the suite is read, and its
    pytest step must set `AGENTIC_TEST_POSIX_SHELL` from the runner's
    operating system, so a Windows leg gets Git Bash and no other leg gets a
    value. The job is named on a failure. Seen red against the workflow with
    the value in a matrix key (`${{ matrix.posix_shell }}`), and with the
    step's `env` taken off."""
    jobs = pytest_jobs(load(TEST))
    assert jobs, "no job of test.yml runs pytest"
    windows = 0
    for name, job in jobs.items():
        steps = [
            step
            for step in job["steps"]
            if bare(step.get("run", "")).startswith("pytest ")
        ]
        assert len(steps) == 1, (name, steps)
        assert steps[0].get("env", {}).get(POSIX_SHELL_VARIABLE) == POSIX_SHELL_VALUE, (
            f"`{name}`'s pytest step does not set `{POSIX_SHELL_VARIABLE}` "
            f"to `{POSIX_SHELL_VALUE}`: {steps[0].get('env')}"
        )
        windows += sum(
            entry["os"].startswith("windows")
            for entry in job["strategy"]["matrix"]["include"]
        )
    assert windows, "no Windows leg runs the suite"


_REPORT_SPEC = importlib.util.spec_from_file_location(
    "agentic_release_report_under_ci_names",
    os.path.join(ROOT, ".github", "scripts", "release_report.py"),
)
RELEASE_REPORT = importlib.util.module_from_spec(_REPORT_SPEC)
_REPORT_SPEC.loader.exec_module(RELEASE_REPORT)

# GitHub cuts a job name past this many characters to its first 97 and `...`.
JOB_NAME_LIMIT = 100
MATRIX_VALUE = re.compile(r"\$\{\{\s*matrix\.(\w+)\s*\}\}")


def reported_name(job_id, job, entry):
    """The name GitHub reports for the leg ENTRY of JOB, as `frame/design.md`
    G14 reads it: the job's `name:` with the entry's values put in, or, where
    the job has none, the job's id and the entry's values in the order the
    entry writes them, joined by `, ` inside parentheses."""
    if "name" in job:
        return MATRIX_VALUE.sub(lambda m: entry[m.group(1)], job["name"])
    return f"{job_id} ({', '.join(entry.values())})"


def test_every_leg_has_a_job_name_the_release_report_reads():
    """#1880. `.github/scripts/release_report.py#PYTEST_JOB` reads a leg's
    minutes by the leg's job name, and GitHub cuts a name past 100 characters
    to `...`, which drops the closing parenthesis the pattern needs. Each leg
    of every job that runs the suite has a name of at most 100 characters
    that the pattern fullmatches, giving the leg's operating system and
    Python. Seen red with a `posix_shell` key holding Git Bash's path on a
    Windows entry."""
    jobs = pytest_jobs(load(TEST))
    assert jobs, "no job of test.yml runs pytest"
    for job_id, job in jobs.items():
        for entry in job["strategy"]["matrix"]["include"]:
            name = reported_name(job_id, job, entry)
            assert len(name) <= JOB_NAME_LIMIT, (
                f"`{job_id}`'s leg is named `{name}`, {len(name)} characters; "
                f"GitHub cuts a name past {JOB_NAME_LIMIT}"
            )
            match = RELEASE_REPORT.PYTEST_JOB.fullmatch(name)
            assert match, f"release_report.PYTEST_JOB reads no leg in `{name}`"
            assert match.groups() == (entry["os"].split("-")[0], entry["python"]), (
                name,
                match.groups(),
            )


# The legs each job runs, as `(os, python)` in the file's order: the owner's
# decision on #1516. `pytest` runs on every run but one on which `version-only`
# reported a skip (#1822). `pytest-wide` runs on a pull request into `main`, a
# push to `main`, and a dispatch whose input `wide` asks for it or whose branch
# is under `release/` (#2154). A pull request into `release/*` and any other
# dispatch skip it.
RELEASE_BRANCH_LEGS = [
    ("ubuntu-latest", "3.12"),
    *[("windows-latest", "3.12")] * 4,
]
WIDE_LEGS = [("ubuntu-latest", "3.14"), ("macos-latest", "3.12")]
# The condition GitHub evaluates before `pytest-wide`'s matrix expands, and
# the name its legs report, which is the name the `pytest` job's legs take
# by default and the one `.github/scripts/release_report.py#PYTEST_JOB`
# reads a leg's minutes by.
WIDE_IF = (
    "${{ !startsWith(github.base_ref, 'release/') "
    "&& (github.event_name != 'workflow_dispatch' || inputs.wide "
    "|| startsWith(github.ref_name, 'release/')) }}"
)
# The input a dispatch asks for those two legs by (#2154 H1).
WIDE_INPUT = {"type": "boolean", "required": "false", "default": "false"}
# The condition of `pytest`: it runs unless `version-only` reported a skip,
# and the status function keeps it running where that job was skipped or
# failed, since GitHub skips a job whose `needs:` job was either unless the
# `if` holds one. The condition of `version-only` itself: a pull request into
# a release branch whose payload counts one changed file, and no other run.
PYTEST_IF = "${{ !cancelled() && needs.version-only.outputs.skip != 'true' }}"
VERSION_ONLY_IF = (
    "${{ github.event_name == 'pull_request' "
    "&& startsWith(github.base_ref, 'release/') "
    "&& github.event.pull_request.changed_files == 1 }}"
)
WIDE_NAME = "pytest (${{ matrix.os }}, ${{ matrix.python }}, ${{ matrix.timeout }})"


def test_a_pull_request_into_a_release_branch_runs_ubuntu_3_12_and_windows():
    """#1516. A pull request into `release/*` runs ubuntu at Python 3.12 and
    the four Windows shards, and so does a dispatch that did not ask for more
    at a branch not under `release/` (#2154). A pull request into `main`, a
    push to `main`, a dispatch that asks and a dispatch at a branch under
    `release/` run ubuntu at Python 3.14 and macOS as well, so the release
    pull request is where those two legs first read a release's code.

    The two leg sets stand in two jobs because a job's `if` cannot read the
    matrix and an `exclude:` cannot remove an `include:` entry. The jobs that
    run the suite are read by what their scripts run, so a third job or a
    leg moved between the two fails here. `pytest-wide` runs the steps of
    `pytest` through a YAML alias, so it runs them as `pytest` does."""
    jobs = pytest_jobs(load(TEST))
    legs = {
        name: [
            (e.get("os"), e.get("python")) for e in job["strategy"]["matrix"]["include"]
        ]
        for name, job in jobs.items()
    }
    assert legs == {"pytest": RELEASE_BRANCH_LEGS, "pytest-wide": WIDE_LEGS}, legs
    release, wide = jobs["pytest"], jobs["pytest-wide"]
    assert release.get("if") == PYTEST_IF, release.get("if")
    assert release.get("needs") == ["version-only", "division"], release.get("needs")
    assert wide.get("if") == WIDE_IF, wide.get("if")
    assert wide.get("name") == WIDE_NAME, wide.get("name")
    for key in ("runs-on", "timeout-minutes"):
        assert wide.get(key) == release.get(key), (key, wide.get(key))
    assert wide["strategy"].get("fail-fast") == release["strategy"].get("fail-fast")
    assert wide["steps"] == release["steps"], (
        "`pytest-wide` runs steps that are not `pytest`'s, so a leg of one job "
        "runs the suite another way than a leg of the other"
    )


def test_a_dispatch_asks_for_the_two_wide_legs_by_one_input():
    """#2154 H1, H2. The input is a boolean that defaults to `false`, and its
    description says it runs the two legs, which the `if` of `pytest-wide`
    reads (`WIDE_IF`, compared by the case of the two leg sets)."""
    dispatch = load(TEST)["on"]["workflow_dispatch"]
    assert dispatch and "wide" in dispatch["inputs"], dispatch
    wide = dict(dispatch["inputs"]["wide"])
    description = " ".join(wide.pop("description").split())
    assert wide == WIDE_INPUT, wide
    assert "macOS" in description and "3.14" in description, description


@pytest.mark.parametrize(
    "path, heading",
    [
        ("CONTRIBUTING.md", "Running the checks"),
        ("docs/releasing/release-checklist.md", "The release pull request"),
    ],
)
def test_the_documents_name_the_input_beside_the_two_legs(path, heading):
    """#2154, the issue's fourth line. The paragraph that names `wide=true`
    names macOS and 3.14 too, in the contributing guide and in the release
    checklist. Seen red with the sentence taken out."""
    # Fenced blocks off first: a shell comment in one opens with `#` too.
    text = re.sub(r"^```.*?^```$", "", read(path), flags=re.M | re.S)
    start = re.search(rf"^#+ {re.escape(heading)}$", text, re.M)
    assert start, (path, heading)
    level = len(start.group(0).split()[0])
    rest = text[start.end() :]
    end = re.search(rf"^#{{1,{level}}} ", rest, re.M)
    section = rest[: end.start()] if end else rest
    named = [" ".join(p.split()) for p in section.split("\n\n") if "wide=true" in p]
    assert named and all("macOS" in p and "3.14" in p for p in named), (path, named)


def test_version_only_runs_only_where_a_skip_is_possible_and_passes_its_answer_on():
    """#1822 S1 to S7. The job runs on a pull request whose base starts with
    `release/` and whose payload counts one changed file, and on no other run,
    so a pull request into `main`, a push and a dispatch pay nothing for it
    and none of their `pytest` legs is skipped by it. It reads the list through
    `.github/scripts/version_only.py` and hands the script's `skip` output to
    `pytest` and `division`, whose conditions read it. Its name stays outside the pattern
    `.github/scripts/release_report.py#PYTEST_JOB` reads a leg's minutes by,
    and it runs no pytest, so it is no job `pytest_jobs` returns. `lint`,
    `pytest-wide` and `release-report` read nothing of it."""
    workflow = load(TEST)
    jobs = workflow["jobs"]
    version = jobs["version-only"]
    assert version.get("if") == VERSION_ONLY_IF, version.get("if")
    assert version.get("outputs") == {"skip": "${{ steps.judge.outputs.skip }}"}
    assert not re.match(r"pytest\b", version.get("name", "")), version.get("name")
    assert "version-only" not in pytest_jobs(workflow)
    judge = [s for s in version["steps"] if s.get("id") == "judge"]
    assert len(judge) == 1, version["steps"]
    assert bare(judge[0]["run"]) == "python3 .github/scripts/version_only.py"
    for name in ("lint", "pytest-wide", "release-report"):
        assert "version-only" not in str(jobs[name].get("needs", "")), name
    assert "version-only" not in jobs["durations"].get("if", "")


# What `broad gate` waits for and the condition that keeps it from being
# skipped (#2067 H1, H3): GitHub counts a skipped required check as passed, so
# a cancelled run must run the job and fail it.
BROAD_GATE_NEEDS = ["version-only", "lint", "pytest", "pytest-wide"]
BROAD_GATE_ENV = {
    "LINT": "${{ needs.lint.result }}",
    "PYTEST": "${{ needs.pytest.result }}",
    "PYTEST_WIDE": "${{ needs.pytest-wide.result }}",
    "VERSION_SKIP": "${{ needs.version-only.outputs.skip }}",
    "BASE_REF": "${{ github.base_ref }}",
    "EVENT_NAME": "${{ github.event_name }}",
    "WIDE": "${{ inputs.wide }}",
    "REF_NAME": "${{ github.ref_name }}",
}


def test_broad_gate_is_one_job_of_one_name_that_runs_on_every_run():
    """#2067 H1, H3, scenarios 1 to 3 and 12. The job's name is `broad gate`
    with no matrix value, which the `Test runner` key and the rulesets
    declare, and it needs the four jobs whose results it judges. Its `if` is
    `always()`: a condition that reads `cancelled()` skips the job on a
    stopped run and GitHub counts a skipped required check as passed. It runs
    no matrix and no suite, passes each result in through `env` and hands them
    to `.github/scripts/broad_gate_job.py`, so a branch name never stands in a
    command line. Seen red with the `if` removed, which a failed `needs:`
    job then skips."""
    workflow = load(TEST)
    jobs = workflow["jobs"]
    gate = jobs["broad-gate"]
    assert gate.get("name") == "broad gate", gate.get("name")
    assert gate.get("needs") == BROAD_GATE_NEEDS, gate.get("needs")
    assert gate.get("if") == "${{ always() }}", gate.get("if")
    assert "strategy" not in gate and "broad-gate" not in pytest_jobs(workflow)
    runs = [s for s in gate["steps"] if "run" in s]
    assert len(runs) == 1, gate["steps"]
    assert runs[0].get("env") == BROAD_GATE_ENV, runs[0].get("env")
    assert bare(runs[0]["run"]) == "python3 .github/scripts/broad_gate_job.py"
    for needed in BROAD_GATE_NEEDS:
        assert needed in jobs, needed
    for name, job in jobs.items():
        if name != "broad-gate":
            assert job.get("name") != "broad gate", name


def test_the_shipped_workflow_states_its_token_scope_and_reads_the_whole_history():
    """#1055 S8. The template's token was whatever the user's account
    defaulted to, which nobody installing it reads, and its steps write
    nothing and call no `gh`, so `contents: read` is the whole of what it
    needs. The chain check diffs against the base branch, so the checkout
    carries the whole history."""
    template = load(TEMPLATE)
    assert template.get("permissions") == {"contents": "read"}, template.get(
        "permissions"
    )
    found = [step for job in template["jobs"].values() for step in checkouts(job)]
    assert found and all(
        step.get("with", {}).get("fetch-depth") == "0" for step in found
    ), f"{TEMPLATE} checks out one commit: {found}"


# The checkout of a workflow that runs the chain check: the job and its file.
HEAD_CHECKOUTS = [(TEMPLATE, "hygiene"), (HYGIENE, "release")]
HEAD_SHA = "${{ github.event.pull_request.head.sha }}"


@pytest.mark.rule("the-check-runs-at-the-head")
@pytest.mark.parametrize(
    "path, job", HEAD_CHECKOUTS, ids=["template", "this repository"]
)
def test_the_check_checks_out_the_pull_requests_head_commit(path, job):
    """#2013 S1, S2. The job that runs the chain check checks out with
    exactly `ref:` naming the pull request's head commit and the whole
    history, as its first step, so every step after it, the check from
    whichever release the gate record names among them, reads the head and
    not GitHub's merge. Seen red against the workflows before #2013, whose
    checkout named no `ref:`."""
    steps = load(path)["jobs"][job]["steps"]
    first = steps[0]
    assert first.get("uses") == "actions/checkout@v4", first
    assert first.get("with") == {"ref": HEAD_SHA, "fetch-depth": "0"}, first
    assert len(checkouts({"steps": steps})) == 1, steps


# Where the chain checker's refusals are listed, which the template's comment
# on the chain step names instead of listing them.
REFUSALS = (
    "`docs/checks/the-pull-request-check.md` *What the check reads at the pull request*"
)
CHAIN_STEP = "a declared review chain has the round record it claimed"


def named_steps(path):
    """{step name: step} for the named steps of the workflow at PATH."""
    return {
        step["name"]: step
        for job in load(path)["jobs"].values()
        for step in job.get("steps", [])
        if "name" in step
    }


def comment_above(path, name):
    """The comment lines directly above the step called NAME in the file at
    PATH, each with its `#` off.

    The comment is the subject here, and a parser drops comments, so this
    reads the file's text: the one line `- name: NAME`, and the lines above
    it whose first non-blank character is `#`."""
    lines = read(path).splitlines()
    at = [i for i, line in enumerate(lines) if line.strip() == f"- name: {name}"]
    assert len(at) == 1, f"{path} names the step {name!r} {len(at)} times"
    above = []
    for line in reversed(lines[: at[0]]):
        if not line.lstrip().startswith("#"):
            break
        above.insert(0, line.lstrip()[1:].strip())
    return above


def command(run):
    """A `run:` script as one command: continuations joined, each whitespace
    run one space, and the clone's prefix taken off with its closing quote."""
    text = " ".join(line.strip().rstrip("\\") for line in run.splitlines())
    text = re.sub(re.escape(CLONE) + r'([^"]*)"', r"\1", text)
    return " ".join(text.split())


def test_the_steps_the_template_shares_have_one_source():
    """#1055 S9 and S10. Each step the template names stands in this
    repository's `hygiene.yml` under the same name and runs the same command,
    once the template's prefix for the root the checks run from is off: the repository
    runs the checker from its own tree, so a change to it is checked by
    itself. The repository's copy carries the one-line pointer and no other
    comment, and the template's comment on the chain step names the review
    record's section rather than listing the refusals."""
    template = named_steps(TEMPLATE)
    ours = named_steps(HYGIENE)
    shared = [name for name, step in template.items() if CLONE in step.get("run", "")]
    assert CHAIN_STEP in shared, sorted(template)
    for name in shared:
        assert name in ours, f"the template's step {name!r} is not in hygiene.yml"
        assert command(ours[name].get("run", "")) == command(template[name]["run"]), (
            name
        )
        above = comment_above(HYGIENE, name)
        # The one comment line `.github/workflows/hygiene.yml` carries above
        # each step it shares with the template, and the template's path in
        # it, which a reader of the step opens as the step's one source.
        assert len(above) == 1 and f"`{TEMPLATE}`" in above[0], (name, above)
    comment = " ".join(comment_above(TEMPLATE, CHAIN_STEP))
    assert REFUSALS in comment, comment


def command_of(run):
    """A `run:` script as one command: continuations joined and each
    whitespace run one space, the clone's prefix left on."""
    text = " ".join(line.strip().rstrip("\\") for line in run.splitlines())
    return " ".join(text.split())


def test_the_checks_run_from_the_root_the_release_step_names():
    """#1584 S16 and S17. The step that settles the release runs
    `checks_release.py` from the pinned clone, through the wrapper, after
    the clone and before every step that reads `$AGENTIC_CHECKS`; and no
    step but that one names a script of the pinned clone, so the two
    check steps run from the root the release step appended, and a workflow
    cannot run a check from the pin by leaving the variable out."""
    steps = named_steps(TEMPLATE)
    order = list(steps)
    assert RELEASE_STEP in steps, order
    assert command_of(steps[RELEASE_STEP]["run"]) == (
        f'python3 {PIN}lib/stop_commands.py" python3 {PIN}{RELEASE_SCRIPT}" '
        '--into "$RUNNER_TEMP/agentic-composed"'
    ), steps[RELEASE_STEP]["run"]
    clone = [n for n, s in steps.items() if "git clone" in s.get("run", "")]
    assert len(clone) == 1, clone
    readers = [n for n, s in steps.items() if CLONE in s.get("run", "")]
    assert readers, order
    assert order.index(clone[0]) < order.index(RELEASE_STEP), order
    assert all(order.index(RELEASE_STEP) < order.index(n) for n in readers), order
    others = [
        n for n, s in steps.items() if PIN in s.get("run", "") and n != RELEASE_STEP
    ]
    assert not others, f"steps that run from the pin and not from the release: {others}"
