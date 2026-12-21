#!/usr/bin/env python3
"""changed_sections — the sections of the policy root each released work item's
commits changed.

`settle.py` loads this module through `lib/sibling.py` for the groups of its
dry run. The settling session reads each group's section against the code and
against the `## Rule changes` of the designs the group lists
(`skills/settle/SKILL.md`), so what this module answers is where to look, from
the one record that cannot drift from the documents: git.

`read` names, for each released work item, the places its commits changed, a
place being a document of the policy root and the innermost heading that holds
a changed line, or no heading. A work item's commits, where the root is shared,
are the commits of the ref that are no merge and that add a file inside its
directory or carry a routing trailer naming it, the two facts
`no_item_commits.py` tells a work item's commit from another by. In local mode,
where no ref holds a work item's directory, they are the pull request's merge
commit, read against its first parent. A merge commit of the shared reading is
not read, since it shows no diff of its own.

A commit's places are the documents it changed that stand in the policy root,
`<policy>/<name>.md` or `<policy>/<group>/<name>.md`
(`lib/config.py#policy_group`); a `.ko.md` edition is a document of its own,
and a file of any other kind or at another depth is not listed. A document a
commit adds or deletes is one place with no heading, and so is a changed line
above a document's first heading. A line a commit adds is read under the
heading the commit's text holds it under, and a line a commit removes under
the heading its parent's text held it under. A place with no heading is the
lines above the first heading, or the document a commit added or deleted, and
overlaps another place with no heading in the same document only.

`group` joins places into groups: two places are one group where one section
holds the other (`overlapping`). `order`, `merge_order` and `unordered` give
the merge order of the work items, which is the order of the commits that add
their designs, or for a work item with no design its first file, or in local
mode of their pull requests' merge commits, and the pairs no ancestry orders. `section_lines` finds a section's lines in a
document, for the group's place and for the plan's *Judgments of the run*.

The merge order of `order`, `merge_order` and `unordered` starts `git` through
`lib/gitcmd.py`. `read` is handed the runner that returns a command's
standard output as text and raises `RuntimeError`, saying what `git` said,
where it fails (`settle.py#git_out`). A commit whose places `git` could not
read is returned in `Reading.unread` with what git said, and the commits after
it are read.
"""

import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "lib"))
import sibling  # noqa: E402

LINES = sibling.load("lib/lines.py")
BLOCKS = sibling.load("lib/blocks.py")
CONFIG = sibling.load("lib/config.py")
GITCMD = sibling.load("lib/gitcmd.py")
OPTIN = sibling.load("lib/optin.py")
NO_ITEM = sibling.load("skills/settle/scripts/no_item_commits.py")

# What `read` returns: `places` is `{work item id: [(document, heading or
# None)]}` in the order the places were found, each once, for the work items
# whose commits changed one; `unread` is `[(work item id or None, why)]`,
# None where no work item can be named.
Reading = collections.namedtuple("Reading", "places unread")

# A hunk's header of `git diff -U0`: the first line and the count of the old
# side, then of the new side; a count that is absent is 1.
HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", re.M)


# --- where a section's lines stand in a document --------------------------------


def heading_text(line):
    """A heading line's text, without its `#` runs, trimmed."""
    text = line.strip().lstrip("#").strip()
    return re.sub(r"(^|\s+)#+\s*$", "", text).strip()


def headings(lines, comments=True):
    """`[(index, level, text)]` for every live heading in LINES. `comments`
    is `lib/lines.py#live_lines`'s: a policy document keeps the comment
    state, and a record keeps none."""
    out = []
    for n, (line, live) in enumerate(LINES.live_lines(lines, comments=comments)):
        level = LINES.heading_level(line) if live else None
        if level is not None:
            out.append((n, level, heading_text(line)))
    return out


def letters(text):
    """TEXT's letters, case folded. A heading whose letters are those of a
    section's and that is not that section's is a near miss of it."""
    return re.sub(r"[^a-z]", "", text.casefold())


def section_lines(text, section):
    """`((first, last), None)`: the lines, counted from 1, that SECTION spans
    in TEXT, from its heading to its last line of text before the next
    heading of its level or higher, and the whole document where SECTION is
    None; or `(None, why)` where the document is absent or the heading is not
    there once. Headings are read through `headings`, with the comment state
    a policy document keeps."""
    if text is None:
        return None, "the document is not in the tree"
    lines = BLOCKS.gfm_lines(text)
    if section is None:
        return (1, len(lines)), None
    marks = headings(lines)
    at = [(n, lv) for n, lv, t in marks if t == section]
    if not at:
        return None, f"no heading `{section}`"
    if len(at) > 1:
        return None, f"heading `{section}` appears {len(at)} times"
    h, level = at[0]
    end = next((n for n, lv, _ in marks if n > h and lv <= level), len(lines))
    while end > h + 1 and not lines[end - 1].strip():
        end -= 1
    return (h + 1, end), None


def heading_of(marks, line):
    """The text of the innermost heading that holds LINE, counted from 1,
    among MARKS, `headings`' list: the last heading at or above it, or None
    where the line stands above the first."""
    held = [t for n, _lv, t in marks if n < line]
    return held[-1] if held else None


# --- the places a commit changed ------------------------------------------------


def parent_of(root, commit, git_out):
    """The full hash of COMMIT's first parent, or None for a root commit."""
    parents = git_out(root, "rev-list", "--parents", "-n", "1", commit).split()
    return parents[1] if len(parents) > 1 else None


def changed_documents(root, commit, parent, policy, git_out):
    """`[(status, path)]` for each file of the policy root POLICY that COMMIT
    changed against PARENT, None for a root commit, that is a policy document
    (`lib/config.py#policy_group`), in git's order. `-z` quotes no path."""
    listed = git_out(
        root,
        "diff-tree",
        "-r",
        "-z",
        "--root",
        "--no-commit-id",
        "--no-renames",
        "--name-status",
        *([parent] if parent else []),
        commit,
        "--",
        policy,
    )
    fields = [f for f in listed.split("\0") if f]
    return [
        (status[0], path)
        for status, path in zip(fields[0::2], fields[1::2], strict=False)
        if CONFIG.policy_group(path, policy) is not None
    ]


def changed_lines(root, commit, parent, path, git_out):
    """`(removed, added)` for PATH, each a list of line numbers counted from
    1: the lines of PARENT's text that COMMIT took out and the lines of its
    own text that it put in, from one `git diff -U0`."""
    shown = git_out(
        root, "diff-tree", "-p", "-U0", "--no-ext-diff", "--no-renames",
        parent, commit, "--", path,
    )  # fmt: skip
    removed, added = [], []
    for first, count, start, kept in HUNK.findall(shown):
        old = 1 if count == "" else int(count)
        new = 1 if kept == "" else int(kept)
        removed += range(int(first), int(first) + old)
        added += range(int(start), int(start) + new)
    return removed, added


def text_at(root, commit, path, git_out):
    """PATH as COMMIT holds it, as `headings` reads it: its lines' marks."""
    return headings(BLOCKS.gfm_lines(git_out(root, "show", f"{commit}:{path}")))


def commit_places(root, commit, policy, git_out):
    """`[(document, heading or None)]` for COMMIT, each once, in the order
    found: the places of the policy root that its change against its first
    parent touched. Raises `RuntimeError`, saying what `git` said, where a
    `git` fails."""
    parent = parent_of(root, commit, git_out)
    found = []
    for status, path in changed_documents(root, commit, parent, policy, git_out):
        if status != "M" or parent is None:
            places = [(path, None)]
        else:
            removed, added = changed_lines(root, commit, parent, path, git_out)
            places = []
            if removed:
                marks = text_at(root, parent, path, git_out)
                places += [(path, heading_of(marks, n)) for n in removed]
            if added:
                marks = text_at(root, commit, path, git_out)
                places += [(path, heading_of(marks, n)) for n in added]
        found += [p for p in places if p not in found]
    return found


def item_commits(root, ref, ids, specs, git_out):
    """`{id: [commit]}` for the work items IDS under SPECS, `<name>/threads`,
    each commit of REF that is no merge and that adds a file inside the work
    item's directory or carries a routing trailer naming it, oldest first. One
    `git log` of REF, whatever the number of work items
    (`no_item_commits.py#log_of`). Raises `RuntimeError`, saying what `git`
    said, where it fails."""
    wanted, held = set(ids), {i: [] for i in ids}
    for (full, _short, rest), paths in NO_ITEM.log_of(git_out, root, ref):
        _date, trailers, _subject = rest.split("\x1f", 2)
        named = {
            line.partition(":")[2].strip()
            for line in trailers.split("\x1e")
            if line.strip()
        }
        named |= {
            path[len(specs) + 1 :].split("/", 1)[0]
            for path in paths
            if path.startswith(specs + "/") and path.count("/") > specs.count("/") + 1
        }
        for i in named & wanted:
            held[i].append(full)
    return {i: list(reversed(held[i])) for i in ids}


def read(root, ref, ids, specs, policy, git_out, merged=None):
    """The `Reading` of the released work items IDS under SPECS: the places
    each one's commits changed in the policy root POLICY. MERGED, `{id:
    (number, merge commit)}`, is given in local mode, and then a work item's
    commit is its pull request's merge commit. Each commit is read once, and
    one whose `git` fails is named in `unread` with what git said, at the
    first work item that holds it, and the others are read."""
    places, unread = {}, []
    try:
        if merged is None:
            commits = item_commits(root, ref, ids, specs, git_out)
        else:
            commits = {i: [merged[i][1]] for i in ids if i in merged}
    except RuntimeError as failed:
        return Reading({}, [(None, f"the commits of {ref} were not read: {failed}")])
    seen = {}
    for work_item_id in ids:
        for commit in commits.get(work_item_id, []):
            if commit not in seen:
                try:
                    seen[commit] = commit_places(root, commit, policy, git_out)
                except RuntimeError as failed:
                    seen[commit] = []
                    unread.append(
                        (work_item_id, f"{commit[:9]} was not read: {failed}")
                    )
            for place in seen[commit]:
                held = places.setdefault(work_item_id, [])
                if place not in held:
                    held.append(place)
    return Reading(places, unread)


# --- the work items of a place, in merge order ------------------------------------


def overlapping(read_text):
    """`same(p, q)`: whether two places can name one text. They do when they
    are one document and one section holds the other, a section's range
    holding its sub-sections, or both have no heading. READ_TEXT(path) is the
    document as it stands, whose headings decide what holds what."""
    held_by = {}

    def lineage(p):
        if p not in held_by:
            text, found = read_text(p[0]), {p[1]}
            marks = headings(BLOCKS.gfm_lines(text)) if text and p[1] else []
            at = [n for n, (_, _, t) in enumerate(marks) if t == p[1]]
            if len(at) == 1:
                level = marks[at[0]][1]
                for _, lv, t in reversed(marks[: at[0]]):
                    if lv < level:
                        found.add(t)
                        level = lv
            held_by[p] = found
        return held_by[p]

    def same(p, q):
        if p[0] != q[0]:
            return False
        if None in (p[1], q[1]):
            return p[1] == q[1]
        return p[1] in lineage(q) or q[1] in lineage(p)

    return same


def group(places, same):
    """`[(places, [id])]` for PLACES, `[(id, [place])]` in merge order.

    Two places are one group where SAME (`overlapping`) says they can name one
    text, and a place joins every group it overlaps, so a group is the history
    of one section. Each group lists its places in the order PLACES hands
    them, and its work items in merge order; the groups come in the order of
    their first place. A work item with places that cannot name one text is
    in two groups."""
    every = []
    for _, held in places:
        for p in held:
            if p not in every:
                every.append(p)
    parent = list(range(len(every)))

    def find(n):
        while parent[n] != n:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n

    for n, p in enumerate(every):
        for m in range(n):
            if same(p, every[m]):
                parent[find(n)] = find(m)
    out = {}
    for n, p in enumerate(every):
        out.setdefault(find(n), ([], []))[0].append(p)
    for work_item_id, held in places:
        for p in held:
            members = out[find(every.index(p))][1]
            if work_item_id not in members:
                members.append(work_item_id)
    return list(out.values())


def order(root, ref, ids, specs):
    """`[(id, commit)]` for IDS in merge order: the first commit reachable from
    REF that adds the id's `frame/design.md` under SPECS, the `/`-joined
    `<name>/threads` of the root in the tree, in `git log --topo-order
    --reverse` order, a directory moved under a new id counting as added
    where it lands. An id with no design is dated by the first such commit
    that adds any file inside its directory, as the others are. An id no
    commit adds a file of comes last, with commit None.
    Raises `lib/gitcmd.py#Exited` where git exits non-zero, since it then
    printed no history to read."""
    r = GITCMD.git(
        root, "log", "-z", "--full-history", "--topo-order",
        "--reverse", "--no-renames", "--diff-filter=A", "--name-only",
        "--format=%x01%H",
        ref, "--", specs,
        check=True,
    )  # fmt: skip
    first, anyfile, seen, commit, design = {}, {}, {}, None, OPTIN.DESIGN
    # `-z` ends each path with a NUL and quotes none, whatever
    # `core.quotePath` says; a commit's field opens with U+0001, which no
    # path under SPECS starts with, and the path that follows it opens with
    # a newline.
    for line in r.stdout.split("\0"):
        line = line.lstrip("\n")
        if line.startswith("\x01"):
            commit = line[1:]
            seen.setdefault(commit, len(seen))
            continue
        parts = line[len(specs) + 1 :].split("/", 1)
        if line.startswith(specs + "/") and len(parts) == 2:
            anyfile.setdefault(parts[0], commit)
            if parts[1] == design:
                first.setdefault(parts[0], commit)
    dated = [(i, first.get(i, anyfile.get(i))) for i in ids]
    return sorted(dated, key=lambda pair: seen.get(pair[1], len(seen)))


def merge_order(root, ref, pairs):
    """PAIRS, `[(id, commit)]`, sorted by each commit's place in `git rev-list
    --topo-order --reverse REF`: the merge order of local-mode designs, which
    no commit adds, read from their pull requests' merge commits. A pair
    whose commit REF does not reach comes last, in the order handed. Raises
    `lib/gitcmd.py#Exited` where git exits non-zero, as `order` does."""
    r = GITCMD.git(root, "rev-list", "--topo-order", "--reverse", ref, check=True)
    place = {commit: n for n, commit in enumerate(r.stdout.split())}
    return sorted(pairs, key=lambda pair: place.get(pair[1], len(place)))


def _ancestor(root, a, b):
    return a != b and GITCMD.is_ancestor(root, a, b)


def unordered(root, commits):
    """`[(a, b)]` for the ids of COMMITS, `[(id, commit)]` in merge order,
    whose commits no ancestry orders: commits on two branches, or a commit
    None, which `order` hands an id no commit adds a file of. The commits are
    the ones that add each design, or a design-less work item's first file, or
    in local mode the pull request's merge commit."""
    out = []
    for n, (a, ca) in enumerate(commits):
        for b, cb in commits[n + 1 :]:
            if a == b:
                continue
            if None in (ca, cb) or not (
                ca == cb or _ancestor(root, ca, cb) or _ancestor(root, cb, ca)
            ):
                out.append((a, b))
    return out
