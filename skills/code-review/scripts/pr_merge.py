#!/usr/bin/env python3
"""agentic pr-merge: merge a cleared pull request, or the pull request that
moves the version alone, into the release branch, where the person delegated
that merge at the outset, and never into the repository's default branch.

  agentic pr-merge <N>    merge pull request N, squashed and pinned to HEAD

The orchestrator runs it from a checkout of the work item's branch, at the
point where it would otherwise hand the pull request over: after
`agentic pr-wait <N>` exits 0, where the work item's `routing.md` reads
`Merge` `the orchestrator`. For the pull request that moves the version
alone, which carries no work item, it runs from a checkout of that pull
request's branch, where every work item the release brought delegated its
merge (read 5 below). A merge typed outside it, such as a bare
`gh pr merge`, is refused by nothing here.

Exit codes:

  0  the merge was made: `gh pr merge` exited 0 and the pull request's
     `state` then read `MERGED`
  1  a read below did not hold, and nothing was merged; each read that did
     not hold is named on a line of its own. Also where `gh pr merge` exited
     0 and the pull request stayed open
  2  the command could not ask, or could not read the answer: no `gh`, a
     `gh` or `git` call that exits non-zero, `gh pr merge` among them, a
     value `gh` does not name, a base git cannot resolve, or an unusable
     argument. Nothing was merged, unless the line opens with "`gh pr merge`
     exited 0", where the merge call was answered and the state after it
     was not

What it reads, in this order:

  1. `gh pr view <N> --json state,baseRefName,headRefName,headRefOid`: the
     pull request is open; one that is merged or closed is refused, and
     nothing else is read
  2. `gh repo view --json defaultBranchRef`: the base is not the
     repository's default branch
  3. this checkout's HEAD, `git rev-parse HEAD`, is `headRefOid`
  4. the records root is shared, as `chain_check.py#local_root` tells
  5. `lib/routing.py#own_declarations` gives one declaration, and that
     `routing.md`, as git carries it at HEAD, is a declaration whose
     `Branch` is `headRefName` and whose `Merge` row reads `the
     orchestrator`. Where it gives none, read 5 is the release's
     delegation below, in place of reads 5 and 6; where it gives two, the
     command refuses
  6. `chain_check.py#inspection` names no problem for that work item at
     HEAD, read against `origin/<base>`. Not read for a pull request no
     work item carries
  7. `pr_wait.py#wait(<N>, HEAD, <Rerun wait>, <Broad gate check>)` returns
     `PASSED`, the seconds read through `pr_wait.py#rerun_seconds` and the
     check through `pr_wait.py#broad_gate_declared` before read 1: a
     `Rerun wait`, a `Broad gate check` or a `config.json` that will not
     read is exit 2 with nothing asked, a declared `Rerun wait` makes the
     wait hold a cancelled check whose job no runner took as it does for
     `agentic pr-wait`, and a declared `Broad gate check` makes it refuse
     a read that lists no check of that name or lists one that did not
     pass, so this command has no read of its own for that check
  8. `gh api repos/{owner}/{repo}/compare/<base>...<HEAD>`'s `status` reads
     `ahead` or `identical`
  9. `gh pr view <N> --json baseRefName` once more: the base is still the
     one read 1 read, which read 2 compared with the default branch

The release's delegation, for a pull request that carries no work item, is
read where read 4 holds, after reads 2 to 4, and each refusal among them is
named:

  - **the bound:** `gh pr view <N> --json files` lists exactly one file, and
    its path lies outside the records root
  - **the declarations:** the `routing.md` files under the records root that
    git carries at HEAD and does not carry at the merge base of HEAD and
    `origin/<default>`, `<default>` being the branch read 2 names; there is
    at least one, each parses as a declaration at HEAD, and each one's
    `Merge` row reads `the orchestrator` in its one spelling. Each that does
    not is named by its path. An `origin/<default>` git cannot resolve and a
    merge base git does not find are exit 2: fetch the default branch

Reads 2 to 4 are each made and each refusal among them named, and reads 5
and 6 too where read 4 holds, since at a local root git carries neither
the declaration nor the inspection. Reads 7 to 9 are made in order and
only where none refused: the wait can take minutes, and a merge an earlier
read refuses is refused whatever the checks say. Only where every read
holds, it runs `gh pr merge <N> --squash --match-head-commit <HEAD>` and
reads `state` once more.

Why each read is there:

- **The base is compared with the default branch.** The merge into the
  default branch is a release, and it stays the person's whatever
  `routing.md` reads. Both names are what `gh` returns, so the refusal
  stands on an exact read and not on a branch name this file spells.
- **HEAD is the pull request's head.** Every later read answers for HEAD,
  and the merge is pinned to it, so a checkout of another commit has read
  nothing about the commit the merge would take.
- **The records root is shared.** At a local root the pull request's check
  judges no work item, and both the declaration and the inspection are
  read as git carries them, so neither a delegation nor a cleared
  inspection can be read there.
- **The delegation is the `Merge` row, in its one spelling, as git carries
  it at HEAD.** `own_declarations` picks the work item from the branch
  checked out, and its `routing.md` is then read with `git show`, so a row
  or a `Branch` edited on disk and never committed is a record no party
  read, and grants nothing; a `routing.md` HEAD does not carry is refused.
  An absent row, `the person`, a row written twice and a value that is
  neither answer are refused; the last is named as not read, with the
  value it holds, from `lib/routing.py#table_rows`, since `parse` reads it
  as unanswered.
- **A pull request no work item carries is the version's, by its bound.**
  The version move changes one version line and carries no `routing.md`,
  so no inspector reads it and its own declaration cannot say the person
  delegated it. The person's answer for it is the answer given for the
  release's work items, which each `routing.md` the release brought
  records. Every one is asked, so a person who kept any merge of the
  release keeps this one. The one-file bound keeps the grant from a pull
  request of more than one file, such as the settle's, and its
  records-root clause keeps the one file from being a `Merge` row the
  delegation read takes. A change of one file outside the records root
  that no work item carries passes the bound whatever it changes, a change
  taken `direct` among them: whether such a pull request is the version
  move is the orchestrator's judgment (`docs/running/what-a-script-gates.md`
  *The checks*). The bound is the shape and not a version number: the
  release check reads the number at the pull request into the default
  branch, which stays the person's. The declarations are read at HEAD
  before the checks, and read 8 then refuses a head that does not hold the
  base's tip, so no merge is made unless every declaration of the base was
  among them.
- **The inspection is the inspection arm's own reading.** It is read
  against `origin/<base>`, the base the orchestrator's procedure fetches
  before its wait, so a merge of the base that brought only the base's
  commits leaves the inspection standing, as it does at the pull request.
  A merge after the inspection whose resolution changed a path other than
  the closing records, or that `lib/merge_resolution.py` cannot read, has
  lapsed it, as the arm reads each such merge, and the command refuses
  with the arm's line naming the merge and merges nothing. That reading is
  this machine's git's: a path a merge driver or a `merge.*` setting of
  this machine resolved reads here as no change, while the pull request's
  check, whose runner's git holds neither, names it and fails, so the
  refusal for that merge comes from read 7, the checks.
  Where a git command of that reading exits non-zero, the arm names it as
  not cleared, with git's line, and the command refuses at exit 1 as it does
  for any arm line. A base git cannot resolve is exit 2: whether the
  inspection has lapsed cannot be read against it. A stale one refuses more,
  never less.
- **The checks are `agentic pr-wait`'s reading,** taken through its `wait`
  at HEAD, so this command keeps no second reading of the checks, and a
  push between the orchestrator's wait and this merge is read again.
- **The base's tip is read after the checks, from GitHub.** The pull
  request's checks tested HEAD, or HEAD merged into the base as the base
  stood at the push, and a squash puts HEAD's tree onto the base as it
  stands now.
  GitHub's compare of the base with HEAD says, with no fetch, whether the
  base's tip is in HEAD; `baseRefOid` is not that tip once the base has
  moved. `behind` or `diverged` means another merge moved the base past
  the checks, and the refusal says to merge the base in.
- **The merge is a squash pinned to HEAD, and nothing more.** The squash is
  the method the release branch's ruleset allows. `--match-head-commit`
  makes GitHub refuse the merge where the head moved after these reads.
  Nothing pins the base: `gh pr merge` merges into the base the pull
  request names when it runs, and a pull request can be retargeted while
  the checks are read, by a person or by GitHub where its base branch is
  deleted. So read 9 takes the base last, and a window of one call stays
  between it and the merge, which no flag of `gh pr merge` closes. No
  `--auto`, which merges later on a state nobody read, no `--admin`,
  which passes the base's rules, and no `--delete-branch`: without it `gh`
  deletes neither branch, and with `--squash` given it asks nothing
  (`pkg/cmd/pr/merge/merge.go` in `cli/cli`, at v2.92.0). The state is read
  after the call because a merge queue that takes the pull request leaves
  it open, and exit 0 says only that the merge was made.

Every exit prints one line on stdout that opens `agentic pr-merge:` and
names the pull request, the commit where one was read, and the outcome;
exits 1 and 2 add indented lines below it. An unusable argument is
argparse's usage error on stderr, at exit 2.
"""

import argparse
import json
import os
import sys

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
# The readers this command takes its reads from rather than reading a second
# way: the declaration, the inspection arm, and pr-wait's wait, with its `gh`
# and `git` runners and its `Unanswered`, which carries exit 2.
ROUTING = sibling.load("lib/routing.py")
CHAIN = sibling.load("skills/code-review/scripts/chain_check.py")
WAIT = sibling.load("skills/code-review/scripts/pr_wait.py")

MERGED, REFUSED, UNANSWERED = range(3)

Unanswered = WAIT.Unanswered
gh = WAIT.gh
head = WAIT.head

VIEW = ("state", "baseRefName", "headRefName", "headRefOid")
STATES = ("OPEN", "MERGED", "CLOSED")
# GitHub's four answers to a compare, and the two where the base's tip is in
# HEAD.
COMPARED = ("ahead", "identical", "behind", "diverged")
HOLDS_THE_TIP = ("ahead", "identical")
# What `gh api` prints of the compare: its status alone, as a JSON object,
# rather than every commit and file the compare lists.
STATUS_ONLY = "{status: .status}"

NOT_DELEGATED = "so the person did not delegate the merge"


def _json(*args):
    """`gh <args>`'s stdout read as a JSON object, or `Unanswered`."""
    out = gh(*args)
    try:
        answer = json.loads(out)
    except ValueError:
        answer = None
    if not isinstance(answer, dict):
        shown = "`gh " + " ".join(args) + "`"
        raise Unanswered(f"could not read the answer: {shown} printed no JSON object")
    return answer


def _view(number):
    """Read 1: the pull request's state, base, head branch and head, each a
    value `gh` names."""
    answer = _json("pr", "view", str(number), "--json", ",".join(VIEW))
    state = answer.get("state")
    if state not in STATES:
        raise Unanswered(
            f"could not read the answer: `gh pr view` answered state {state!r}, "
            f"which is none of {', '.join(STATES)}"
        )
    if state == "OPEN" and not all(
        isinstance(answer.get(key), str) and answer[key] for key in VIEW[1:]
    ):
        raise Unanswered(
            "could not read the answer: `gh pr view` answered no baseRefName, "
            "headRefName or headRefOid string"
        )
    return answer


def _default_branch():
    """Read 2: the repository's default branch, as `gh` names it."""
    answer = _json("repo", "view", "--json", "defaultBranchRef")
    ref = answer.get("defaultBranchRef")
    name = ref.get("name") if isinstance(ref, dict) else None
    if not isinstance(name, str) or not name:
        raise Unanswered(
            "could not read the answer: `gh repo view` answered no "
            "defaultBranchRef name"
        )
    return name


def _merge_row(rel, text, said):
    """Read 5's last part: None where SAID, the declaration the `routing.md`
    at REL parses to from TEXT as HEAD carries it, reads `Merge` `the
    orchestrator`, else why the person did not delegate the merge."""
    if said["merge"] == ROUTING.MERGE_ORCHESTRATOR:
        return None
    if said["merge"] == ROUTING.MERGE_PERSON:
        return f"`{rel}` reads `Merge` `{ROUTING.MERGE_PERSON}`, {NOT_DELEGATED}"
    values = [
        value for label, value in ROUTING.table_rows(text) if label == ROUTING.MERGE
    ]
    if not values:
        return f"`{rel}` holds no `Merge` row, {NOT_DELEGATED}"
    if len(values) > 1:
        return (
            f"`{rel}` holds the `Merge` row twice, and a row written twice has "
            f"no value, {NOT_DELEGATED}"
        )
    answers = " nor ".join(f"`{answer}`" for answer in ROUTING.MERGE_ANSWERS)
    return (
        f"not read: `{rel}` reads `Merge` `{values[0]}`, which is neither "
        f"{answers}, {NOT_DELEGATED}"
    )


def _files(number):
    """The paths of the files GitHub lists for the pull request, as `gh`
    names them; `Unanswered` where it names no list of paths."""
    answer = _json("pr", "view", str(number), "--json", "files")
    files = answer.get("files")
    paths = [f.get("path") if isinstance(f, dict) else None for f in files or ()]
    if not isinstance(files, list) or not all(isinstance(p, str) and p for p in paths):
        raise Unanswered(
            "could not read the answer: `gh pr view` answered no list of files "
            "with a path each"
        )
    return paths


def _bound(number):
    """The version move's bound: [] where GitHub lists exactly one changed
    file and it lies outside the records root, else the refusal."""
    paths = _files(number)
    if len(paths) != 1:
        return [
            "no routing.md names the branch checked out here, and the pull "
            f"request changes {len(paths)} files, not one, so it is no version "
            "move alone, and no delegation of its merge was read"
        ]
    if paths[0].split("/")[0] == ROUTING.optin.HOME:
        return [
            f"the one file the pull request changes, `{paths[0]}`, lies under the "
            "records root, where a `Merge` row the delegation read takes could "
            "be written, so no work item delegated its merge"
        ]
    return []


def _declared(top, ref):
    """The `routing.md` paths, `/`-joined from the top, that git carries at
    REF under the records root, one per work item."""
    where = f"{ROUTING.optin.HOME}/{ROUTING.optin.WORK_ITEMS}"
    out = CHAIN.git(top, "ls-tree", "-r", "-z", "--name-only", ref, "--", where + "/")
    if out is None:
        raise Unanswered(f"could not ask: `git ls-tree` of {ref} exited non-zero")
    return {
        path
        for path in out.split("\0")
        if path.split("/")[-1:] == [ROUTING.FILENAME]
        and len(path.split("/")) == len(where.split("/")) + 2
    }


def _release_delegation(top, default):
    """The release's delegation, for a pull request no work item carries:
    the refusals, each declaration the release brought named by its path.
    DEFAULT is the repository's default branch."""
    ref = f"origin/{default}"
    if not CHAIN.resolves(top, ref):
        raise Unanswered(
            f"could not read: `{ref}` names no commit in this checkout, so the "
            "release's declarations cannot be told from the default branch's; "
            "fetch the default branch"
        )
    fork = CHAIN.merge_base(top, ref)
    if not fork:
        raise Unanswered(
            f"could not read: HEAD and `{ref}` have no merge base, so the "
            "release's declarations cannot be told from the default branch's; "
            "fetch the default branch"
        )
    brought = sorted(_declared(top, "HEAD") - _declared(top, fork))
    if not brought:
        return [
            "no routing.md is carried here that the default branch's merge base "
            "does not carry, so no work item of the release delegated the merge"
        ]
    refused = []
    for rel in brought:
        text = CHAIN.read_record(top, rel)
        said = ROUTING.parse(text) if text is not None else None
        if said is None:
            refused.append(
                f"not read: `{rel}` holds no declaration as HEAD carries it, "
                f"{NOT_DELEGATED}"
            )
            continue
        why = _merge_row(rel, text, said)
        if why:
            refused.append(why)
    return refused


def _delegation(cwd, found, branch):
    """Read 5: (the work item's directory from the top of the worktree CWD
    stands in, `/`-joined, or None; the refusals). FOUND is the one or more
    declarations `own_declarations` gave, BRANCH the pull request's head
    branch."""
    top = ROUTING.optin.toplevel(cwd)
    if len(found) > 1:
        named = ", ".join(
            "`" + "/".join(os.path.relpath(path, top).split(os.sep)) + "`"
            for path, _parsed in found
        )
        return None, [
            f"more than one routing.md names the branch checked out here "
            f"({named}), and one work item's delegation cannot be told from another's"
        ]
    path, _parsed = found[0]
    rel = "/".join(os.path.relpath(path, top).split(os.sep))
    # The declaration as git carries it at HEAD, the commit the inspection
    # cleared and the merge is pinned to: a row only the working tree holds
    # is a record no party read, so it grants nothing. `CHAIN.WORKTREE` is
    # never set by this command, so `read_record` is `git show HEAD:<rel>`.
    text = CHAIN.read_record(top, rel)
    said = ROUTING.parse(text) if text is not None else None
    if said is None:
        return None, [
            f"`{rel}` holds no declaration as HEAD carries it, {NOT_DELEGATED}"
        ]
    if said["branch"] != branch:
        return None, [
            f"the work item checked out here names the branch `{said['branch']}`, "
            f"and the pull request's head branch is `{branch}`"
        ]
    refused = _merge_row(rel, text, said)
    item = "/".join(os.path.relpath(os.path.dirname(path), top).split(os.sep))
    return item, [refused] if refused else []


def _inspection(top, item, base):
    """Read 6: the inspection arm's problems for ITEM at HEAD, read against
    `origin/<BASE>`, each as `path:line: why`."""
    ref = f"origin/{base}"
    if not CHAIN.resolves(top, ref):
        raise Unanswered(
            f"could not read: `{ref}` names no commit in this checkout, so the "
            "inspection cannot be read against the base; fetch the base"
        )
    return [
        f"{path}:{line}: {why}" for path, line, why in CHAIN.inspection(top, item, ref)
    ]


def _checks(number, sha, rerun, required):
    """Read 7: [] where pr-wait's wait at SHA passed, else its lines as one
    refusal. RERUN is the seconds `Rerun wait` declares, None for none,
    which the wait holds a cancelled check whose job no runner took for;
    REQUIRED is the check `Broad gate check` declares, None for none, which
    the wait requires listed and passed."""
    code, lines = WAIT.wait(number, sha, rerun, required)
    if code == WAIT.PASSED:
        return []
    return [
        f"the checks at HEAD: {lines[0]}" + "".join(f"\n  {line}" for line in lines[1:])
    ]


def _compare(base, sha):
    """Read 8: [] where the base's tip is in SHA, as GitHub's compare of the
    two says, else the refusal."""
    answer = _json(
        "api", f"repos/{{owner}}/{{repo}}/compare/{base}...{sha}", "--jq", STATUS_ONLY
    )
    status = answer.get("status")
    if status not in COMPARED:
        raise Unanswered(
            f"could not read the answer: GitHub's compare answered status "
            f"{status!r}, which is none of {', '.join(COMPARED)}"
        )
    if status in HOLDS_THE_TIP:
        return []
    return [
        f"the base `{base}` reads `{status}` against HEAD: its tip is not in HEAD, "
        "so no check tested the tree the merge would make; merge the base in, "
        "which owes what `skills/code-review/merge-of-the-base.md` *Orchestrator: "
        "a merge of the base into the branch* gives a merge of the base"
    ]


def reads(number, sha):
    """(the pull request's base, the refusals) of reads 1 to 9 for pull
    request NUMBER from this checkout, whose HEAD is SHA; no refusal means
    every read held. A call that fails, or a value it does not name, raises
    `Unanswered`."""
    rerun = WAIT.rerun_seconds()
    required = WAIT.broad_gate_declared()
    pr = _view(number)
    base = pr.get("baseRefName")
    if pr["state"] != "OPEN":
        return base, [f"the pull request is {pr['state'].lower()}, not open"]
    refused = []
    default = _default_branch()
    if base == default:
        refused.append(
            f"the base `{base}` is the repository's default branch: a merge into "
            "it is a release, and the person's"
        )
    if pr["headRefOid"] != sha:
        refused.append(
            f"this checkout's HEAD {sha} is not the pull request's head "
            f"{pr['headRefOid']}, so no read here answers for the commit the "
            "merge would take"
        )
    cwd = os.path.abspath(os.curdir)
    top = ROUTING.optin.toplevel(cwd)
    if CHAIN.local_root(top, ROUTING):
        refused.append(
            "the records root is local, where the pull request's check judges no "
            "work item, so no declaration or inspection git carries can be read"
        )
    else:
        found = ROUTING.own_declarations(cwd)
        if found:
            item, delegation = _delegation(cwd, found, pr["headRefName"])
            refused.extend(delegation)
            if item:
                refused.extend(_inspection(top, item, base))
        else:
            refused.extend(_bound(number))
            refused.extend(_release_delegation(top, default))
    if refused:
        return base, refused
    refused = _checks(number, sha, rerun, required)
    if refused:
        return base, refused
    refused = _compare(base, sha)
    if refused:
        return base, refused
    # Read 9: the base once more, last. `--match-head-commit` pins the head
    # and nothing pins the base, so a pull request retargeted while the
    # checks were read would be merged into the base it names now.
    again = _json("pr", "view", str(number), "--json", "baseRefName").get("baseRefName")
    if not isinstance(again, str) or not again:
        raise Unanswered(
            "could not read the answer: `gh pr view` answered no baseRefName "
            "string after the checks were read"
        )
    if again != base:
        return base, [
            f"the pull request's base moved from `{base}` to `{again}` while the "
            "checks were read, so no read here answers for the branch the merge "
            "would write"
        ]
    return base, []


def merge(number, sha, base):
    """(exit, lines) of the one merge call, squashed and pinned to SHA, and
    the state read after it. A merge call that fails raises `Unanswered`,
    and a state read that fails after it raises one that says the merge
    call exited 0."""
    gh("pr", "merge", str(number), "--squash", "--match-head-commit", sha)
    try:
        state = _json("pr", "view", str(number), "--json", "state").get("state")
    except Unanswered as unread:
        raise Unanswered(
            f"`gh pr merge` exited 0, and then {unread.what}", unread.said
        ) from None
    if state == "MERGED":
        return MERGED, [f"merged into `{base}`, squashed"]
    if state == "OPEN":
        return REFUSED, [
            "not merged: `gh pr merge` exited 0 and the pull request is still "
            "open, as it stays where a merge queue took it"
        ]
    return REFUSED, [
        f"not merged: `gh pr merge` exited 0 and the pull request's state reads {state!r}"
    ]


def _number(text):
    """A pull request number: a whole number above 0."""
    if not text.isdigit() or int(text) < 1:
        raise argparse.ArgumentTypeError(f"{text!r} is not a pull request number")
    return int(text)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic pr-merge",
        description="Merge a cleared pull request, or the pull request that moves "
        "the version alone, into the release branch, where the person delegated "
        "that merge, squashed and pinned to HEAD, and never into the default "
        "branch: 0 merged, 1 a read did not hold, 2 could not ask.",
    )
    parser.add_argument("number", type=_number, help="the pull request's number")
    args = parser.parse_args(argv)
    sha = None
    try:
        sha = head()
        base, refused = reads(args.number, sha)
        if refused:
            code = REFUSED
            lines = ["not merged"] + [
                f"  {line}" for entry in refused for line in entry.split("\n")
            ]
        else:
            code, lines = merge(args.number, sha, base)
    except Unanswered as exc:
        code, lines = UNANSWERED, exc.lines()
    except gitcmd.Failed as failed:
        code, lines = UNANSWERED, [f"could not ask: {failed.line}"]
    at = f" at {sha}" if sha else ""
    print(f"agentic pr-merge: pull request #{args.number}{at}: {lines[0]}")
    for line in lines[1:]:
        print(line)
    return code


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
