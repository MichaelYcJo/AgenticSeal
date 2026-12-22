"""`docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py`,
run over transcripts the cases write, and the document it stands under.

#2114's design gives the cases:

  S1  the document holds the sections `docs/experiments/README.md` names, in
      that order
  S2  a model call on several lines with one `message.id` is counted once,
      with its context taken as input, cache write and cache read tokens, and
      a line that is no JSON is passed over
  S3  a crafter past a threshold that then commits with calls left counts one
      handover, a commit after a compaction brought the context under the
      threshold counts none, and at a compaction the simulated crafter follows
      the run again and the notice is withdrawn
  S4  a work item with no transcript, or a missing argument, is named, no
      table is printed and the exit code is not 0
  S5  the probe's source names no machine's path and reads no transcript but
      under the directory it was given
"""

import json
import os
import re
import subprocess
import sys

from conftest import ROOT, census_case

TARGET = (
    "docs/experiments/"
    "2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py"
)

EXPERIMENTS = os.path.join(ROOT, "docs", "experiments")
NAME = "2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays"
SCRIPT = os.path.join(EXPERIMENTS, NAME, "probe.py")
ITEM = "1700000000-an-item"
COMPACTION = (
    "This session is being continued from a previous conversation that ran out."
)
EDIT = ("Edit", {"file_path": "a.py"})
COMMIT = ("Bash", {"command": "git -C repo commit -m x"})


def _call(message, context, *tools, usage=None):
    """One transcript line of a model call, holding the given tool uses."""
    blocks = [{"type": "tool_use", "name": n, "input": i} for n, i in tools]
    return {
        "type": "assistant",
        "message": {
            "id": message,
            "usage": usage or {"input_tokens": context},
            "content": blocks,
        },
    }


def _prompt(text):
    return {"type": "user", "message": {"content": text}}


def _crafter(tmp_path, *steps):
    """A transcripts directory holding one crafter's transcript of STEPS: a
    number is a call of that context in thousands, a `(number, tool)` pair a
    call that uses the tool, and a string a prompt or, not being JSON, a line
    of the file as it stands."""
    lines = [json.dumps(_prompt(f"Build {ITEM}."))]
    for index, step in enumerate(steps):
        if isinstance(step, str):
            lines.append(json.dumps(_prompt(step)) if step == COMPACTION else step)
        elif isinstance(step, tuple):
            lines.append(json.dumps(_call(f"m{index}", step[0] * 1000, step[1])))
        elif isinstance(step, dict):
            lines.append(json.dumps(step))
        else:
            lines.append(json.dumps(_call(f"m{index}", step * 1000)))
    session = tmp_path / "project" / "session" / "subagents"
    session.mkdir(parents=True)
    (session / "agent-one.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (session / "agent-one.meta.json").write_text(
        json.dumps({"agentType": "agentic:crafter"}), encoding="utf-8"
    )
    return tmp_path / "project"


def _handover_probe(*args):
    """Run the handover probe with ARGS as its command line."""
    return subprocess.run(
        [sys.executable, "-I", SCRIPT, *map(str, args)],
        capture_output=True,
        encoding="utf-8",
    )


def _row(out, table, threshold):
    """The row of THRESHOLD in the table whose title opens with TABLE."""
    part = out.split(f"\n{table} ")[1].split("\n\n")[0]
    return next(x for x in part.splitlines() if x.startswith(f"| {threshold} |"))


class Test_module:
    def test_accepts_the_document_with_the_readmes_sections_in_order(self):
        """S1: the section names and their order are read from the README."""
        with open(os.path.join(EXPERIMENTS, "README.md"), encoding="utf-8") as handle:
            named = re.findall(r"^\d\. \*\*(.+?)\*\*", handle.read(), re.M)
        with open(os.path.join(EXPERIMENTS, NAME + ".md"), encoding="utf-8") as handle:
            headings = re.findall(r"^## (.+)$", handle.read(), re.M)
        assert len(named) > 1
        assert headings == named

    def test_accepts_a_call_on_several_lines_as_one_call(self, tmp_path):
        """S2: two lines of one id, the second holding the whole usage, and a
        line that is no JSON between them."""
        whole = {
            "input_tokens": 1000,
            "cache_creation_input_tokens": 2000,
            "cache_read_input_tokens": 3000,
        }
        first = _call("m", 0, usage={"input_tokens": 10})
        second = _call("m", 0, usage=whole)
        root = _crafter(tmp_path, first, "{not json", second)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert "calls 1 context summed 6000\n" in done.stdout

    def test_refuses_a_source_that_names_one_machines_path(self):
        """S5: the source names no home directory and no environment."""
        with open(SCRIPT, encoding="utf-8") as handle:
            source = handle.read()
        # exempt from real_identifiers: the pattern searches for any home path and names none
        assert not re.search(r"/Users/|/home/|expanduser|os\.environ|\.claude", source)


class Test_main:
    def test_accepts_each_form_of_a_commit_as_the_hand_back_point(self, tmp_path):
        """M3: `git commit` behind each option the command may carry, and
        `git` called by a path."""
        forms = (
            "git commit -m x",
            "git -c user.name=a commit -m x",
            'git -C "a b" commit -m x',
            "git --no-pager commit -m x",
            "git --git-dir d commit -m x",
            "bin/git commit -m x",
            "git add a.py && git commit -m x",
        )
        for index, command in enumerate(forms):
            step = (270, ("Bash", {"command": command}))
            root = _crafter(tmp_path / str(index), 50, (60, EDIT), 260, step, 280)
            done = _handover_probe(root, 0, ITEM)
            assert done.returncode == 0, done.stderr
            row = _row(done.stdout, "F4", 250)
            assert row.startswith("| 250 | 1 (1) | [1] |"), command

    def test_accepts_a_commit_past_the_threshold_as_one_handover(self, tmp_path):
        """S3: the context passes 250k, then a commit with a call left."""
        root = _crafter(tmp_path, 50, (60, EDIT), 260, (270, COMMIT), 280)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 1 (1) | [1] |")

    def test_refuses_a_commit_after_a_compaction_brought_the_context_down(
        self, tmp_path
    ):
        """S3: the first commit comes after the run's compaction."""
        root = _crafter(tmp_path, 50, (60, EDIT), 260, COMPACTION, 80, (90, COMMIT), 99)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 0 (0) | [] |")

    def test_refuses_to_keep_the_shed_context_past_a_compaction(self, tmp_path):
        """S3: one handover sheds 210k; after the run's own compaction the
        simulated crafter holds the run's context again, so only the calls
        before it save."""
        root = _crafter(
            tmp_path, 50, (60, EDIT), 260, (270, COMMIT), 280, COMPACTION, 100, 110
        )
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert "| +0.16 M " in _row(done.stdout, "F4", 250)

    def test_refuses_a_commit_in_the_call_that_gives_the_notice(self, tmp_path):
        """M3: the call that first passes the threshold commits, and no later
        call does, so no hand-back falls."""
        root = _crafter(tmp_path, 50, (60, EDIT), (260, COMMIT), 270, 280)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 0 (0) | [] |")

    def test_refuses_a_hand_back_at_the_last_call(self, tmp_path):
        """M3: the only commit after the notice is the crafter's last call, so
        no call is left for a fresh crafter."""
        root = _crafter(tmp_path, 50, (60, EDIT), 260, (270, COMMIT))
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F4", 250).startswith("| 250 | 0 (0) | [] |")

    def test_refuses_a_hand_back_once_the_context_fell_under_the_threshold(
        self, tmp_path
    ):
        """S3: the context passes the threshold once and falls under it with no
        compaction, so two calls after the notice there is nothing to hand
        back."""
        root = _crafter(tmp_path, 50, (60, EDIT), 260, 240, 240, 240)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F6", 250).startswith("| 250 | 0 (0) | [] |")

    def test_refuses_a_probe_repository_and_a_grep_as_a_commit(self, tmp_path):
        """M3: a commit in a repository the same command inits, a `git grep`
        for the word, `commit-tree` and a quoted `git commit` are no hand-back
        point past the threshold."""
        commands = (
            "git init -q r && cd r && git commit -q --allow-empty -m a",
            "git -C r init -q; git -C r commit -q --allow-empty -m a",
            "git grep -n 'commit' -- docs",
            "git commit-tree HEAD -m a",
            "grep -rn 'git commit' docs",
        )
        for index, command in enumerate(commands):
            step = (270, ("Bash", {"command": command}))
            root = _crafter(tmp_path / str(index), 50, (60, EDIT), 260, step, 280)
            done = _handover_probe(root, 0, ITEM)
            assert done.returncode == 0, done.stderr
            row = _row(done.stdout, "F4", 250)
            assert row.startswith("| 250 | 0 (0) | [] |"), command

    def test_refuses_a_notice_that_a_compaction_withdrew(self, tmp_path):
        """S3: the notice before the compaction is gone, so the hand-back two
        calls after a notice has no call to fall at."""
        root = _crafter(tmp_path, 50, (60, EDIT), 260, COMPACTION, 100, 260, 265)
        done = _handover_probe(root, 0, ITEM)
        assert done.returncode == 0, done.stderr
        assert _row(done.stdout, "F6", 250).startswith("| 250 | 0 (0) | [] |")

    def test_refuses_a_work_item_that_no_transcript_names(self, tmp_path):
        """S4: the item is named and no table is printed."""
        root = _crafter(tmp_path, 50)
        done = _handover_probe(root, 0, ITEM, "1700000001-absent-item")
        assert done.returncode == 1
        assert "1700000001-absent-item" in done.stderr
        assert done.stdout == ""

    def test_refuses_a_command_line_without_its_arguments(self, tmp_path):
        """S4: each shorter command line, and an mtime that is no number."""
        for args in ((), (tmp_path,), (tmp_path, 0), (tmp_path, "now", ITEM)):
            done = _handover_probe(*args)
            assert done.returncode == 2, args
            assert "usage:" in done.stderr
            assert done.stdout == ""


test_census = census_case(TARGET)
