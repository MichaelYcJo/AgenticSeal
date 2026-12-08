"""`hooks/ask-under-automation.py`: while the work item checked out in the
worktree a call is made from does not read `Automation` `no`, an
`AskUserQuestion` call is refused unless each of its questions states why it
goes to a person. A work item whose `inspection.md` is cleared at HEAD, as
`skills/code-review/scripts/pr_body.py#cleared_at_head` reads it against
the second parent of the newest merge on HEAD's first-parent line, has
ended its run and is not read (#1672); `tests/skills/test_pr_body.py`
holds the cases of that reader's other answers.

The hook prints a `PreToolUse` deny object or nothing, and exits 0 on every
path (#1608). The cases run the hook's command as `hooks/hooks.json` spells
it, through `tests/hooks/test_core_start.py#start`: its `python3` half with
this interpreter in place of `python3` and `${CLAUDE_PLUGIN_ROOT}` filled
in. Which work items a call answers for is `tests/lib/test_routing.py`'s
`Test_own_declarations`, and the registration is held by
`tests/behaviour/test_chain_hooks_hardening.py`.
"""

import json
import os
import shutil

import pytest
from conftest import (
    ROOT,
    census_case,
    declare_automation,
    git,
    git_out,
    git_repo,
    iadd_block,
    load,
)
from test_core_start import start

TARGET = "hooks/ask-under-automation.py"

hook = load(TARGET, "agentic_ask_under_automation")

EVENT = "PreToolUse"
ITEM = "1780000000-a-work-item"
BRANCH = "feature/x"

# The document the hook reads the rule from, and its section, which the
# refusal names where the paragraph cannot be read.
DOC = "docs/running/the-run.md"

# The verdict lines of an `inspection.md` block, as `lib/fields.py` reads them.
CLEARED = "Verdict: cleared"
WITHHELD = "Verdict: withheld reason: a claim does not hold"


def paragraph(root=ROOT):
    """The lines of `DOC` under ROOT from the one opening with `hook.LEAD`
    to the blank line after it, as the tree's own document holds them."""
    with open(os.path.join(root, *DOC.split("/")), encoding="utf-8") as f:
        lines = f.read().split("\n")
    (at,) = [i for i, line in enumerate(lines) if line.startswith(hook.LEAD)]
    end = lines.index("", at)
    return lines[at:end]


def declared(where, answer="yes", branch=BRANCH):
    """A repository at WHERE on `feature/x`, whose root holds `ITEM`'s
    `routing.md` naming BRANCH, its `Automation` row reading ANSWER, or no
    such row where ANSWER is None."""
    repo = git_repo(where)
    git(repo, "checkout", "-q", "-b", BRANCH)
    declare_automation(repo / "agentory", answer, branch, ITEM)
    return repo


def inspected(repo, *verdicts):
    """REPO's tree committed as the build on `feature/x`, then `ITEM`'s
    `inspection.md` holding one block per verdict of VERDICTS, each naming
    that commit against the commit the branch forked from, committed after
    it as the orchestrator commits the inspector's verdict; the fork
    commit."""
    fork = git_out(repo, "rev-parse", "HEAD")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "the build")
    target = git_out(repo, "rev-parse", "HEAD")
    blocks = "".join(
        "\n" + iadd_block(f"target: {target} against {fork}", verdict)
        for verdict in verdicts or (CLEARED,)
    )
    item = repo / "agentory" / "threads" / ITEM
    (item / "inspection.md").write_text(
        f"# Inspection: {ITEM}\n{blocks}", encoding="utf-8"
    )
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "the inspection")
    return fork


def question(text, header="Scope"):
    """One question in the shape an `AskUserQuestion` call's input holds."""
    options = [
        {"label": "a", "description": "one"},
        {"label": "b", "description": "two"},
    ]
    return {
        "question": text,
        "header": header,
        "multiSelect": False,
        "options": options,
    }


def asked(cwd, *questions):
    """The `PreToolUse` payload of an `AskUserQuestion` call from CWD."""
    return json.dumps(
        {
            "cwd": str(cwd),
            "hook_event_name": EVENT,
            "tool_name": "AskUserQuestion",
            "tool_input": {"questions": list(questions)},
        }
    )


def run(body, root=None):
    """The hook's stdout for BODY, `CLAUDE_PLUGIN_ROOT` at ROOT or unset."""
    return start(body, root=root, event=EVENT)


def refused(out):
    """The reason of the deny object OUT holds whole, and nothing else."""
    said = json.loads(out)
    assert list(said) == ["hookSpecificOutput"], said
    held = said["hookSpecificOutput"]
    assert held["hookEventName"] == EVENT, held
    assert held["permissionDecision"] == "deny", held
    assert sorted(held) == [
        "hookEventName",
        "permissionDecision",
        "permissionDecisionReason",
    ], held
    return held["permissionDecisionReason"]


class Test_main:
    """The pairs differ by the payload's questions, or by the tree the
    fixture builds: whether the work item checked out where the call is made
    reads `no`, whether its `inspection.md` is cleared at HEAD, and which
    plugin root holds the rule or the reader of the inspection."""

    def test_refuses_a_question_under_automation_yes_with_the_rule(self, tmp_path):
        """S1, and S1 of #1681. The reason holds the paragraph of `DOC`
        *The run* from its first line to its last, read from the plugin root
        the hook stands in, says the work item does not read `Automation`
        `no`, and names the work item and its branch, which work item the
        call answers for, that a work item cleared at HEAD is not read, what
        ends the refusal where a run ended without such an inspection, and
        that a question the person asked for during the run, or one made
        where that run has ended, states so after the marker. The sentence
        on a cleared work item is #1672's, seen red against the reason as
        #1681 left it."""
        repo = declared(tmp_path / "repo")
        reason = refused(run(asked(repo, question("Which scope?"))))
        lines = paragraph()
        assert lines[0] in reason and lines[-1] in reason, reason
        assert ITEM + " on branch " + BRANCH in reason, reason
        opened = (
            "A call answers for the work item whose branch is checked out in "
            "the worktree it is made from, and for no other worktree's."
        )
        ends = (
            "A work item whose `inspection.md` is cleared at HEAD is not read "
            "here, since its run has ended. Where a run ended without such an "
            "inspection, checking out another branch in that worktree ends "
            "this refusal, and that work item's records take nothing from "
            "this call."
        )
        refused_for = (
            "because the work item checked out where this call is made does "
            "not read `Automation` `no`."
        )
        states = (
            "A question that goes to a person states why in its own text: "
            "`No default:` and the reason, on the same line, such as that "
            "the person asked for it during the run, or that the run of the "
            "work item named above has ended."
        )
        assert opened in reason, reason
        assert ends in reason, reason
        assert refused_for in reason, reason
        assert states in reason, reason
        assert '"Scope"' in reason, reason

    @pytest.mark.parametrize("answer", [None, "maybe"], ids=["absent", "unreadable"])
    def test_refuses_where_the_row_is_absent_or_unreadable(self, tmp_path, answer):
        """S2 of #1681. A `routing.md` that holds no `Automation` row, or a
        row `lib/routing.py#parse` cannot read, records no run that may stop
        to ask, so the call is refused as under `yes`, naming the work item
        and its branch."""
        repo = declared(tmp_path / "repo", answer=answer)
        # The absent member holds no row at all, so it does not collapse
        # into the unreadable one.
        text = (repo / "agentory" / "threads" / ITEM / "routing.md").read_text(
            encoding="utf-8"
        )
        assert ("| Automation |" in text) == (answer is not None), text
        out = run(asked(repo, question("Which scope?")))
        assert out, "the hook let the call through"
        reason = refused(out)
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_accepts_a_call_from_a_worktree_another_runs_automation_from(
        self, tmp_path
    ):
        """S1 of #1690. A linked worktree on BRANCH holds a declaration that
        reads `yes`, and the call comes from the main checkout on another
        branch: that run is another session's, so the call goes through. The
        same call from the linked worktree is refused, naming the item."""
        repo = git_repo(tmp_path / "repo")
        linked = tmp_path / "linked"
        git(repo, "worktree", "add", "-q", "-b", BRANCH, str(linked))
        declare_automation(linked / "agentory", "yes", BRANCH, ITEM)
        assert run(asked(repo, question("Which scope?"))) == ""
        reason = refused(run(asked(linked, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_accepts_a_call_where_head_holds_a_cleared_inspection(self, tmp_path):
        """S1 of #1672. The checked-out work item reads `yes` and its
        `inspection.md` reads `cleared` at a commit only the closing records
        follow, so its run has ended and the call goes through. Seen red
        against the hook as #1681 left it, which refused it."""
        repo = declared(tmp_path / "repo")
        inspected(repo)
        assert run(asked(repo, question("Which scope?"))) == ""

    def test_accepts_a_call_where_the_first_parts_files_follow_the_cleared_one(
        self, tmp_path
    ):
        """#1888, S15. `pr.md` and a `pr.<lang>.md` committed after the cleared
        inspection are closing records, so the run has ended and the call goes
        through. Seen red with the two files outside the closing records,
        where the call was refused."""
        repo = declared(tmp_path / "repo")
        inspected(repo)
        item = repo / "agentory" / "threads" / ITEM
        (item / "pr.md").write_text("Closes #1\n", encoding="utf-8")
        (item / "pr.ko.md").write_text("Closes #1\n", encoding="utf-8")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "the body's first part")
        assert run(asked(repo, question("Which scope?"))) == ""

    def test_refuses_where_a_commit_after_the_cleared_one_touches_the_work(
        self, tmp_path
    ):
        """S2 of #1672. A commit after the cleared one touches a path outside
        the closing records, so the inspection has lapsed, the run goes on,
        and the call is refused, naming the work item."""
        repo = declared(tmp_path / "repo")
        inspected(repo)
        (repo / "f.txt").write_text("two\n", encoding="utf-8")
        git(repo, "commit", "-qam", "a fix after the verdict")
        reason = refused(run(asked(repo, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_accepts_where_a_clean_merge_of_a_moved_base_follows_the_verdict(
        self, tmp_path
    ):
        """S3 of #1672. After the verdict, the base gains a commit outside
        the records and is merged in cleanly. The inspection is read against
        the merge's second parent, where the base stood when it was merged,
        so the base's commit does not read as following the cleared one and
        the call goes through. Seen red against the hook as #1681 left it."""
        repo = declared(tmp_path / "repo")
        fork = inspected(repo)
        git(repo, "switch", "-q", "-c", "base", fork)
        (repo / "g.txt").write_text("the base moved\n", encoding="utf-8")
        git(repo, "add", "g.txt")
        git(repo, "commit", "-qm", "the base moves")
        git(repo, "switch", "-q", BRANCH)
        git(repo, "merge", "-q", "--no-edit", "base")
        assert run(asked(repo, question("Which scope?"))) == ""

    def test_refuses_where_a_git_command_of_the_reading_exits_non_zero(self, tmp_path):
        """#1885, S6, on the real path: a commit after the cleared one whose
        tree object is gone makes `git diff-tree` exit 128, so whether the
        inspection has lapsed is not read, the work item is kept and the call
        is refused, naming it. Seen red against the reading before #1885, where
        `follows` read no path and the call went through."""
        repo = declared(tmp_path / "repo")
        inspected(repo)
        (repo / "f.txt").write_text("two\n", encoding="utf-8")
        git(repo, "commit", "-qam", "a fix nobody read")
        tree = git_out(repo, "rev-parse", "HEAD^{tree}")
        gone = repo / ".git" / "objects" / tree[:2] / tree[2:]
        gone.chmod(0o644)
        gone.unlink()
        reason = refused(run(asked(repo, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_refuses_where_a_merge_resolved_by_hand_follows_the_verdict(self, tmp_path):
        """#1709, S7. After the verdict, the base changes `f.txt`, which the
        branch changed too, and the branch merges it with the conflict
        resolved by hand. `cleared_at_head` reads that merge as the
        inspection arm does, so the inspection has lapsed, the run goes on,
        and the call is refused, naming the work item. Seen red against the
        hook as #1672 left it, where the call went through."""
        repo = declared(tmp_path / "repo")
        (repo / "f.txt").write_text("the branch's\n", encoding="utf-8")
        fork = inspected(repo)
        git(repo, "switch", "-q", "-c", "base", fork)
        (repo / "f.txt").write_text("the base's\n", encoding="utf-8")
        git(repo, "commit", "-qam", "the base moves")
        git(repo, "switch", "-q", BRANCH)
        assert git(repo, "merge", "-q", "base", check=False).returncode == 1
        (repo / "f.txt").write_text("resolved by hand\n", encoding="utf-8")
        git(repo, "commit", "-qam", "merge the base, resolved by hand")
        reason = refused(run(asked(repo, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_refuses_where_the_newest_verdict_is_withheld(self, tmp_path):
        """S4 of #1672. The newest verdict block reads `withheld` after one
        that read `cleared`, so the run goes on and the call is refused."""
        repo = declared(tmp_path / "repo")
        inspected(repo, CLEARED, WITHHELD)
        reason = refused(run(asked(repo, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_accepts_where_the_row_is_absent_and_the_inspection_cleared(self, tmp_path):
        """S5 of #1672. A `routing.md` with no `Automation` row is kept as a
        `yes` is, and its cleared inspection ends its run the same way, so
        the call goes through. Seen red against the hook as #1681 left it."""
        repo = declared(tmp_path / "repo", answer=None)
        inspected(repo)
        assert run(asked(repo, question("Which scope?"))) == ""

    def test_refuses_where_the_plugin_holds_no_reader_of_the_inspection(self, tmp_path):
        """S6 of #1672. A copy of the plugin holding `hooks/` and `lib/` and
        no `skills/code-review/scripts/pr_body.py` cannot read the
        inspection, and a fact not read ends no run: the copy's hook refuses
        S1's call as it did before #1672, and writes nothing to stderr
        (`start` asserts it)."""
        copy = tmp_path / "plugin"
        for part in ("hooks", "lib"):
            shutil.copytree(
                os.path.join(ROOT, part),
                copy / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        repo = declared(tmp_path / "repo")
        inspected(repo)
        assert run(asked(repo, question("Which scope?"))) == ""
        out = start(asked(repo, question("Which scope?")), where=copy, event=EVENT)
        reason = refused(out)
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_refuses_where_the_plugin_holds_no_merged_base_module(self, tmp_path):
        """S9 of #1856. A copy of the plugin whose `lib/merged_base.py`
        stands but gives the hook no base to read (it holds no
        `second_parent`) leaves the reader of the inspection loading, since
        `pr_body.py` and `run_path.py` only load the module. The hook's own
        read of the base then fails, a fact not read ends no run, and the
        copy's hook refuses the call that the whole copy lets through,
        writing nothing to stderr (`start` asserts it). Seen red against the
        hook as `05fbaf2ca` has it, which took its base from a command of
        its own, and with the hook's load of the module dropped and `None`
        passed as the base. Taking the file out of the copy is no such case:
        `pr_body.py` then fails to load and the guard refuses whatever the
        hook does."""
        copy = tmp_path / "plugin"
        for part in ("hooks", "lib", "skills"):
            shutil.copytree(
                os.path.join(ROOT, part),
                copy / part,
                ignore=shutil.ignore_patterns("__pycache__"),
            )
        repo = declared(tmp_path / "repo")
        inspected(repo)
        body = asked(repo, question("Which scope?"))
        assert start(body, where=copy, event=EVENT) == ""
        (copy / "lib" / "merged_base.py").write_text(
            '"""A module that gives no base."""\n', encoding="utf-8"
        )
        reason = refused(start(body, where=copy, event=EVENT))
        assert ITEM + " on branch " + BRANCH in reason, reason

    def test_accepts_a_call_whose_every_question_states_why(self, tmp_path):
        """S2. Each question holds `No default:` and a reason on its line,
        so the call goes through."""
        repo = declared(tmp_path / "repo")
        body = asked(
            repo,
            question("Ship it? No default: it reaches the owner's account.", "Ship"),
            question("Which key?\nNo default: the key is the owner's.", "Key"),
        )
        assert run(body) == ""

    def test_refuses_a_call_one_of_whose_questions_does_not_state_why(self, tmp_path):
        """S3. Each question is its own stop, so one stated reason does not
        carry another; the reason names the header of the one that does not,
        and of no other."""
        repo = declared(tmp_path / "repo")
        body = asked(
            repo,
            question("Ship it? No default: it reaches the owner's account.", "Ship"),
            question("Which name?", "Naming"),
        )
        reason = refused(run(body))
        assert '"Naming"' in reason and '"Ship"' not in reason, reason

    def test_refuses_a_marker_with_nothing_after_it_on_its_line(self, tmp_path):
        """A marker with no reason after it on its line states nothing."""
        repo = declared(tmp_path / "repo")
        body = asked(repo, question("Which name? No default:\nthe owner's.", "Name"))
        assert '"Name"' in refused(run(body))

    def test_refuses_a_marker_in_another_case_and_names_it_as_not_read(self, tmp_path):
        """S4. `no default: x` is not the form, so the call is refused, and
        the reason says the hook did not read that spelling."""
        repo = declared(tmp_path / "repo")
        reason = refused(run(asked(repo, question("Which? no default: x", "Near"))))
        assert '"Near" holds `no default:`, which this hook does not read' in reason

    def test_accepts_a_tree_where_the_checked_out_work_item_reads_no(self, tmp_path):
        """S5, and S5 of #1681. A `no` on the checked-out branch, which the
        person writes by unchecking box 1 under `manual`, lets the call
        through; so do a `yes` for a branch the calling worktree has not
        checked out, a repository with no root and a directory outside
        git."""
        plain = git_repo(tmp_path / "plain")
        outside = tmp_path / "outside"
        outside.mkdir()
        for cwd in (
            declared(tmp_path / "no", answer="no"),
            declared(tmp_path / "released", branch="feature/released"),
            plain,
            outside,
        ):
            assert run(asked(cwd, question("Which scope?"))) == "", cwd

    def test_accepts_a_payload_that_is_not_json_and_prints_nothing(self, tmp_path):
        """S7. A payload that is not a JSON object, under S1's repository,
        prints nothing, writes nothing to stderr and exits 0 (`start`
        asserts the last two)."""
        repo = declared(tmp_path / "repo")
        for body in ("not json", "[1]", json.dumps({"cwd": 7})):
            assert run(body) == "", body
        assert run(asked(repo, question("Which scope?"))) != ""

    def test_accepts_a_payload_with_no_question_list_and_prints_nothing(self, tmp_path):
        """S7. An input with no question list, an empty one, or a question
        with no string `question`, under S1's repository, prints nothing,
        writes nothing to stderr and exits 0."""
        repo = declared(tmp_path / "repo")
        for tool_input in ({}, {"questions": []}, {"questions": [{"header": "x"}]}):
            body = json.dumps({"cwd": str(repo), "tool_input": tool_input})
            assert run(body) == "", tool_input

    def test_refuses_with_the_coordinate_where_the_paragraph_is_gone(self, tmp_path):
        """S9. Under a plugin root whose `DOC` lacks the paragraph, the
        reason names the document, its section and the paragraph's lead in
        the paragraph's place."""
        root = tmp_path / "plugin"
        (root / "docs" / "running").mkdir(parents=True)
        (root / "docs" / "running" / "the-run.md").write_text(
            "# The run\n\nAnother paragraph.\n", encoding="utf-8"
        )
        repo = declared(tmp_path / "repo")
        reason = refused(run(asked(repo, question("Which scope?")), root=root))
        # The sentence that stands in the paragraph's place: its document,
        # its section and the opening of its first line.
        said = f"`{DOC}` *The run* that opens with: {hook.LEAD}"
        assert said in reason, reason
        assert paragraph()[-1] not in reason, reason


test_census = census_case(TARGET)
