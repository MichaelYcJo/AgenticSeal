#!/usr/bin/env python3
"""PreToolUse on `AskUserQuestion`: put the rule that a run stops for no
decision about its branch's content in front of the orchestrator at the
moment it asks.

`docs/running/the-run.md` *The run* says that after the batch asked before
the first edit no decision about the branch's content stops a run, unless
the person chose at the outset, under `manual`, a run that may stop to ask,
which writes `Automation` `no`. #1608's run read the rule of that section
when it wrote `routing.md` and still put two questions to a person who was
not there, so the rule is shown where the question is made rather than
recalled from half an hour earlier.

The worktree's reading reads four things exactly and nothing else:

- the work items of the worktree the call is made from, as
  `lib/routing.py#own_declarations` gives them, and of those the ones whose
  `Automation` row does not read `no`: a `yes`, an absent row and a row
  `lib/routing.py#parse` cannot read alike, since only a person's `no`
  chose a run that may stop to ask;
- of those, each one's `inspection.md`, where it stands, as
  `skills/code-review/scripts/pr_body.py#cleared_at_head` reads it: a work
  item cleared at HEAD has ended its run, since a run ends at the
  inspector's hand-back (`skills/verify/orchestration.md` *Measure the run,
  and feed the flow log*), and is dropped. The base it is read against is
  the one `lib/merged_base.py#second_parent` gives, the second parent of the
  newest merge on HEAD's first-parent line, where the base stood when it was
  merged in, so a clean merge of a moved base after the verdict does not
  read as following it; with no merge there, it is the inspection's own
  base. A run resumed after its verdict commits
  outside the closing records, and its work item is read again from that
  commit; a merge after the verdict whose resolution changed a path outside
  them, or cannot be read, leaves the work item read in the same way;
- the question list of the call's input, `tool_input["questions"]`, each
  question an object holding a string `question`;
- in each question's text, `MARKER` in its one spelling, followed on the
  same line by a character that is not blank.

**A second reading holds the session that orchestrates a run from another
worktree.** The first, above, is the worktree's reading, and it answers for
the worktree the call is made from alone: a session on `main` that opens a
new request is refused nothing for another session's run (#1690). A session
that orchestrates a run under the routing answer `agentic` works from a
worktree whose branch names no work item, so the worktree's reading never
holds it, and its late questions went to a person who was not there (#1905).
The session's reading holds it, and reads three more things exactly:

- the session's mark, `lib/session_mark.py#marked` of the payload's
  `session_id` under the clone's common git directory, which
  `hooks/spawn-marks-orchestrator.py` writes when the session spawns one of
  the plugin's agents, which a run does after its batch. A session that has
  spawned none is refused nothing for another worktree's run, and a
  session that continues a run is held from its first spawn;
- each other worktree of the clone, as `lib/worktree_runs.py#other_runs`
  lists them, a work item of it read as the worktree's reading reads its
  own, from the branch checked out there and against that worktree's HEAD;
- of those, only a work item whose `routing.md` holds the line
  `ANSWER` once, as `lib/routing.py#orchestrator_lines` reads it, which is
  how the orchestrator says it chose the rows under `agentic`. A line that
  opens with `Answered`, holds `orchestrator` in any case and is not that
  line is named in the refusal as not read, and decides nothing.

A call made where the checked-out work item reads `Automation` `no` with its
run not ended is refused on neither reading, since the person chose there a
run that may stop to ask. Where the mark cannot be read, git does not list
the worktrees, a listed worktree cannot be read or `lib/session_mark.py` or
`lib/worktree_runs.py` is absent or raises, the session's reading gives no
work item for what it could not read and the worktree's reading decides as
before. The reading starts one `git worktree list` and, for each other
worktree, the commands the worktree's reading starts for its own. A mark
stays after its session ends and nothing prunes it: it refuses nothing
where no such work item stands.

Where such a work item stands on either reading and any question of the call
does not hold that form, it prints a `PreToolUse` deny object whose reason holds the
paragraph, read from the plugin root, those work items with their
branches, which work item the call answers for and what
ends the refusal, the header of each question that does not state why, and the form
that lets the call through. Each question is its own stop, so one reason
does not carry another. A question that holds `MARKER` with its case
changed is named in the reason as a line this hook did not read; no other
spelling is read or named. Whether the stated reason is true, and whether
the question is one that goes to a person, is not this hook's to judge:
the person reads the reason in the question. A question the person asked
for during the run, and one made in a worktree still on the branch of a
run that ended without a cleared inspection, go through the same way: the
reason after `MARKER` says so.

Where the paragraph cannot be read from the plugin root, the reason names
`DOC` *The run* and `LEAD` in its place, so a rewrite that drops the lead
still refuses with a coordinate.

**It fails toward letting the call through.** A payload that is not a JSON
object, a `cwd` that is not a string, a question list of another shape, a
git that does not start or exits non-zero, and a repository with no root
each print nothing, and so does anything that raises, `lib/gitcmd.py#Failed`
among them: the `__main__` block turns every raise into exit 0. An absent or
unreadable `Automation` row is not among them: it refuses as a `yes` does,
because it records no person's choice of a run that may stop to ask. Nor
is a reading of `inspection.md` that fails: where `PR_BODY`, `MERGED_BASE` or
a module either loads is absent or raises, or a git command of the reading
does not start, the work item counts as not ended and the hook refuses as it
did before it read inspections, since the reading only takes refusals away
and a fact not read takes none. A git command of the reading that exits
non-zero, such as the `rev-list` of the commits after the cleared one or a
`diff-tree` of one of them, is not a fact read either: `cleared_at_head`
answers not cleared there, so the work item is kept, and the hook's code
reads nothing more. That reading's wrong allows are a question in
the window after a clean verdict and before the run's next commit, one after a
merge of a branch other than the base, and one after a merge whose conflict a
merge driver or a `merge.*` setting of this machine resolved, which this
machine's git reads as no change and the pull request's check, on a git
without them, reads as lapsing the inspection. A wrong allow costs one question that
should have waited; a wrong deny under a hook that fires on every call
would be an outage. The hook writes nothing, reaches no network, and
starts one `git rev-parse` per call for the worktree's reading, plus the
one `lib/optin.py#home_at` asks from a linked worktree. The session's
reading starts, on every call whether or not the session is marked, the
`rev-parse --show-toplevel` of `lib/optin.py#repo_root` and, from a linked
worktree, the `rev-parse --git-common-dir` of `git_common_dir`; for a
marked session it starts one `git worktree list` more and reads each other
worktree as the worktree's reading reads its own. For each kept work
item whose `inspection.md` stands, it also starts one `git rev-list` for
the newest merge and the commands `cleared_at_head` starts: a `rev-parse`
of the base and of the cleared commit, an ancestry check, a `rev-list` of
the commits after it with their parents, one `diff-tree` per such commit
that is no merge, and, for each merge among them, the `rev-list` of its
parents and the `git show --remerge-diff` that
`lib/merge_resolution.py#read` starts. Its command
in `hooks/hooks.json` ends with ` || exit 0`, so the command exits 0 whatever
happens, a file its interpreter cannot load among them.
"""

import json
import os
import re
import sys

LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lib")

# The plugin root this file stands in, read where `CLAUDE_PLUGIN_ROOT` is not
# set: the harness sets it, and a hand run may not.
OWN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# The form a question states why it goes to a person in: this text,
# in this one spelling, then a reason on the same line. This is its one home:
# a document that states the form cites `hooks/ask-under-automation.py#MARKER`.
MARKER = "No default:"

# The opening of the first line of the paragraph the reason carries, under
# `DOC`. It locates the paragraph and is no copy of its text.
LEAD = "**After the batch asked before the first edit, no decision about the"

# The document the paragraph stands in, `/`-joined, and its section.
DOC = "docs/running/the-run.md"
SECTION = "The run"

# The reader of a work item's `inspection.md`, `/`-joined under the plugin
# root, whose `cleared_at_head` tells a run that has ended.
PR_BODY = "skills/code-review/scripts/pr_body.py"

# The module that gives the base a cleared inspection is read against,
# `/`-joined under the plugin root: the second parent of the newest merge on
# HEAD's first-parent line.
MERGED_BASE = "lib/merged_base.py"

# The line a work item's `routing.md` holds once where the orchestrator
# answered it, as `lib/routing.py#ANSWERED` reads it, spelt for a person.
ANSWER = "Answered <date> by the orchestrator, before the first edit."

# The marker followed, on its line, by a character that is not blank.
STATED = re.compile(re.escape(MARKER) + r"[^\S\r\n]*[^\s]")

# The marker in any case, so a spelling other than `MARKER` can be named.
NEAR = re.compile(re.escape(MARKER), re.IGNORECASE)


def _paragraph(root):
    """The paragraph of `DOC` under ROOT whose first line opens with `LEAD`,
    its lines as the document holds them, or "" where it cannot be read."""
    try:
        with open(os.path.join(root, *DOC.split("/")), encoding="utf-8") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeDecodeError):
        return ""
    for at, line in enumerate(lines):
        if line.startswith(LEAD):
            end = at
            while end < len(lines) and lines[end].strip():
                end += 1
            return "\n".join(lines[at:end])
    return ""


def _questions(tool_input):
    """The question objects of TOOL_INPUT, or None where it is not a
    non-empty list of objects each holding a string `question`."""
    found = tool_input.get("questions") if isinstance(tool_input, dict) else None
    if not isinstance(found, list) or not found:
        return None
    for one in found:
        if not isinstance(one, dict) or not isinstance(one.get("question"), str):
            return None
    return found


def _label(one):
    """The question's `header` in double quotes, or its `question` text
    where the header is missing, empty or not a string."""
    header = one.get("header")
    return (
        '"' + (header if isinstance(header, str) and header else one["question"]) + '"'
    )


def _reason(paragraph, items, unstated, others=(), unread=()):
    """The refusal's text: the rule, the work items whose `Automation` row
    does not read `no`, which work item the call answers for and what ends
    the refusal, the questions that do not state why they go to a person,
    the form, and each spelling of the marker this hook did not read.

    ITEMS are the work items of the worktree's reading, `(name, branch)`.
    OTHERS are those of the session's reading, `(name, branch, worktree)`,
    and UNREAD the lines of `lib/worktree_runs.py#other_runs`, `(name,
    worktree, line)`, named as not read. Where OTHERS is empty the text is
    the worktree's reading's alone."""
    rule = paragraph or (
        "Read the paragraph of `" + DOC + "` *" + SECTION + "* that opens with: " + LEAD
    )
    named = ", ".join(_label(one) for one in unstated)
    if others:
        head = (
            "This AskUserQuestion call is refused by the plugin's PreToolUse hook, "
            "hooks/ask-under-automation.py, because this session has spawned "
            "one of the plugin's agents, which a run does after its batch, and "
            "a work item of this clone whose run the orchestrator answered "
            "does not read `Automation` `no` and has not ended. The rule, from `"
            + DOC
            + "` *"
            + SECTION
            + "*:"
        )
        held = []
        if items:
            held.append(
                "Checked out where this call is made: "
                + "; ".join(name + " on branch " + branch for name, branch in items)
                + "."
            )
        held.append(
            "Run by the orchestrator, checked out in another worktree of this clone: "
            + "; ".join(
                name + " on branch " + branch + " in " + where
                for name, branch, where in others
            )
            + ". A work item counts there where its `routing.md` holds the "
            "line `" + ANSWER + "` once, its `Automation` row does not read "
            "`no` and its `inspection.md` is not cleared at that worktree's HEAD. "
            "The refusal ends where that work item's `inspection.md` is cleared "
            "at that worktree's HEAD, or where that worktree checks out "
            "another branch or is removed."
        )
        for name, where, line in unread:
            held.append(
                "Not read: the line `"
                + line
                + "` of "
                + name
                + " in "
                + where
                + " opens with `Answered` and names the orchestrator, and is "
                "not the line this hook reads, `" + ANSWER + "`."
            )
        reasons = (
            "such as that the person asked for it during the run, that the "
            "call opens the batch of another request this session takes, or "
            "that the run of the work item named above has ended."
        )
    else:
        head = (
            "This AskUserQuestion call is refused by the plugin's PreToolUse hook, "
            "hooks/ask-under-automation.py, because the work item checked out "
            "where this call is made does not read `Automation` `no`. The rule, "
            "from `" + DOC + "` *" + SECTION + "*:"
        )
        held = [
            "Work items whose `Automation` row does not read `no`: "
            + "; ".join(name + " on branch " + branch for name, branch in items)
            + ". A call answers for the work item whose branch is checked out in "
            "the worktree it is made from, and, for a session that has spawned "
            "one of the plugin's agents, for a work item of another worktree of "
            "this clone whose `routing.md` the orchestrator answered. A work "
            "item whose `inspection.md` is cleared at HEAD is not read here, "
            "since its run has ended. Where a run ended without such an "
            "inspection, checking out another branch in that worktree ends this "
            "refusal, and that work item's records take nothing from this call."
        ]
        reasons = (
            "such as that the person asked for it during the run, or that the "
            "run of the work item named above has ended."
        )
    parts = [
        head,
        rule,
        *held,
        "The questions that do not state why they go to a person: "
        + named
        + ". Where the tree or the frame/questions.md of the work item this "
        "session runs answers a question, proceed on its default and record "
        "it as that paragraph says. A question that goes to a person states "
        "why in its own text: `"
        + MARKER
        + "` and the reason, on the same line, "
        + reasons
        + " A call whose every question does so goes through.",
    ]
    for one in unstated:
        for spelt in sorted({m.group(0) for m in NEAR.finditer(one["question"])}):
            if spelt != MARKER:
                parts.append(
                    "Question "
                    + _label(one)
                    + " holds `"
                    + spelt
                    + "`, which this hook does not read: it reads `"
                    + MARKER
                    + "` in that one spelling."
                )
    return "\n\n".join(parts)


def _ended(item, cwd, routing):
    """Whether the run of the work item whose directory is ITEM has ended:
    its `inspection.md` stands and `PR_BODY`'s `cleared_at_head` reads it
    cleared at HEAD of the worktree CWD stands in, against the base
    `MERGED_BASE`'s `second_parent` gives, the commit the base stood at when
    it was merged in, and against the inspection's own base where it gives
    none. ROUTING is the hook's `lib/routing.py`.

    False where the file does not stand, and where `PR_BODY`, `MERGED_BASE`
    or a module either loads is absent or raises, or git does not start: a
    fact that was not read ends no run, so the work item stays read and the
    hook refuses as it did before the reading. What a git command of `cleared_at_head` that
    exits non-zero answers is that function's own reading."""
    if not os.path.isfile(os.path.join(item, routing.optin.INSPECTION)):
        return False
    try:
        import sibling

        with sibling.going_on():
            reader = sibling.load(PR_BODY)
            merged = sibling.load(MERGED_BASE)
        cleared, _note = reader.cleared_at_head(item, cwd, merged.second_parent(cwd))
        return cleared
    except (Exception, SystemExit):
        return False


def _others(payload, routing):
    """`(runs, unread)` of the session's reading, as
    `lib/worktree_runs.py#other_runs` gives them, or two empty lists: where
    the payload's session is not marked for the clone, where a work item
    checked out where the call is made reads `Automation` `no` with its run
    not ended, since the person chose there a run that may stop to ask, and
    where anything of the reading fails, `session_mark` or `worktree_runs`
    absent among it, so the worktree's reading decides alone."""
    cwd = payload["cwd"]
    try:
        import session_mark
        import worktree_runs

        common = routing.optin.git_common_dir(routing.optin.repo_root(cwd))
        if not session_mark.marked(common, payload.get("session_id")):
            return [], []
        for path, parsed in routing.own_declarations(cwd):
            if parsed["automation"] == routing.AUTOMATION_NO and not _ended(
                os.path.dirname(path), cwd, routing
            ):
                return [], []
        return worktree_runs.other_runs(
            cwd, lambda item, where: _ended(item, where, routing)
        )
    except (Exception, SystemExit):
        return [], []


def main():
    """Print the deny object for the payload on stdin where it refuses, and
    nothing otherwise. A payload that is not a JSON object raises here, and
    the `__main__` block turns every raise into exit 0."""
    sys.path.insert(0, LIB)
    import routing

    payload = json.load(sys.stdin)
    kept = [
        (path, parsed["branch"])
        for path, parsed in routing.own_declarations(payload["cwd"])
        if parsed["automation"] != routing.AUTOMATION_NO
    ]
    items = [
        (os.path.basename(os.path.dirname(path)), branch)
        for path, branch in kept
        if not _ended(os.path.dirname(path), payload["cwd"], routing)
    ]
    others, unread = _others(payload, routing)
    if not items and not others:
        return
    questions = _questions(payload.get("tool_input"))
    if questions is None:
        return
    unstated = [one for one in questions if not STATED.search(one["question"])]
    if not unstated:
        return
    root = os.environ.get("CLAUDE_PLUGIN_ROOT") or OWN_ROOT
    said = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": _reason(
                _paragraph(root), items, unstated, others, unread
            ),
        }
    }
    sys.stdout.write(json.dumps(said) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    # A console that cannot encode what this prints kills it with stdout
    # empty, which is how a hook says "nothing to see here". `lib/console.py`
    # owns the reasoning and the three decisions behind these lines. They are
    # its loop rather than its `to_utf8()`, because they run before `lib/` is
    # imported, which this script survives the absence of.
    for _name, _errors in (
        ("stdin", "replace"),
        ("stdout", "replace"),
        ("stderr", "backslashreplace"),
    ):
        _stream = getattr(sys, _name, None)
        if hasattr(_stream, "reconfigure"):
            _stream.reconfigure(encoding="utf-8", errors=_errors)
    try:
        main()
    except BaseException:
        pass
    sys.exit(0)
