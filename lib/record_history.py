"""The commit of a work item's history that first holds a row of its frame.

`agentic path` places each question of `frame/questions.md`, each judgment of
`frame/plan.md` *Judgments of the run* and each change of `frame/design.md` or `frame/grounding.md`
in its flowchart at the step the work item's history places it
(`skills/code-review/scripts/run_path.py`). Nothing in a record says where a
row stands, and nothing is kept beside the tree to say it: git is asked on
each run, in the checkout that holds the work item.

`versions` lists the commits of HEAD's history that changed one of the
frame's files, oldest first, each with the files as that commit holds them,
read in one `git cat-file --batch`. `earliest` gives the first of them whose
text the caller's reader says holds a row, so a row rewritten in place is
dated by the commit that wrote it as it reads, and a question by the commit
that answered it. `changes` lists the commits that changed one of the files it is given.
`ordered` puts the steps that name a commit in the order of their commits,
`latest` gives the latest of the commits a fix's closes name, `follows`
gives the last step, of those that name a commit, whose commit a commit's
history holds, and `unheld` the first step whose commit HEAD's history does
not hold, which is how a tree that holds a squash of the work item, and not
its branch, is told apart. Each of those four reads the history of the
commits it is asked about once (`_ancestry`), whatever their number. This
module reads no record's form: the caller
hands `earliest` its reader of the rows and the others the commits its
records name.

Every git command starts through `lib/gitcmd.py#git`, and none is one a git
older than `lib/gitcmd.py#OLDEST` refuses.

Standard library only, and Python 3.9 syntax: `pr_body.py` reaches it on
whatever `python3` starts it.
"""

import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gitcmd

# One commit that changed a frame file: its full id, and `{path: text}` for
# each path asked, None where the commit holds no file there.
Version = collections.namedtuple("Version", "commit texts")

NOT_LISTED = "git did not list the history"


def _log(top, paths):
    """`([commit], why)` for each commit of HEAD's history in TOP that
    changed one of PATHS, oldest first."""
    done = gitcmd.git(
        top,
        "--literal-pathspecs",
        "log",
        "--reverse",
        "--format=%H",
        "HEAD",
        "--",
        *paths,
    )
    if done.returncode:
        return [], NOT_LISTED
    return [commit for commit in done.stdout.split("\n") if commit], None


def versions(top, paths):
    """`(found, why)`: a `Version` for each commit of HEAD's history in TOP
    that changed one of PATHS, git's paths from TOP, oldest first, holding
    the text of each of PATHS at that commit; WHY is the sentence for a
    history git did not list, or None."""
    listed, why = _log(top, paths)
    if why or not listed:
        return [], why
    names = [f"{commit}:{path}" for commit in listed for path in paths]
    if any("\n" in name for name in names):
        return [], "a path of the work item holds a line break"
    done = gitcmd.git(
        top,
        "cat-file",
        "--batch",
        given="".join(f"{name}\n" for name in names).encode("utf-8"),
        binary=True,
    )
    if done.returncode:
        return [], "git did not read the frame's files at their commits"
    read = iter(gitcmd.batch_texts(done.stdout, names))
    found = []
    for commit in listed:
        texts = {path: next(read)[0] for path in paths}
        found.append(Version(commit, texts))
    return found, None


def changes(top, *paths):
    """`(changes, why)`: each commit of HEAD's history in TOP that changed
    one of PATHS, oldest first; WHY as `versions` gives it."""
    return _log(top, list(paths))


def earliest(found, path, holds):
    """The commit of the first of FOUND, a list `versions` gave, whose text
    of PATH HOLDS answers true of, or None where none does."""
    for version in found:
        text = version.texts.get(path)
        if text is not None and holds(text):
            return version.commit
    return None


def _holds(top, commit, ref):
    """Whether REF's history holds COMMIT, asked of git in TOP; false where
    git gave no answer."""
    try:
        return gitcmd.is_ancestor(top, commit, ref)
    except gitcmd.Failed:
        return False


def _commits(top, names):
    """`{name: commit}` for each of NAMES, the full id of the commit git
    resolves it to in TOP, or None where it resolves to none, read in one
    `git cat-file --batch-check`; None where git gave no answer. A name is
    peeled with `^{}`, which hints no kind of object, so an abbreviation git
    reads as ambiguous resolves to none, as `merge-base --is-ancestor`
    refuses it, and a tag of a commit resolves to the commit."""
    given = "".join(f"{name}^{{}}\n" for name in names).encode("utf-8")
    done = gitcmd.git(top, "cat-file", "--batch-check", given=given, binary=True)
    if done.returncode:
        return None
    lines = gitcmd.decoded(done.stdout).split("\n")[: len(names)]
    if len(lines) != len(names):
        return None
    out = {}
    for name, line in zip(names, lines):
        fields = line.split(" ")
        found = len(fields) == 3 and fields[1] == "commit"
        out[name] = fields[0] if found else None
    return out


def _ancestry(top, names):
    """`holds(commit, ref)`: whether REF's history holds COMMIT, for two of
    NAMES, answered as `_holds` answers it, from one reading of their
    history in TOP and not from one git command for each pair, which made
    an ordering of N commits ask git N times N-1 times (#2034).

    At most three commands read it: `cat-file --batch-check` gives each name's
    commit, `merge-base --octopus` the commit every one of those histories
    holds that no other such commit's history holds, and `rev-list
    --parents` each commit the names' histories hold that that commit's
    history does not, with its parents. A commit of that listing is held by
    REF where a walk of the parents from REF's commit reaches it. A name's
    commit outside the listing is held by every name's history, since that
    common commit's history holds it. A name git resolves to no commit holds
    nothing and is held by nothing, as `merge-base --is-ancestor` refuses
    it. A pair outside NAMES, and every pair where a command gives no
    answer, is asked of git as `_holds` asks it."""
    names = [name for name in dict.fromkeys(names) if name]

    def asked(commit, ref):
        return _holds(top, commit, ref)

    if not names or any("\n" in name for name in names):
        return asked
    try:
        commits = _commits(top, names)
        if commits is None:
            return asked
        found = sorted({commit for commit in commits.values() if commit})
        common = found[0] if len(found) == 1 else None
        if len(found) > 1:
            done = gitcmd.git(top, "merge-base", "--octopus", *found)
            if done.returncode not in (0, 1):
                return asked
            common = done.stdout.strip() or None
        exclude = [f"^{common}"] if common else []
        done = gitcmd.git(top, "rev-list", "--parents", *found, *exclude)
        if found and done.returncode:
            return asked
    except gitcmd.Failed:
        return asked
    parents = {}
    for line in done.stdout.split("\n") if found else ():
        if line:
            commit, *above = line.split(" ")
            parents[commit] = above
    reached = {}

    def under(commit):
        if commit not in reached:
            seen, walk = set(), [commit]
            while walk:
                at = walk.pop()
                if at in parents and at not in seen:
                    seen.add(at)
                    walk.extend(parents[at])
            reached[commit] = seen
        return reached[commit]

    def holds(commit, ref):
        if commit not in commits or ref not in commits:
            return asked(commit, ref)
        held, holder = commits[commit], commits[ref]
        if held is None or holder is None:
            return False
        return held not in parents or held in under(holder)

    return holds


def latest(top, commits):
    """The latest of COMMITS in HEAD's history in TOP: walking them in
    their order, a commit whose history holds the one kept replaces it; None
    where COMMITS is empty."""
    holds = _ancestry(top, commits)
    kept = None
    for commit in commits:
        if kept is None or holds(kept, commit):
            kept = commit
    return kept


def ordered(top, commits, after=None):
    """The indexes of COMMITS, each a commit or None, in the order of their
    commits in TOP: an index stands after each other whose commit its own
    commit's history holds, where the two are not one commit, and after each
    index AFTER, `{index: [index]}`, gives it. The rest keep the order
    COMMITS gives them, so two that name one commit, or neither of whose
    histories holds the other's, stand as given, and a None asks nothing. A
    loop AFTER makes against the history is broken by the given order."""
    count = len(commits)
    before = {i: set((after or {}).get(i, ())) for i in range(count)}
    named = [i for i in range(count) if commits[i]]
    held = _ancestry(top, [commits[i] for i in named])
    holds = {
        (i, j): held(commits[j], commits[i]) for i in named for j in named if i != j
    }
    for (i, j), held in holds.items():
        if held and not holds[(j, i)]:
            before[i].add(j)
    placed, out = set(), []
    while len(out) < count:
        left = [i for i in range(count) if i not in placed]
        pick = next((i for i in left if before[i] <= placed), left[0])
        placed.add(pick)
        out.append(pick)
    return out


def follows(top, commit, targets, read=()):
    """The index in TARGETS, the commits the steps name in drawing order,
    each a commit or None, of the last whose commit COMMIT's history holds,
    or None where it holds none. A step whose index READ holds read its
    commit, as a round reads the commit its `target:` line names, so what
    that commit holds stood before the step: COMMIT follows it only where
    COMMIT is a later commit than its own."""
    holds = _ancestry(top, [commit, *targets])
    last = None
    for index, target in enumerate(targets):
        if not target or (index in read and commit.startswith(target)):
            continue
        if holds(target, commit):
            last = index
    return last


def unheld(top, targets):
    """The index in TARGETS of the first commit HEAD's history in TOP does
    not hold, or None where it holds each; a None of TARGETS asks
    nothing."""
    holds = _ancestry(top, [*targets, "HEAD"])
    for index, target in enumerate(targets):
        if target and not holds(target, "HEAD"):
            return index
    return None
