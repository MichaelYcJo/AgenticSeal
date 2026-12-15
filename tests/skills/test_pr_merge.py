"""`skills/code-review/scripts/pr_merge.py`, one class per function.

No case reaches the real `gh`, and none can merge anything. Each case that
calls the module replaces its `gh`, and the `gh` of `pr_wait.py`, whose wait
the command reads, with one `Hub`, which serves JSON in the shapes `gh`
2.92.0 prints and fails the case on a call it does not serve. The case that
runs the script as a process puts the `gh` stub of
`tests/skills/test_pr_wait.py` first on `PATH`, and that stub answers from a
file and calls nothing else. The repository each case runs in is a real
one, so the work item's declaration and its inspection are read through
`lib/routing.py` and `chain_check.py` as the command reads them.
"""

import json
import os
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    commit_everything,
    git,
    iadd_block,
    load_module,
    local_home,
    mark_root,
    two_axis_text,
    write,
)
from test_pr_wait import stub_gh

TARGET = "skills/code-review/scripts/pr_merge.py"

MERGE = load_module(os.path.join(ROOT, *TARGET.split("/")), "pr_merge_under_test")

BASE = "release/next"
DEFAULT = "main"
BRANCH = "feature/x"
ITEM = "1780000000-a-work-item"
OTHER = "c" * 40

# What `gh pr view <N> --json state,baseRefName,headRefName,headRefOid`,
# the wait's `gh pr view` and read 9's ask for, told apart by their fields.
OWN_VIEW = "state,baseRefName,headRefName,headRefOid"
FILES_VIEW = "files"
VERSION_BRANCH = "chore/version-0.60.1"
VERSION_FILE = ".claude-plugin/plugin.json"
WAIT_VIEW = "state,mergeable,headRefOid,statusCheckRollup"
BASE_VIEW = "baseRefName"


def verb(args):
    """The name a `Hub` serves ARGS under."""
    if args[:2] == ("pr", "view"):
        return {
            OWN_VIEW: "view",
            WAIT_VIEW: "wait",
            BASE_VIEW: "base",
            FILES_VIEW: "files",
            "state": "state",
        }[args[-1]]
    if args[0] == "api" and "/actions/jobs/" in args[1]:
        return "job"
    if args[0] == "api":
        return "compare"
    return {
        ("repo", "view"): "repo",
        ("pr", "checks"): "checks",
        ("run", "list"): "runs",
        ("pr", "merge"): "merge",
    }[args[:2]]


class Hub:
    """`gh` as the command and its wait call it: each call recorded in
    order, and each verb answered from its own list, the last repeating. An
    answer that is an exception is raised, one that is a string is printed
    as it is, and anything else is printed as JSON."""

    def __init__(self, served):
        self.served = {name: list(answers) for name, answers in served.items()}
        self.calls = []

    def gh(self, *args):
        self.calls.append(args)
        name = verb(args)
        queue = self.served.get(name)
        assert queue, (
            f"the command asked `gh {' '.join(args)}`, which this case does not serve"
        )
        answer = queue.pop(0) if len(queue) > 1 else queue[0]
        if isinstance(answer, Exception):
            raise answer
        return answer if isinstance(answer, str) else json.dumps(answer)

    def verbs(self):
        return [verb(args) for args in self.calls]


def answers(sha, **changed):
    """What `gh` answers where every read holds for pull request 12, whose
    head is SHA, with each verb in CHANGED answered by its own list."""
    served = {
        "view": [
            {
                "state": "OPEN",
                "baseRefName": BASE,
                "headRefName": BRANCH,
                "headRefOid": sha,
            }
        ],
        "repo": [{"defaultBranchRef": {"name": DEFAULT}}],
        "wait": [
            {
                "state": "OPEN",
                "mergeable": "MERGEABLE",
                "headRefOid": sha,
                "statusCheckRollup": [{"name": "pytest"}],
            }
        ],
        "checks": [
            [
                {
                    "name": "pytest",
                    "workflow": "tests",
                    "event": "pull_request",
                    "bucket": "pass",
                }
            ]
        ],
        "runs": [[{"status": "completed", "workflowName": "tests"}]],
        "compare": [{"status": "ahead"}],
        "base": [{"baseRefName": BASE}],
        "files": [{"files": [{"path": VERSION_FILE}]}],
        "merge": [""],
        "state": [{"state": "MERGED"}],
    }
    served.update(changed)
    return served


def serve(monkeypatch, served):
    """A `Hub` answering SERVED in place of the command's `gh` and its
    wait's. The wait may not sleep: every case serves a decided read."""
    hub = Hub(served)
    monkeypatch.setattr(MERGE, "gh", hub.gh)
    monkeypatch.setattr(MERGE.WAIT, "gh", hub.gh)

    def no_sleep(seconds):
        raise AssertionError("the wait slept, so a case served an undecided read")

    monkeypatch.setattr(MERGE.WAIT, "sleep", no_sleep)
    return hub


def routing_text(merge):
    """A declaration for `BRANCH` whose `Merge` row reads MERGE, or with no
    such row where MERGE is None; MERGE may be a list, written as one row
    each."""
    rows = [] if merge is None else [merge] if isinstance(merge, str) else merge
    added = "".join(f"| Merge | {value} |\n" for value in rows)
    return two_axis_text(BRANCH).replace("| Branch |", added + "| Branch |")


def delegated(
    tmp_path,
    monkeypatch,
    merge="the orchestrator",
    verdict="Verdict: cleared",
    later=False,
    local=False,
):
    """A repository whose `BRANCH` holds a built work item and its
    inspection, checked out and made the working directory; HEAD. The
    base and the default branch both stand at the first commit, as
    `origin/<branch>`. MERGE is the `Merge` row, VERDICT the inspection's
    verdict line, LATER a commit after the inspection outside the closing
    records, and LOCAL puts the records root under the git directory."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", DEFAULT)
    git(repo, "config", "user.email", "t@t")
    git(repo, "config", "user.name", "t")
    write(repo, "f.txt", "one\n")
    commit_everything(repo, "the base")
    for branch in (BASE, DEFAULT):
        git(repo, "update-ref", f"refs/remotes/origin/{branch}", "HEAD")
    git(repo, "switch", "-q", "-c", BRANCH)
    home = local_home(repo) if local else mark_root(repo / "agentory")
    item = home / "threads" / ITEM
    write(item, "routing.md", routing_text(merge))
    write(repo, "g.txt", "built\n")
    built = commit_everything(repo, "the build")
    write(
        item,
        "inspection.md",
        f"# Inspection: {ITEM}\n\n"
        + iadd_block(f"target: {built} against origin/{BASE}", verdict),
    )
    # Empty at a local root, which git does not carry.
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", "the inspection")
    sha = git(repo, "rev-parse", "HEAD").stdout.strip()
    if later:
        write(repo, "h.txt", "later\n")
        sha = commit_everything(repo, "a fix after the inspection")
    monkeypatch.chdir(repo)
    return sha


def released(
    tmp_path,
    monkeypatch,
    merges=("the orchestrator", "the orchestrator"),
    files=None,
    local=False,
):
    """A repository whose checked-out branch, `VERSION_BRANCH`, is named by no
    `routing.md`, and whose head carries one declaration for each of MERGES
    (each of them `Merge` the value, or no row where None) that the default
    branch's merge base does not carry, beside an earlier release's
    declaration, `Merge` `the person`, that it does carry. The version file is
    the last commit's. The base and the default branch stand at the first
    commit, as `origin/<branch>`, and FILES is written beside the version
    file; HEAD."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", DEFAULT)
    git(repo, "config", "user.email", "t@t")
    git(repo, "config", "user.name", "t")
    home = local_home(repo) if local else mark_root(repo / "agentory")
    write(
        home / "threads" / "1770000000-earlier",
        "routing.md",
        routing_text("the person"),
    )
    write(repo, "f.txt", "one\n")
    commit_everything(repo, "the base")
    for branch in (BASE, DEFAULT):
        git(repo, "update-ref", f"refs/remotes/origin/{branch}", "HEAD")
    git(repo, "switch", "-q", "-c", VERSION_BRANCH)
    for number, merge in enumerate(merges):
        write(
            home / "threads" / f"178000000{number}-brought",
            "routing.md",
            routing_text(merge).replace(BRANCH, f"feature/{number}"),
        )
    write(repo, "g.txt", "the release's work\n")
    commit_everything(repo, "the release's work items")
    for path in files or ():
        write(repo, path, "x\n")
    write(repo, VERSION_FILE, '{"version": "0.60.1"}\n')
    sha = commit_everything(repo, "the version moves")
    monkeypatch.chdir(repo)
    return sha


def brought(number):
    """The path of the declaration `released` writes as its NUMBERth."""
    return f"agentory/threads/178000000{number}-brought/routing.md"


class Test_reads:
    def test_accepts_a_cleared_delegated_pull_request_into_the_release_branch(
        self, tmp_path, monkeypatch
    ):
        """S7's reads: every read of D4 holds, and nothing is merged by
        them. The checks are read through `pr_wait.py#wait` at HEAD, then the
        base's tip, and the base itself last."""
        sha = delegated(tmp_path, monkeypatch)
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.reads(12, sha) == (BASE, [])
        assert hub.verbs() == [
            "view",
            "repo",
            "wait",
            "checks",
            "runs",
            "checks",
            "compare",
            "base",
        ]
        assert hub.calls[-2] == (
            "api",
            f"repos/{{owner}}/{{repo}}/compare/{BASE}...{sha}",
            "--jq",
            "{status: .status}",
        )
        assert hub.calls[-1] == ("pr", "view", "12", "--json", "baseRefName")

    def test_refuses_a_base_that_is_the_default_branch(self, tmp_path, monkeypatch):
        """S1: the pull request's base is the repository's default branch,
        and every other read holds. Seen red with the default-branch read
        removed, where the reads held and the command merged."""
        sha = delegated(tmp_path, monkeypatch)
        view = {
            "state": "OPEN",
            "baseRefName": DEFAULT,
            "headRefName": BRANCH,
            "headRefOid": sha,
        }
        hub = serve(monkeypatch, answers(sha, view=[view]))
        assert MERGE.reads(12, sha) == (
            DEFAULT,
            [
                f"the base `{DEFAULT}` is the repository's default branch: a merge "
                "into it is a release, and the person's"
            ],
        )
        assert "merge" not in hub.verbs()
        assert "wait" not in hub.verbs()

    @pytest.mark.parametrize(
        "merge, said",
        [
            (
                None,
                f"`agentory/threads/{ITEM}/routing.md` holds no `Merge` row, so "
                "the person did not delegate the merge",
            ),
            (
                "the person",
                f"`agentory/threads/{ITEM}/routing.md` reads `Merge` `the person`, "
                "so the person did not delegate the merge",
            ),
            (
                "yes",
                f"not read: `agentory/threads/{ITEM}/routing.md` reads `Merge` "
                "`yes`, which is neither `the orchestrator` nor `the person`, so "
                "the person did not delegate the merge",
            ),
            (
                ["the orchestrator", "the orchestrator"],
                f"`agentory/threads/{ITEM}/routing.md` holds the `Merge` row "
                "twice, and a row written twice has no value, so the person did "
                "not delegate the merge",
            ),
        ],
        ids=["absent", "the person", "unreadable", "twice"],
    )
    def test_refuses_a_merge_the_person_did_not_delegate(
        self, tmp_path, monkeypatch, merge, said
    ):
        """S2: no `Merge` row, `the person`, a value that is neither answer,
        named as not read, and a row written twice. Seen red with the
        delegation read removed, where each read held."""
        sha = delegated(tmp_path, monkeypatch, merge=merge)
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.reads(12, sha) == (BASE, [said])
        assert "wait" not in hub.verbs()

    @pytest.mark.parametrize(
        "committed, said",
        [
            (
                None,
                f"`agentory/threads/{ITEM}/routing.md` holds no `Merge` row, so "
                "the person did not delegate the merge",
            ),
            (
                "the person",
                f"`agentory/threads/{ITEM}/routing.md` reads `Merge` `the person`, "
                "so the person did not delegate the merge",
            ),
        ],
        ids=["absent at HEAD", "the person at HEAD"],
    )
    def test_refuses_a_merge_row_only_the_working_tree_holds(
        self, tmp_path, monkeypatch, committed, said
    ):
        """D2 and D4 read 5: the delegation is the row HEAD carries. A row
        written on disk and never committed grants nothing."""
        sha = delegated(tmp_path, monkeypatch, merge=committed)
        write(
            tmp_path / "repo" / "agentory" / "threads" / ITEM,
            "routing.md",
            routing_text("the orchestrator"),
        )
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.reads(12, sha) == (BASE, [said])
        assert "wait" not in hub.verbs()

    def test_refuses_a_branch_row_only_the_working_tree_holds(
        self, tmp_path, monkeypatch
    ):
        """D4 read 5: the `Branch` compared with the head branch is the one
        HEAD carries. A `Branch` written on disk to match the checkout, and
        never committed, answers for nothing."""
        delegated(tmp_path, monkeypatch)
        item = tmp_path / "repo" / "agentory" / "threads" / ITEM
        text = routing_text("the orchestrator")
        write(item, "routing.md", text.replace(f"| {BRANCH} |", "| feature/z |"))
        sha = commit_everything(tmp_path / "repo", "the declaration names another")
        write(item, "routing.md", text)
        serve(monkeypatch, answers(sha))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                "the work item checked out here names the branch `feature/z`, and "
                f"the pull request's head branch is `{BRANCH}`"
            ],
        )

    def test_refuses_a_declaration_head_does_not_carry(self, tmp_path, monkeypatch):
        """D4 read 5: a `routing.md` that stands on disk and that HEAD does
        not carry is no declaration the merge can read, whatever its rows
        say on disk."""
        delegated(tmp_path, monkeypatch)
        git(".", "rm", "-q", "--cached", f"agentory/threads/{ITEM}/routing.md")
        git(".", "commit", "-q", "-m", "the declaration untracked")
        sha = git(".", "rev-parse", "HEAD").stdout.strip()
        hub = serve(monkeypatch, answers(sha))
        _base, refused = MERGE.reads(12, sha)
        assert (
            f"`agentory/threads/{ITEM}/routing.md` holds no declaration as HEAD "
            "carries it, so the person did not delegate the merge"
        ) in refused, refused
        assert "wait" not in hub.verbs()

    def test_refuses_two_declarations_of_the_checked_out_branch(
        self, tmp_path, monkeypatch
    ):
        """D4 read 5: one declaration. Two work items naming the branch
        cannot say whose delegation this merge is. The work item is picked
        from the declarations on disk, so the second refuses uncommitted,
        and leaves the inspection of the first standing at HEAD."""
        sha = delegated(tmp_path, monkeypatch)
        other = tmp_path / "repo" / "agentory" / "threads" / "1780000001-another"
        write(other, "routing.md", routing_text("the orchestrator"))
        hub = serve(monkeypatch, answers(sha))
        _base, refused = MERGE.reads(12, sha)
        assert len(refused) == 1 and refused[0].startswith(
            "more than one routing.md names the branch checked out here"
        ), refused
        assert "wait" not in hub.verbs()

    def test_refuses_a_base_that_moved_while_the_checks_were_read(
        self, tmp_path, monkeypatch
    ):
        """D4 read 9: the pull request was retargeted to the default branch
        after read 1, and `gh pr merge` would merge into the base it names
        when it runs, which nothing pins."""
        sha = delegated(tmp_path, monkeypatch)
        hub = serve(monkeypatch, answers(sha, base=[{"baseRefName": DEFAULT}]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                f"the pull request's base moved from `{BASE}` to `{DEFAULT}` while "
                "the checks were read, so no read here answers for the branch the "
                "merge would write"
            ],
        )
        assert hub.verbs()[-2:] == ["compare", "base"]

    @pytest.mark.parametrize(
        "verdict, later, opens",
        [
            (
                "Verdict: withheld reason: the claims do not hold",
                False,
                f"agentory/threads/{ITEM}/inspection.md:5: the work item is not "
                "cleared: the inspector's verdict reads `Verdict: withheld reason: "
                "the claims do not hold`",
            ),
            (
                "Verdict: cleared",
                True,
                f"agentory/threads/{ITEM}/inspection.md:0: the inspection has "
                "lapsed: commit ",
            ),
        ],
        ids=["withheld", "lapsed"],
    )
    def test_refuses_an_inspection_that_does_not_clear_head(
        self, tmp_path, monkeypatch, verdict, later, opens
    ):
        """S3: the inspection arm's problem, at its line, for a verdict that
        is not `cleared` and for a cleared one a commit outside the closing
        records follows. Seen red with the inspection read removed."""
        sha = delegated(tmp_path, monkeypatch, verdict=verdict, later=later)
        hub = serve(monkeypatch, answers(sha))
        _base, refused = MERGE.reads(12, sha)
        assert len(refused) == 1, refused
        assert refused[0].startswith(opens), refused
        assert "wait" not in hub.verbs()

    @pytest.mark.parametrize(
        "bucket, named",
        [("fail", "failed: tests / pytest"), ("cancel", "cancelled: tests / pytest")],
    )
    def test_refuses_a_check_that_failed_or_was_cancelled(
        self, tmp_path, monkeypatch, bucket, named
    ):
        """S4: pr-wait's lines, as `pr_wait.py#wait` gives them. Seen red
        with the checks read removed."""
        sha = delegated(tmp_path, monkeypatch)
        check = {
            "name": "pytest",
            "workflow": "tests",
            "event": "pull_request",
            "bucket": bucket,
        }
        hub = serve(monkeypatch, answers(sha, checks=[[check]]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [f"the checks at HEAD: a check failed or was cancelled\n    {named}"],
        )
        assert "compare" not in hub.verbs()

    @pytest.mark.parametrize("status", ["behind", "diverged"])
    def test_refuses_a_base_whose_tip_head_does_not_hold(
        self, tmp_path, monkeypatch, status
    ):
        """S5: GitHub's compare of the base with HEAD reads `behind` or
        `diverged`, so the base moved past the checks. Seen red with the
        compare read removed."""
        sha = delegated(tmp_path, monkeypatch)
        serve(monkeypatch, answers(sha, compare=[{"status": status}]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                f"the base `{BASE}` reads `{status}` against HEAD: its tip is not "
                "in HEAD, so no check tested the tree the merge would make; merge "
                "the base in, which owes what `skills/code-review/orchestration.md` "
                "*Orchestrator: the pull request opens once the work item is "
                "cleared* gives a merge of the base"
            ],
        )

    def test_refuses_a_checkout_whose_head_is_not_the_pull_requests(
        self, tmp_path, monkeypatch
    ):
        """S6: the pull request's head is another commit than this
        checkout's HEAD. Seen red with the head read removed."""
        sha = delegated(tmp_path, monkeypatch)
        view = {
            "state": "OPEN",
            "baseRefName": BASE,
            "headRefName": BRANCH,
            "headRefOid": OTHER,
        }
        hub = serve(monkeypatch, answers(sha, view=[view]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                f"this checkout's HEAD {sha} is not the pull request's head "
                f"{OTHER}, so no read here answers for the commit the merge "
                "would take"
            ],
        )
        assert "wait" not in hub.verbs()

    def test_refuses_a_local_records_root(self, tmp_path, monkeypatch):
        """S6: at a local root the pull request's check judges no work item,
        and neither the declaration nor the inspection git carries can be
        read. Seen red with the root's refusal removed, where the command
        refused nothing: neither is read at a local root, so nothing else
        names it."""
        sha = delegated(tmp_path, monkeypatch, local=True)
        hub = serve(monkeypatch, answers(sha))
        _base, refused = MERGE.reads(12, sha)
        assert refused == [
            "the records root is local, where the pull request's check judges "
            "no work item, so no declaration or inspection git carries can be "
            "read"
        ]
        assert "wait" not in hub.verbs()

    def test_refuses_a_branch_no_declaration_names_where_the_bound_fails(
        self, tmp_path, monkeypatch
    ):
        """S5, the case this one narrows: the checked-out branch is the
        pull request's head branch, no `routing.md` names it, and GitHub
        lists two files. Nothing merges it, and the refusal names the
        missing declaration beside the count, so the orchestrator reads that
        the repair may be to check out the work item's branch."""
        sha = delegated(tmp_path, monkeypatch)
        git(".", "switch", "-q", "-c", "feature/y")
        view = {
            "state": "OPEN",
            "baseRefName": BASE,
            "headRefName": "feature/y",
            "headRefOid": sha,
        }
        files = {"files": [{"path": "a.py"}, {"path": "b.py"}]}
        hub = serve(monkeypatch, answers(sha, view=[view], files=[files]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                "no routing.md names the branch checked out here, and the pull "
                "request changes 2 files, not one, so it is no version move "
                "alone, and no delegation of its merge was read"
            ],
        )
        assert "wait" not in hub.verbs()

    def test_refuses_a_declaration_for_another_branch_than_the_head(
        self, tmp_path, monkeypatch
    ):
        """D4 read 5: the work item checked out here names `BRANCH`, and the
        pull request's head branch is another."""
        sha = delegated(tmp_path, monkeypatch)
        view = {
            "state": "OPEN",
            "baseRefName": BASE,
            "headRefName": "feature/y",
            "headRefOid": sha,
        }
        serve(monkeypatch, answers(sha, view=[view]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                f"the work item checked out here names the branch `{BRANCH}`, and "
                "the pull request's head branch is `feature/y`"
            ],
        )

    @pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
    def test_refuses_a_pull_request_that_is_not_open(
        self, tmp_path, monkeypatch, state
    ):
        """D4 read 1: nothing else is read of a pull request that is merged
        or closed."""
        sha = delegated(tmp_path, monkeypatch)
        view = {
            "state": state,
            "baseRefName": BASE,
            "headRefName": BRANCH,
            "headRefOid": sha,
        }
        hub = serve(monkeypatch, answers(sha, view=[view]))
        assert MERGE.reads(12, sha) == (
            BASE,
            [f"the pull request is {state.lower()}, not open"],
        )
        assert hub.verbs() == ["view"]

    @pytest.mark.parametrize(
        "changed, said",
        [
            (
                {"view": [{"state": "DRAFT"}]},
                "could not read the answer: `gh pr view` answered state 'DRAFT', "
                "which is none of OPEN, MERGED, CLOSED",
            ),
            (
                {"repo": [{"defaultBranchRef": None}]},
                "could not read the answer: `gh repo view` answered no "
                "defaultBranchRef name",
            ),
            (
                {"compare": [{"status": "unknown"}]},
                "could not read the answer: GitHub's compare answered status "
                "'unknown', which is none of ahead, identical, behind, diverged",
            ),
            (
                {"base": [{"baseRefName": ""}]},
                "could not read the answer: `gh pr view` answered no baseRefName "
                "string after the checks were read",
            ),
        ],
        ids=["state", "default branch", "compare", "base again"],
    )
    def test_refuses_a_value_gh_does_not_name(
        self, tmp_path, monkeypatch, changed, said
    ):
        """S8: a value the command does not name is exit 2, never a
        reading."""
        sha = delegated(tmp_path, monkeypatch)
        serve(monkeypatch, answers(sha, **changed))
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert raised.value.lines() == [said]

    def test_refuses_a_base_git_cannot_resolve(self, tmp_path, monkeypatch):
        """D4 read 6: the inspection is read against `origin/<base>`, and
        where git has no such ref, nothing can say which commits are the
        base's, so the command could not read it."""
        sha = delegated(tmp_path, monkeypatch)
        git(".", "update-ref", "-d", f"refs/remotes/origin/{BASE}")
        serve(monkeypatch, answers(sha))
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert raised.value.lines() == [
            f"could not read: `origin/{BASE}` names no commit in this checkout, "
            "so the inspection cannot be read against the base; fetch the base"
        ]

    # `Rerun wait` in the records root: the checks are read as
    # `pr_wait.py#wait` reads them with the declared seconds (S7).
    LINK = "https://github.com/MichaelYcJo/owlery/actions/runs/48170419437/job/111"

    def keyed(self, tmp_path, monkeypatch, value):
        sha = delegated(tmp_path, monkeypatch)
        home = tmp_path / "repo" / "agentory"
        write(home, "config.json", f'{{"Rerun wait": {json.dumps(value)}}}\n')
        return sha

    def held(self):
        return {
            "name": "pytest",
            "workflow": "tests",
            "event": "pull_request",
            "bucket": "cancel",
            "link": self.LINK,
        }

    def slept(self, monkeypatch):
        """The wait's clock and sleep, time moving by what is slept."""
        now = [0.0]
        monkeypatch.setattr(MERGE.WAIT, "clock", lambda: now[0])
        monkeypatch.setattr(
            MERGE.WAIT, "sleep", lambda seconds: now.__setitem__(0, now[0] + seconds)
        )
        return now

    def test_accepts_a_rerun_that_passes_where_the_wait_holds_the_check(
        self, tmp_path, monkeypatch
    ):
        """The merge: the first deciding read holds a job no runner took, the
        wait holds it, and the rerun's pass lets the reads hold. Seen red
        against the wait before the key, where the first read refused."""
        sha = self.keyed(tmp_path, monkeypatch, "300")
        passed = {**self.held(), "bucket": "pass"}
        hub = serve(
            monkeypatch,
            answers(
                sha,
                checks=[[self.held()], [self.held()], [passed], [passed]],
                job=[
                    {
                        "conclusion": "cancelled",
                        "runner_id": 0,
                        "steps": [],
                    }
                ],
            ),
        )
        self.slept(monkeypatch)
        assert MERGE.reads(12, sha) == (BASE, [])
        assert "job" in hub.verbs()
        assert hub.verbs()[-2:] == ["compare", "base"]

    def test_refuses_where_no_rerun_starts_and_names_the_held_check(
        self, tmp_path, monkeypatch
    ):
        """The merge: the declared seconds pass with no rerun, and the
        refusal is the wait's line, which says that no runner took the job."""
        sha = self.keyed(tmp_path, monkeypatch, "20")
        hub = serve(
            monkeypatch,
            answers(
                sha,
                checks=[[self.held()]],
                job=[{"conclusion": "cancelled", "runner_id": 0, "steps": []}],
            ),
        )
        now = self.slept(monkeypatch)
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                "the checks at HEAD: a check failed or was cancelled\n"
                "    cancelled: tests / pytest (no runner took its job; held 20 "
                "seconds for a rerun)"
            ],
        )
        assert now[0] == 20
        assert "compare" not in hub.verbs()

    def test_refuses_a_key_that_will_not_read_before_any_call_is_made(
        self, tmp_path, monkeypatch
    ):
        """A key that will not read: exit 2 for the command, nothing asked of
        `gh`, nothing merged."""
        sha = self.keyed(tmp_path, monkeypatch, "5m")
        hub = serve(monkeypatch, answers(sha))
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert raised.value.what.startswith("could not read: `Rerun wait` is '5m'")
        assert hub.calls == []


class Test_the_version_pull_request:
    """H1: a branch no `routing.md` names is read as the pull request that
    moves the version alone, on its bound and on the release's declarations."""

    def serve_version(self, monkeypatch, sha, **changed):
        view = {
            "state": "OPEN",
            "baseRefName": BASE,
            "headRefName": VERSION_BRANCH,
            "headRefOid": sha,
        }
        return serve(monkeypatch, answers(sha, view=[view], **changed))

    def test_accepts_the_version_move_where_every_declaration_delegated(
        self, tmp_path, monkeypatch
    ):
        """S1 and S10's other side: one file outside the records root, every
        declaration the release brought reading `the orchestrator`, and the
        earlier release's `the person`, which the merge base carries, read by
        nothing. Reads 7 to 9 follow, and no inspection is read."""
        sha = released(tmp_path, monkeypatch)
        hub = self.serve_version(monkeypatch, sha)
        assert MERGE.reads(12, sha) == (BASE, [])
        assert hub.verbs() == [
            "view",
            "repo",
            "files",
            "wait",
            "checks",
            "runs",
            "checks",
            "compare",
            "base",
        ]
        assert hub.calls[2] == ("pr", "view", "12", "--json", "files")

    def test_refuses_each_declaration_that_did_not_delegate(
        self, tmp_path, monkeypatch
    ):
        """S2: `the person`, no row, a row written twice and another value,
        each named by its path with what its row reads, and the checks not
        waited on."""
        sha = released(
            tmp_path,
            monkeypatch,
            merges=["the person", None, ["the orchestrator"] * 2, "yes"],
        )
        hub = self.serve_version(monkeypatch, sha)
        said = (
            f"`{brought(0)}` reads `Merge` `the person`, {MERGE.NOT_DELEGATED}",
            f"`{brought(1)}` holds no `Merge` row, {MERGE.NOT_DELEGATED}",
            f"`{brought(2)}` holds the `Merge` row twice, and a row written twice "
            f"has no value, {MERGE.NOT_DELEGATED}",
            f"not read: `{brought(3)}` reads `Merge` `yes`, which is neither "
            f"`the orchestrator` nor `the person`, {MERGE.NOT_DELEGATED}",
        )
        assert MERGE.reads(12, sha) == (BASE, list(said))
        assert "wait" not in hub.verbs()

    def test_refuses_where_the_release_brought_no_declaration(
        self, tmp_path, monkeypatch
    ):
        """S3: the head carries no declaration the merge base does not."""
        sha = released(tmp_path, monkeypatch, merges=())
        hub = self.serve_version(monkeypatch, sha)
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                "no routing.md is carried here that the default branch's merge "
                "base does not carry, so no work item of the release delegated "
                "the merge"
            ],
        )
        assert "wait" not in hub.verbs()

    def test_names_a_declaration_that_will_not_parse_as_not_read(
        self, tmp_path, monkeypatch
    ):
        """S4: a `routing.md` that parses as no declaration is named by its
        path, and is not counted a delegation."""
        sha = released(tmp_path, monkeypatch)
        path = tmp_path / "repo" / brought(1)
        write(path.parent, "routing.md", "nothing a declaration holds\n")
        sha = commit_everything(tmp_path / "repo", "an unreadable declaration")
        hub = self.serve_version(monkeypatch, sha)
        assert MERGE.reads(12, sha) == (
            BASE,
            [
                f"not read: `{brought(1)}` holds no declaration as HEAD carries "
                f"it, {MERGE.NOT_DELEGATED}"
            ],
        )
        assert "wait" not in hub.verbs()

    @pytest.mark.parametrize(
        "files, said",
        [
            (
                [],
                "no routing.md names the branch checked out here, and the pull "
                "request changes 0 files, not one, so it is no version move "
                "alone, and no delegation of its merge was read",
            ),
            (
                [{"path": VERSION_FILE}, {"path": "uv.lock"}],
                "no routing.md names the branch checked out here, and the pull "
                "request changes 2 files, not one, so it is no version move "
                "alone, and no delegation of its merge was read",
            ),
            (
                [{"path": brought(0)}],
                f"the one file the pull request changes, `{brought(0)}`, lies "
                "under the records root, where a `Merge` row the delegation read "
                "takes could be written, so no work item delegated its merge",
            ),
        ],
        ids=["none", "two", "under the records root"],
    )
    def test_refuses_a_pull_request_the_bound_does_not_hold(
        self, tmp_path, monkeypatch, files, said
    ):
        """S5 and S6: no file, more than one, and the one file under the
        records root; the release's delegation holds, so the bound alone
        refuses."""
        sha = released(tmp_path, monkeypatch)
        hub = self.serve_version(monkeypatch, sha, files=[{"files": files}])
        assert MERGE.reads(12, sha) == (BASE, [said])
        assert "wait" not in hub.verbs()

    def test_could_not_ask_where_the_default_branch_is_not_fetched(
        self, tmp_path, monkeypatch
    ):
        """S7: `origin/<default>` names no commit here."""
        sha = released(tmp_path, monkeypatch)
        git(".", "update-ref", "-d", f"refs/remotes/origin/{DEFAULT}")
        hub = self.serve_version(monkeypatch, sha)
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert f"`origin/{DEFAULT}` names no commit in this checkout" in str(
            raised.value.lines()
        )
        assert "fetch the default branch" in " ".join(raised.value.lines())
        assert "merge" not in hub.verbs()

    def test_could_not_ask_where_the_head_and_the_default_branch_share_no_commit(
        self, tmp_path, monkeypatch
    ):
        """S7: unrelated histories give no merge base."""
        sha = released(tmp_path, monkeypatch)
        git(".", "switch", "-q", "--orphan", "other")
        write(".", "o.txt", "o\n")
        commit_everything(".", "an unrelated root")
        other = git(".", "rev-parse", "HEAD").stdout.strip()
        git(".", "update-ref", f"refs/remotes/origin/{DEFAULT}", other)
        git(".", "checkout", "-q", sha)
        self.serve_version(monkeypatch, sha)
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert "have no merge base" in " ".join(raised.value.lines())

    def test_could_not_ask_where_gh_names_no_file_list(self, tmp_path, monkeypatch):
        """H1: an answer without a list of paths is exit 2."""
        sha = released(tmp_path, monkeypatch)
        self.serve_version(monkeypatch, sha, files=[{"files": [{"name": "x"}]}])
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.reads(12, sha)
        assert "answered no list of files with a path each" in " ".join(
            raised.value.lines()
        )

    def test_names_each_refusal_together_and_waits_on_nothing(
        self, tmp_path, monkeypatch
    ):
        """S9: the base is the default branch, the head is not this
        checkout's, the bound fails and a declaration did not delegate; each
        is named on its own, in the order of the reads, and the checks are not
        waited on."""
        sha = released(tmp_path, monkeypatch, merges=["the person"])
        view = {
            "state": "OPEN",
            "baseRefName": DEFAULT,
            "headRefName": VERSION_BRANCH,
            "headRefOid": OTHER,
        }
        hub = serve(
            monkeypatch,
            answers(sha, view=[view], files=[{"files": []}]),
        )
        _base, refused = MERGE.reads(12, sha)
        assert [line.split(":")[0].split(" ")[0] for line in refused] == [
            "the",
            "this",
            "the",
            f"`{brought(0)}`",
        ], refused
        assert "wait" not in hub.verbs()

    def test_reads_a_local_root_as_before_and_no_release_delegation(
        self, tmp_path, monkeypatch
    ):
        """S8: at a local root the command refuses as it does for a work item's
        pull request, and asks GitHub for no file."""
        sha = released(tmp_path, monkeypatch, local=True)
        hub = self.serve_version(monkeypatch, sha)
        _base, refused = MERGE.reads(12, sha)
        assert refused == [
            "the records root is local, where the pull request's check judges "
            "no work item, so no declaration or inspection git carries can be "
            "read"
        ]
        assert "files" not in hub.verbs()

    def test_reads_a_work_items_branch_as_it_did(self, tmp_path, monkeypatch):
        """S10: a branch one `routing.md` names takes reads 5 and 6 and asks
        for no file list."""
        sha = delegated(tmp_path, monkeypatch)
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.reads(12, sha) == (BASE, [])
        assert "files" not in hub.verbs()

    def test_merges_the_version_move_through_main(self, tmp_path, monkeypatch, capsys):
        """S1 end to end: every read holds, the merge is made, and the one
        line names the pull request, the commit and the outcome."""
        sha = released(tmp_path, monkeypatch)
        hub = self.serve_version(monkeypatch, sha)
        assert MERGE.main(["12"]) == 0
        assert capsys.readouterr().out == (
            f"agentic pr-merge: pull request #12 at {sha}: merged into `{BASE}`, "
            "squashed\n"
        )
        assert hub.verbs().count("merge") == 1


class Test_merge:
    def test_accepts_a_squash_pinned_to_head_that_github_reports_merged(
        self, tmp_path, monkeypatch
    ):
        """S7: the one merge call, squashed and pinned to HEAD, with no
        `--auto`, `--admin` or `--delete-branch`, and then the state read
        once."""
        sha = delegated(tmp_path, monkeypatch)
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.merge(12, sha, BASE) == (0, [f"merged into `{BASE}`, squashed"])
        assert hub.calls == [
            ("pr", "merge", "12", "--squash", "--match-head-commit", sha),
            ("pr", "view", "12", "--json", "state"),
        ]

    def test_refuses_a_pull_request_github_leaves_open(self, tmp_path, monkeypatch):
        """S7: `gh pr merge` exits 0 and the pull request stays open, as a
        merge queue that took it leaves it. Seen red with the state read
        after the merge removed."""
        sha = delegated(tmp_path, monkeypatch)
        serve(monkeypatch, answers(sha, state=[{"state": "OPEN"}]))
        assert MERGE.merge(12, sha, BASE) == (
            1,
            [
                "not merged: `gh pr merge` exited 0 and the pull request is still "
                "open, as it stays where a merge queue took it"
            ],
        )

    def test_refuses_a_merge_gh_refused(self, tmp_path, monkeypatch):
        """S8: `gh pr merge` exits non-zero, as where the head moved past
        `--match-head-commit`, and nothing is read after it."""
        sha = delegated(tmp_path, monkeypatch)
        refused = MERGE.Unanswered(
            "could not ask: `gh pr merge` exited 1", "Head branch was modified.\n"
        )
        hub = serve(monkeypatch, answers(sha, merge=[refused]))
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.merge(12, sha, BASE)
        assert raised.value.lines() == [
            "could not ask: `gh pr merge` exited 1",
            "  Head branch was modified.",
        ]
        assert hub.verbs() == ["merge"]

    def test_refuses_a_state_unread_after_the_merge_naming_the_merge(
        self, tmp_path, monkeypatch
    ):
        """S8: the state read after a merge call that exited 0 fails, and the
        line says the merge call exited 0, so nobody reads it as nothing
        merged."""
        sha = delegated(tmp_path, monkeypatch)
        failed = MERGE.Unanswered(
            "could not ask: `gh pr view 12 --json state` exited 1"
        )
        serve(monkeypatch, answers(sha, state=[failed]))
        with pytest.raises(MERGE.Unanswered) as raised:
            MERGE.merge(12, sha, BASE)
        assert raised.value.lines() == [
            "`gh pr merge` exited 0, and then could not ask: `gh pr view 12 "
            "--json state` exited 1"
        ]


class Test_main:
    def test_accepts_a_delegated_pull_request_and_prints_one_line(
        self, tmp_path, monkeypatch, capsys
    ):
        """S7 end to end in the process: every read holds, the merge is made,
        and one line names the pull request, the commit and the outcome."""
        sha = delegated(tmp_path, monkeypatch)
        hub = serve(monkeypatch, answers(sha))
        assert MERGE.main(["12"]) == 0
        assert capsys.readouterr().out == (
            f"agentic pr-merge: pull request #12 at {sha}: merged into `{BASE}`, "
            "squashed\n"
        )
        assert hub.verbs().count("merge") == 1

    def test_refuses_a_default_branch_base_and_merges_nothing(
        self, tmp_path, monkeypatch, capsys
    ):
        """S1 at exit 1: the refusal names each read that did not hold, and
        `gh pr merge` is never called."""
        sha = delegated(tmp_path, monkeypatch, merge="the person")
        view = {
            "state": "OPEN",
            "baseRefName": DEFAULT,
            "headRefName": BRANCH,
            "headRefOid": sha,
        }
        hub = serve(monkeypatch, answers(sha, view=[view]))
        assert MERGE.main(["12"]) == 1
        assert capsys.readouterr().out == (
            f"agentic pr-merge: pull request #12 at {sha}: not merged\n"
            f"  the base `{DEFAULT}` is the repository's default branch: a merge "
            "into it is a release, and the person's\n"
            f"  `agentory/threads/{ITEM}/routing.md` reads `Merge` `the person`, "
            "so the person did not delegate the merge\n"
        )
        assert "merge" not in hub.verbs()

    def test_refuses_a_merge_resolved_by_hand_after_the_inspection(
        self, tmp_path, monkeypatch, capsys
    ):
        """#1709, S6: after the cleared inspection, `origin/<base>` gains a
        commit adding `g.txt`, which the branch added too, and the branch
        merges it with the conflict resolved by hand. Read 6 takes the
        inspection arm's line, which names the merge, the command exits 1,
        and `gh pr merge` is never called. `gh` is the case's `Hub`; the run
        with the real `gh` is `frame/questions.md` Q2's of the work item."""
        delegated(tmp_path, monkeypatch)
        repo = tmp_path / "repo"
        git(repo, "switch", "-q", "-c", "the-base", f"origin/{BASE}")
        write(repo, "g.txt", "the base's\n")
        commit_everything(repo, "the base moves")
        git(repo, "update-ref", f"refs/remotes/origin/{BASE}", "HEAD")
        git(repo, "switch", "-q", BRANCH)
        assert git(repo, "merge", "-q", f"origin/{BASE}", check=False).returncode == 1
        write(repo, "g.txt", "resolved by hand\n")
        merge = commit_everything(repo, "merge the base, resolved by hand")
        hub = serve(monkeypatch, answers(merge))
        assert MERGE.main(["12"]) == 1
        out = capsys.readouterr().out
        assert out.startswith(f"agentic pr-merge: pull request #12 at {merge}: "), out
        assert (
            f"agentory/threads/{ITEM}/inspection.md:0: the inspection has lapsed: "
            f"merge {merge[:8]} after its commit changed `g.txt` in its "
            "resolution, outside the closing records;"
        ) in " ".join(line.strip() for line in out.splitlines()), out
        assert "merge" not in hub.verbs()

    def test_refuses_where_gh_fails_and_merges_nothing(
        self, tmp_path, monkeypatch, capsys
    ):
        """S8: the first `gh` call exits non-zero, and the command ends at
        exit 2 naming it."""
        sha = delegated(tmp_path, monkeypatch)
        failed = MERGE.Unanswered(
            "could not ask: `gh pr view 12 --json "
            "state,baseRefName,headRefName,headRefOid` exited 1",
            "HTTP 502\n",
        )
        hub = serve(monkeypatch, answers(sha, view=[failed]))
        assert MERGE.main(["12"]) == 2
        assert capsys.readouterr().out == (
            f"agentic pr-merge: pull request #12 at {sha}: could not ask: `gh pr "
            "view 12 --json state,baseRefName,headRefName,headRefOid` exited 1\n"
            "  HTTP 502\n"
        )
        assert hub.verbs() == ["view"]

    def test_refuses_a_number_that_names_no_pull_request(self):
        with pytest.raises(SystemExit) as raised:
            MERGE.main(["0"])
        assert raised.value.code == 2

    def test_refuses_as_a_process_where_gh_answers_an_error(
        self, tmp_path, monkeypatch
    ):
        """S8 end to end: the script run as a process in a checkout, through
        its own `gh` call, which the stub answers with exit 1; nothing after
        it is asked."""
        sha = delegated(tmp_path, monkeypatch)
        asked = stub_gh(tmp_path, monkeypatch, err="HTTP 502\n", code=1)
        done = subprocess.run(
            [sys.executable, os.path.join(ROOT, *TARGET.split("/")), "12"],
            capture_output=True,
            encoding="utf-8",
            cwd=os.getcwd(),
        )
        assert done.returncode == 2, done.stderr
        assert done.stdout == (
            f"agentic pr-merge: pull request #12 at {sha}: could not ask: `gh pr "
            "view 12 --json state,baseRefName,headRefName,headRefOid` exited 1\n"
            "  HTTP 502\n"
        )
        with open(asked, encoding="utf-8") as handle:
            assert json.load(handle)[:2] == ["pr", "view"]


def flat(rel):
    """The file at REL in the tree, its line breaks read as spaces."""
    with open(os.path.join(ROOT, *rel.split("/")), encoding="utf-8") as handle:
        return " ".join(handle.read().split())


class Test_the_texts:
    def test_question_3_grants_the_version_pull_request_on_no_inspection(self):
        """S12, H2: answer 1 names the pull request that moves the release's
        version alone, once every check passed and every work item of the
        release answered this way, and says no inspector reads it."""
        text = flat("skills/implement/routing-question.md")
        assert (
            "It also merges the pull request that moves the release's version "
            "alone and carries no work item, once every check on its head passed "
            "and every work item of the release answered this way; no inspector "
            "reads that pull request."
        ) in text

    def test_the_orchestrator_merges_the_version_pull_request_last(self):
        """S13: the orchestrator's step and the merge order name the pull
        request that moves the version alone, through `agentic pr-merge`."""
        step = flat("skills/code-review/gate-to-pull-request.md")
        assert (
            "the orchestrator runs `agentic pr-merge <N>` for the pull request "
            "that moves the version alone**, from a checkout of that pull "
            "request's branch, after `agentic pr-wait <N>` exits 0."
        ) in step
        order = flat("skills/implement/merge-order.md")
        assert (
            "The pull request that moves the version alone merges after every "
            "work item of the release, through `agentic pr-merge`"
        ) in order


test_census = census_case(TARGET)
