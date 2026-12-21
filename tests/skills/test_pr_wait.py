"""`skills/code-review/scripts/pr_wait.py`, one class per function.

No case reaches the real `gh` or a network. The cases of the wait replace
the module's `gh` with `Hub`, which serves JSON in the shapes `gh` 2.92.0
printed for this repository's pull request #1537 and records each call, and
replace its `clock` and `sleep` with `Clock`, which advances by what is
slept, so the two-minute limit runs at once. The cases of `gh` itself and
the one that runs the script as a process put a `gh` stub of their own
first on `PATH`, ahead of the suite's, and that stub answers from a file
and calls nothing else.
"""

import json
import os
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    config_json,
    git,
    git_repo,
    load_module,
    mark_root,
    write,
)
from test_settle import past_the_bound, unanswered

TARGET = "skills/code-review/scripts/pr_wait.py"

PR = load_module(os.path.join(ROOT, *TARGET.split("/")), "pr_wait_under_test")

HEAD = "a" * 40
BEFORE = "b" * 40

# One entry of `statusCheckRollup` as `gh pr view` printed it on #1537; the
# command reads only how many there are.
ROLLUP_ENTRY = {
    "__typename": "CheckRun",
    "name": "pytest (ubuntu-latest, 3.12)",
    "status": "IN_PROGRESS",
    "conclusion": "",
    "workflowName": "tests",
}


def view(state="OPEN", mergeable="MERGEABLE", head=HEAD, rollup=1):
    """`gh pr view --json state,mergeable,headRefOid,statusCheckRollup`."""
    return {
        "state": state,
        "mergeable": mergeable,
        "headRefOid": head,
        "statusCheckRollup": [ROLLUP_ENTRY] * rollup,
    }


def check(name, bucket, event="pull_request", workflow="tests", link=None):
    """One entry of `gh pr checks --json name,workflow,event,bucket`, and of
    `...,link` where LINK is given."""
    entry = {"name": name, "workflow": workflow, "event": event, "bucket": bucket}
    if link is not None:
        entry["link"] = link
    return entry


def job_link(job):
    """The `link` `gh pr checks` printed for a check of GitHub Actions on
    2026-12-09, whose last segment is the job's own id (G8)."""
    return f"https://github.com/MichaelYcJo/owlery/actions/runs/48170419437/job/{job}"


# What `gh api repos/{owner}/{repo}/actions/jobs/<id>` answered on 2026-12-09
# for a job no runner took (G4), and the same job as a job that ran holds it.
NO_RUNNER = {
    "conclusion": "cancelled",
    "runner_id": 0,
    "runner_name": "",
    "steps": [],
    "status": "completed",
    "run_attempt": 1,
}
RAN = {
    "conclusion": "failure",
    "runner_id": 7,
    "runner_name": "GitHub Actions 7",
    "steps": [{"name": "Set up job", "conclusion": "success"}],
    "status": "completed",
    "run_attempt": 1,
}


def run(status, workflow="tests"):
    """One entry of `gh run list --json status,workflowName`."""
    return {"status": status, "workflowName": workflow}


# The three calls the command makes, by their first two arguments.
VERBS = {
    ("pr", "view"): "view",
    ("pr", "checks"): "checks",
    ("run", "list"): "runs",
}


class Hub:
    """`gh` as the command calls it: each call recorded in order, and each
    verb answered from its own list of answers, the last repeating."""

    def __init__(self, views, checks=(), runs=(), jobs=None):
        self.served = {"view": list(views), "checks": list(checks), "runs": list(runs)}
        self.jobs = jobs or {}
        self.calls = []

    def gh(self, *args):
        self.calls.append(args)
        if args[0] == "api":
            # A job answer that is an exception is raised, one that is a
            # string is printed as it is.
            answer = self.jobs[args[1].rsplit("/", 1)[1]]
            if isinstance(answer, Exception):
                raise answer
            return answer if isinstance(answer, str) else json.dumps(answer)
        queue = self.served[VERBS[args[:2]]]
        assert queue, (
            f"the command asked `gh {' '.join(args)}`, which this case does not serve"
        )
        answer = queue.pop(0) if len(queue) > 1 else queue[0]
        return json.dumps(answer)

    def verbs(self):
        return ["job" if args[0] == "api" else VERBS[args[:2]] for args in self.calls]


class Clock:
    """The module's clock and sleep: time moves only by what is slept. A
    wait still going after an hour is a case gone wrong, and stops."""

    def __init__(self):
        self.now = 0.0

    def monotonic(self):
        return self.now

    def sleep(self, seconds):
        assert self.now < 3600, "the wait never ended"
        self.now += seconds


@pytest.fixture
def clock(monkeypatch):
    held = Clock()
    monkeypatch.setattr(PR, "clock", held.monotonic)
    monkeypatch.setattr(PR, "sleep", held.sleep)
    return held


def serve(monkeypatch, views, checks=(), runs=(), jobs=None):
    """A `Hub` answering in place of the module's `gh`."""
    hub = Hub(views, checks, runs, jobs)
    monkeypatch.setattr(PR, "gh", hub.gh)
    return hub


def stub_gh(tmp_path, monkeypatch, out="", err="", code=0):
    """A `gh` first on PATH that writes OUT and ERR, exits CODE, and records
    its arguments in `tmp_path/asked.json`."""
    home = tmp_path / "stub"
    home.mkdir()
    write(
        tmp_path,
        "answer.json",
        json.dumps({"out": out, "err": err, "code": code}),
    )
    script = home / "gh_stub.py"
    write(
        home,
        "gh_stub.py",
        "import json, sys\n"
        f"ANSWER, ASKED = {str(tmp_path / 'answer.json')!r}, "
        f"{str(tmp_path / 'asked.json')!r}\n"
        "with open(ASKED, 'w', encoding='utf-8') as handle:\n"
        "    json.dump(sys.argv[1:], handle)\n"
        "with open(ANSWER, encoding='utf-8') as handle:\n"
        "    answer = json.load(handle)\n"
        "sys.stdout.write(answer['out'])\n"
        "sys.stderr.write(answer['err'])\n"
        "sys.exit(answer['code'])\n",
    )
    if os.name == "nt":
        write(home, "gh.cmd", f'@"{sys.executable}" "{script}" %*\r\n')
    else:
        stub = home / "gh"
        write(home, "gh", f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n')
        stub.chmod(0o755)
    monkeypatch.setenv("PATH", str(home) + os.pathsep + os.environ["PATH"])
    return tmp_path / "asked.json"


class Test_gh:
    def test_accepts_a_zero_exit_and_answers_its_stdout(self, tmp_path, monkeypatch):
        asked = stub_gh(tmp_path, monkeypatch, out='{"state":"OPEN"}\n')
        assert PR.gh("pr", "view", "12", "--json", "state") == '{"state":"OPEN"}\n'
        with open(asked, encoding="utf-8") as handle:
            assert json.load(handle) == ["pr", "view", "12", "--json", "state"]

    def test_refuses_a_non_zero_exit_naming_the_command_and_its_stderr(
        self, tmp_path, monkeypatch
    ):
        """S9, in the shape `gh pr view 999999 --json state` answered: a
        number GitHub does not resolve."""
        said = (
            "GraphQL: Could not resolve to a PullRequest with the number of 999999.\n"
        )
        stub_gh(tmp_path, monkeypatch, err=said, code=1)
        with pytest.raises(PR.Unanswered) as raised:
            PR.gh("pr", "view", "999999", "--json", "state")
        assert raised.value.lines() == [
            "could not ask: `gh pr view 999999 --json state` exited 1",
            "  GraphQL: Could not resolve to a PullRequest with the number of 999999.",
        ]

    def test_refuses_where_no_gh_is_on_path(self, tmp_path, monkeypatch):
        """S9: no `gh` to ask, in `lib/gitcmd.py#gh`'s line (#1573)."""
        monkeypatch.setenv("PATH", str(tmp_path))
        with pytest.raises(PR.Unanswered) as raised:
            PR.gh("pr", "view", "12", "--json", "state")
        assert raised.value.lines() == [
            "could not ask: `gh pr view 12 --json state` could not be run: "
            "`gh` is not on PATH"
        ]

    def test_refuses_a_gh_past_the_bound_in_the_runners_line(self, monkeypatch):
        """#1573: a `gh` past `lib/gitcmd.py#TIMEOUT` is a call that could
        not ask, named in the runner's line. Seen red against `pr_wait.py`
        before #1573, whose own line said `did not answer within`."""
        asked = unanswered(monkeypatch, "pr", "view")
        with pytest.raises(PR.Unanswered) as raised:
            PR.gh("pr", "view", "12", "--json", "state")
        assert raised.value.lines() == [f"could not ask: {past_the_bound(asked[0])}"]


class Test_head:
    def test_accepts_a_checkout_and_answers_its_head(self, tmp_path, monkeypatch):
        git(tmp_path, "init", "-q")
        write(tmp_path, "a.txt", "a\n")
        git(tmp_path, "add", "a.txt")
        git(tmp_path, "-c", "user.name=e", "-c", "user.email=e@e", "commit", "-qm", "a")
        monkeypatch.chdir(tmp_path)
        assert PR.head() == git(tmp_path, "rev-parse", "HEAD").stdout.strip()

    def test_refuses_a_directory_git_cannot_read(self, tmp_path, monkeypatch):
        """S9: a working directory with no HEAD to wait on."""
        monkeypatch.chdir(tmp_path)
        monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
        with pytest.raises(PR.Unanswered) as raised:
            PR.head()
        assert (
            raised.value.lines()[0] == "could not ask: `git rev-parse HEAD` exited 128"
        )

    def test_refuses_a_git_past_the_bound_in_the_runners_line(
        self, tmp_path, monkeypatch
    ):
        """#1573: a `git rev-parse HEAD` past `lib/gitcmd.py#TIMEOUT` is a
        call that could not ask, so the wait ends at exit 2 and does not
        hang. Seen red against `pr_wait.py` before #1573, where the call had
        no bound and the timeout was raised out of `head`."""
        monkeypatch.chdir(tmp_path)
        asked = unanswered(monkeypatch, "rev-parse", "HEAD")
        with pytest.raises(PR.Unanswered) as raised:
            PR.head()
        assert raised.value.lines() == [f"could not ask: {past_the_bound(asked[0])}"]


class Test_decide:
    def test_accepts_a_read_of_passed_and_skipped_checks(self):
        listed = [check("pytest", "pass"), check("lint", "skipping")]
        assert PR.decide(listed) == (0, ["every check passed or was skipped"])

    def test_refuses_a_failed_check_naming_its_workflow_and_name(self):
        """S2."""
        listed = [check("pytest", "pass"), check("pytest (windows)", "fail")]
        assert PR.decide(listed) == (
            1,
            ["a check failed or was cancelled", "  failed: tests / pytest (windows)"],
        )

    def test_refuses_a_cancelled_check_where_watch_passes_it(self):
        """S7: `gh pr checks --watch` exits 0 where the only bad check is in
        `cancel`; this command does not."""
        listed = [
            check("pytest", "pass"),
            check("hygiene", "cancel", workflow="hygiene"),
        ]
        assert PR.decide(listed) == (
            1,
            ["a check failed or was cancelled", "  cancelled: hygiene / hygiene"],
        )

    def test_accepts_a_declared_check_that_passed(self):
        """H4: the deciding read lists the declared check passed."""
        listed = [check("pytest", "pass"), check("broad gate", "pass")]
        assert PR.decide(listed, required="broad gate") == (
            0,
            ["every check passed or was skipped"],
        )

    def test_refuses_a_read_that_lists_no_check_of_the_declared_name(self):
        """H4: a check renamed or removed is not listed. Seen red with the
        required read taken out of `decide`."""
        listed = [check("pytest", "pass")]
        assert PR.decide(listed, required="broad gate") == (
            1,
            [
                "the declared Broad gate check did not pass",
                "  `broad gate`, the declared Broad gate check: the read lists none",
            ],
        )

    @pytest.mark.parametrize("bucket", ["skipping"])
    def test_refuses_a_declared_check_that_was_skipped(self, bucket):
        """H4: a skipped check passes the read without the key, and not with
        it."""
        listed = [check("broad gate", bucket)]
        assert PR.decide(listed, required="broad gate") == (
            1,
            [
                "the declared Broad gate check did not pass",
                f"  `broad gate`, the declared Broad gate check: {bucket}",
            ],
        )

    def test_names_a_failed_declared_check_once_and_by_its_workflow(self):
        """H4: a failed check is named as any failed check is, not twice."""
        listed = [check("broad gate", "fail")]
        assert PR.decide(listed, required="broad gate") == (
            1,
            ["a check failed or was cancelled", "  failed: tests / broad gate"],
        )

    def test_refuses_where_one_check_of_the_name_passed_and_another_was_skipped(self):
        """H4: each check of that name must have passed."""
        listed = [check("broad gate", "pass"), check("broad gate", "skipping")]
        code, lines = PR.decide(listed, required="broad gate")
        assert code == 1 and lines[-1].endswith(": skipping"), lines

    def test_accepts_a_skipped_check_where_no_key_is_declared(self):
        """With no key the read is as it was."""
        listed = [check("broad gate", "skipping")]
        assert PR.decide(listed)[0] == 0


class Test_wait:
    def test_refuses_a_declared_check_the_deciding_read_does_not_list(
        self, monkeypatch, clock
    ):
        """H4, scenario 4: the wait ends at exit 1 where every listed check
        passed and none is the declared one."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[[check("pytest", "pass")]] * 2,
            runs=[[run("completed")]],
        )
        code, lines = PR.wait(12, HEAD, required="broad gate")
        assert code == 1
        assert lines[-1].endswith("the read lists none"), lines

    def test_accepts_a_declared_check_that_passed_in_the_deciding_read(
        self, monkeypatch, clock
    ):
        serve(
            monkeypatch,
            views=[view()],
            checks=[[check("pytest", "pass"), check("broad gate", "pass")]] * 2,
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD, required="broad gate")[0] == 0

    def test_accepts_a_push_before_any_check_has_reported(self, monkeypatch, clock):
        """S1: the checks are asked for only once the rollup is not empty,
        and the pass is decided on a read taken after every run completed."""
        hub = serve(
            monkeypatch,
            views=[view(rollup=0), view(rollup=0), view()],
            checks=[
                [check("pytest", "pending"), check("label", "pass", event="push")],
                [check("pytest", "pass"), check("label", "pass", event="push")],
            ],
            runs=[[run("completed"), run("completed", workflow="hygiene")]],
        )
        assert PR.wait(12, HEAD) == (0, ["every check passed or was skipped"])
        assert hub.verbs() == [
            "view",
            "view",
            "view",
            "checks",
            "view",
            "checks",
            "runs",
            "checks",
        ]
        assert hub.calls[-2] == (
            "run",
            "list",
            "--commit",
            HEAD,
            "--event",
            "pull_request",
            "--json",
            "status,workflowName",
        )

    def test_refuses_to_start_past_two_minutes_with_no_check(self, monkeypatch, clock):
        """S3."""
        hub = serve(monkeypatch, views=[view(rollup=0)])
        assert PR.wait(12, HEAD) == (
            3,
            [f"no check of a pull_request run was listed on {HEAD} within 120 seconds"],
        )
        assert clock.now == 120
        assert set(hub.verbs()) == {"view"}

    def test_refuses_a_head_that_is_still_the_commit_before_the_push(
        self, monkeypatch, clock
    ):
        """S4: the commit before the push has every check passed, and the
        command reads none of them."""
        hub = serve(
            monkeypatch,
            views=[view(head=BEFORE)],
            checks=[[check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            3,
            [
                f"no check of a pull_request run was listed on {HEAD} within 120 "
                f"seconds, and the pull request's head stayed {BEFORE}"
            ],
        )
        assert set(hub.verbs()) == {"view"}

    def test_accepts_a_head_that_moves_to_the_pushed_commit(self, monkeypatch, clock):
        """S4: the head reaches HEAD within the limit, and the wait goes on
        from there."""
        hub = serve(
            monkeypatch,
            views=[view(head=BEFORE), view(head=BEFORE), view()],
            checks=[[check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD)[0] == 0
        assert hub.verbs()[:3] == ["view", "view", "view"]

    def test_refuses_a_head_that_leaves_the_pushed_commit_after_the_start(
        self, monkeypatch, clock
    ):
        """S4: a check of HEAD is listed and pending, and then the head moves
        to a commit another party pushed, such as a merge of the base. The
        command ends at that read, naming both commits, and reads no check
        of the new head."""
        hub = serve(
            monkeypatch,
            views=[view(), view(head=BEFORE)],
            checks=[[check("pytest", "pending")], [check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            3,
            [
                f"the pull request's head moved from {HEAD} to {BEFORE} after its "
                f"checks started, so no check of {HEAD} can be read any more"
            ],
        )
        assert hub.verbs() == ["view", "checks", "view"]

    def test_refuses_to_start_on_another_events_finished_check(
        self, monkeypatch, clock
    ):
        """S5, in the shape of #1537's `label` check, of event `push`."""
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[[check("label", "pass", event="push", workflow="label")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            3,
            [f"no check of a pull_request run was listed on {HEAD} within 120 seconds"],
        )
        assert "runs" not in hub.verbs()

    def test_refuses_to_decide_while_a_run_has_not_completed(self, monkeypatch, clock):
        """S6: `pytest` has passed and `release-report`, which needs it, has
        no check yet; the run says it is not over, and the read after it
        has completed holds the dependent's failure."""
        passed = [check("pytest", "pass")]
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[passed, passed, [*passed, check("release-report", "fail")]],
            runs=[[run("in_progress")], [run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            1,
            ["a check failed or was cancelled", "  failed: tests / release-report"],
        )
        assert hub.verbs() == [
            "view",
            "checks",
            "runs",
            "view",
            "checks",
            "runs",
            "checks",
        ]

    def test_refuses_to_decide_on_a_last_read_that_holds_a_pending_check(
        self, monkeypatch, clock
    ):
        """The read after every run completed lists `hygiene` pending: a
        new run, started by an edit of the body, cancelled the one before it
        and has not been listed among the runs yet. The command polls on and
        decides on the read where `hygiene` has failed."""
        passed = [check("pytest", "pass")]
        rerun = [*passed, check("hygiene", "pending", workflow="hygiene")]
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[
                passed,
                rerun,
                [*passed, check("hygiene", "fail", workflow="hygiene")],
            ],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            1,
            ["a check failed or was cancelled", "  failed: hygiene / hygiene"],
        )
        assert hub.verbs() == [
            "view",
            "checks",
            "runs",
            "checks",
            "view",
            "checks",
            "runs",
            "checks",
        ]

    @pytest.mark.parametrize(
        "answer, code, outcome",
        [
            (view(state="MERGED", mergeable="UNKNOWN"), 4, "merged"),
            (view(state="CLOSED"), 5, "closed"),
            (view(mergeable="CONFLICTING"), 6, "conflicts with its base"),
        ],
    )
    def test_refuses_a_pull_request_that_is_not_open_and_mergeable(
        self, monkeypatch, clock, answer, code, outcome
    ):
        """S8, at the first read and at a later one. The checks on HEAD have
        all passed, and the state decides first."""
        serve(
            monkeypatch,
            views=[answer],
            checks=[[check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (code, [outcome])
        hub = serve(
            monkeypatch,
            views=[view(), answer],
            checks=[[check("pytest", "pending")]],
        )
        assert PR.wait(12, HEAD) == (code, [outcome])
        assert hub.verbs() == ["view", "checks", "view"]

    def test_refuses_to_start_while_mergeable_is_never_known(self, monkeypatch, clock):
        """S8: `UNKNOWN` is read again, and past the limit it is said, and
        nothing about the checks, which the command did not read. The checks
        on HEAD have all passed, and the command asks for none of them while
        GitHub has not said the pull request can be merged."""
        hub = serve(
            monkeypatch,
            views=[view(mergeable="UNKNOWN")],
            checks=[[check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            3,
            [
                "GitHub never said within 120 seconds whether the pull request is mergeable"
            ],
        )
        assert len(hub.calls) == 13
        assert set(hub.verbs()) == {"view"}

    def test_accepts_a_mergeable_that_goes_unknown_after_the_start(
        self, monkeypatch, clock
    ):
        """S8: once a check of HEAD is listed, `UNKNOWN` reads the checks as
        `MERGEABLE` does, so a base that moves under the wait does not keep
        it from ending."""
        hub = serve(
            monkeypatch,
            views=[view(), view(mergeable="UNKNOWN")],
            checks=[[check("pytest", "pending")], [check("pytest", "pass")]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (0, ["every check passed or was skipped"])
        assert hub.verbs() == ["view", "checks", "view", "checks", "runs", "checks"]

    def test_refuses_a_bucket_gh_does_not_name(self, monkeypatch, clock):
        """S9: a bucket none of gh's five is never read as `pass`."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[[check("pytest", "pass"), check("lint", "succeeded")]],
            runs=[[run("completed")]],
        )
        with pytest.raises(PR.Unanswered) as raised:
            PR.wait(12, HEAD)
        assert raised.value.lines() == [
            "could not read the answer: `gh pr checks` answered bucket 'succeeded' for "
            "tests / lint, which is none of pass, skipping, fail, cancel, pending"
        ]

    # `Rerun wait` declared: a deciding read that holds a cancelled check
    # whose job no runner took is held as pending, up to S seconds from the
    # series' first read. Each case serves the values of G4 for the job.
    HELD = check("pytest", "cancel", link=job_link("111"))

    def test_accepts_a_wait_with_no_key_and_asks_what_it_asked_before(
        self, monkeypatch, clock
    ):
        """No key: the wait is asked for no `link`, makes no call of `gh
        api` (the hub serves no job and raises on one), and decides at the
        first deciding read. Seen red with the `link` always asked for."""
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[[check("pytest", "cancel", link=job_link("111"))]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD) == (
            1,
            ["a check failed or was cancelled", "  cancelled: tests / pytest"],
        )
        assert clock.now == 0
        assert "job" not in hub.verbs()
        assert {args[-1] for args in hub.calls if args[:2] == ("pr", "checks")} == {
            "name,workflow,event,bucket"
        }

    def test_accepts_a_rerun_that_passes(self, monkeypatch, clock):
        """The rerun passes: the deciding read holds the check, a later poll
        shows the rerun pending, and the wait answers from the rerun's pass.
        The checks are asked for with their `link`."""
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[
                [self.HELD],
                [self.HELD],
                [check("pytest", "pending")],
                [check("pytest", "pass")],
                [check("pytest", "pass")],
            ],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 300) == (0, ["every check passed or was skipped"])
        assert clock.now == 20
        assert hub.calls[1] == (
            "pr",
            "checks",
            "12",
            "--json",
            "name,workflow,event,bucket,link",
        )
        assert hub.calls[4] == (
            "api",
            "repos/{owner}/{repo}/actions/jobs/111",
        )

    def test_refuses_a_rerun_that_fails_naming_its_check(self, monkeypatch, clock):
        """The rerun fails: the wait exits 1 naming the rerun's check as
        failed, with no mention of a hold."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[
                [self.HELD],
                [self.HELD],
                [check("pytest", "pending")],
                [check("pytest", "fail")],
                [check("pytest", "fail")],
            ],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 300) == (
            1,
            ["a check failed or was cancelled", "  failed: tests / pytest"],
        )

    def test_refuses_where_no_rerun_starts_after_the_declared_seconds(
        self, monkeypatch, clock
    ):
        """No rerun starts: the wait holds S seconds, and decides on that
        read as it does without the key, the line saying that no runner
        took the job and how long the wait held. Seen red with the hold
        removed, where it decided at the first read."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[[self.HELD]],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 30) == (
            1,
            [
                "a check failed or was cancelled",
                "  cancelled: tests / pytest (no runner took its job; held 30 "
                "seconds for a rerun)",
            ],
        )
        assert clock.now == 30

    def test_refuses_beside_a_failed_check_and_names_each_at_the_end(
        self, monkeypatch, clock
    ):
        """Beside a failed check, and a cancelled one whose job ran (G5):
        the held check is held, and the three are named at the end, the
        sentence on the held one alone."""
        stopped = check("lint", "cancel", link=job_link("222"))
        # A failed check never has its job read, whatever the job would say.
        failed = check("check", "fail", link=job_link("444"))
        serve(
            monkeypatch,
            views=[view()],
            checks=[[failed, self.HELD, stopped]],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER, "222": RAN, "444": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 20) == (
            1,
            [
                "a check failed or was cancelled",
                "  failed: tests / check",
                "  cancelled: tests / pytest (no runner took its job; held 20 "
                "seconds for a rerun)",
                "  cancelled: tests / lint",
            ],
        )
        assert clock.now == 20

    def test_holds_a_new_series_where_the_rerun_took_no_runner_either(
        self, monkeypatch, clock
    ):
        """No runner again: the rerun's check is pending at the second poll,
        which ends the series, and the rerun's job, another job, starts a
        new series at the first deciding read after it, held S seconds from
        there."""
        again = check("pytest", "cancel", link=job_link("333"))
        serve(
            monkeypatch,
            views=[view()],
            checks=[
                [self.HELD],
                [self.HELD],
                [check("pytest", "pending")],
                [again],
                [again],
            ],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER, "333": NO_RUNNER},
        )
        code, lines = PR.wait(12, HEAD, 30)
        assert code == 1
        assert lines[-1].endswith(
            "(no runner took its job; held 30 seconds for a rerun)"
        )
        assert clock.now == 50

    def test_ends_the_series_at_a_run_that_has_not_completed(self, monkeypatch, clock):
        """A poll that reaches no deciding read because a run has not
        completed ends the series: the second series is S seconds from its
        own first read."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[[self.HELD]],
            runs=[[run("completed")], [run("in_progress")], [run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 30)[0] == 1
        assert clock.now == 50

    @pytest.mark.parametrize(
        "job",
        [
            {**NO_RUNNER, "conclusion": "failure"},
            {**NO_RUNNER, "steps": [{"name": "Set up job"}]},
            {**NO_RUNNER, "runner_id": 7},
            {**NO_RUNNER, "runner_id": None},
            {**NO_RUNNER, "runner_id": False},
            {**NO_RUNNER, "steps": None},
        ],
        ids=[
            "conclusion",
            "steps",
            "runner",
            "null runner",
            "false runner",
            "no steps",
        ],
    )
    def test_refuses_a_job_that_ran_at_the_first_read(self, monkeypatch, clock, job):
        """A job that ran: the check is not held, and with no held check the
        wait exits 1 at that read, after one read of the job. Each of the
        three values keeps the hold off alone."""
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[[self.HELD]],
            runs=[[run("completed")]],
            jobs={"111": job},
        )
        assert PR.wait(12, HEAD, 300) == (
            1,
            ["a check failed or was cancelled", "  cancelled: tests / pytest"],
        )
        assert clock.now == 0
        assert hub.verbs().count("job") == 1

    @pytest.mark.parametrize(
        "link",
        [
            None,
            "",
            "https://github.com/MichaelYcJo/owlery/actions/runs/48170419437",
            "https://github.com/MichaelYcJo/owlery/actions/runs/48170419437/job/abc",
            "https://github.com/MichaelYcJo/owlery/actions/runs/x/job/111",
            "https://github.com/MichaelYcJo/owlery/actions/runs/1/job/111/attempts",
            "https://ci.example.com/build/12",
        ],
    )
    def test_refuses_a_check_with_no_job_behind_its_link(
        self, monkeypatch, clock, link
    ):
        """No job behind the check: no job is read for it (the hub serves
        none and raises on a read), and it reads as cancelled."""
        entry = check("pytest", "cancel", link=link)
        hub = serve(
            monkeypatch,
            views=[view()],
            checks=[[entry]],
            runs=[[run("completed")]],
        )
        assert PR.wait(12, HEAD, 300) == (
            1,
            ["a check failed or was cancelled", "  cancelled: tests / pytest"],
        )
        assert "job" not in hub.verbs()

    @pytest.mark.parametrize("answer", ["[]", "not json"])
    def test_refuses_a_job_gh_prints_no_object_for(self, monkeypatch, clock, answer):
        """The job cannot be read: an answer that is no JSON object is exit
        2 naming the call."""
        serve(
            monkeypatch,
            views=[view()],
            checks=[[self.HELD]],
            runs=[[run("completed")]],
            jobs={"111": answer},
        )
        with pytest.raises(PR.Unanswered) as raised:
            PR.wait(12, HEAD, 300)
        assert raised.value.lines() == [
            "could not read the answer: `gh api "
            "repos/{owner}/{repo}/actions/jobs/111` printed no JSON dict"
        ]

    def test_refuses_a_job_gh_cannot_ask_for_naming_what_gh_said(
        self, monkeypatch, clock
    ):
        """The job cannot be read: a `gh api` that exits non-zero ends the
        wait at exit 2 with the call and what `gh` said, as `gh` does for
        every call, here as 404 for an id no job has (G9)."""
        asked = PR.Unanswered(
            "could not ask: `gh api repos/{owner}/{repo}/actions/jobs/111` exited 1",
            "gh: Not Found (HTTP 404)",
        )
        serve(
            monkeypatch,
            views=[view()],
            checks=[[self.HELD]],
            runs=[[run("completed")]],
            jobs={"111": asked},
        )
        with pytest.raises(PR.Unanswered) as raised:
            PR.wait(12, HEAD, 300)
        assert raised.value.lines() == [
            "could not ask: `gh api repos/{owner}/{repo}/actions/jobs/111` exited 1",
            "  gh: Not Found (HTTP 404)",
        ]

    @pytest.mark.parametrize(
        "answer, code",
        [
            (view(state="MERGED", mergeable="UNKNOWN"), 4),
            (view(state="CLOSED"), 5),
            (view(mergeable="CONFLICTING"), 6),
            (view(head=BEFORE), 3),
        ],
    )
    def test_refuses_a_pull_request_that_changes_in_a_series(
        self, monkeypatch, clock, answer, code
    ):
        """The pull request changes in a series: the poll after the first
        held read reads the state first, and the wait exits as it does
        without the key."""
        hub = serve(
            monkeypatch,
            views=[view(), answer],
            checks=[[self.HELD]],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.wait(12, HEAD, 300)[0] == code
        assert hub.verbs() == ["view", "checks", "runs", "checks", "job", "view"]


class Test_rerun_seconds:
    def test_accepts_a_key_the_records_root_declares(self, tmp_path, monkeypatch):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Rerun wait", "300")))
        monkeypatch.chdir(tmp_path)
        assert PR.rerun_seconds() == 300

    def test_accepts_no_key_where_the_root_holds_none(self, tmp_path, monkeypatch):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        monkeypatch.chdir(tmp_path)
        assert PR.rerun_seconds() is None

    def test_accepts_no_key_where_there_is_no_records_root(self, tmp_path, monkeypatch):
        git_repo(tmp_path)
        monkeypatch.chdir(tmp_path)
        assert PR.rerun_seconds() is None

    @pytest.mark.parametrize(
        "pairs",
        [
            [("Rerun wait", "0")],
            [("Rerun wait", "-5")],
            [("Rerun wait", "1.5")],
            [("Rerun wait", "5m")],
            [("Rerun wait", " 300")],
            [("Rerun wait", "300"), ("Rerun wait", "300")],
            [("Rerun wait", 300)],
        ],
    )
    def test_refuses_a_key_that_will_not_read(self, tmp_path, monkeypatch, pairs):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(*pairs))
        monkeypatch.chdir(tmp_path)
        with pytest.raises(PR.Unanswered) as raised:
            PR.rerun_seconds()
        assert raised.value.what.startswith("could not read: ")
        assert "Rerun wait" in raised.value.what

    def test_accepts_no_key_where_git_cannot_say_where_the_root_is(
        self, tmp_path, monkeypatch
    ):
        """A `git rev-parse --show-toplevel` past the bound reads as no
        root, as `lib/optin.py#repo_root` reads it, so the wait holds nothing
        and answers as it did before the key, with no traceback."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Rerun wait", "300")))
        monkeypatch.chdir(tmp_path)
        unanswered(monkeypatch, "rev-parse", "--show-toplevel")
        assert PR.rerun_seconds() is None

    def test_refuses_a_config_that_will_not_parse_in_the_refusal_of_config(
        self, tmp_path, monkeypatch
    ):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", "{not json")
        monkeypatch.chdir(tmp_path)
        with pytest.raises(PR.Unanswered) as raised:
            PR.rerun_seconds()
        assert "does not parse as JSON" in raised.value.what


class Test_broad_gate_declared:
    def test_accepts_a_key_the_records_root_declares(self, tmp_path, monkeypatch):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(
            tmp_path,
            "agentory/config.json",
            config_json(("Broad gate check", "broad gate")),
        )
        monkeypatch.chdir(tmp_path)
        assert PR.broad_gate_declared() == "broad gate"

    def test_accepts_no_key_where_the_root_holds_none_or_there_is_no_root(
        self, tmp_path, monkeypatch
    ):
        git_repo(tmp_path)
        monkeypatch.chdir(tmp_path)
        assert PR.broad_gate_declared() is None
        mark_root(tmp_path / "agentory")
        assert PR.broad_gate_declared() is None

    @pytest.mark.parametrize(
        "pairs",
        [
            [("Broad gate check", " broad gate")],
            [("Broad gate check", "a\nb")],
            [("Broad gate check", "a"), ("Broad gate check", "a")],
            [("Broad gate check", 1)],
        ],
    )
    def test_refuses_a_key_that_will_not_read(self, tmp_path, monkeypatch, pairs):
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(*pairs))
        monkeypatch.chdir(tmp_path)
        with pytest.raises(PR.Unanswered) as raised:
            PR.broad_gate_declared()
        assert raised.value.what.startswith("could not read: ")
        assert "Broad gate check" in raised.value.what


class Test_once:
    @pytest.mark.parametrize(
        "answer, code, outcome",
        [
            (view(mergeable="CONFLICTING", rollup=0), 0, "open"),
            (view(state="MERGED", mergeable="UNKNOWN"), 4, "merged"),
            (view(state="CLOSED"), 5, "closed"),
        ],
    )
    def test_accepts_one_read_of_the_state(self, monkeypatch, answer, code, outcome):
        """S8: one `gh pr view` and nothing else, whatever it answers."""
        hub = serve(monkeypatch, views=[answer])
        assert PR.once(12) == (code, HEAD, [outcome])
        assert hub.verbs() == ["view"]

    def test_refuses_a_state_gh_does_not_name(self, monkeypatch):
        """S9."""
        serve(monkeypatch, views=[view(state="DRAFT")])
        with pytest.raises(PR.Unanswered) as raised:
            PR.once(12)
        assert raised.value.lines() == [
            "could not read the answer: `gh pr view` answered state 'DRAFT', which is none of "
            "OPEN, MERGED, CLOSED"
        ]

    @pytest.mark.parametrize(
        "answer, said",
        [
            (
                view(mergeable="BLOCKED"),
                "could not read the answer: `gh pr view` answered mergeable "
                "'BLOCKED', which is none of MERGEABLE, CONFLICTING, UNKNOWN",
            ),
            (
                {**view(), "headRefOid": None},
                "could not read the answer: `gh pr view` answered no headRefOid "
                "string or no statusCheckRollup list",
            ),
            (
                {**view(), "statusCheckRollup": None},
                "could not read the answer: `gh pr view` answered no headRefOid "
                "string or no statusCheckRollup list",
            ),
        ],
    )
    def test_refuses_a_view_gh_does_not_shape(self, monkeypatch, answer, said):
        """S9: a `mergeable` value `gh` does not name, or an answer without a
        head string or a rollup list, is exit 2 and never read as open."""
        serve(monkeypatch, views=[answer])
        with pytest.raises(PR.Unanswered) as raised:
            PR.once(12)
        assert raised.value.lines() == [said]

    def test_refuses_an_answer_that_is_not_json_of_its_kind(self, monkeypatch):
        """S9: `gh` printing a list where a dict is read is exit 2."""
        monkeypatch.setattr(PR, "gh", lambda *args: "[]")
        with pytest.raises(PR.Unanswered) as raised:
            PR.once(12)
        assert raised.value.lines() == [
            "could not read the answer: `gh pr view 12 --json "
            "state,mergeable,headRefOid,statusCheckRollup` printed no JSON dict"
        ]


class Test_main:
    def test_accepts_a_number_and_prints_the_outcome_on_one_line(
        self, monkeypatch, clock, capsys
    ):
        monkeypatch.setattr(PR, "head", lambda: HEAD)
        serve(monkeypatch, views=[view(state="CLOSED")])
        assert PR.main(["12"]) == 5
        assert (
            capsys.readouterr().out
            == f"agentic pr-wait: pull request #12 at {HEAD}: closed\n"
        )

    def test_refuses_a_key_that_will_not_read_before_the_pull_request_is_read(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """A key that will not read: exit 2 naming the key, with no call of
        `gh` made, the wait's own `git rev-parse HEAD` apart."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Rerun wait", "5m")))
        monkeypatch.chdir(tmp_path)
        monkeypatch.setattr(PR, "head", lambda: HEAD)
        hub = serve(monkeypatch, views=[view()])
        assert PR.main(["12"]) == 2
        out = capsys.readouterr().out
        assert out.startswith(
            f"agentic pr-wait: pull request #12 at {HEAD}: could not read: "
            "`Rerun wait` is '5m'"
        )
        assert hub.calls == []

    def test_refuses_a_broad_gate_check_that_will_not_read_before_the_pull_request_is_read(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """H4: exit 2 naming the key, with no call of `gh` made."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Broad gate check", " x")))
        monkeypatch.chdir(tmp_path)
        monkeypatch.setattr(PR, "head", lambda: HEAD)
        hub = serve(monkeypatch, views=[view()])
        assert PR.main(["12"]) == 2
        assert "could not read: `Broad gate check` is ' x'" in capsys.readouterr().out
        assert hub.calls == []

    def test_refuses_where_the_declared_check_is_not_listed(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """H4 through `main`: the key reaches the wait and the exit is 1."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(
            tmp_path,
            "agentory/config.json",
            config_json(("Broad gate check", "broad gate")),
        )
        monkeypatch.chdir(tmp_path)
        monkeypatch.setattr(PR, "head", lambda: HEAD)
        serve(
            monkeypatch,
            views=[view()],
            checks=[[check("pytest", "pass")]] * 2,
            runs=[[run("completed")]],
        )
        assert PR.main(["12"]) == 1
        assert "the read lists none" in capsys.readouterr().out

    def test_accepts_once_where_the_broad_gate_check_will_not_read(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """`--once` reads no key."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Broad gate check", " x")))
        monkeypatch.chdir(tmp_path)
        serve(monkeypatch, views=[view()])
        assert PR.main(["12", "--once"]) == 0

    def test_accepts_once_where_the_key_will_not_read(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """`--once` reads no key: it answers as it does without one."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Rerun wait", "5m")))
        monkeypatch.chdir(tmp_path)
        serve(monkeypatch, views=[view()])
        assert PR.main(["12", "--once"]) == 0
        assert (
            capsys.readouterr().out
            == f"agentic pr-wait: pull request #12 at {HEAD}: open\n"
        )

    def test_holds_a_job_no_runner_took_where_the_key_is_declared(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """The key through `main`: the declared seconds reach the wait."""
        git_repo(tmp_path)
        mark_root(tmp_path / "agentory")
        write(tmp_path, "agentory/config.json", config_json(("Rerun wait", "20")))
        monkeypatch.chdir(tmp_path)
        monkeypatch.setattr(PR, "head", lambda: HEAD)
        serve(
            monkeypatch,
            views=[view()],
            checks=[[Test_wait.HELD]],
            runs=[[run("completed")]],
            jobs={"111": NO_RUNNER},
        )
        assert PR.main(["12"]) == 1
        assert clock.now == 20
        assert "held 20 seconds for a rerun" in capsys.readouterr().out

    def test_refuses_a_number_that_names_no_pull_request(self):
        with pytest.raises(SystemExit) as raised:
            PR.main(["0"])
        assert raised.value.code == 2

    def test_refuses_where_git_cannot_read_head(
        self, tmp_path, monkeypatch, clock, capsys
    ):
        """S9: nothing is asked of `gh` without a HEAD to wait on. The fake
        clock is there for a wait that starts anyway."""
        monkeypatch.chdir(tmp_path)
        monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
        hub = serve(monkeypatch, views=[view()])
        assert PR.main(["12"]) == 2
        out = capsys.readouterr().out
        assert out.startswith(
            "agentic pr-wait: pull request #12: could not ask: `git rev-parse HEAD` "
            "exited 128\n"
        )
        assert hub.calls == []

    def test_refuses_as_a_process_where_gh_answers_an_error(
        self, tmp_path, monkeypatch
    ):
        """S9 end to end: the script run as a process, through its own `gh`
        call, with `--once`, which reads no HEAD."""
        said = (
            "GraphQL: Could not resolve to a PullRequest with the number of 999999.\n"
        )
        stub_gh(tmp_path, monkeypatch, err=said, code=1)
        done = subprocess.run(
            [
                sys.executable,
                os.path.join(ROOT, *TARGET.split("/")),
                "999999",
                "--once",
            ],
            capture_output=True,
            encoding="utf-8",
            cwd=tmp_path,
        )
        assert done.returncode == 2
        assert done.stdout == (
            "agentic pr-wait: pull request #999999: could not ask: `gh pr view 999999 "
            "--json state,mergeable,headRefOid,statusCheckRollup` exited 1\n"
            "  GraphQL: Could not resolve to a PullRequest with the number of 999999.\n"
        )


test_census = census_case(TARGET)
