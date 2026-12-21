#!/usr/bin/env python3
"""agentic pr-wait: wait on a pull request's checks at this checkout's HEAD,
and answer with one exit code per outcome.

  agentic pr-wait <N>          wait on pull request N's checks at HEAD
  agentic pr-wait <N> --once   read pull request N's state once, wait on nothing

The orchestrator runs `--once` before each push to the pull request's
branch, and the wait when the pull request opens and after each push. It
acts on the exit code; what it does at each one is
`skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
preflight to the open pull request*.

Exit codes:

  0  the deciding read holds only checks that passed or were skipped, and,
     where `Broad gate check` is declared, a check of that name among them
     that passed
  1  the deciding read holds a check that failed or was cancelled; each is
     named by its workflow and its name. Where `Rerun wait` is declared, a
     cancelled check whose job no runner took is first held for the
     declared seconds, and its line then says so. Where `Broad gate check`
     is declared, it is also the read that lists no check of that name or
     lists one that was skipped, each named on a line of its own
  2  the command could not ask, or could not read the answer: no `gh`, a
     `gh` or `git` call that exits non-zero, a value of `state`, `mergeable`
     or `bucket` that `gh` does not name, a job whose answer is no JSON
     object, a `Rerun wait`, a `Broad gate check` or a `config.json` that
     will not read, or an unusable argument
  3  within two minutes of the start, the pull request's head never became
     HEAD, `mergeable` was never known, or no check of a `pull_request` run
     was listed on HEAD; or, after such a check was listed, the head left
     HEAD. The line names the one cause that held, and under a `mergeable`
     never known it says only that, since no check was read
  4  the pull request is merged
  5  the pull request is closed
  6  the pull request is open and conflicts with its base

Under `--once` the command reads the state once and exits 0 for an open
pull request, 4 and 5 as above, and reads nothing else, HEAD included, and
no `Rerun wait` and no `Broad gate check`.

Before the first poll, after HEAD, the command reads `Rerun wait` and
`Broad gate check` from the `config.json` of the records root this checkout
resolves, through `lib/rerun_wait.py` and `lib/broad_gate_check.py`. Where
one declares nothing, the polls below are asked for exactly as they are
without that key.

What each poll reads, every ten seconds, in this order:

  1. `gh pr view <N> --json state,mergeable,headRefOid,statusCheckRollup`
  2. once the pull request is open, mergeable, its head is HEAD and the
     rollup holds a check, and after the start under a `mergeable` of
     `UNKNOWN` too: `gh pr checks <N> --json name,workflow,event,bucket`,
     with `link` after `bucket` where `Rerun wait` is declared
  3. once a check of event `pull_request` is listed and none is pending:
     `gh run list --commit <HEAD> --event pull_request --json
     status,workflowName`, and where every run it lists has completed, an
     empty list among such answers, `gh pr checks` once more, and the
     command decides on that read where nothing in it is pending, the
     deciding read
  4. where `Rerun wait` is declared, for each check of the deciding read in
     the `cancel` bucket, `gh api repos/{owner}/{repo}/actions/jobs/<id>`,
     the id being the job's in the check's `link`
     (`skills/code-review/scripts/unstarted_job.py`)

Exits 4, 5 and 6 are taken at whichever read first shows them. The
two-minute limit runs from the start until the first check of a
`pull_request` run is listed on HEAD, and no time limit applies after
that, the hold on a job no runner took apart: CI's own job timeouts bound
the wait, and a job that waits for a runner can run longer than any limit
short enough to help. After the
start, a read whose head is not HEAD ends the wait at exit 3, and a
`mergeable` of `UNKNOWN` reads the checks as `MERGEABLE` does: GitHub
can compute it again while the checks of HEAD run, as when the base
moves, and those checks are still the ones to read. Each `gh` and `git`
call is bounded at `lib/gitcmd.py#TIMEOUT`, so a call that hangs ends the
wait at exit 2.

Why each read is there:

- **The head is compared with HEAD.** The command answers for HEAD, and
  `gh pr checks` lists the checks of the pull request's head, so it reads
  them only while the two are one commit. Read right after a push, the
  head can still be the commit before it, whose checks may all have
  finished; how long GitHub takes to move it has not been measured here.
  After the start, another party can push to the branch, GitHub's "Update
  branch" button among them, and from then on no check of HEAD can be
  read, so the wait ends at exit 3 naming both commits.
- **The rollup is counted before the checks are asked for.** With no check
  reported, `gh pr checks` exits 1, with or without `--json`: its
  `no checks reported` is an error raised before any JSON is written
  (`pkg/cmd/pr/checks/checks.go` in `cli/cli`, at v2.92.0), while
  `gh pr view --json statusCheckRollup` exits 0 with an empty list. An exit
  1 is also every other `gh` failure, so this command reads "no check yet"
  from the empty list and takes every non-zero exit as exit 2.
- **The start counts checks of event `pull_request` alone.** A `push` run
  on the pushed commit lists its checks on the pull request too, often
  finished before the pull request opens.
  `.github/workflows/label-merged-on-release-branch.yml` runs on a push to
  `release/*`, so a pull request from a release branch lists its check. A
  check of another CI service, or of another event, counts toward the
  result and never toward the start, so a pull request whose checks all
  come from elsewhere ends at exit 3.
- **A read with nothing pending is held against the workflow runs.** A job
  that `needs:` another gets its check only when the job it needs ends, so
  between the two every listed check has finished while the run has not.
  `.github/workflows/test.yml` holds such jobs. A run's `status` stays
  short of `completed` until its last job
  ends, and a newer run that cancelled an older one on the same commit is
  not `completed` while the older run's cancelled check is still listed.
- **A cancelled check is not a pass.** `gh` puts `CANCELLED` in the
  `cancel` bucket, which is neither failed nor pending, so
  `gh pr checks --watch` exits 0 on a pull request whose only bad check was
  cancelled (`pkg/cmd/pr/checks/aggregate.go` in `cli/cli`, at v2.92.0).
  So this command reads `gh`'s JSON and decides by itself, and never runs
  `--watch`, which also ends in the gap above.
- **A cancelled check whose job no runner took is held, where the
  repository reruns it.** GitHub cancels a job it finds no runner for, and
  the same bucket holds a job a person stopped, so the job tells them
  apart: its `conclusion` is `cancelled`, its `steps` an empty list and its
  `runner_id` the number 0. A repository that reruns such a job from its own
  workflow declares `Rerun wait`, the seconds the rerun may take to start
  after the run ends, and the wait holds the check as pending for them.
  The seconds are counted on this machine's clock from the first deciding
  read of an unbroken series of reads that hold such a check: a poll that
  reaches no deciding read, or whose deciding read holds none, ends the
  series, and no time GitHub answers is compared. A started rerun reads as
  a pending check to the reads above, so the wait answers from it with no
  new state, and a rerun whose job no runner took either starts a series of
  its own. A held check stands beside a failed check as well, since a job
  that needs the job no runner took fails. Where no rerun starts, the wait
  decides as it would have, and the line of each held check says so.
  Annotations are not read: the sentence GitHub words there is not stable,
  so a job cancelled while it was queued reads as one no runner took and is
  held too, and the cost is the declared seconds. The wait asks GitHub to
  rerun nothing. A `Rerun wait` that will not read is exit 2, because a
  value read as absent would be today's exit 1 with nothing saying the key
  was not read.
- **A declared `Broad gate check` is required, listed and passed.** The
  repository's pull request workflow runs the `Broad gate` command in one
  check, and the key names it, so the deciding read must list at least one
  check of that name, each in the bucket `pass`. A skipped check passes the
  read otherwise, and a check a workflow no longer reports, as one renamed
  or removed, is not in the read at all, so without this the wait would
  exit 0 on a suite nobody ran. Both are exit 1 naming the check, with its
  bucket or saying the read lists none. A `Broad gate check` that will not
  read is exit 2 before the pull request is read, for the reason a `Rerun
  wait` that will not read is: a key read as absent would wait on nothing.
- **Every bad check is named at once.** The command waits until nothing is
  pending rather than stopping at the first failure, so a second check that
  fails on its own shows before the repair, not after the next push.

`bucket` is `gh`'s own reading of a check's state, so this command keeps no
table of states. A `gh` release that renames a field or a bucket ends at
exit 2 naming the value, or at exit 3, and never at a pass.

Every exit prints one line on stdout that opens `agentic pr-wait:` and names
the pull request, the commit where one was read, and the outcome; exits 1
and 2 add indented lines below it. An unusable argument is argparse's
usage error on stderr, at exit 2.
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

console = sibling.load("lib/console.py")
gitcmd = sibling.load("lib/gitcmd.py")
optin = sibling.load("lib/optin.py")
broad_gate_check = sibling.load("lib/broad_gate_check.py")
rerun_wait = sibling.load("lib/rerun_wait.py")
unstarted_job = sibling.load("skills/code-review/scripts/unstarted_job.py")

PASSED, FAILED, UNANSWERED, NO_CHECK, MERGED, CLOSED, CONFLICTING = range(7)

INTERVAL = 10  # seconds between two polls, as `gh pr checks --watch` waits
LIMIT = 120  # seconds from the start for a `pull_request` check to be listed

VIEW = ("state", "mergeable", "headRefOid", "statusCheckRollup")
CHECKS = ("name", "workflow", "event", "bucket")
# What the read asks for where `Rerun wait` is declared: the link of each
# check names its job.
CHECKS_WITH_LINK = (*CHECKS, "link")
RUNS = ("status", "workflowName")

STATES = {"OPEN": None, "MERGED": (MERGED, "merged"), "CLOSED": (CLOSED, "closed")}
MERGEABLE = ("MERGEABLE", "CONFLICTING", "UNKNOWN")
# `gh`'s five buckets, in the order its help gives them; how a bad one is
# named in the outcome.
BUCKETS = ("pass", "skipping", "fail", "cancel", "pending")
BAD = {"fail": "failed", "cancel": "cancelled"}

# What the module waits with; the cases replace both.
clock = time.monotonic
sleep = time.sleep


class Unanswered(Exception):
    """Exit 2: WHAT the command could not ask or read, and what the tool
    SAID on stderr."""

    def __init__(self, what, said=""):
        super().__init__(what)
        self.what, self.said = what, said

    def lines(self):
        """The outcome, then each line the tool said, indented."""
        said = self.said.strip()
        return [self.what] + (
            ["  " + line for line in said.split("\n")] if said else []
        )


def gh(*args):
    """`gh <args>`'s stdout, or `Unanswered` naming the call and its stderr;
    a `gh` that did not answer, `lib/gitcmd.py#Unrun`, in the runner's
    line."""
    try:
        done = gitcmd.gh(*args)
    except gitcmd.Unrun as unrun:
        raise Unanswered(f"could not ask: {unrun.line}") from None
    if done.returncode:
        shown = "`gh " + " ".join(args) + "`"
        raise Unanswered(
            f"could not ask: {shown} exited {done.returncode}", done.stderr
        )
    return done.stdout


def head():
    """The commit this checkout's HEAD names, the one the orchestrator
    pushed last, or `Unanswered`; a git that did not answer in the runner's
    line, as `gh` gives it."""
    try:
        done = gitcmd.git(os.curdir, "rev-parse", "HEAD")
    except gitcmd.Unrun as unrun:
        raise Unanswered(f"could not ask: {unrun.line}") from None
    if done.returncode:
        raise Unanswered(
            f"could not ask: `git rev-parse HEAD` exited {done.returncode}", done.stderr
        )
    return done.stdout.strip()


def _answer(kind, *args):
    """`gh <args>`'s stdout read as JSON of KIND, `dict` or `list`."""
    out = gh(*args)
    try:
        answer = json.loads(out)
    except ValueError:
        answer = None
    if not isinstance(answer, kind):
        shown = "`gh " + " ".join(args) + "`"
        raise Unanswered(
            f"could not read the answer: {shown} printed no JSON {kind.__name__}"
        )
    return answer


def _named(entry):
    """A check as its workflow and its name, the name alone where no
    workflow ran it."""
    name, workflow = entry.get("name") or "", entry.get("workflow") or ""
    return f"{workflow} / {name}" if workflow else name


def _view(number):
    """The pull request's state, mergeable, head and rollup, each a value
    `gh` names."""
    answer = _answer(dict, "pr", "view", str(number), "--json", ",".join(VIEW))
    state, mergeable = answer.get("state"), answer.get("mergeable")
    if state not in STATES:
        raise Unanswered(
            f"could not read the answer: `gh pr view` answered state {state!r}, "
            f"which is none of {', '.join(STATES)}"
        )
    if mergeable not in MERGEABLE:
        raise Unanswered(
            f"could not read the answer: `gh pr view` answered mergeable "
            f"{mergeable!r}, which is none of {', '.join(MERGEABLE)}"
        )
    if not isinstance(answer.get("headRefOid"), str) or not isinstance(
        answer.get("statusCheckRollup"), list
    ):
        raise Unanswered(
            "could not read the answer: `gh pr view` answered no headRefOid "
            "string or no statusCheckRollup list"
        )
    return answer


def _checks(number, fields=CHECKS):
    """Every check `gh pr checks` lists with FIELDS, each with a bucket `gh`
    names."""
    listed = _answer(list, "pr", "checks", str(number), "--json", ",".join(fields))
    for entry in listed:
        if not isinstance(entry, dict) or entry.get("bucket") not in BUCKETS:
            bucket = entry.get("bucket") if isinstance(entry, dict) else None
            named = _named(entry) if isinstance(entry, dict) else repr(entry)
            raise Unanswered(
                f"could not read the answer: `gh pr checks` answered bucket "
                f"{bucket!r} for {named}, which is none of {', '.join(BUCKETS)}"
            )
    return listed


def _completed(sha):
    """Whether every `pull_request` run on SHA has completed."""
    runs = _answer(
        list,
        "run",
        "list",
        "--commit",
        sha,
        "--event",
        "pull_request",
        "--json",
        ",".join(RUNS),
    )
    return all(isinstance(r, dict) and r.get("status") == "completed" for r in runs)


def _started(listed):
    """Whether LISTED holds a check of a `pull_request` run."""
    return any(entry.get("event") == "pull_request" for entry in listed)


def _settled(listed):
    """Whether LISTED holds a `pull_request` check and nothing pending."""
    return _started(listed) and not any(e["bucket"] == "pending" for e in listed)


def _required(listed, check):
    """The lines naming CHECK, the declared `Broad gate check`, where LISTED
    does not hold it passed: one saying the read lists none, or one for each
    entry of that name that is neither passed nor already named as failed or
    cancelled."""
    named = [entry for entry in listed if entry.get("name") == check]
    if not named:
        return [f"  `{check}`, the declared Broad gate check: the read lists none"]
    return [
        f"  `{check}`, the declared Broad gate check: {entry['bucket']}"
        for entry in named
        if entry["bucket"] not in ("pass", *BAD)
    ]


def decide(listed, held=(), seconds=0, required=None):
    """(exit, lines) for a read with nothing pending: 0 where every check
    passed or was skipped, 1 naming each that failed or was cancelled. Each
    entry of HELD, an entry of LISTED the wait held for SECONDS seconds as
    one whose job no runner took, says so in its line. Where REQUIRED names
    the declared `Broad gate check`, 1 too where LISTED lists no check of
    that name or lists one that is neither passed nor already named."""
    bad = [entry for entry in listed if entry["bucket"] in BAD]
    lacking = [] if required is None else _required(listed, required)
    if not bad and not lacking:
        return PASSED, ["every check passed or was skipped"]
    said = f" (no runner took its job; held {seconds} seconds for a rerun)"
    first = (
        "a check failed or was cancelled"
        if bad
        else "the declared Broad gate check did not pass"
    )
    return FAILED, (
        [first]
        + [
            f"  {BAD[entry['bucket']]}: {_named(entry)}"
            + (said if any(entry is one for one in held) else "")
            for entry in bad
        ]
        + lacking
    )


def _unstarted(listed):
    """The entries of LISTED in the `cancel` bucket whose job no runner took,
    each job read with `gh api`; a call that fails raises `Unanswered`."""
    return [
        entry
        for entry in listed
        if entry["bucket"] == "cancel"
        and unstarted_job.unstarted(
            entry.get("link"), lambda *args: _answer(dict, *args)
        )
    ]


def rerun_seconds():
    """The seconds `Rerun wait` declares in the records root this checkout
    resolves, None where it declares nothing, or `Unanswered` where the key
    or the file will not read. A git that cannot say where the root is reads
    as no root, as `lib/optin.py#repo_root` reads it everywhere, and the
    wait then holds nothing: its answer is the one it gave before the key."""
    seconds, refusal = rerun_wait.declared(optin.home(os.curdir))
    if refusal is not None:
        raise Unanswered(f"could not read: {refusal}")
    return seconds


def broad_gate_declared():
    """The check name `Broad gate check` declares in the records root this
    checkout resolves, None where it declares nothing, or `Unanswered` where
    the key or the file will not read; a git that cannot say where the root
    is reads as no root, as `rerun_seconds` reads it."""
    check, refusal = broad_gate_check.declared(optin.home(os.curdir))
    if refusal is not None:
        raise Unanswered(f"could not read: {refusal}")
    return check


def wait(number, sha, rerun=None, required=None):
    """(exit, lines) once pull request NUMBER's checks at SHA are decided,
    or it is merged, closed or conflicting, or no `pull_request` check was
    listed on SHA within `LIMIT`, or its head left SHA after one was. RERUN
    is the seconds `Rerun wait` declares, None for none: a deciding read
    that holds a cancelled check whose job no runner took is then held as
    pending until the series of such reads has lasted RERUN seconds. REQUIRED
    is the check `Broad gate check` declares, None for none: the deciding
    read must then list it, passed (`decide`). A call that fails raises
    `Unanswered`."""
    start, started = clock(), False
    fields = CHECKS if rerun is None else CHECKS_WITH_LINK
    series = None
    while True:
        pr = _view(number)
        if STATES[pr["state"]]:
            code, outcome = STATES[pr["state"]]
            return code, [outcome]
        if pr["mergeable"] == "CONFLICTING":
            return CONFLICTING, ["conflicts with its base"]
        moved = pr["headRefOid"] != sha
        if moved and started:
            return NO_CHECK, [
                f"the pull request's head moved from {sha} to {pr['headRefOid']} "
                f"after its checks started, so no check of {sha} can be read any more"
            ]
        unknown = pr["mergeable"] == "UNKNOWN" and not started
        holding = False
        if not unknown and not moved and pr["statusCheckRollup"]:
            listed = _checks(number, fields)
            started = started or _started(listed)
            if _settled(listed) and _completed(sha):
                final = _checks(number, fields)
                if _settled(final):
                    held = _unstarted(final) if rerun is not None else []
                    series = clock() if held and series is None else series
                    if not held or clock() - series >= rerun:
                        return decide(final, held, rerun, required)
                    holding = True
        if not holding:
            series = None
        if not started and clock() - start >= LIMIT:
            if unknown:
                return NO_CHECK, [
                    f"GitHub never said within {LIMIT} seconds whether the pull "
                    "request is mergeable"
                ]
            why = f", and the pull request's head stayed {pr['headRefOid']}"
            return NO_CHECK, [
                f"no check of a pull_request run was listed on {sha} within "
                f"{LIMIT} seconds{why if moved else ''}"
            ]
        sleep(INTERVAL)


def once(number):
    """(exit, the pull request's head, lines) from one read of its state."""
    pr = _view(number)
    if STATES[pr["state"]]:
        code, outcome = STATES[pr["state"]]
        return code, pr["headRefOid"], [outcome]
    return PASSED, pr["headRefOid"], ["open"]


def _number(text):
    """A pull request number: a whole number above 0."""
    if not text.isdigit() or int(text) < 1:
        raise argparse.ArgumentTypeError(f"{text!r} is not a pull request number")
    return int(text)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic pr-wait",
        description="Wait on a pull request's checks at HEAD, and answer with "
        "one exit code per outcome: 0 passed, 1 failed or cancelled, 2 could "
        "not ask, 3 the wait never reached HEAD's checks within two minutes "
        "or the head left HEAD, 4 merged, 5 closed, 6 conflicting.",
    )
    parser.add_argument("number", type=_number, help="the pull request's number")
    parser.add_argument(
        "--once",
        action="store_true",
        help="read the state once: 0 open, 4 merged, 5 closed",
    )
    args = parser.parse_args(argv)
    sha = None
    try:
        if args.once:
            code, sha, lines = once(args.number)
        else:
            sha = head()
            code, lines = wait(args.number, sha, rerun_seconds(), broad_gate_declared())
    except Unanswered as exc:
        code, lines = UNANSWERED, exc.lines()
    at = f" at {sha}" if sha else ""
    print(f"agentic pr-wait: pull request #{args.number}{at}: {lines[0]}")
    for line in lines[1:]:
        print(line)
    return code


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
