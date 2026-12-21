"""`skills/code-review/scripts/run_path.py`, one class per function.

The cases build a work item's directory in a repository of their own, with
the records a run leaves, and read what the command draws from them. Git is
the real one: a change of the frame is a commit.
"""

import json
import os
import re
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    census_case,
    git,
    git_repo,
    load_module,
    mark_root,
    write,
)

TARGET = "skills/code-review/scripts/run_path.py"

PATH = load_module(os.path.join(ROOT, *TARGET.split("/")), "run_path_under_test")

CHAIN = "through the review chain"
DIRECT = "straight to the PR"
ITEM = "agentory/threads/1796000000-the-work"
BRANCH = "feat/the-work"
MARKER = "# What IADD keeps in agentory/\n"


def routing(review=CHAIN, branch=BRANCH):
    return (
        "# Routing: x\n\n| Axis | Answer |\n|---|---|\n"
        f"| Review | {review} |\n| Destination | open the pull request |\n"
        f"| Branch | {branch} |\n\nAnswered today.\n"
    )


def plan(phases=(), judgments=()):
    """A `frame/plan.md` with one row for each of PHASES, `(number, status)`
    or `(number, status, delivers)`, its `Delivers` cell `y` where it names
    none, and one for each of JUDGMENTS, `(date, judgment)`."""
    out = ["# Plan", "", "## Phases", ""]
    out += ["| Phase | Stands on | Delivers | Verified by | Status |"]
    out += ["|---|---|---|---|---|"]
    out += [
        f"| {row[0]} | x | {row[2] if len(row) > 2 else 'y'} | z | {row[1]} |"
        for row in phases
    ]
    out += ["", "## Judgments of the run", ""]
    out += ["| Date | Judgment | Grounds | Judged against |", "|---|---|---|---|"]
    out += [f"| {date} | {said} | g | a |" for date, said in judgments]
    return "\n".join(out) + "\n"


def questions_of(*rows):
    """A `frame/questions.md` in the template's shape with one row for each
    of ROWS, `(number, summary, chosen)`: CHOSEN is `open`, or the name of
    the option the row's `Status` names in bold, one of the two in its
    `Options & what each implies` cell, beside `other`."""
    out = ["# Questions", ""]
    out += [
        "| # | Summary | Question | Who can answer | Options & what each implies | "
        "Default until answered | Status |",
        "|---|---|---|---|---|---|---|",
    ]
    out += [
        f"| {n} | {q} | The whole question of {q} | a person | **{c}** or "
        f"**other** | a | "
        f"{c if c == 'open' else f'answered today by me: **{c}**'} |"
        for n, q, c in rows
    ]
    return "\n".join(out) + "\n"


def commit(repo, message):
    """Every change in REPO committed as MESSAGE; the commit's full id."""
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", message)
    return git(repo, "rev-parse", "HEAD").stdout.strip()


def round_record(target="abcdef1", findings=(), base="main"):
    """A round record reviewing TARGET against BASE: FINDINGS are dicts of
    `heading`, `severity`, the reference keys and `verdict`."""
    out = ["# Review round", "", "```iadd", f"target: {target} against {base}"]
    out += ["```", "", "## Findings", ""]
    for number, found in enumerate(findings, 1):
        out += [f"### {number}. {found.get('heading', 'a symptom')}", ""]
        out += ["```iadd", f"severity: {found.get('severity', 'must')}"]
        out += ["location: `a.py:1`"]
        out += [
            f"{k}: {found[k]}"
            for k in ("regression", "reopens", "recurs")
            if k in found
        ]
        out += ["```", "", "Why it matters: text.", ""]
        if "verdict" in found:
            out += ["```iadd", f"verdict: {found['verdict']}"]
            out += [f"answer: {found['answer']}"] if "answer" in found else []
            out += ["```", ""]
    return "\n".join(out) + "\n"


def build(
    repo,
    review=CHAIN,
    design=True,
    plan_text=None,
    phases=(),
    rounds=None,
    gate=None,
    inspection=None,
    questions=None,
):
    """The work item's directory in REPO: the records named, committed.
    DESIGN is true for a design of no title, or the design's text."""
    item = repo / ITEM
    write(item, "routing.md", routing(review))
    if design:
        write(item, "frame/design.md", "# Design\n" if design is True else design)
    if plan_text is not None:
        write(item, "frame/plan.md", plan_text)
    if questions is not None:
        write(item, "frame/questions.md", questions)
    for number in phases:
        write(item, f"trail/phases/phase-{number}.md", "# Phase\n")
    for number, text in (rounds or {}).items():
        write(item, f"trail/rounds/round-{number}.md", text)
    if gate is not None:
        write(item, "trail/gate.md", gate)
    if inspection is not None:
        write(item, "inspection.md", inspection)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "the records")
    return str(item)


def run_block(sha="abcdef1"):
    return f"```iadd\nrun: {sha} against 1234567\n```\n"


def verdict(word="cleared", sha="abcdef1", base="main"):
    said = {"withheld": "withheld reason: why", "undecided": "undecided question: q"}
    return (
        f"```iadd\ntarget: {sha} against {base}\nVerdict: {said.get(word, word)}\n```\n"
    )


def named_repo(where):
    """`git_repo` with its branches named here and not by the machine's
    `init.defaultBranch`: the first commit stands on `main`, which a verdict
    names as its base, and the branch checked out is `BRANCH`, the one
    `routing()` names."""
    git_repo(where)
    git(where, "branch", "-m", "main")
    git(where, "switch", "-q", "-c", BRANCH)
    return where


@pytest.fixture
def repo(tmp_path):
    return named_repo(tmp_path / "repo")


def labels(item):
    """`[(number, label with its keywords)]` of the steps `flow` gives,
    NUMBER None for a run of the gate and an inspection."""
    return [(n, PATH._name(step, now)) for n, step, now in PATH.flow(item).steps]


def notes_of(item):
    return PATH.flow(item).notes


def drawn(item, mermaid=False):
    lines, _notes = PATH.draw(item, mermaid)
    return lines


def unescaped(text):
    """TEXT with each Mermaid entity code `#<base 10>;` read back."""
    return re.sub(r"#([0-9]+);", lambda m: chr(int(m[1])), text)


def read_flow(lines, mermaid):
    """`(steps, decisions, backs)` a drawing's flow holds, whichever form it
    is in, from its lines up to the first blank one. STEPS are `(number,
    keywords)`, NUMBER None for a step with no number of the drawing;
    DECISIONS are `(number, question, answer)` in the steps' order, NUMBER
    the step's keywords where it has none; BACKS are `(from, to, label)`."""
    steps, decisions, backs = [], [], []
    flow_lines = lines[: lines.index("")]
    if mermaid:
        # The lanes group the nodes by kind, so the steps' order is the one
        # the edges between them give, from the step no edge leads to.
        keys, asked, onward, answered = {}, [], {}, {}
        for line in flow_lines:
            if found := re.fullmatch(r'\s+n(\w+)\["(.*)"\]', line):
                label = unescaped(found[2])
                number, _space, name = label.partition(" ")
                keys[found[1]] = (
                    (int(number), name) if number.isdigit() else (None, label)
                )
            elif found := re.fullmatch(r'\s+d(\w+)\{"(.*)"\}', line):
                asked.append([found[1], found[2], None])
            elif found := re.fullmatch(r'\s+d(\w+) -->\|"(.*)"\| (\S+)', line):
                for each in asked:
                    if each[0] == found[1]:
                        each[2] = found[2]
                answered[found[1]] = found[3]
            elif found := re.fullmatch(r"\s+n(\w+) --> (\S+)", line):
                onward[found[1]] = found[2]
            elif found := re.fullmatch(r'\s+n(\d+) -\.->\|"(.*)"\| n(\d+)', line):
                backs.append((int(found[1]), int(found[3]), unescaped(found[2])))

        def after(key):
            where = onward.get(key)
            if where is not None and where.startswith("d"):
                where = answered.get(where[1:])
            return where[1:] if where and where.startswith("n") else None

        led_to = {after(key) for key in keys}
        at = next(key for key in keys if key not in led_to)
        order = []
        while at is not None:
            order.append(at)
            at = after(at)
        steps = [keys[key] for key in order]
        asked.sort(key=lambda each: order.index(each[0]))
        decisions = [
            (keys[key][1] if keys[key][0] is None else keys[key][0], question, said)
            for key, question, said in asked
        ]
    else:
        at = None
        for line in flow_lines:
            if found := re.fullmatch(r" {0,2}(\d+) (.+)", line):
                at = int(found[1])
                steps.append((at, found[2]))
            elif (found := re.fullmatch(r" {4}(\w.*)", line)) and found[1] != "end":
                at = found[1]
                steps.append((None, at))
            elif found := re.fullmatch(r" {6}back to (\d+): (.+)", line):
                backs.append((at, int(found[1]), found[2]))
            elif found := re.fullmatch(r" {6}(\S+\?) (.+)", line):
                decisions.append((at, found[1], found[2]))
    return steps, decisions, backs


def shape(lines, mermaid):
    """`(steps, decisions, backs)` a drawing's flow holds."""
    return read_flow(lines, mermaid)


def held_in_list(lines):
    """`{number: [line]}`: the lines each step holds in the list under the
    flowchart, keyed by its number of the drawing, or by its label where it
    has none, up to the blank line before any row placed at no step."""
    held, at = {}, None
    for line in content(lines):
        if not line:
            break
        if line.startswith("- "):
            number, _space, _name = line[2:].partition(" ")
            at = int(number) if number.isdigit() else line[2:]
            held[at] = []
        elif line.startswith("  - "):
            held[at].append(line[4:])
    return held


def content(lines):
    return lines[lines.index("") + 1 :]


def texts(pairs):
    """The lines of PAIRS, `run_path.py#section`'s `(line, record)` each."""
    return [line for line, _record in pairs]


class Test_flow:
    def test_accepts_a_build_in_progress_and_marks_the_first_step_without_a_record(
        self, repo
    ):
        """S1, S7: three phases, one record, so phase 2 is the step in
        progress, and the gate and the inspection to come after it each
        take the first number of their kind and no number of the
        drawing."""
        item = build(
            repo,
            plan_text=plan([(1, "a1"), (2, ""), (3, "")]),
            phases=[1],
        )
        assert labels(item) == [
            (1, "routing"),
            (2, "frame"),
            (3, "phase 1"),
            (4, "phase 2 now"),
            (5, "phase 3"),
            (None, "gate 1"),
            (None, "inspection 1"),
        ]

    def test_refuses_to_mark_a_step_once_every_step_has_its_record(self, repo):
        """S1, S6: a gate and a cleared inspection leave no step without a
        record, so none is marked."""
        item = build(
            repo,
            plan_text=plan([(1, "")]),
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict(),
        )
        assert not [name for _n, name in labels(item) if name.endswith("now")]

    def test_accepts_a_round_with_an_open_finding_as_yes_and_its_fix_as_now(self, repo):
        """H1, S9: the decision answers `yes` with no count of the findings,
        and the fix of the round is the marked step."""
        record = round_record(
            findings=[
                {"severity": "must"},
                {"severity": "should"},
                {"severity": "should", "verdict": "rejected"},
            ]
        )
        item = build(repo, phases=[1], rounds={1: record})
        steps, decisions, _backs = shape(drawn(item), False)
        assert (4, "findings?", "yes") in decisions
        assert (5, "fix 1 now") in steps

    def test_refuses_a_fix_as_the_step_once_each_finding_is_closed(self, repo):
        """S2, S3: where the chain check cannot be asked, as here, where the
        base `nowhere` is no revision of the repository, a close that reads
        `fixed` or `rejected` draws the next round as the marked step in
        place of the fix, and one line on stderr says the chain check was not
        asked."""
        for word in ("fixed abcdef2", "rejected"):
            record = round_record(findings=[{"verdict": word}], base="nowhere")
            item = build(repo, phases=[1], rounds={1: record})
            names = [name for _n, name in labels(item)]
            assert "fix 1" in names
            assert "round 2 now" in names
            notes = notes_of(item)
            assert [n for n in notes if n.startswith("the chain check was not asked")]

    def chained(self, repo, tail, close, inspection=None):
        """The work item with one round record whose one finding is closed
        by CLOSE, in a repository where the target, a fix touching the files
        of TAIL and the records follow the base, the base a commit of it."""
        base = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(repo, "built.py", "x = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "the build")
        target = git(repo, "rev-parse", "HEAD").stdout.strip()
        for name in tail:
            write(repo, name, "y = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "the fix")
        fix = git(repo, "rev-parse", "HEAD").stdout.strip()
        record = round_record(
            target=target,
            base=base,
            findings=[{"verdict": close.format(fix=fix)}],
        )
        return build(repo, phases=[1], rounds={1: record}, inspection=inspection)

    @pytest.mark.parametrize("close", ["fixed {fix}", "rejected"])
    def test_accepts_the_next_round_where_the_chain_check_owes_a_verifying_round(
        self, repo, close
    ):
        """S3, H1: a fix that touches two files is not small by count, so the
        records arm of `chain_check.py` names the last record in the words of
        `VERIFYING_ROUND`, and the next round is the marked step. A
        `rejected` close is owed one whatever the commits after it hold. The
        chain check was asked, so no line says it was not."""
        item = self.chained(repo, ["one.py", "two.py"], close)
        names = [name for _n, name in labels(item)]
        assert "round 2 now" in names
        assert notes_of(item) == []

    def after_a_round(self, repo, close, base=None):
        """The work item with one round record whose findings are none where
        CLOSE is None, else one closed by CLOSE, and two code files committed
        after its target; BASE is the base the record names."""
        head = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(repo, "built.py", "x = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "the build")
        target = git(repo, "rev-parse", "HEAD").stdout.strip()
        findings = [] if close is None else [{"verdict": close}]
        record = round_record(target=target, base=base or head, findings=findings)
        item = build(repo, phases=[1], rounds={1: record})
        for name in ("one.py", "two.py"):
            write(repo, name, "y = 1\n")
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "code after the last round")
        return item

    @pytest.mark.parametrize("close", [None, "deferred #99"])
    def test_accepts_the_next_round_after_a_last_round_with_nothing_to_fix(
        self, repo, close
    ):
        """S3, H1: a last round with no finding, or with each one deferred,
        and commits after its target that touch code and are not small by
        count, is owed a verifying round by the chain check, so the next
        round is the marked step, and the chain check was asked."""
        item = self.after_a_round(repo, close)
        assert "round 2 now" in [n for _i, n in labels(item)]
        assert notes_of(item) == []

    @pytest.mark.parametrize("close", [None, "deferred #99"])
    def test_refuses_the_closes_word_a_round_with_nothing_to_fix_where_unasked(
        self, repo, close
    ):
        """H1: where the chain check cannot be asked, a last round with no
        finding or with each one deferred draws no next round by a close's
        word, and no line says the chain check was not asked."""
        item = self.after_a_round(repo, close, base="nowhere")
        names = [n for _i, n in labels(item)]
        assert not [n for n in names if n.startswith("round 2")]
        assert notes_of(item) == []

    def test_accepts_a_last_record_the_proofer_has_not_committed_yet(self, repo):
        """H1: the records are read as they stand on disk, so a round record
        rewritten to a `rejected` close and not committed owes the next
        round, where the one committed, a `fixed` close over a small tail,
        does not."""
        item = self.chained(repo, ["one.py"], "fixed {fix}")
        assert not [n for _i, n in labels(item) if n.startswith("round 2")]
        base = git(repo, "rev-parse", "HEAD~3").stdout.strip()
        target = git(repo, "rev-parse", "HEAD~2").stdout.strip()
        record = round_record(
            target=target, base=base, findings=[{"verdict": "rejected"}]
        )
        write(item, "trail/rounds/round-1.md", record)
        assert "round 2 now" in [n for _i, n in labels(item)]

    def test_accepts_the_newest_base_a_round_record_names(self, repo):
        """H1: the base is the newest `target:` line's that names one: a
        first record naming a base that does not resolve and a second
        naming one that does are asked with the second's, so the chain check
        is asked and no line says it was not."""
        item = self.chained(repo, ["one.py", "two.py"], "rejected")
        base = git(repo, "rev-parse", "HEAD~3").stdout.strip()
        first = round_record(
            target="abcdef1", base="nowhere", findings=[{"verdict": "rejected"}]
        )
        target = git(repo, "rev-parse", "HEAD~2").stdout.strip()
        second = round_record(
            target=target,
            base=base,
            findings=[
                {"verdict": "rejected", "regression": "round-1#1"},
            ],
        )
        write(item, "trail/rounds/round-1.md", first)
        write(item, "trail/rounds/round-2.md", second)
        notes = notes_of(item)
        assert not [n for n in notes if n.startswith("the chain check")]

    def test_refuses_the_next_round_where_the_last_pass_is_small_by_count(self, repo):
        """S3, H1: a fix that touches one file and a few lines is the
        inspector's to confirm (`CONFIRMATION_OWED`), so no round is owed and
        the gate is the marked step."""
        item = self.chained(repo, ["one.py"], "fixed {fix}")
        names = [name for _n, name in labels(item)]
        assert not [n for n in names if n.startswith("round 2")]
        assert "gate 1 now" in names

    def test_refuses_the_next_round_once_an_inspection_holds_a_verdict_block(
        self, repo
    ):
        """S3, H1: after a `fixed` close that owes a verifying round, a
        verdict block of `inspection.md` has ended the rounds, so none is
        drawn, and the gate, which holds no run, is the marked step."""
        item = self.chained(
            repo, ["one.py", "two.py"], "fixed {fix}", inspection=verdict()
        )
        names = [name for _n, name in labels(item)]
        assert not [n for n in names if n.startswith("round 2")]
        assert "gate 1 now" in names

    def test_accepts_a_finding_that_came_back_as_one_edge_back_for_each_line(
        self, repo
    ):
        """S3: a `regression:`, a `reopens:` and a `recurs:` line each draw
        one edge from their round to the round they name."""
        first = round_record(findings=[{"verdict": "fixed abcdef2"}])
        second = round_record(
            findings=[
                {
                    "regression": "round-1#1",
                    "recurs": "round-1#1",
                    "verdict": "fixed abcdef3",
                },
                {"reopens": "round-1#1", "verdict": "rejected"},
            ]
        )
        item = build(repo, phases=[1], rounds={1: first, 2: second})
        _steps, _decisions, backs = shape(drawn(item), False)
        assert backs == [
            (6, 4, "regression: round-1#1"),
            (6, 4, "recurs: round-1#1"),
            (6, 4, "reopens: round-1#1"),
        ]

    def test_refuses_an_edge_to_a_round_the_drawing_holds_no_step_for(self, repo):
        """S3: a reference to a round with no record is drawn as no edge."""
        record = round_record(
            findings=[{"regression": "round-9#1", "verdict": "rejected"}]
        )
        item = build(repo, phases=[1], rounds={1: record})
        assert shape(drawn(item), False)[2] == []

    def test_accepts_a_chain_with_no_round_and_the_build_ended_as_round_1_now(
        self, repo
    ):
        """S4: the build's phases have ended and the routing answers `through
        the review chain`, so the first round is the step in progress."""
        item = build(repo, plan_text=plan([(1, "")]), phases=[1])
        assert (4, "round 1 now") in shape(drawn(item), False)[0]

    def test_refuses_a_round_for_a_work_item_routed_straight_to_the_pr(self, repo):
        """S4: `straight to the PR` draws no round, and the build still going
        keeps the round off the drawing too."""
        direct = build(repo, review=DIRECT, plan_text=plan([(1, "")]), phases=[1])
        assert not [n for _i, n in labels(direct) if n.startswith("round")]
        git(repo, "rm", "-q", "-r", ITEM)
        git(repo, "commit", "-qm", "again")
        unfinished = build(repo, plan_text=plan([(1, "")]))
        assert not [n for _i, n in labels(unfinished) if n.startswith("round")]

    def test_accepts_a_round_with_no_finding_as_no_and_the_gate_next(self, repo):
        """S4: no finding answers `no` and leads to the next step."""
        item = build(repo, phases=[1], rounds={1: round_record()})
        steps, decisions, _backs = shape(drawn(item), False)
        assert (4, "findings?", "no") in decisions
        assert steps[4] == (None, "gate 1 now")

    def test_refuses_a_round_record_its_reader_refuses_as_not_read(self, repo):
        """S5: the step is drawn `not read` with no decision, the note names
        the file, and the command still exits 0."""
        item = build(repo, phases=[1], rounds={1: "no block in here\n"})
        notes = notes_of(item)
        steps, decisions, _backs = shape(drawn(item), False)
        assert (4, "round 1 not read now") in steps
        assert decisions == []
        assert len(notes) == 1 and notes[0].startswith("trail/rounds/round-1.md")
        assert PATH.main([item]) == 0

    def test_refuses_a_gate_a_routing_and_an_inspection_their_readers_refuse(
        self, repo
    ):
        """S5, S7: each is drawn `not read` and named in its own note, a
        run of the gate and an inspection with the number after the last
        block its file holds."""
        item = build(
            repo,
            gate="```iadd\nnot a block key\n```\n",
            inspection="```iadd\nVerdict: cleared\n```\n",
        )
        write(item, "routing.md", "nothing a reader reads\n")
        numbered, notes = PATH.flow(item).steps, notes_of(item)
        names = [PATH._name(step, now) for _n, step, now in numbered]
        assert "routing not read" in names
        assert "gate 1 not read now" in names
        assert "inspection 1 not read" in names
        assert [n.split(":")[0].split(",")[0] for n in notes] == [
            "routing.md",
            "trail/gate.md",
            "inspection.md",
        ]

    def test_refuses_a_gate_file_after_its_first_block_as_the_second_run(self, repo):
        """H1: a `trail/gate.md` whose reader refuses a block after a run
        block it read is drawn as one step, `gate 2 not read`, the number
        after the block the file holds, and a refused `inspection.md` the
        same as `inspection 2 not read`."""
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block() + "\n```iadd\nnot a block key\n```\n",
            inspection=verdict("withheld") + "\n```iadd\nVerdict: cleared\n```\n",
        )
        names = [PATH._name(step, now) for _n, step, now in PATH.flow(item).steps]
        assert [n for n in names if n.startswith(("gate", "inspection"))] == [
            "gate 2 not read now",
            "inspection 2 not read",
        ]

    def test_accepts_a_plan_phase_table_its_reader_refuses_as_one_step_not_read(
        self, repo
    ):
        """S5: the plan's table cannot be read, so the files give the phases
        and one step says the plan's were not read."""
        item = build(repo, plan_text="# Plan\n\n## Phases\n\nnothing\n", phases=[1])
        assert (3, "phase 1") in labels(item)
        assert (4, "phases not read") in labels(item)

    def test_accepts_a_plan_with_no_phases_section_as_a_plan_with_no_phases(self, repo):
        """S24, H6: a second-rung plan holds its title and `## Judgments of
        the run` alone, and draws no `phases` step, names nothing as not read
        and writes no note on `frame/plan.md`; its judgment is drawn, and a
        file of `trail/phases/` still draws its `phase <N>` step."""
        text = (
            "# Plan\n\n"
            + "## Judgments of the run"
            + plan(judgments=[("2026-12-08", "the prefix")]).split(
                "## Judgments of the run"
            )[1]
        )
        assert "## Phases" not in text
        item = build(repo, plan_text=text, phases=[1])
        names = " ".join(n for _i, n in labels(item))
        assert "phases" not in names and "not read" not in names
        assert (4, "phase 1") in labels(item)
        assert notes_of(item) == []
        assert "the prefix" in "\n".join(drawn(item))

    def test_refuses_a_plan_with_two_phases_sections_as_one_step_not_read(self, repo):
        """S24: a second `## Phases` section is no absent one, so the
        `phases` step marked not read and the note on the plan stand."""
        text = plan([(1, "")]) + "\n## Phases\n\nagain\n"
        item = build(repo, plan_text=text, phases=[1])
        assert (3, "phase 1") in labels(item)
        assert "phases not read" in " ".join(n for _i, n in labels(item))
        assert any(n.startswith("frame/plan.md: ") for n in notes_of(item))

    def test_accepts_a_gate_and_inspections_with_each_verdict_answered(self, repo):
        """S6: `cleared` is yes, `withheld` is no and leads to the next
        inspection, which is the step in progress."""
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict("withheld") + "\n" + verdict("cleared"),
        )
        steps, decisions, _backs = shape(drawn(item), False)
        inspections = [d for d in decisions if d[1] == "cleared?"]
        assert [d[2] for d in inspections] == ["no", "yes"]
        assert not [n for _i, n in steps if n.endswith("now")]

    def declare(self, repo, value):
        """The repository's root marked and its `config.json` holding the
        `Test runner` key as VALUE."""
        mark_root(repo / "agentory")
        write(repo / "agentory", "config.json", json.dumps({"Test runner": value}))

    def test_draws_no_run_of_the_gate_to_come_where_the_check_is_declared(self, repo):
        """H7, scenario 8: where the root declares a check no run of the gate
        is to come, whether the record is absent or holds no run block, and
        the inspection is the step in progress. With no key the gate is
        drawn, as the case after this one holds. Seen red with the key's
        read taken out of `flow`."""
        self.declare(repo, "broad gate")
        item = build(repo, phases=[1], rounds={1: round_record()})
        names = [n for _i, n in labels(item)]
        assert names[-2:] == ["round 1", "inspection 1 now"], names
        assert not [n for n in names if n.startswith("gate")], names
        assert not [n for n in notes_of(item) if "Test runner" in n]

    def test_draws_a_run_of_the_gate_that_stands_where_the_check_is_declared(
        self, repo
    ):
        """H7: a run block that stands is drawn as it is without the key."""
        self.declare(repo, "broad gate")
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict(),
        )
        assert labels(item)[-2:] == [(None, "gate 1"), (None, "inspection 1")]

    def test_draws_no_run_of_the_gate_to_come_for_a_record_with_no_run_block(
        self, repo
    ):
        """H7: a `trail/gate.md` that holds no run block is no run to come
        where the check is declared. Seen red with the to-come step drawn
        whatever the key says."""
        self.declare(repo, "broad gate")
        item = build(
            repo, phases=[1], rounds={1: round_record()}, gate="# a gate record\n"
        )
        names = [n for _i, n in labels(item)]
        assert not [n for n in names if n.startswith("gate")], names

    def test_draws_the_gate_to_come_where_the_key_is_local(self, repo):
        """H2, H7: `local` reads as an absent key."""
        self.declare(repo, "local")
        item = build(repo, phases=[1], rounds={1: round_record()})
        assert (None, "gate 1 now") in labels(item)

    def test_names_a_key_that_will_not_read_and_draws_the_drawing_with_no_key(
        self, repo
    ):
        """H7: the note names the key, and the gate to come is drawn."""
        self.declare(repo, " broad gate")
        item = build(repo, phases=[1], rounds={1: round_record()})
        assert (None, "gate 1 now") in labels(item)
        [note] = [n for n in notes_of(item) if "Test runner" in n]
        assert note.startswith("agentory/config.json: `Test runner` is "), note

    def test_accepts_a_gate_step_for_each_run_block(self, repo):
        """S10, H1: a `trail/gate.md` that holds two run blocks draws two
        `gate` steps, each its keyword and its own number, and each holding
        no line in the list. Seen red against `run_path.py` as #1842's round
        3 reviewed it, which drew one."""
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block("abcdef1") + "\n" + run_block("abcdef2"),
            inspection=verdict(),
        )
        assert labels(item)[-3:] == [
            (None, "gate 1"),
            (None, "gate 2"),
            (None, "inspection 1"),
        ]
        for form in (False, True):
            held = held_in_list(drawn(item, form))
            assert held["gate 1"] == [] and held["gate 2"] == []

    def test_refuses_to_answer_an_undecided_inspection_yes_or_no(self, repo):
        """S6: an undecided block is drawn with that word."""
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection="```iadd\ntarget: abcdef1 against main\n"
            "Verdict: undecided question: which one\n```\n",
        )
        assert shape(drawn(item), False)[1][-1][2] == "undecided"

    def test_accepts_each_withheld_inspection_without_a_later_block_as_now(self, repo):
        """S1, S6: after a `withheld`, the inspection to come is marked."""
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict("withheld"),
        )
        assert labels(item)[-1] == (None, "inspection 2 now")

    def repaired(
        self, repo, repair, verdicts=("withheld",), base=None, verdict_base=None
    ):
        """S8 to S13's run: round 1, whose one finding is closed `fixed` by a
        fix to `one.py`, small by count; a run of the gate and a verdict
        block for each of VERDICTS, each naming the commit of the records
        that hold the round against VERDICT_BASE, the first commit where
        None; then the repair, each path of REPAIR, from the top of REPO,
        written and committed, and no commit where REPAIR is empty. BASE is
        the base the round record names, the first commit where None; the
        run block names the first commit."""
        first = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(repo, "built.py", "x = 1\n")
        target = commit(repo, "fix: the build")
        write(repo, "one.py", "y = 1\n")
        fix = commit(repo, "fix: round 1")
        record = round_record(
            target=target, base=base or first, findings=[{"verdict": f"fixed {fix}"}]
        )
        item = build(repo, phases=[1], rounds={1: record})
        closed = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        write(
            item, "trail/gate.md", f"```iadd\nrun: {closed} against {first[:9]}\n```\n"
        )
        if verdicts:
            blocks = [
                verdict(word, closed, verdict_base or first[:9]) for word in verdicts
            ]
            write(item, "inspection.md", "\n".join(blocks))
        commit(repo, "docs: the gate and the inspection")
        for path in repair:
            write(repo, path, "z = 1\n")
        if repair:
            commit(repo, "fix: the repair")
        return item

    def test_accepts_the_round_the_gate_and_the_inspection_a_repair_owes(self, repo):
        """S8, H3: a repair after a withheld verdict that touches two more
        files is not small by count, so the records arm owes a verifying
        round and the broad gate arm says the run is behind HEAD: the round
        after the last round is marked, and the gate and the inspection to
        come follow it, unmarked. Seen red against `run_path.py` before
        #1845, which marked `inspection 2` and drew neither."""
        item = self.repaired(repo, ["two.py", "three.py"])
        assert [name for _n, name in labels(item)][-4:] == [
            "inspection 1",
            "round 2 now",
            "gate 2",
            "inspection 2",
        ]
        assert notes_of(item) == []

    def test_accepts_the_gate_a_repair_small_by_count_owes(self, repo):
        """S9, S11, H3: a repair that touches the one file the fix touched
        stays small by count, so no round is owed and the run of the gate
        numbered after the last run block is marked, before the inspection
        to come, whether `inspection.md` holds a withheld verdict or no
        verdict block. Seen red against `run_path.py` before #1845, which
        marked the inspection."""
        withheld = self.repaired(repo, ["one.py"])
        assert labels(withheld)[-3:] == [
            (None, "inspection 1"),
            (None, "gate 2 now"),
            (None, "inspection 2"),
        ]
        os.remove(os.path.join(withheld, "inspection.md"))
        commit(repo, "docs: no verdict block")
        assert labels(withheld)[-2:] == [(None, "gate 2 now"), (None, "inspection 1")]
        assert notes_of(withheld) == []

    def test_accepts_the_base_of_the_run_block_where_no_round_record_names_one(
        self, repo
    ):
        """S11, H3: with no round record, the broad gate arm is asked with
        the base the newest run block's `run:` line names; a commit after
        the run outside the records marks the run after it, and a run block
        at HEAD written and not committed yet draws none, since the arm
        reads the records on disk. A base that does not resolve leaves the
        arm unasked: no run to come is drawn and no line says so. Seen red
        against `run_path.py` before #1845."""
        first = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        item = build(repo, review=DIRECT)
        gated = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        write(item, "trail/gate.md", f"```iadd\nrun: {gated} against {first}\n```\n")
        commit(repo, "docs: the gate")
        write(repo, "one.py", "z = 1\n")
        commit(repo, "fix: after the gate")
        assert labels(item)[-2:] == [(None, "gate 2 now"), (None, "inspection 1")]
        head = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        runs = f"```iadd\nrun: {gated} against {first}\n```\n"
        write(
            item,
            "trail/gate.md",
            runs + f"\n```iadd\nrun: {head} against {first}\n```\n",
        )
        assert labels(item)[-3:] == [
            (None, "gate 1"),
            (None, "gate 2"),
            (None, "inspection 1 now"),
        ]
        write(item, "trail/gate.md", f"```iadd\nrun: {gated} against 1234567\n```\n")
        assert labels(item)[-2:] == [(None, "gate 1"), (None, "inspection 1 now")]
        assert notes_of(item) == []

    def test_accepts_the_inspection_after_a_repair_in_the_records_alone(self, repo):
        """S10, H3: a repair that touches only the work item's directory
        owes neither a round nor a run of the gate, so the inspection to
        come is marked."""
        item = self.repaired(repo, [f"{ITEM}/gaps.md"])
        names = [name for _n, name in labels(item)]
        assert names[-3:] == ["gate 1", "inspection 1", "inspection 2 now"]

    @pytest.mark.parametrize(
        "verdicts, repair",
        [
            (("cleared",), []),
            (("withheld", "cleared"), []),
            (("cleared",), [f"{ITEM}/pr.md", f"{ITEM}/pr.ko.md"]),
            (("undecided",), ["two.py", "three.py"]),
        ],
    )
    def test_refuses_to_draw_a_step_to_come_where_the_newest_verdict_holds(
        self, repo, verdicts, repair
    ):
        """S6, S7, H1: a newest verdict reading `cleared` that only
        `trail/gate.md`, `inspection.md`, `pr.md` and each `pr.<lang>.md`
        follow (#1888, S15), or reading `undecided` whatever follows it,
        draws neither a round nor a run of the gate nor an inspection to
        come, and no step is marked, and nothing is written to stderr."""
        item = self.repaired(repo, repair, verdicts)
        names = [name for _n, name in labels(item)]
        assert not [n for n in names if n.startswith(("round 2", "gate 2"))]
        assert not [n for n in names if n.endswith("now")]
        assert names[-1] == f"inspection {len(verdicts)}"
        assert notes_of(item) == []

    def test_accepts_the_round_the_gate_and_the_inspection_a_lapse_owes(self, repo):
        """S1, H1: a commit after a `cleared` verdict that touches two more
        files outside the records is not small by count, so the round after
        the last round is marked, and `gate 2` and `inspection 2` follow it,
        unmarked; the verdict's own decision still reads `yes`. Seen red
        against `run_path.py` before #1856, which ended at `inspection 1`
        with no step marked."""
        item = self.repaired(repo, ["two.py", "three.py"], ("cleared",))
        assert [name for _n, name in labels(item)][-4:] == [
            "inspection 1",
            "round 2 now",
            "gate 2",
            "inspection 2",
        ]
        answers = [(d[1], d[2]) for d in shape(drawn(item), False)[1]]
        assert ("cleared?", "yes") in answers
        assert notes_of(item) == []

    def test_accepts_the_gate_a_lapse_small_by_count_owes(self, repo):
        """S2, H1: a commit after a `cleared` verdict that touches the one
        file the fix touched owes no round, so the run of the gate numbered
        after the last run block is marked, and `inspection 2` follows it.
        Seen red against `run_path.py` before #1856."""
        item = self.repaired(repo, ["one.py"], ("cleared",))
        assert [name for _n, name in labels(item)][-3:] == [
            "inspection 1",
            "gate 2 now",
            "inspection 2",
        ]
        assert notes_of(item) == []

    def test_accepts_the_inspection_a_lapse_in_the_records_owes(self, repo):
        """S3, H1: a commit after a `cleared` verdict that touches a record
        of the work item other than the closing records
        owes neither a round nor a run of the gate: `inspection 2` is
        marked. Seen red against `run_path.py` before #1856."""
        item = self.repaired(repo, [f"{ITEM}/gaps.md"], ("cleared",))
        assert [name for _n, name in labels(item)][-3:] == [
            "gate 1",
            "inspection 1",
            "inspection 2 now",
        ]
        assert notes_of(item) == []

    def moved(self, repo, name="g.py", text="the base moves\n"):
        """A branch `base` cut from the first commit gains a commit that
        writes NAME; REPO's own branch is checked out again, the name of the
        branch returned."""
        own = git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        first = git(repo, "rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
        git(repo, "switch", "-q", "-c", "base", first)
        write(repo, name, text)
        commit(repo, "the base moves")
        git(repo, "switch", "-q", own)
        return own

    def test_accepts_a_lapse_by_a_merge_resolved_by_hand(self, repo):
        """S4, H1: the base and the branch both change `f.txt`, the verdict
        follows the branch's change, and the merge of the base resolves the
        conflict by hand: the merge changed a path outside the records, so
        an inspection numbered after the last verdict block is drawn and the
        first step to come is marked. Seen red against `run_path.py` before
        #1856."""
        self.moved(repo, "f.txt", "the base's\n")
        write(repo, "f.txt", "the branch's\n")
        commit(repo, "fix: the branch changes it")
        item = self.repaired(repo, [], ("cleared",))
        assert git(repo, "merge", "-q", "base", check=False).returncode == 1
        write(repo, "f.txt", "resolved by hand\n")
        commit(repo, "merge the base, resolved by hand")
        names = [name for _n, name in labels(item)]
        assert names[-1] == "inspection 2"
        assert [n for n in names if n.endswith("now")] != []
        assert notes_of(item) == []

    def test_refuses_to_read_a_clean_merge_of_a_moved_base_as_a_lapse(self, repo):
        """S5, H2: the base gains a commit after the verdict and is merged in
        cleanly, git making the merge on its own and no other commit
        following: the base `lib/merged_base.py` gives, the base as it stood
        when it was merged in, keeps the base's commit from reading as the
        branch's, so no step to come is drawn and no step is marked. Seen
        red with that base replaced by the verdict's own, which named the
        base's commit as following the verdict."""
        item = self.repaired(repo, [], ("cleared",))
        self.moved(repo)
        git(repo, "merge", "-q", "--no-edit", "base")
        names = [name for _n, name in labels(item)]
        assert names[-1] == "inspection 1"
        assert not [n for n in names if n.endswith("now")]
        assert notes_of(item) == []

    def test_refuses_a_round_and_a_gate_for_a_clean_merge_of_a_moved_base(self, repo):
        """S1, H2: a withheld verdict, and the base gains a commit that is
        merged in cleanly, git making the merge on its own and no other commit
        following: the records arm and the broad gate arm are asked with the
        base as it stood when it was merged in, so the base's commit reads as
        no commit of the branch's, and the inspection to come is the marked
        step, with no round and no run of the gate drawn after it. Seen red
        against `23ece0501`, which asked both with the base the records name
        and drew `round 2 now` and `gate 2`; and with `_asked` taking only the
        records' base."""
        item = self.repaired(repo, [])
        self.moved(repo)
        git(repo, "merge", "-q", "--no-edit", "base")
        assert [name for _n, name in labels(item)][-3:] == [
            "gate 1",
            "inspection 1",
            "inspection 2 now",
        ]
        assert notes_of(item) == []

    def test_accepts_the_round_a_merge_resolved_by_hand_owes(self, repo):
        """S2, H1, H2: the base and the branch both change `f.txt`, the
        merge of the base resolves the conflict by hand, and a withheld
        verdict precedes it: the records arm, asked with the base the merge
        brought in, owes a verifying round, so the round after the last round
        is the marked step."""
        self.moved(repo, "f.txt", "the base's\n")
        write(repo, "f.txt", "the branch's\n")
        commit(repo, "fix: the branch changes it")
        item = self.repaired(repo, [])
        assert git(repo, "merge", "-q", "base", check=False).returncode == 1
        write(repo, "f.txt", "resolved by hand\n")
        commit(repo, "merge the base, resolved by hand")
        names = [name for _n, name in labels(item)]
        assert "round 2 now" in names, names
        assert notes_of(item) == []

    def test_accepts_the_round_a_repair_owes_after_a_merge_before_the_records(
        self, repo
    ):
        """S10, H2: the newest merge on the first-parent line stands before
        the commit the records name, as a merge of the base does, and a
        repair of two files follows the verdict: the base the merge gives
        holds no commit after the records, so each arm answers as it does
        with the records' bases, the round, the gate and the inspection."""
        self.moved(repo)
        git(repo, "merge", "-q", "--no-edit", "base")
        item = self.repaired(repo, ["two.py", "three.py"])
        assert [name for _n, name in labels(item)][-4:] == [
            "inspection 1",
            "round 2 now",
            "gate 2",
            "inspection 2",
        ]
        assert notes_of(item) == []

    @pytest.mark.parametrize("why", ["nowhere", "unrun"])
    def test_refuses_the_arms_where_the_merged_base_cannot_be_read(
        self, repo, monkeypatch, why
    ):
        """S9, H2: where the base `lib/merged_base.py` gives does not resolve,
        or git does not start while it is read, neither arm is asked: the
        round is drawn from the close's word, with the line that says the
        chain check was not asked, and no run of the gate is drawn. Seen red
        with the failure of that reading left to raise."""
        item = self.repaired(repo, ["two.py", "three.py"])
        if why == "nowhere":
            monkeypatch.setattr(
                PATH.MERGED_BASE, "second_parent", lambda _top: "nowhere"
            )
        else:

            def unrun(_top):
                raise PATH.GITCMD.Unrun(["git"], "git did not start")

            monkeypatch.setattr(PATH.MERGED_BASE, "second_parent", unrun)
        names = [name for _n, name in labels(item)]
        assert names[-3:] == ["inspection 1", "round 2 now", "inspection 2"]
        notes = notes_of(item)
        assert len(notes) == 1 and notes[0].startswith("the chain check was not asked")

    def test_accepts_the_work_items_branch_where_a_tag_shares_its_name(self, repo):
        """Round 2, finding 1: a tag named as the work item's branch makes
        `git rev-parse --abbrev-ref HEAD` print `heads/<name>`, and the
        drawing read its own branch as another one. The branch is read off
        the full ref as the hook reads it, so the lapse that stands is drawn
        and nothing is said on stderr. Seen red with the branch read through
        `--abbrev-ref`."""
        item = self.repaired(repo, ["two.py", "three.py"], ("cleared",))
        git(repo, "tag", BRANCH)
        names = [name for _n, name in labels(item)]
        assert names[-4:] == ["inspection 1", "round 2 now", "gate 2", "inspection 2"]
        assert notes_of(item) == []

    @pytest.mark.parametrize("where", ["release", "detached", "no row"])
    def test_refuses_to_read_a_lapse_in_a_checkout_of_another_branch(self, repo, where):
        """S11, H1: the work item merged into another branch, which a commit
        outside the records follows, is drawn from a checkout of that branch,
        from a detached HEAD, or with no `Branch` row of `routing.md` read:
        no step to come is drawn, nothing is marked, and one line says that
        whether the inspection has lapsed was not read, and why. Seen red
        against `run_path.py` before the branch condition, which drew `round 2 now` on
        the release branch, and with the guard that reads the branch removed."""
        item = self.repaired(repo, [], ("cleared",))
        first = git(repo, "rev-list", "--max-parents=0", "HEAD").stdout.split()[0]
        git(repo, "switch", "-q", "-c", "release", first)
        git(repo, "merge", "-q", "--no-ff", "-m", "merge the work", BRANCH)
        write(repo, "two.py", "z = 1\n")
        write(repo, "three.py", "z = 1\n")
        commit(repo, "fix: after the merge")
        if where == "detached":
            git(repo, "switch", "-q", "--detach", BRANCH)
            write(repo, "two.py", "z = 2\n")
            write(repo, "three.py", "z = 2\n")
            commit(repo, "fix: on no branch")
        elif where == "no row":
            git(repo, "switch", "-q", BRANCH)
            write(item, "routing.md", "# Routing: x\n")
            commit(repo, "docs: no Branch row")
            write(repo, "two.py", "z = 3\n")
            write(repo, "three.py", "z = 3\n")
            commit(repo, "fix: after the verdict")
        names = [name for _n, name in labels(item)]
        assert names[-1] == "inspection 1"
        assert not [n for n in names if n.endswith("now")]
        lapse = "whether the inspection has lapsed was not read ("
        notes = [note for note in notes_of(item) if note.startswith(lapse)]
        assert len(notes) == 1, notes_of(item)
        said = {
            "release": "the branch checked out is `release`, not `feat/the-work`",
            "detached": "HEAD names no branch",
            "no row": "no `Branch` row of `routing.md` is read",
        }[where]
        assert said in notes[0], notes

    @pytest.mark.parametrize(
        "why", ["outside", "base", "unseen", "off", "raises", "unrun"]
    )
    def test_refuses_to_draw_a_step_to_come_where_a_lapse_cannot_be_read(
        self, repo, tmp_path, monkeypatch, why
    ):
        """S8, H1: where git does not read the work item, the base does not
        resolve, the commit the verdict names does not resolve or is not
        HEAD's ancestor, or the reading raises, a repair that would lapse
        the verdict draws no step to come, nothing is marked, and one line
        says that whether the inspection has lapsed was not read, and why.
        Seen red with the guard that leaves the lapse unread set to read it."""
        if why == "outside":
            first = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
            item = self.repaired(repo, ["two.py", "three.py"], ("cleared",))
            outside = tmp_path / "outside" / "item"
            for name in ("routing.md", "trail/rounds/round-1.md", "trail/gate.md"):
                write(outside, name, (repo / ITEM / name).read_text(encoding="utf-8"))
            write(outside, "inspection.md", verdict("cleared", first, first))
            item = str(outside)
        elif why == "base":
            item = self.repaired(
                repo, ["two.py", "three.py"], ("cleared",), verdict_base="nowhere"
            )
        else:
            item = self.repaired(repo, ["two.py", "three.py"], ("cleared",))
            text = (repo / ITEM / "inspection.md").read_text(encoding="utf-8")
            closed = re.search(r"target: ([0-9a-f]+) against", text)[1]
            if why == "unseen":
                write(item, "inspection.md", text.replace(closed, "abcdef1"))
            elif why == "off":
                git(repo, "switch", "-q", "-c", "elsewhere", "HEAD~1")
                write(repo, "e.py", "e = 1\n")
                elsewhere = commit(repo, "elsewhere")
                git(repo, "switch", "-q", "-")
                write(item, "inspection.md", text.replace(closed, elsewhere[:9]))
            else:
                error = (
                    PATH.GITCMD.Unrun(["git"], "git did not start")
                    if why == "unrun"
                    else ValueError("no reading")
                )

                def raising(*_args):
                    raise error

                monkeypatch.setattr(PATH.CHAIN, "follows_inspection", raising)
        names = [name for _n, name in labels(item)]
        assert names[-1] == "inspection 1"
        assert not [n for n in names if n.endswith("now")]
        lapse = "whether the inspection has lapsed was not read ("
        notes = [note for note in notes_of(item) if note.startswith(lapse)]
        assert len(notes) == 1, notes_of(item)
        if why == "outside":
            assert PATH.OUTSIDE in notes[0], notes

    def unreadable_repair(self, repo, verdicts):
        """`repaired`'s run with a repair of two files after the last verdict
        and a commit after it, the repair's tree object then taken out of
        REPO, so `git diff-tree` of it exits 128 while `git rev-list` still
        lists it (#1885, G1)."""
        item = self.repaired(repo, ["two.py", "three.py"], verdicts)
        tree = git(repo, "rev-parse", "HEAD^{tree}").stdout.strip()
        write(repo, "four.py", "z = 1\n")
        commit(repo, "fix: after the repair")
        gone = repo / ".git" / "objects" / tree[:2] / tree[2:]
        gone.chmod(0o644)
        gone.unlink()
        return item

    def test_says_a_lapse_was_not_read_where_a_git_command_of_it_exits_non_zero(
        self, repo
    ):
        """#1885, S7, on the real path: a repair after a `cleared` verdict
        whose tree git cannot read draws no step to come, marks nothing, and
        says on stderr, opening with the words of every other lapse not
        read, that whether the inspection has lapsed was not read and naming
        git's line. Seen red against the reading before #1885, where the arm
        read no path and the verdict stood without a word."""
        item = self.unreadable_repair(repo, ("cleared",))
        names = [name for _n, name in labels(item)]
        assert names[-1] == "inspection 1"
        assert not [n for n in names if n.endswith("now")]
        lapse = "whether the inspection has lapsed was not read ("
        notes = [note for note in notes_of(item) if note.startswith(lapse)]
        assert len(notes) == 1, notes_of(item)
        assert "`git diff-tree " in notes[0] and " exited 128: " in notes[0], notes

    def test_draws_no_round_and_no_run_for_a_reading_git_did_not_answer(self, repo):
        """#1885, S8: the same repair after a `withheld` verdict owes, where
        git reads it, a round and a run of the gate. Where git cannot read
        it, the records arm and the broad gate arm answer that they could not,
        and the drawing draws neither, the round to come after the last
        round's fix and the inspection to come being owed with no repair,
        and writes no line, as before #1885. Green there and here."""
        item = self.unreadable_repair(repo, ("withheld",))
        assert [name for _n, name in labels(item)][2:] == [
            "phase 1",
            "round 1",
            "fix 1",
            "round 2 now",
            "gate 1",
            "inspection 1",
            "inspection 2",
        ]
        # The object left out stops `git log` as well, which another reader
        # says in its own line; the arms of the chain check say nothing.
        said = [n for n in notes_of(item) if not n.startswith("the history was not")]
        assert said == [], said

    def test_refuses_a_run_to_come_where_the_broad_gate_arm_cannot_be_asked(
        self, repo, tmp_path
    ):
        """S13, H3: where the base the round record names does not resolve,
        the round to come is drawn by the close's word with the line that
        says the chain check was not asked, and the broad gate arm, asked
        with that base and not the run block's, is not asked: no run to come
        is drawn and no line says so. Outside a git checkout the same
        holds, the steps standing in the order of their kinds."""
        item = self.repaired(repo, ["two.py", "three.py"], base="nowhere")
        assert [name for _n, name in labels(item)][-3:] == [
            "inspection 1",
            "round 2 now",
            "inspection 2",
        ]
        notes = notes_of(item)
        assert len(notes) == 1 and notes[0].startswith("the chain check was not asked")
        outside = tmp_path / "outside" / "item"
        for name in ("routing.md", "trail/rounds/round-1.md", "trail/gate.md"):
            write(outside, name, (repo / ITEM / name).read_text(encoding="utf-8"))
        write(outside, "inspection.md", verdict("withheld"))
        names = [name for _n, name in labels(str(outside))]
        assert names[1:] == [
            "round 1",
            "fix 1",
            "round 2 now",
            "gate 1",
            "inspection 1",
            "inspection 2",
        ]
        notes = notes_of(str(outside))
        assert len(notes) == 1 and notes[0].startswith("the chain check was not asked")

    def test_accepts_each_change_of_the_frame_with_the_parts_its_own_commit_changed(
        self, repo
    ):
        """H3: two changes of the frame each hold the parts their own
        commit changed, the earlier step the earlier commit's."""
        text = "# Design\n\n## Scope\n\na\n\n## Removes\n\nc\n"
        item = build(repo, phases=[1], design=text)
        write(item, "frame/design.md", text.replace("\na\n", "\nb\n"))
        commit(repo, "docs: first fold")
        write(
            item,
            "frame/design.md",
            text.replace("\na\n", "\nb\n").replace("\nc\n", "\nd\n"),
        )
        commit(repo, "docs: second fold")
        held = held_in_list(drawn(item))
        assert held[3] == ["`frame/design.md`: `Scope`"]
        assert held[4] == ["`frame/design.md`: `Removes`"]

    def test_accepts_a_change_of_the_frame_as_a_step_holding_the_parts_it_changed(
        self, repo
    ):
        """H1, H3, S5: each commit after the first that changed
        `frame/design.md` is a step `frame changed`, placed after `frame`
        where no round precedes it, holding in place of the commit's
        subject the parts of the frame it changed, as
        `lib/frame_parts.py` gives them, in the list under either form: the
        file's line with the heading, and no word of the handover it
        changed (#1873). No edge goes back to `frame`, and no line holds the
        commit's id or a word of its subject (#1852)."""
        table = "## Data & interfaces\n\n| # | Handover | Read by |\n|---|---|---|\n"
        item = build(
            repo, phases=[1], design="# Design\n\n" + table + "| H1 | a | b |\n"
        )
        write(
            item,
            "frame/design.md",
            "# Design\n\n" + table + "| H1 | All of it. | b |\n",
        )
        git(repo, "commit", "-qam", "docs: fold it")
        folded = git(repo, "rev-parse", "HEAD").stdout.strip()
        parts = ["`frame/design.md`: `Data & interfaces`"]
        for form in (False, True):
            lines = drawn(item, form)
            steps, _decisions, backs = shape(lines, form)
            assert (3, "frame changed") in steps
            assert held_in_list(lines)[3] == parts
            assert backs == []
            assert folded[:7] not in "\n".join(lines)
            assert "fold it" not in "\n".join(lines)
            assert "All of it" not in "\n".join(lines)
        assert "- 3 frame changed\n  - " + "\n  - ".join(parts) in "\n".join(
            drawn(item)
        )

    def test_accepts_a_commit_that_changed_the_grounding_alone_as_a_change_of_the_frame(
        self, repo
    ):
        """S9 of #2069: a commit after the first that changed
        `frame/grounding.md` alone is a step `frame changed` naming that file
        and the heading it changed, in each form, and a commit that changed
        no frame file draws none."""
        item = build(repo, phases=[1], design="# Design\n\n## Scope\n\na\n")
        write(item, "frame/grounding.md", "# Grounding\n\n## Facts\n\n- a\n")
        commit(repo, "docs: the grounds")
        write(item, "frame/grounding.md", "# Grounding\n\n## Facts\n\n- b\n")
        commit(repo, "docs: the grounds, read again")
        parts = ["`frame/grounding.md`: `Facts`"]
        for form in (False, True):
            lines = drawn(item, form)
            steps, _decisions, _backs = shape(lines, form)
            assert (3, "frame changed") in steps
            assert (4, "frame changed") in steps
            assert held_in_list(lines)[4] == parts
            assert "the grounds" not in "\n".join(lines)

    def test_accepts_a_change_of_the_frame_as_one_line_of_each_files_headings(
        self, repo
    ):
        """S8 of #1873: a commit that changed lines under `## Scope` and
        `## Data & interfaces` of `frame/design.md` and a row of
        `frame/plan.md` *Phases* gives the step the one line `frame/design.md`
        with `Scope` and `Data & interfaces`, `; `, then `frame/plan.md` with
        `Phases`, each in code spans as `lib/frame_parts.py` writes them, the
        files' lines joined by `; `, and no row's id or words."""
        design = (
            "# Design\n\n## Scope\n\na\n\n## Data & interfaces\n\n"
            "| # | Handover | Read by |\n|---|---|---|\n| H1 | one | b |\n"
        )
        item = build(repo, phases=[1], design=design, plan_text=plan([(1, "", "x")]))
        write(
            item,
            "frame/design.md",
            design.replace("\na\n", "\nb\n").replace("| one |", "| two |"),
        )
        write(item, "frame/plan.md", plan([(1, "", "wider")]))
        commit(repo, "docs: fold")
        want = (
            "`frame/design.md`: `Scope`, `Data & interfaces`; `frame/plan.md`: `Phases`"
        )
        for form in (False, True):
            lines = drawn(item, form)
            assert held_in_list(lines)[3] == [want]

    def test_refuses_a_change_of_the_frame_git_does_not_show_as_not_read(self, repo):
        """S6: a commit whose `frame/design.md` is no UTF-8 text draws its
        `frame changed` step with the keyword `not read` and no line, one
        line on stderr names the commit and why, and the drawing goes on."""
        item = build(repo, phases=[1])
        with open(os.path.join(item, "frame", "design.md"), "wb") as handle:
            handle.write(b"# Design\n\n\xff\n")
        folded = commit(repo, "docs: fold it")
        assert (3, "frame changed not read") in labels(item)
        assert "- 3 frame changed not read\n  - not read" in "\n".join(drawn(item))
        why = PATH.PARTS.NOT_TEXT.format(path="frame/design.md", held="the commit")
        assert PATH.FRAME_NOT_READ.format(commit=folded[:12], why=why) in notes_of(item)

    def test_accepts_a_change_after_a_round_placed_after_that_rounds_unit(self, repo):
        """S7: the change follows the latest round whose `target:` commit its
        history holds, a phase's `Status` commit aside, and a later round's target it does not hold is
        passed over."""
        item = build(repo, phases=[1])
        target = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(item, "frame/design.md", "# Design\n\nfolded\n")
        git(repo, "commit", "-qam", "docs: fold it")
        write(item, "trail/rounds/round-1.md", round_record(target=target[:9]))
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "round 1")
        later = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(item, "trail/rounds/round-2.md", round_record(target=later[:9]))
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "round 2")
        names = [name.split(" ")[0:2] for _n, name in labels(item)]
        assert names.index(["frame", "changed"]) == names.index(["round", "1"]) + 1

    def test_accepts_a_change_after_a_phase_placed_after_the_phase_its_status_names(
        self, repo
    ):
        """S7: a phase whose `Status` cell is a commit alone anchors a change
        its history holds, so the change stands after that phase and not
        before it; a phase whose cell is other words anchors none, and a
        change placed by no round or phase stands after `frame`."""
        item = build(repo, plan_text=plan([(1, "x"), (2, "x")]), phases=[1, 2])
        built = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(item, "frame/design.md", "# Design\n\nfolded\n")
        git(repo, "commit", "-qam", "docs: fold it")
        folded = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(item, "frame/plan.md", plan([(1, built[:9]), (2, "x")]))
        git(repo, "commit", "-qam", "docs: the status")
        names = [name for _n, name in labels(item)]
        assert names[:5] == [
            "routing",
            "frame",
            "phase 1",
            "frame changed",
            "phase 2",
        ]
        assert folded
        write(item, "frame/plan.md", plan([(1, "x"), (2, "x")]))
        names = [name for _n, name in labels(item)]
        assert names[2] == "frame changed"

    def test_accepts_a_plan_whose_phase_header_lacks_the_stands_on_column(self, repo):
        """H1: a plan of an earlier release holds `| Phase | Delivers |
        Verified by | Status |`, and its phases and `Delivers` cells are read,
        not drawn as `phases not read`, and its `Status` commit is no line."""
        text = (
            "# Plan\n\n## Phases\n\n| Phase | Delivers | Verified by | Status |\n"
            "|---|---|---|---|\n| 1 | y | z | abc1234 |\n| 2 | y | z | |\n"
        )
        item = build(repo, plan_text=text, phases=[1])
        names = [name for _n, name in labels(item)]
        assert "phases not read" not in " ".join(names)
        assert "phase 2 now" in names
        assert "- 3 phase 1\n  - y" in "\n".join(drawn(item))
        assert "abc1234" not in "\n".join(drawn(item))

    def test_refuses_a_phase_table_with_no_status_cell(self, repo):
        """H1: a header whose first cell is `Phase` and that holds no `Status`
        cell is no table of phases, drawn as `phases not read` with the
        reader's sentence."""
        text = "# Plan\n\n## Phases\n\n| Phase | Delivers |\n|---|---|\n| 1 | y |\n"
        item = build(repo, plan_text=text, phases=[1])
        assert "phases not read" in " ".join(n for _i, n in labels(item))

    def test_refuses_to_draw_a_change_of_a_design_the_work_item_no_longer_holds(
        self, repo
    ):
        """H5: a work item that holds no `frame/design.md` draws no `frame`
        step, and no `frame changed` step for the commits that changed the
        one its history held."""
        item = build(repo, phases=[1])
        write(item, "frame/design.md", "# Design\n\nfolded\n")
        commit(repo, "docs: fold it")
        (repo / ITEM / "frame" / "design.md").unlink()
        names = [name for _n, name in labels(item)]
        assert "frame" not in names and "frame changed" not in names

    def test_refuses_to_draw_a_change_where_git_cannot_read_the_history(self, tmp_path):
        """S7: a work item outside a checkout draws no `frame changed` step
        and one line says the history was not read, and why."""
        item = tmp_path / "item"
        write(item, "routing.md", routing())
        write(item, "frame/design.md", "# Design\n")
        notes = notes_of(str(item))
        assert notes == [PATH.HISTORY_NOT_READ.format(why=PATH.OUTSIDE)]
        assert "frame changed" not in "\n".join(PATH.draw(str(item))[0])

    def test_refuses_to_draw_a_change_of_records_kept_under_the_git_directory(
        self, repo
    ):
        """S7: in local mode the records stand under the git directory, where
        no commit holds them, so git is not read for them."""
        item = repo / ".git" / "agentory" / "threads" / "1-x"
        write(item, "routing.md", routing())
        write(item, "frame/design.md", "# Design\n")
        notes = notes_of(str(item))
        assert notes == [PATH.HISTORY_NOT_READ.format(why=PATH.UNDER_GIT_DIRECTORY)]

    def test_refuses_to_read_records_under_the_git_directory_git_is_told(
        self, repo, monkeypatch
    ):
        """S7: where git is told its directory, as in a hook, git answers
        from the records' own directory, and the records stand under the
        git directory, so the line names that and not a missing checkout."""
        monkeypatch.setenv("GIT_DIR", str(repo / ".git"))
        item = repo / ".git" / "agentory" / "threads" / "1-x"
        write(item, "routing.md", routing())
        write(item, "frame/design.md", "# Design\n")
        assert notes_of(str(item)) == [
            PATH.HISTORY_NOT_READ.format(why=PATH.UNDER_GIT_DIRECTORY)
        ]

    def test_accepts_what_each_step_holds_as_the_records_spell_it(self, repo):
        """H1, H2, S1, S10: each step holds the lines its record's forms
        give, in the list under the flow of either form and in no line of
        the flow: the routing rows but `Branch`, the design's title, a
        phase's `Delivers` cell, a round's count of findings by severity, the
        numbers of a fix's findings under each close's word with a
        deferral's home, a withheld inspection's reason; the gate holds none.
        A round holds no finding's heading, and a fix no word of a close's
        `answer:` line."""
        record = round_record(
            findings=[
                {
                    "heading": "The first thing",
                    "verdict": "fixed abcdef2",
                    "answer": "the writer keeps it now",
                },
                {
                    "heading": "The second thing",
                    "severity": "should",
                    "verdict": "deferred #1807",
                },
                {"heading": "The third thing", "verdict": "rejected"},
                {"heading": "The fourth thing"},
            ]
        )
        item = build(
            repo,
            design="# Design: the drawing tells what happened\n\n## Scope\n",
            phases=[1],
            plan_text=plan([(1, "abc1234", "The reader reads the records")]),
            rounds={1: record},
            gate=run_block(),
            inspection=verdict("withheld"),
        )
        expected = {
            1: [f"Review: {CHAIN}; Destination: open the pull request"],
            2: ["the drawing tells what happened"],
            3: ["The reader reads the records"],
            4: ["3 must, 1 should"],
            5: ["fixed 1; deferred 2 #1807; rejected 3; open 4"],
            "gate 1": [],
            "inspection 1": ["why"],
        }
        for form in (False, True):
            lines = drawn(item, form)
            held = held_in_list(lines)
            assert {n: held[n] for n in expected} == expected
            flow_text = "\n".join(lines[: lines.index("")])
            for said in [line for held in expected.values() for line in held]:
                assert said not in flow_text, (form, said)
        text = "\n".join(content(drawn(item)))
        for number, lines in expected.items():
            assert "\n".join([f"  - {line}" for line in lines]) in text, number
        for said in ("first thing", "second thing", "third thing", "fourth thing"):
            assert said not in text
        assert BRANCH not in text
        assert "Axis" not in text
        for form in (False, True):
            assert "writer keeps" not in "\n".join(drawn(item, form)), form

    def test_accepts_the_routing_rows_but_branch_as_one_line_in_the_files_order(
        self, repo
    ):
        """S10 of #1873, the routing step: a `routing.md` of seven rows holds
        each row but `Branch` as `<axis>: <answer>`, in the file's order,
        joined by `; `, in the one nested line of either form."""
        item = build(repo)
        write(
            item,
            "routing.md",
            "# Routing: x\n\n| Axis | Answer |\n|---|---|\n"
            "| Review | through the review chain |\n| Destination | open the pull request |\n"
            "| Planning | framer |\n| Implementation | crafter |\n"
            "| Automation | yes |\n| Merge | the orchestrator |\n"
            f"| Branch | {BRANCH} |\n\nAnswered today.\n",
        )
        want = (
            "Review: through the review chain; Destination: open the pull request; "
            "Planning: framer; Implementation: crafter; Automation: yes; "
            "Merge: the orchestrator"
        )
        for form in (False, True):
            assert held_in_list(drawn(item, form))[1] == [want]

    def test_accepts_a_round_as_its_count_of_findings_by_severity_in_first_seen_order(
        self, repo
    ):
        """S6 of #1873: a round whose findings carry `should`, `must` and
        `must` has the line `1 should, 2 must`, the value as written and the
        order of the first finding that carries it, which is neither the
        values' sorted order nor their counts' order, and a round with no
        finding the line `no finding`; no finding's heading stands in the
        list."""
        findings = [
            {"severity": "should", "heading": "Alpha symptom"},
            {"severity": "must", "heading": "Beta symptom"},
            {"severity": "must", "heading": "Gamma symptom"},
        ]
        item = build(
            repo,
            phases=[1],
            rounds={1: round_record(findings=findings), 2: round_record()},
        )
        for form in (False, True):
            lines = drawn(item, form)
            held = held_in_list(lines)
            assert held[4] == ["1 should, 2 must"]
            assert held[6] == [PATH.NO_FINDING]
            assert "symptom" not in "\n".join(lines)

    def test_accepts_a_fix_as_the_findings_numbers_under_each_close_word(self, repo):
        """S7 of #1873: a round whose findings 1 and 3 close `fixed`, 2
        closes `deferred #45` and 4 has no close has the fix's line `fixed 1,
        3; deferred 2 #45; open 4`: each word in the order of the first
        finding that carries it, the numbers of its findings joined by `, `,
        a deferral's home after its number. No commit and no word of an
        `answer:` line stands in it."""
        findings = [
            {"verdict": "fixed abcdef2", "answer": "the writer keeps it now"},
            {"verdict": "deferred #45"},
            {"verdict": "fixed abcdef3", "answer": "kept at abcdef5"},
            {},
        ]
        item = build(repo, phases=[1], rounds={1: round_record(findings=findings)})
        want = "fixed 1, 3; deferred 2 #45; open 4"
        for form in (False, True):
            lines = drawn(item, form)
            assert held_in_list(lines)[5] == [want]
            said = "\n".join(lines)
            assert "abcdef" not in said and "writer keeps" not in said

    def test_accepts_a_phase_with_no_record_as_its_delivers_cell_then_the_words(
        self, repo
    ):
        """S10 of #1873, the other steps: a phase whose plan row holds a
        `Delivers` cell and no phase record has the cell, `; `, and
        `NO_PHASE_RECORD`, or the words alone where the cell is empty."""
        item = build(repo, plan_text=plan([(1, "", "The slice"), (2, "", "")]))
        held = held_in_list(drawn(item))
        assert held[3] == [f"The slice; {PATH.NO_PHASE_RECORD}"]
        assert held[4] == [PATH.NO_PHASE_RECORD]

    def test_accepts_a_question_as_its_summary_and_its_option_in_bold_and_no_other_cell(
        self, repo
    ):
        """S1 and S2 of #1873: a row whose `Summary` cell reads `Which reader
        reads the table?` and whose `Status` names the option `One reader` in
        bold has the one line `Which reader reads the table?: **One
        reader**` in either form, an open row `<summary>: open`, and no word
        of the `Question` cell or of the `Status` cell's prose stands in the
        list."""
        item = build(
            repo,
            questions=questions_of(
                ("Q1", "Which reader reads the table?", "One reader"),
                ("Q2", "Which cut?", "open"),
            ),
        )
        for form in (False, True):
            lines = drawn(item, form)
            held = held_in_list(lines)
            assert held[3] == ["Which reader reads the table?: **One reader**"]
            assert held[4] == ["Which cut?: open"]
            assert "whole question" not in "\n".join(lines)
            assert "answered today" not in "\n".join(lines)

    @pytest.mark.parametrize(
        "row, line",
        [
            (
                "| Q1 | | A question | a person | **a** | a | answered x: **a** |",
                "no summary: **a**",
            ),
            ("| Q1 | | A question | a person | **a** | a | open |", "no summary: open"),
            (
                "| Q1 | Which? | A question | a person | **a** | a | answered x: a |",
                "Which?: no option named",
            ),
            (
                "| Q1 | Which? | A question | a person | **a** | a | answered x: **A** |",
                "Which?: no option named",
            ),
            (
                "| Q1 | | A question | a person | **a** | a | answered x: a |",
                "no summary: no option named",
            ),
        ],
        ids=[
            "no summary, an option named",
            "no summary, open",
            "no option, written in words",
            "an option differing in a letter's case",
            "neither",
        ],
    )
    def test_accepts_a_row_that_agentic_pr_body_refuses_as_the_fixed_words(
        self, repo, row, line
    ):
        """S3 and S4 of #1873: `agentic path` refuses nothing, and gives a row
        with no summary the line `no summary: ` followed by its option or
        `open`, a row whose `Status` names no option, one written in words or
        one whose bold name differs from the option's in a letter's case,
        `<summary>: no option named`, and a row lacking both the two words."""
        questions = (
            "# Questions\n\n| # | Summary | Question | Who can answer | "
            "Options & what each implies | Default until answered | Status |\n"
            f"|---|---|---|---|---|---|---|\n{row}\n"
        )
        item = build(repo, questions=questions)
        for form in (False, True):
            assert held_in_list(drawn(item, form))[3] == [line]
        assert notes_of(item) == []

    def test_refuses_to_compose_a_commits_id_in_any_line_or_label(self, repo):
        """H1: a phase's `Status` commit, a round's `target:` commit, a
        `fixed` close's commit, the commits a close's `answer:` line names
        and a gate's `run:` commits stand in no keyword, edge or line of
        either form."""
        record = round_record(
            target="abcdef1",
            findings=[
                {
                    "verdict": "fixed abcdef2",
                    "answer": "abcdef5 holds the fix",
                    "regression": "round-1#1",
                }
            ],
        )
        item = build(
            repo,
            phases=[1],
            plan_text=plan([(1, "fedcba9")]),
            rounds={1: round_record(target="abcdef1"), 2: record},
            gate=run_block("abcdef3"),
            inspection=verdict(sha="abcdef4"),
        )
        for form in (False, True):
            said = "\n".join(drawn(item, form))
            for commit in (
                "fedcba9",
                "abcdef1",
                "abcdef2",
                "abcdef3",
                "abcdef4",
                "abcdef5",
            ):
                assert commit not in said, (form, commit)
            assert "1234567" not in said

    def test_accepts_a_title_of_another_shape_as_the_keyword_alone(self, repo):
        """H2: a design whose first line does not open `# Design: ` draws
        the `frame` step with no line in the list."""
        item = build(repo, design="Design notes\n\n# Design: later\n")
        assert held_in_list(drawn(item))[2] == []
        assert held_in_list(drawn(item, True))[2] == []

    def test_refuses_to_copy_a_record_a_step_was_not_read_from(self, repo):
        """H2: a step not read holds the one line `not read` in the list
        and nothing copied."""
        item = build(repo, phases=[1], rounds={1: "prose only, no block\n"})
        assert "- 4 round 1 not read now\n  - not read" in "\n".join(
            content(drawn(item))
        )
        assert held_in_list(drawn(item))[4] == ["not read"]

    def test_accepts_a_line_of_any_length_whole_in_the_list_and_none_in_the_flow(
        self, repo
    ):
        """S4: a summary longer than 80 characters, and a `Delivers` cell of
        80, stand whole in the list under the flow of both forms, no line of
        the flow holds either, and no line of the drawing ends in a cut. Seen
        red against `run_path.py` as `6079831d2` holds it, which held the
        first 77 characters and `...` in the flow."""
        long = "A summary that runs on " + "and on " * 12 + "to its end?"
        exact = "x" * 80
        item = build(
            repo,
            phases=[1],
            plan_text=plan([(1, "", exact)]),
            questions=questions_of(("Q1", long, "open")),
        )
        for form in (False, True):
            lines = drawn(item, form)
            held = held_in_list(lines)
            assert held[3] == [f"{long}: open"] and held[4] == [exact]
            flow_text = "\n".join(lines[: lines.index("")])
            assert "A summary" not in flow_text and exact not in flow_text, form
            assert not [line for line in lines if line.endswith("...")], form

    def test_accepts_the_questions_then_the_judgments_after_the_list(self, repo):
        """S7, H2, H6: where HEAD's history does not hold the commit a
        round's `target:` line names, as in a tree that holds the work
        item's squash, the rows of `frame/questions.md`, each as its `#` cell
        with its summary and chosen option under it, and then the
        `Judgment` cell of each row of the plan's judgments of the run, each
        kind under its fixed line, in its table's order, stand after the
        steps, none in the flow and no `frame changed` step there, one line
        on stderr says the history was not read for their places, and the
        exit code is 0."""
        questions = questions_of(
            ("Q1", "Which reader?", "me"),
            ("Q2", "Which length?", "open"),
        )
        item = build(
            repo,
            phases=[1],
            plan_text=plan(judgments=[("2026-12-04", "First?"), ("2026-12-05", "B")]),
            questions=questions,
            rounds={1: round_record(target="abcdef1")},
        )
        write(item, "frame/design.md", "# Design\n\nfolded\n")
        commit(repo, "docs: fold it")
        lines = drawn(item)
        assert "frame changed" not in "\n".join(lines)
        said = notes_of(item)
        assert [n.split(" (")[0] for n in said] == [
            PATH.HISTORY_NOT_READ.split(" (")[0]
        ]
        assert "round 1" in said[0]
        assert PATH.main([item]) == 0
        assert content(lines)[-10:] == [
            "",
            PATH.QUESTIONS_LINE,
            "- Q1",
            "  - Which reader?: **me**",
            "- Q2",
            "  - Which length?: open",
            "",
            PATH.JUDGMENTS_LINE,
            "- First?",
            "- B",
        ]
        assert "2026-12-04" not in "\n".join(lines)
        for form in (False, True):
            flow_text = "\n".join(drawn(item, form)[: drawn(item, form).index("")])
            assert "Which" not in flow_text and "First" not in flow_text

    def test_accepts_a_questions_header_of_another_release_by_its_three_cells(
        self, repo
    ):
        """S6, H7: a table whose header opens with `#` and holds `Question`
        and `Status` among other cells is read by those three, and its row
        is drawn at the step the history places it, with the line `no
        summary: open` since the header holds no `Summary` cell."""
        questions = (
            "# Questions\n\n## Rows\n\n"
            "| # | Question | Who can answer | Options | Default | Status |\n"
            "|---|---|---|---|---|---|\n| Q1 | Which? | a person | a | a | open |\n"
        )
        item = build(repo, questions=questions)
        assert "- 3 question Q1\n  - no summary: open\n" in "\n".join(drawn(item))
        assert notes_of(item) == []

    def test_accepts_a_questions_table_whose_pipes_hold_no_space(self, repo):
        """S6, H7: a table line is a line `lib/tables.py` reads as a row, so a
        table written with no space beside its pipes is a table line, and
        its row is drawn."""
        questions = (
            "# Questions\n\n|#|Question|Status|\n|---|---|---|\n|Q1|Which?|open|\n"
        )
        item = build(repo, questions=questions)
        assert "- 3 question Q1\n  - no summary: open\n" in "\n".join(drawn(item))
        assert notes_of(item) == []

    def test_accepts_an_indented_questions_table_under_a_header_in_a_comment(
        self, repo
    ):
        """S5 of #1844, H1: a table indented two spaces is read as
        `lib/tables.py` reads it, and a header inside a closed comment above
        it is no header of the questions' table, so the row is drawn and
        nothing is said on stderr. Seen red against `_questions_header` as
        it stood before #1844, which read the header from every line of the
        file, the comment's among them, and so refused the table."""
        questions = (
            "# Questions\n\n<!--\n| # | Question | Who | Status |\n-->\n\n"
            "  | # | Question | Status |\n  |---|---|---|\n  | Q1 | Which? | open |\n"
        )
        item = build(repo, questions=questions)
        assert "- 3 question Q1\n  - no summary: open\n" in "\n".join(drawn(item))
        assert notes_of(item) == []

    @pytest.mark.parametrize(
        "questions",
        [
            None,
            "# Questions\n\n| # | Question | Status |\n|---|---|---|\n",
            "# Questions\n\nNo question is open: the tree answered each.\n",
            "# Questions\n\n```\n| # | Question | Status |\n|---|---|---|\n```\n",
            "# Questions\n\n|\n",
            "# Questions\n\n|   \n",
            "# Questions\n\n| a \\\\| b |\n",
            "# Questions\n\n<!--\n| Q1 | Which? | a person | a | a | open |\n-->\n",
        ],
        ids=[
            "no file",
            "no row",
            "no table line",
            "a table line only in a fence",
            "a lone pipe",
            "a pipe and spaces",
            "a pipe after two backslashes",
            "a row in a closed comment",
        ],
    )
    def test_refuses_to_say_anything_of_questions_absent_or_with_no_row(
        self, repo, questions
    ):
        """S6, H7 of #1805, and S2, S3 and S4 of #1844: no
        `frame/questions.md`, a table with no row, or a file that holds no
        table line as `lib/questions.py` reads one, a line holding only a
        pipe or a pipe and spaces, a pipe after an even run of backslashes
        and a row in a closed comment or a fence among them, draws no
        question and says nothing on stderr."""
        item = build(repo, questions=questions)
        assert PATH.QUESTIONS_LINE not in drawn(item)
        assert not [n for n in notes_of(item) if n.startswith("frame/questions.md")]

    @pytest.mark.parametrize(
        "questions",
        [
            "# Questions\n\n| # | Question | Status |\n|---|---|---|\n| Q1 | a |\n",
            "# Questions\n\n| a | b |\n|---|---|\n| 1 | 2 |\n",
            "# Questions\n\n  | Q1 | Which? | a person | a | a | open |\n",
            "# Questions\n\n| a \\| b |\n",
            "# Questions\n\n| # | Question | Status |\n|---|---|\n",
        ],
        ids=[
            "a row its reader refuses",
            "a table line under no header H7 finds",
            "an indented row",
            "a pipe after one backslash",
            "a delimiter row of another width",
        ],
    )
    def test_refuses_a_questions_table_its_reader_refuses_with_one_line(
        self, repo, questions
    ):
        """S6, H7 of #1805, and S1, S3 and S6 of #1844: a questions table
        its reader refuses, a header over a delimiter row of another width
        among them, or a file that holds a table line and no header H7
        finds, an indented row and a row whose pipe follows one backslash
        among them, draws no row, one note names the file and the reader's
        sentence, and the exit code is 0."""
        item = build(repo, questions=questions)
        assert PATH.QUESTIONS_LINE not in drawn(item)
        said = [n for n in notes_of(item) if n.startswith("frame/questions.md: ")]
        assert len(said) == 1 and "table" in said[0]
        assert PATH.main([item]) == 0

    def test_refuses_to_copy_judgments_from_a_plan_with_no_such_table(
        self, repo, tmp_path
    ):
        """S6: a plan whose judgments' section holds no table draws no
        judgment and no fixed line, one note names the plan, and the exit
        code stays 0; a plan with no such section says nothing."""
        item = build(repo, plan_text="# Plan\n\n## Judgments of the run\n\nnone\n")
        assert PATH.JUDGMENTS_LINE not in drawn(item)
        said = [n for n in notes_of(item) if "Judgment" in n]
        assert len(said) == 1 and said[0].startswith("frame/plan.md: ")
        assert PATH.main([item]) == 0
        other = git_repo(tmp_path / "other")
        text = plan([(1, "", "")]).split("\n## Judgments of the run")[0]
        item = build(other, plan_text=text, phases=[1])
        assert PATH.JUDGMENTS_LINE not in drawn(item)
        assert notes_of(item) == []
        assert held_in_list(drawn(item))[3] == []

    def placed(self, repo):
        """A work item whose history places each kind of row: Q1 asked with
        the records, then answered in one commit that adds a judgment and
        folds the design; phase 1 built and closed with a second judgment;
        round 1 reviewing a later commit; then Q2 and a third judgment in
        one commit after it. `(item, commits)`, the commits by name."""
        item = build(
            repo,
            design="# Design: the work\n",
            plan_text=plan([(1, "")]),
            questions=questions_of(("Q1", "Which reader?", "open")),
        )
        commits = {"asked": git(repo, "rev-parse", "HEAD").stdout.strip()}
        write(item, "frame/questions.md", questions_of(("Q1", "Which reader?", "me")))
        write(item, "frame/plan.md", plan([(1, "")], [("d", "J0 at the answer")]))
        write(item, "frame/design.md", "# Design: the work\n\nfolded\n")
        commits["answered"] = commit(repo, "docs: fold Q1's answer")
        write(repo, "built.py", "x = 1\n")
        commits["built"] = commit(repo, "fix: the build")
        write(item, "trail/phases/phase-1.md", "# Phase\n")
        write(
            item,
            "frame/plan.md",
            plan([(1, commits["built"][:9])], [("d", "J0 at the answer"), ("d", "J1")]),
        )
        commit(repo, "docs: phase 1")
        write(repo, "built.py", "x = 2\n")
        commits["reviewed"] = commit(repo, "fix: more")
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=commits["reviewed"][:9], base="nowhere"),
        )
        commit(repo, "docs: round 1")
        write(
            item,
            "frame/questions.md",
            questions_of(("Q1", "Which reader?", "me"), ("Q2", "Which cut?", "open")),
        )
        write(
            item,
            "frame/plan.md",
            plan(
                [(1, commits["built"][:9])],
                [("d", "J0 at the answer"), ("d", "J1"), ("d", "J2")],
            ),
        )
        commit(repo, "docs: ask Q2")
        return item, commits

    def test_accepts_each_question_judgment_and_change_where_the_history_places_it(
        self, repo
    ):
        """S1, S11, S12, H5: a question stands at the commit that answered
        it and not where its row was added, its `Status` cell after its
        summary, `: ` and its chosen option in the list; within that commit
        the question stands first, the judgment it added next and the change
        of the frame last; a judgment stands
        after the phase whose `Status` commit its commit's history holds; a
        question and a judgment added after round 1 stand after it; no row
        stands after the list and nothing is said on stderr. Both forms hold
        the one flow."""
        item, _commits = self.placed(repo)
        assert labels(item) == [
            (1, "routing"),
            (2, "frame"),
            (3, "question Q1"),
            (4, "judgment"),
            (5, "frame changed"),
            (6, "phase 1"),
            (7, "judgment"),
            (8, "round 1"),
            (9, "question Q2"),
            (10, "judgment"),
            (None, "gate 1 now"),
            (None, "inspection 1"),
        ]
        for form in (False, True):
            lines = drawn(item, form)
            held = held_in_list(lines)
            assert held[3] == ["Which reader?: **me**"]
            assert held[4] == ["J0 at the answer"]
            assert held[5] == [
                "`frame/design.md`; `frame/plan.md`: `Judgments of the run`; "
                "`frame/questions.md`"
            ]
            assert held[7] == ["J1"]
            assert held[9] == ["Which cut?: open"]
            assert held[10] == ["J2"]
            assert [d for d in shape(lines, form)[1] if d[1] is None] == []
            assert PATH.QUESTIONS_LINE not in lines
            assert PATH.JUDGMENTS_LINE not in lines
        assert read_flow(drawn(item), False) == read_flow(drawn(item, True), True)
        assert "- 3 question Q1\n  - Which reader?: **me**\n" in "\n".join(drawn(item))
        assert notes_of(item) == []

    def test_accepts_a_judgment_where_the_commit_that_reworded_it_places_it(self, repo):
        """S11: a judgment whose `Judgment` cell a later commit rewrote stands
        where the rewriting commit places it, and not where its row was
        first added."""
        item, _commits = self.placed(repo)
        write(
            item,
            "frame/plan.md",
            plan(
                [(1, _commits["built"][:9])],
                [("d", "J0 reworded"), ("d", "J1"), ("d", "J2")],
            ),
        )
        commit(repo, "docs: reword J0")
        names = [name for _n, name in labels(item)]
        assert names[2:5] == ["question Q1", "frame changed", "phase 1"]
        held = held_in_list(drawn(item))
        assert held[9] == ["J2"]
        assert held[10] == ["J0 reworded"]

    def test_accepts_a_row_no_commit_holds_after_the_rows_a_commit_dates(self, repo):
        """S8: a question and a judgment that stand on disk as no commit
        holds them stand after the last step that has a commit, after each
        row a commit dates there: as a commit made now would stand."""
        item, commits = self.placed(repo)
        write(
            item,
            "frame/questions.md",
            questions_of(
                ("Q1", "Which reader?", "me"),
                ("Q2", "Which cut?", "open"),
                ("Q3", "Not yet committed?", "open"),
            ),
        )
        write(
            item,
            "frame/plan.md",
            plan(
                [(1, commits["built"][:9])],
                [("d", "J0 at the answer"), ("d", "J1"), ("d", "J2"), ("d", "J3")],
            ),
        )
        names = [name for _n, name in labels(item)]
        assert names[7:13] == [
            "round 1",
            "question Q2",
            "judgment",
            "question Q3",
            "judgment",
            "gate 1 now",
        ]
        held = held_in_list(drawn(item))
        assert held[11] == ["Not yet committed?: open"]
        assert held[12] == ["J3"]

    def test_accepts_an_answer_written_on_disk_where_no_commit_answers_it(self, repo):
        """S8, H5: a question answered on disk and not yet committed has no
        commit that holds its answer, so it stands where a commit made now
        would, after round 1, with the answer the disk holds in the list."""
        item, _commits = self.placed(repo)
        write(
            item,
            "frame/questions.md",
            questions_of(("Q1", "Which reader?", "me"), ("Q2", "Which cut?", "80")),
        )
        assert labels(item)[8:10] == [(9, "judgment"), (10, "question Q2")]
        assert held_in_list(drawn(item))[10] == ["Which cut?: **80**"]

    def test_refuses_to_place_a_row_where_git_does_not_read_the_records(self, tmp_path):
        """S7: outside a checkout the questions and the judgments stand after
        the list, the flow holds none, and one line says the history was not
        read for their places."""
        item = tmp_path / "item"
        write(item, "routing.md", routing())
        write(item, "frame/questions.md", questions_of(("Q1", "Which?", "open")))
        write(item, "frame/plan.md", plan(judgments=[("d", "J")]))
        lines = drawn(str(item))
        assert content(lines)[-6:] == [
            PATH.QUESTIONS_LINE,
            "- Q1",
            "  - Which?: open",
            "",
            PATH.JUDGMENTS_LINE,
            "- J",
        ]
        notes = notes_of(str(item))
        assert len(notes) == 1
        assert notes[0].startswith(PATH.HISTORY_NOT_READ.split(" (")[0])
        assert "question" not in "\n".join(lines[: lines.index("")])

    @pytest.mark.parametrize("kind", ["questions", "judgments"])
    def test_refuses_to_place_one_kind_of_row_where_git_does_not_read_the_records(
        self, tmp_path, kind
    ):
        """S7: outside a checkout, a work item that holds no design and rows
        of one kind alone, questions or judgments, still has one line say
        the history was not read for their places."""
        item = tmp_path / "item"
        write(item, "routing.md", routing())
        if kind == "questions":
            write(item, "frame/questions.md", questions_of(("Q1", "Which?", "open")))
        else:
            write(item, "frame/plan.md", plan(judgments=[("d", "J")]))
        assert notes_of(str(item)) == [PATH.HISTORY_NOT_READ.format(why=PATH.OUTSIDE)]

    @pytest.mark.parametrize("asked", ["--show-toplevel", "log"])
    def test_refuses_to_place_a_row_where_git_gives_no_answer(
        self, repo, monkeypatch, asked
    ):
        """S7: where git gives no answer, asked for the top of the checkout
        or for the commits that changed the frame, the history places
        nothing, the question stands after the list, and the line names
        git's own sentence."""
        item = build(repo, questions=questions_of(("Q1", "Which?", "open")))
        real = PATH.GITCMD.git

        def silent(root, *args, **kwargs):
            if asked in args:
                raise PATH.GITCMD.Unrun(("git", *args), "git gave no answer")
            return real(root, *args, **kwargs)

        monkeypatch.setattr(PATH.GITCMD, "git", silent)
        assert notes_of(item) == [
            PATH.HISTORY_NOT_READ.format(why="git gave no answer")
        ]
        assert content(drawn(item))[-3:] == [
            PATH.QUESTIONS_LINE,
            "- Q1",
            "  - Which?: open",
        ]

    @pytest.mark.parametrize(
        "where, why",
        [
            ("no commit", PATH.HISTORY.NOT_LISTED),
            pytest.param(
                "a line break",
                "a path of the work item holds a line break",
                marks=pytest.mark.skipif(
                    os.name == "nt", reason="no Windows path holds a line break"
                ),
            ),
        ],
    )
    def test_refuses_to_place_a_row_where_git_lists_no_history_of_the_frame(
        self, tmp_path, where, why
    ):
        """S7: in a repository with no commit, or where the work item's path
        holds a line break, which `lib/record_history.py#versions` cannot
        ask git for, the history places nothing and the line names why,
        whatever the commits that changed `frame/design.md` would say."""
        repo = tmp_path / "repo"
        if where == "no commit":
            repo.mkdir()
            git(repo, "init", "-q")
            item = repo / ITEM
        else:
            repo = git_repo(repo)
            item = repo / "agentory" / "threads" / "1-x\ny"
        write(item, "routing.md", routing())
        write(item, "frame/design.md", "# Design\n")
        write(item, "frame/questions.md", questions_of(("Q1", "Which?", "open")))
        if where != "no commit":
            commit(repo, "the records")
        assert notes_of(str(item)) == [PATH.HISTORY_NOT_READ.format(why=why)]

    def withheld_run(self, repo):
        """S19's run: phase 1 built at a commit; round 1 reviewing a later
        one, its finding closed `fixed` at a commit after it; a run of the
        gate, then a withheld inspection, each naming a later commit; a
        judgment and a change of the frame committed after that
        inspection's `target:` commit; round 2 reviewing a commit after
        them; a second run of the gate, and a cleared inspection naming a
        commit after it. `(item, commits)`, the commits by name."""
        item = build(repo, design="# Design: the work\n", plan_text=plan([(1, "")]))
        commits = {}
        write(repo, "built.py", "x = 1\n")
        commits["built"] = commit(repo, "fix: the build")
        write(item, "trail/phases/phase-1.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, commits["built"][:9])]))
        commits["reviewed"] = commit(repo, "docs: phase 1")
        target = commits["reviewed"][:9]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=target, findings=[{}], base="nowhere"),
        )
        commit(repo, "docs: round 1")
        write(repo, "built.py", "x = 2\n")
        commits["fixed"] = commit(repo, "fix: round 1")
        closed = {"verdict": f"fixed {commits['fixed'][:9]}"}
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=target, findings=[closed], base="nowhere"),
        )
        commits["gated"] = commit(repo, "docs: close round 1")
        write(item, "trail/gate.md", run_block(commits["gated"][:9]))
        commits["inspected"] = commit(repo, "docs: the gate")
        withheld = verdict("withheld", commits["inspected"][:9])
        write(item, "inspection.md", withheld)
        commit(repo, "docs: the inspection")
        write(
            item,
            "frame/plan.md",
            plan([(1, commits["built"][:9])], [("d", "J after the inspection")]),
        )
        write(item, "frame/design.md", "# Design: the work\n\nrepaired\n")
        commits["repaired"] = commit(repo, "docs: fold the inspection")
        write(
            item,
            "trail/rounds/round-2.md",
            round_record(target=commits["repaired"][:9], base="nowhere"),
        )
        commits["gated again"] = commit(repo, "docs: round 2")
        runs = (
            run_block(commits["gated"][:9])
            + "\n"
            + run_block(commits["gated again"][:9])
        )
        write(item, "trail/gate.md", runs)
        commits["inspected again"] = commit(repo, "docs: the gate again")
        cleared = verdict("cleared", commits["inspected again"][:9])
        write(item, "inspection.md", withheld + "\n" + cleared)
        commit(repo, "docs: cleared")
        return item, commits

    def test_accepts_the_steps_in_the_order_of_the_commits_they_name(self, repo):
        """S7, S19 of #1842, H1, H5: a run of the gate, a withheld
        inspection, the judgment and the change of the frame committed after
        that inspection's `target:` commit, round 2, a second run of the
        gate and a cleared inspection stand in the order of their commits,
        in both forms, each run of the gate a `gate` step of its own. The
        runs of the gate and the inspections carry their own numbers, `gate
        1`, `inspection 1`, `gate 2` and `inspection 2`, and no number of
        the drawing, every other step is numbered from 1, and the body's
        section holds the same steps without the gate and the inspections,
        each with the number the command gives it (#1847). Seen red against
        `run_path.py` as #1842's round 3 reviewed it, which drew one `gate`
        step and the inspections after round 2, and against `run_path.py` as
        `6079831d2` holds it, which numbered the runs of the gate and the
        inspections, so the command drew `10 round 2` where the section
        drew `8 round 2`."""
        item, _commits = self.withheld_run(repo)
        assert labels(item) == [
            (1, "routing"),
            (2, "frame"),
            (3, "phase 1"),
            (4, "round 1"),
            (5, "fix 1"),
            (None, "gate 1"),
            (None, "inspection 1"),
            (6, "judgment"),
            (7, "frame changed"),
            (8, "round 2"),
            (None, "gate 2"),
            (None, "inspection 2"),
        ]
        for form in (False, True):
            lines = drawn(item, form)
            assert shape(lines, form)[0] == labels(item)
            decisions = shape(lines, form)[1]
            assert ("inspection 1", "cleared?", "no") in decisions
            assert ("inspection 2", "cleared?", "yes") in decisions
            held = held_in_list(lines)
            assert held[6] == ["J after the inspection"]
            assert held[7] == [
                "`frame/design.md`; `frame/plan.md`: `Judgments of the run`"
            ]
            assert held["inspection 1"] == ["why"]
        assert read_flow(drawn(item), False) == read_flow(drawn(item, True), True)
        assert notes_of(item) == []
        section = texts(PATH.section(item))
        assert shape(section, True)[0] == [
            (1, "routing"),
            (2, "frame"),
            (3, "phase 1"),
            (4, "round 1"),
            (5, "fix 1"),
            (6, "judgment"),
            (7, "frame changed"),
            (8, "round 2"),
        ]
        assert [line for line in section if line.startswith("- ")] == [
            "- 1 routing",
            "- 2 frame",
            "- 3 phase 1",
            "- 4 round 1",
            "- 5 fix 1",
            "- 6 judgment",
            "- 7 frame changed",
            "- 8 round 2",
        ]

    def test_accepts_each_row_after_the_step_whose_commit_it_follows(self, repo):
        """S19, H5: a judgment committed after a round's `target:` commit and
        before the commit its close names stands after the round's decision
        and before its fix; a judgment the `fixed` commit first holds stands
        after the fix; a phase whose `Status` commit follows the fix stands
        after it; a judgment the commit a run of the gate names first holds
        stands before that `gate` step, and one an inspection's `target:`
        commit first holds before that inspection. Seen red against `run_path.py` as
        #1842's round 3 reviewed it, which drew every phase before every round and
        a judgment after a round after its fix."""
        item = build(repo, plan_text=plan([(1, ""), (2, "")]))
        write(repo, "built.py", "x = 1\n")
        built = commit(repo, "fix: phase 1")[:9]
        write(item, "trail/phases/phase-1.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, built), (2, "")]))
        target = commit(repo, "docs: phase 1")[:9]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=target, findings=[{}], base="nowhere"),
        )
        commit(repo, "docs: round 1")
        rows = [("d", "J before the fix")]
        write(item, "frame/plan.md", plan([(1, built), (2, "")], rows))
        commit(repo, "docs: a judgment")
        rows.append(("d", "J at the fix"))
        write(item, "frame/plan.md", plan([(1, built), (2, "")], rows))
        write(repo, "built.py", "x = 2\n")
        fixed = commit(repo, "fix: round 1")[:9]
        write(repo, "built.py", "x = 3\n")
        second = commit(repo, "fix: phase 2")[:9]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(
                target=target, findings=[{"verdict": f"fixed {fixed}"}], base="nowhere"
            ),
        )
        write(item, "trail/phases/phase-2.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, built), (2, second)], rows))
        commit(repo, "docs: close round 1, phase 2")
        rows.append(("d", "J at the gate's run"))
        write(item, "frame/plan.md", plan([(1, built), (2, second)], rows))
        gated = commit(repo, "docs: a judgment the gate ran over")[:9]
        write(item, "trail/gate.md", run_block(gated))
        commit(repo, "docs: the gate")
        rows.append(("d", "J at the inspection's target"))
        write(item, "frame/plan.md", plan([(1, built), (2, second)], rows))
        inspected = commit(repo, "docs: a judgment the inspection read")[:9]
        write(item, "inspection.md", verdict("cleared", inspected))
        commit(repo, "docs: the inspection")
        assert labels(item) == [
            (1, "routing"),
            (2, "frame"),
            (3, "phase 1"),
            (4, "round 1"),
            (5, "judgment"),
            (6, "fix 1"),
            (7, "judgment"),
            (8, "phase 2"),
            (9, "judgment"),
            (None, "gate 1"),
            (10, "judgment"),
            (None, "inspection 1"),
        ]
        held = held_in_list(drawn(item))
        assert [held[5], held[7], held[9], held[10]] == [
            ["J before the fix"],
            ["J at the fix"],
            ["J at the gate's run"],
            ["J at the inspection's target"],
        ]
        assert PATH.HISTORY_NOT_READ.split(" (")[0] not in "\n".join(notes_of(item))

    def test_refuses_to_order_a_step_where_the_history_does_not_hold_a_run(self, repo):
        """S7, H5: a run of the gate that names a commit HEAD's history does
        not hold places no row and orders no step: the steps stand in
        #1805's order, the judgment after the list, and the line on stderr
        names the `run:` line. Seen red against `run_path.py` as #1842's
        round 3 reviewed it, which read no `run:` line."""
        item, commits = self.withheld_run(repo)
        runs = run_block(commits["gated"][:9]) + "\n" + run_block("abcdef9")
        write(repo / ITEM, "trail/gate.md", runs)
        assert [name for _n, name in labels(item)] == [
            "routing",
            "frame",
            "phase 1",
            "round 1",
            "fix 1",
            "round 2",
            "gate 1",
            "gate 2",
            "inspection 1",
            "inspection 2",
        ]
        assert notes_of(item) == [
            PATH.HISTORY_NOT_READ.format(
                why=PATH.UNHELD.format(what="the `run:` line", step="gate 2")
            )
        ]
        assert content(drawn(item))[-2:] == [
            PATH.JUDGMENTS_LINE,
            "- J after the inspection",
        ]

    @pytest.mark.parametrize("what", ["phase", "round", "fix", "inspection"])
    def test_refuses_to_order_a_step_whose_other_commit_the_history_lacks(
        self, repo, what
    ):
        """S7, H5 of #1842: a phase's `Status` commit, a round's `target:`
        commit, a close's `fixed` commit or an inspection's `target:`
        commit that HEAD's history does not hold orders no step and places
        no row, and the line on stderr names the cell or the line of the
        record that names it. Each member was seen red with the mutant of
        its path in `_named` (#1846)."""
        item, commits = self.withheld_run(repo)
        if what == "phase":
            judged = [("d", "J after the inspection")]
            write(repo / ITEM, "frame/plan.md", plan([(1, "abcdef9")], judged))
            said = PATH.UNHELD.format(what="the `Status` cell", step="phase 1")
        elif what == "round":
            unheld = round_record(target="abcdef9", base="nowhere")
            write(repo / ITEM, "trail/rounds/round-2.md", unheld)
            said = PATH.UNHELD.format(what="the `target:` line", step="round 2")
        elif what == "fix":
            closed = [{"verdict": "fixed abcdef9"}]
            write(
                repo / ITEM,
                "trail/rounds/round-1.md",
                round_record(
                    target=commits["reviewed"][:9], findings=closed, base="nowhere"
                ),
            )
            said = PATH.UNHELD.format(what="a `fixed` verdict", step="fix 1")
        else:
            withheld = verdict("withheld", commits["inspected"][:9])
            write(
                repo / ITEM,
                "inspection.md",
                withheld + "\n" + verdict("cleared", "abcdef9"),
            )
            said = PATH.UNHELD.format(what="the `target:` line", step="inspection 2")
        expected = [PATH.HISTORY_NOT_READ.format(why=said)]
        if what == "inspection":
            # The newest verdict reads `cleared` and names a commit this
            # repository cannot resolve, which whether it has lapsed (#1856)
            # says before the history does.
            unseen = (
                "the inspection names `abcdef9`, which this repository cannot resolve"
            )
            expected.insert(0, PATH.LAPSE_NOT_READ.format(why=unseen))
        assert notes_of(item) == expected
        assert content(drawn(item))[-2:] == [
            PATH.JUDGMENTS_LINE,
            "- J after the inspection",
        ]

    def test_accepts_a_row_no_commit_holds_after_the_last_step_naming_one(self, repo):
        """S8, H5: a judgment on disk that no commit holds stands after the
        last step, in the drawing's order, that names a commit, here the
        cleared inspection. Seen red against `run_path.py` as #1842's
        round 3 reviewed it, which placed it after round 2 and before the gate."""
        item, commits = self.withheld_run(repo)
        write(
            repo / ITEM,
            "frame/plan.md",
            plan(
                [(1, commits["built"][:9])],
                [("d", "J after the inspection"), ("d", "J not committed")],
            ),
        )
        assert labels(item)[-2:] == [(None, "inspection 2"), (9, "judgment")]
        assert held_in_list(drawn(item))[9] == ["J not committed"]

    def test_accepts_a_step_to_come_after_each_step_with_a_record(self, repo):
        """S19, H5: after a withheld inspection, the inspection to come
        stands after the judgment, the change of the frame and the round
        that followed the withheld one, and is the marked step."""
        item, commits = self.withheld_run(repo)
        write(repo / ITEM, "trail/gate.md", run_block(commits["gated"][:9]))
        write(
            repo / ITEM,
            "inspection.md",
            verdict("withheld", commits["inspected"][:9]),
        )
        assert [name for _n, name in labels(item)][4:] == [
            "fix 1",
            "gate 1",
            "inspection 1",
            "judgment",
            "frame changed",
            "round 2",
            "inspection 2 now",
        ]

    def test_accepts_a_fix_after_its_round_at_the_latest_commit_its_closes_name(
        self, repo
    ):
        """H5: a fix stands at the latest of the commits its closes' `fixed`
        verdicts name, so a judgment committed between two of them stands
        before the fix; and a fix stands after its round where a close names
        a commit the round's `target:` commit follows."""
        item = build(repo, plan_text=plan([(1, "")]))
        records = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        write(repo, "built.py", "x = 1\n")
        target = commit(repo, "fix: the build")[:9]
        write(repo, "built.py", "x = 2\n")
        first = commit(repo, "fix: finding 1")[:9]
        write(item, "frame/plan.md", plan([(1, "")], [("d", "J between")]))
        commit(repo, "docs: a judgment")
        write(repo, "built.py", "x = 3\n")
        second = commit(repo, "fix: finding 2")[:9]
        closes = [{"verdict": f"fixed {first}"}, {"verdict": f"fixed {second}"}]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=target, findings=closes, base="nowhere"),
        )
        commit(repo, "docs: round 1")
        names = [name for _n, name in labels(item)]
        assert names[2:5] == ["round 1", "judgment", "fix 1"]
        early = [{"verdict": f"fixed {records}"}]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(target=target, findings=early, base="nowhere"),
        )
        names = [name for _n, name in labels(item)]
        assert names.index("fix 1") == names.index("round 1") + 1

    def test_accepts_a_fix_with_no_fixed_close_right_after_its_round(self, repo):
        """H5 of #1842: a fix whose closes name no `fixed` commit has a
        record and names no commit, so it stays right after its round,
        before a phase whose `Status` commit follows the round's `target:`
        commit (#1846)."""
        item = build(repo, plan_text=plan([(1, ""), (2, "")]))
        write(repo, "built.py", "x = 1\n")
        built = commit(repo, "fix: phase 1")[:9]
        write(item, "trail/phases/phase-1.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, built), (2, "")]))
        target = commit(repo, "docs: phase 1")[:9]
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(
                target=target, findings=[{"verdict": "rejected"}], base="nowhere"
            ),
        )
        write(repo, "built.py", "x = 2\n")
        second = commit(repo, "fix: phase 2")[:9]
        write(item, "trail/phases/phase-2.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, built), (2, second)]))
        commit(repo, "docs: phase 2")
        names = [name for _n, name in labels(item)]
        assert names[2:6] == ["phase 1", "round 1", "fix 1", "phase 2"]

    def test_accepts_a_fix_with_an_open_finding_right_after_its_round(self, repo):
        """H5 of #1842: a fix whose finding has no close yet has a record and
        names no commit, so it stays right after its round, before a run of
        the gate whose `run:` commit follows the round's `target:` commit,
        and is the marked step; it is no step to come (#1846)."""
        target = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        record = round_record(target=target, findings=[{}], base="nowhere")
        item = build(repo, phases=[1], rounds={1: record})
        head = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        write(item, "trail/gate.md", run_block(head))
        commit(repo, "docs: the gate")
        names = [name for _n, name in labels(item)]
        assert names[2:6] == ["phase 1", "round 1", "fix 1 now", "gate 1"]

    def test_accepts_a_record_not_read_right_after_the_step_before_it(self, repo):
        """H5 of #1842: a round record its reader refuses has a record and
        names no commit, so it stays right after the step before it, before
        a later round whose `target:` line names a commit; it is no step to
        come (#1846)."""
        item = build(repo, phases=[1], rounds={1: "no block in here\n"})
        target = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        write(
            item, "trail/rounds/round-2.md", round_record(target=target, base="nowhere")
        )
        commit(repo, "docs: round 2")
        names = [name for _n, name in labels(item)]
        assert names[2:5] == ["phase 1", "round 1 not read now", "round 2"]

    def test_accepts_a_phase_at_its_status_commit_before_its_record_stands(self, repo):
        """H5 of #1842: a phase whose `Status` cell names a commit and whose
        phase record does not stand yet stands at that commit, before a
        round whose `target:` commit follows it, and is the marked step; it
        is no step to come (#1846)."""
        item = build(repo, plan_text=plan([(1, "")]))
        write(repo, "built.py", "x = 1\n")
        built = commit(repo, "fix: phase 1")[:9]
        write(item, "frame/plan.md", plan([(1, built)]))
        target = commit(repo, "docs: phase 1's status")[:9]
        write(
            item, "trail/rounds/round-1.md", round_record(target=target, base="nowhere")
        )
        commit(repo, "docs: round 1")
        names = [name for _n, name in labels(item)]
        assert names[2:4] == ["phase 1 now", "round 1"]

    def test_accepts_a_row_a_phases_status_commit_holds_after_the_phase(self, repo):
        """H5 of #1842: a phase closed at the commit its `Status` cell names,
        so a judgment that commit first holds stands after the phase; only a
        round, a run of the gate and an inspection read the tree at their
        own commit (#1846)."""
        item = build(repo, plan_text=plan([(1, "")]))
        write(repo, "built.py", "x = 1\n")
        write(item, "frame/plan.md", plan([(1, "")], [("d", "J at the build")]))
        built = commit(repo, "fix: phase 1")[:9]
        write(item, "trail/phases/phase-1.md", "# Phase\n")
        write(item, "frame/plan.md", plan([(1, built)], [("d", "J at the build")]))
        commit(repo, "docs: phase 1")
        names = [name for _n, name in labels(item)]
        assert names[2:4] == ["phase 1", "judgment"]

    def test_accepts_the_questions_of_one_commit_before_its_judgments(self, repo):
        """H5 of #1842: within one commit the questions stand before the
        judgments, each kind in its table's order, so a judgment the commit
        adds stands after the second question it answers (#1846)."""
        asked = questions_of(("Q1", "Which?", "open"), ("Q2", "Which cut?", "open"))
        item = build(repo, plan_text=plan(), questions=asked)
        answered = questions_of(("Q1", "Which?", "me"), ("Q2", "Which cut?", "80"))
        write(item, "frame/questions.md", answered)
        write(item, "frame/plan.md", plan(judgments=[("d", "J")]))
        commit(repo, "docs: answer both")
        names = [name for _n, name in labels(item)]
        assert names[2:5] == ["question Q1", "question Q2", "judgment"]

    def test_refuses_a_design_that_cannot_be_read_as_utf_8_as_not_read(self, repo):
        """S6: a `frame/design.md` that is no UTF-8 text draws the `frame`
        step with the keyword `not read`, and the list holds `not read` alone
        under it, one line on stderr names the file, and the exit code is
        0."""
        item = build(repo, phases=[1])
        (repo / ITEM / "frame" / "design.md").write_bytes(b"# Design: \xff\xfe\n")
        assert labels(item)[1] == (2, "frame not read")
        for form in (False, True):
            assert held_in_list(drawn(item, form))[2] == ["not read"]
        assert "- 2 frame not read\n  - not read\n- 3" in "\n".join(drawn(item))
        said = [n for n in notes_of(item) if n.startswith("frame/design.md: ")]
        assert len(said) == 1 and "UTF-8" in said[0]
        assert PATH.main([item]) == 0


def lanes_of(lines):
    """`(titles, held, after)` the Mermaid block LINES draws in lanes: the
    lanes' titles in the order they are declared; for each, the keywords of
    the steps and the decisions and `end` nodes inside it, keyed by the
    lane's title; and the lines after the last lane."""
    titles, held, at, last = [], {}, None, 0
    for number, line in enumerate(lines):
        if found := re.fullmatch(r'    subgraph \w+\["(.*)"\]', line):
            at = found[1]
            titles.append(at)
            held[at] = []
        elif line == "    end":
            at, last = None, number
        elif at is not None:
            held[at].append(line.strip())
    return titles, held, lines[last + 1 :]


class Test_draw:
    def test_accepts_both_forms_as_one_flow_with_one_content(self, repo):
        """S13: the same numbered steps in the same order, the same lines in
        each, the same decisions with the same answers, the same edges back
        and the same marked step, and the same list."""
        first = round_record(
            findings=[{"verdict": "fixed abcdef2", "answer": "kept [it] | `x`"}]
        )
        second = round_record(
            findings=[{"regression": "round-1#1", "recurs": "round-1#1"}]
        )
        item = build(repo, phases=[1], rounds={1: first, 2: second})
        text, fancy = drawn(item), drawn(item, True)
        assert read_flow(text, False) == read_flow(fancy, True)
        assert content(text) == content(fancy)
        # H3: an edge's label is copied from its line, so its `#` and colon
        # stand as entity codes in the Mermaid form.
        edges = [line for line in fancy if "-.->" in line]
        assert edges and all(
            '|"regression#58; round#45;1#35;1"|' in line
            or '|"recurs#58; round#45;1#35;1"|' in line
            for line in edges
        ), edges
        assert fancy[0] == "```mermaid"
        assert fancy[fancy.index("") - 1] == "```"
        assert any(n.endswith("now") for _i, n in shape(text, False)[0])

    def test_accepts_a_round_with_findings_as_yes_with_no_count(self, repo):
        """H1, S9: findings of either severity answer `yes`, and none `no`."""
        record = round_record(findings=[{"severity": "should"}, {"severity": "must"}])
        item = build(repo, phases=[1], rounds={1: record})
        assert (4, "findings?", "yes") in shape(drawn(item, True), True)[1]
        assert (4, "findings?", "yes") in shape(drawn(item), False)[1]

    def test_refuses_a_copied_character_that_would_break_the_block(self, repo):
        """S2, H1, H2: a heading, a `Delivers` cell, a question's cells and a
        heading of the frame a change names that hold a double quote, a
        bracket, a brace, a pipe, a backtick, three backticks, a `details`
        tag, a `#` and a closing keyword stand in no node and on no edge of
        the Mermaid block, and the list under it holds them as the records
        spell them. The commit's subject is no line (#1852). A severity of
        another word or script is copied, and no line on stderr names it."""
        trouble = 'a "q" [b] {c} d|e `f` ``` <details> #3 Closes #12'
        cell = trouble.replace("|", "\\|")
        heading = 'a "q" [b] {c} d|e `f`'
        item = build(
            repo,
            phases=[1],
            plan_text=plan([(1, "", cell)]),
            questions=questions_of(("Q1", cell, "o")),
        )
        write(item, "frame/design.md", f"# Design\n\n## {heading}\n\nfolded\n")
        git(repo, "commit", "-qam", trouble)
        write(repo, "built.py", "x = 1\n")
        target = commit(repo, "fix: the build")
        record = round_record(
            target=target, findings=[{"heading": trouble}, {"severity": '높음"x'}]
        )
        write(item, "trail/rounds/round-1.md", record)
        commit(repo, "docs: round 1")
        lines = drawn(item, True)
        block = lines[1 : lines.index("") - 1]
        for line in block:
            found = re.fullmatch(r'\s+n\d+(?:\["(.*)"\]| -->\|"(.*)"\| \S+)', line)
            if not found:
                continue
            inside = found[1] or found[2]
            for char in '"[]{}|`<>':
                assert char not in inside, (char, line)
            assert "#" not in re.sub(r"#[0-9]+;", "", inside), line
        assert "```" not in "\n".join(block)
        assert "Closes #12" not in "\n".join(block)
        held = held_in_list(lines)
        assert [name for _n, name in shape(lines, True)[0][2:6]] == [
            "question Q1",
            "frame changed",
            "phase 1",
            "round 1",
        ]
        assert held[3] == [f"{trouble}: **o**"]
        assert "Closes" not in "\n".join(block) and "<br>" not in "\n".join(block)
        assert held[4] == [f"`frame/design.md`: `` {heading} ``"]
        assert held[5] == [trouble]
        assert held[6] == ['1 must, 1 높음"x']
        assert not [n for n in notes_of(item) if "severity" in n]

    def test_refuses_a_questions_number_and_answer_as_themselves_in_the_block(
        self, repo
    ):
        """S2, H1, H2: in the Mermaid form a question's node holds `question`
        and its `#` cell written as entity codes, and nothing else, and the
        edge that leaves it carries no label; neither form's flow holds its
        `Question` or its `Status` cell, and the list holds both whole. Seen
        red against `run_path.py` as `6079831d2` holds it, which held the
        `Question` cell after a `<br>` and the `Status` cell cut on the
        edge."""
        status = 'yes "yes" [by] `me`' + ", and on" * 12
        item = build(repo, questions=questions_of(("Q-1", "Which?", status)))
        fancy = drawn(item, True)
        node = next(line for line in fancy if "question" in line)
        assert node == '        n3["3 question Q#45;1"]', node
        assert "    n3 --> ngate1" in fancy
        assert not [line for line in fancy if line.startswith("    n3 -->|")]
        for form in (False, True):
            lines = drawn(item, form)
            flow_text = "\n".join(lines[: lines.index("")])
            assert "Which" not in flow_text and "answered" not in flow_text, form
            assert held_in_list(lines)[3] == [f"Which?: **{status}**"]

    def test_accepts_a_drawing_that_follows_the_records_it_is_read_from(self, repo):
        """S10: a close block appended to a finding changes the step the
        drawing marks."""
        item = build(repo, phases=[1], rounds={1: round_record(findings=[{}])})
        before = drawn(item)
        write(
            item,
            "trail/rounds/round-1.md",
            round_record(findings=[{"verdict": "fixed abcdef2"}]),
        )
        after = drawn(item)
        assert before != after
        assert (5, "fix 1 now") in shape(before, False)[0]
        assert (5, "fix 1") in shape(after, False)[0]

    def test_refuses_an_earlier_drawing_once_a_close_says_what_it_did(self, repo):
        """S9, H2: a close block appended to an open finding changes the
        fix's line in the list under either form from `open` to the close's
        word, and no word of its `answer:` line, so a drawing held from
        before the close differs from the one the records now give."""
        item = build(repo, phases=[1], rounds={1: round_record(findings=[{}])})
        closed = {"verdict": "fixed abcdef2", "answer": "kept the last line"}
        for form in (False, True):
            before = drawn(item, form)
            write(item, "trail/rounds/round-1.md", round_record(findings=[closed]))
            after = drawn(item, form)
            write(item, "trail/rounds/round-1.md", round_record(findings=[{}]))
            assert content(after) != content(before)
            assert held_in_list(before)[5] == ["open 1"]
            assert held_in_list(after)[5] == ["fixed 1"]

    def test_accepts_only_ascii_in_the_fixed_text_of_either_form(self, repo):
        """H1: every fixed character is ASCII; a record's text is copied as
        it stands, so the case holds none that is not."""
        item = build(repo, phases=[1], rounds={1: round_record(findings=[{}])})
        for form in (False, True):
            assert "\n".join(drawn(item, form)).isascii()

    PERSON = "The person and the orchestrator"
    BUILD = "The parties that build"
    CHECK = "The parties that check"

    def block(self, lines):
        return lines[: lines.index("")]

    def test_accepts_one_flowchart_lr_of_three_lanes_in_their_order(self, repo):
        """S2, H1: the block opens with `flowchart LR`, then declares the
        lane of the person and the orchestrator, the lane of the parties that
        build and the lane of the parties that check, in that order, each
        title of ASCII; each edge stands after the last lane."""
        item, _commits = Test_flow().withheld_run(repo)
        lines = self.block(drawn(item, True))
        assert lines[:2] == ["```mermaid", "flowchart LR"]
        titles, _held, after = lanes_of(lines)
        assert titles == [self.PERSON, self.BUILD, self.CHECK]
        assert all(title.isascii() for title in titles)
        assert not [line for line in after if "subgraph" in line]
        assert "    n1 --> n2" in after

    def test_refuses_to_declare_a_lane_that_holds_no_node(self, repo):
        """H1 as #1872's correction row after its first inspection withheld
        states it: a work item built by the session with no
        `frame/design.md` and a round that found nothing has no step of the
        parties that build, so neither the body's section nor
        `agentic path --mermaid` declares that lane, and the two lanes left
        stand in H1's order. Seen red against `run_path.py` before that fix,
        which declared every lane whether or not it held a node."""
        plan_text = (
            "# Plan\n\n## Judgments of the run\n\n"
            "| Date | Judgment | Grounds | Judged against |\n|---|---|---|---|\n"
            "| d | Which prefix the pull request's title takes: `refactor:`. "
            "| g | a |\n"
        )
        item = build(
            repo, design=False, plan_text=plan_text, rounds={1: round_record()}
        )
        for lines in (texts(PATH.section(item)), drawn(item, True)):
            titles, held, _after = lanes_of(self.block(lines))
            assert titles == [self.PERSON, self.CHECK], titles
            assert all(held[title] for title in titles), held

    def test_accepts_each_kind_of_step_in_the_lane_of_its_party(self, repo):
        """S2, H1: `routing`, each `question` and each `judgment` stand in the
        lane of the person and the orchestrator; `frame`, each `frame
        changed`, each `phase` and each `fix` in the lane of the parties that
        build; each `round` with its decision, each run of the gate and each
        `inspection` with its decision in the lane of the parties that
        check, and the `end` node in the lane of the decision it follows.
        Seen red against `run_path.py` as `f0ad3b7a` draws it, which holds no
        lane."""
        item, _commits = Test_flow().placed(repo)
        _titles, held, _after = lanes_of(self.block(drawn(item, True)))
        words = {
            lane: [
                re.fullmatch(r'n\w+\["(?:\d+ )?(\w+).*"\]', n)[1]
                for n in nodes
                if n.startswith("n")
            ]
            for lane, nodes in held.items()
        }
        for word in ("routing", "question", "judgment"):
            assert word in words[self.PERSON]
            assert word not in words[self.BUILD] + words[self.CHECK]
        for word in ("frame", "phase"):
            assert word in words[self.BUILD]
            assert word not in words[self.PERSON] + words[self.CHECK]
        for word in ("round", "gate", "inspection"):
            assert word in words[self.CHECK]
            assert word not in words[self.PERSON] + words[self.BUILD]
        assert not [w for w in words[self.PERSON] if w not in PATH.LANE_OF]

    def test_accepts_a_fix_a_decision_and_the_end_in_the_lane_of_their_step(self, repo):
        """H1: a `fix` stands with the parties that build, the `findings?`
        and `cleared?` decisions with the parties that check, and the `end`
        node after the last decision in the lane of that decision."""
        item, _commits = Test_flow().withheld_run(repo)
        _titles, held, _after = lanes_of(self.block(drawn(item, True)))
        assert [n for n in held[self.BUILD] if " fix " in n]
        assert not [n for n in held[self.CHECK] if " fix " in n]
        assert [n for n in held[self.CHECK] if n.startswith("d") and "findings?" in n]
        assert [n for n in held[self.CHECK] if n.startswith("d") and "cleared?" in n]
        assert [n for n in held[self.CHECK] if n.startswith("e") and '"end"' in n]
        assert not [n for n in held[self.BUILD] + held[self.PERSON] if n[0] in "de"]

    def test_accepts_a_pass_and_a_refusal_in_two_classes(self, repo):
        """S3, H1: a decision answered `yes` to `findings?` or `no` to
        `cleared?` is in one class, and one answered `no` to `findings?` or
        `yes` to `cleared?` in the other. Seen red with `REFUSALS` holding
        `(CLEARED_QUESTION, YES)` in place of `(CLEARED_QUESTION, "no")`."""
        item, _commits = Test_flow().withheld_run(repo)
        whole = drawn(item, True)
        lines = self.block(whole)
        classes = {}
        for line in lines:
            if found := re.fullmatch(r"    class ([\w,]+) (\w+)", line):
                classes[found[2]] = found[1].split(",")
        # round 1 findings yes, round 2 no, inspection 1 no, inspection 2 yes
        # (`withheld_run`): the decisions' ids are d<step>.
        steps = shape(whole, True)[0]
        number = {name: n for n, name in steps if n is not None}
        refused = classes[PATH.REFUSED_CLASS]
        passed = classes[PATH.PASSED_CLASS]
        assert sorted(refused) == sorted([f"d{number['round 1']}", "dinspection1"]), (
            classes
        )
        assert sorted(passed) == sorted([f"d{number['round 2']}", "dinspection2"]), (
            classes
        )
        assert f"    classDef {PATH.REFUSED_CLASS} {PATH.REFUSED_STYLE}" in lines
        assert f"    classDef {PATH.PASSED_CLASS} {PATH.PASSED_STYLE}" in lines
        assert PATH.REFUSED_STYLE != PATH.PASSED_STYLE

    def test_accepts_an_undecided_inspection_in_neither_class(self, repo):
        """S3 as the frame's correction row states it (round 1's finding 1):
        an inspection answered `undecided` waits on a person, so its
        decision is in neither the pass class nor the refusal class, while
        the round's `findings? no` beside it stays a pass. Seen red against
        `run_path.py`, which put every answer outside `REFUSALS` in the pass
        class."""
        item = build(
            repo,
            plan_text=plan([(1, "")]),
            phases=[1],
            rounds={1: round_record()},
            gate=run_block(),
            inspection=verdict("undecided"),
        )
        lines = self.block(drawn(item, True))
        # The inspection's decision is drawn, so the case reads a drawing
        # that holds it.
        assert any(line.strip().startswith("dinspection1{") for line in lines), lines
        classes = {}
        for line in lines:
            if found := re.fullmatch(r"    class ([\w,]+) (\w+)", line):
                classes[found[2]] = found[1].split(",")
        held = [name for name, ids in classes.items() if "dinspection1" in ids]
        assert held == [], classes
        assert any(
            d.startswith("d") and d != "dinspection1"
            for d in classes.get(PATH.PASSED_CLASS, [])
        ), classes

    def test_accepts_the_marked_step_in_its_own_class(self, repo):
        """H1: the marked step keeps its own class, which no decision's class
        holds."""
        item = build(repo, plan_text=plan([(1, "a1"), (2, "")]), phases=[1])
        lines = self.block(drawn(item, True))
        assert "    class n4 now" in lines
        assert "    classDef now fill:#ffd,stroke:#333" in lines
        _titles, held, _after = lanes_of(lines)
        assert any(
            n.startswith("n4[") and n.endswith('now"]') for n in held[self.BUILD]
        )

    def test_accepts_the_bodys_section_in_the_same_lanes_with_no_gate(self, repo):
        """S1, H1: the section draws the same three lanes, holds each step
        that has ended in its lane, and holds no run of the gate and no
        inspection."""
        item, _commits = Test_flow().withheld_run(repo)
        lines = texts(PATH.section(item))
        titles, held, _after = lanes_of(self.block(lines))
        assert titles == [self.PERSON, self.BUILD, self.CHECK]
        check = " ".join(held[self.CHECK])
        assert "round" in check and "gate" not in check and "inspection" not in check
        assert "routing" in " ".join(held[self.PERSON])
        assert "phase" in " ".join(held[self.BUILD])


class Test_section:
    def test_accepts_the_ended_steps_in_their_order_and_numbers(self, repo):
        """H4, S3: the Mermaid form of the steps that have ended, each with
        the number `agentic path` gives it, in a fenced block, the same
        nodes `agentic path --mermaid` draws for them, then a blank line and
        the list of the same steps as the command lists them, each line of
        the list with the path of the record its text is copied from, and
        each line of the block and the blank line with none."""
        first = round_record(
            findings=[{"heading": "It drops a line", "verdict": "fixed abcdef2"}]
        )
        item = build(repo, phases=[1], rounds={1: first, 2: round_record()})
        pairs = PATH.section(item)
        lines = texts(pairs)
        assert lines[0] == "```mermaid" and lines[lines.index("") - 1] == "```"
        assert shape(lines, True)[0] == [
            (1, "routing"),
            (2, "frame"),
            (3, "phase 1"),
            (4, "round 1"),
            (5, "fix 1"),
            (6, "round 2"),
        ]
        held = held_in_list(lines)
        assert held[4] == ["1 must"]
        assert held[5] == ["fixed 1"]
        drawing = drawn(item, True)
        nodes = {line for line in lines if re.match(r'\s+n\d+\["', line)}
        assert nodes and nodes <= set(drawing[: drawing.index("")])
        listed = content(lines)
        assert listed == content(drawing)[: len(listed)]
        assert all(record is None for _line, record in pairs[: lines.index("") + 1])
        assert dict(pairs[lines.index("") + 1 :]) == {
            "- 1 routing": "routing.md",
            f"  - Review: {CHAIN}; Destination: open the pull request": "routing.md",
            "- 2 frame": "frame/design.md",
            "- 3 phase 1": "frame/plan.md",
            "- 4 round 1": "trail/rounds/round-1.md",
            "  - 1 must": "trail/rounds/round-1.md",
            "- 5 fix 1": "trail/rounds/round-1.md",
            "  - fixed 1": "trail/rounds/round-1.md",
            "- 6 round 2": "trail/rounds/round-2.md",
            "  - no finding": "trail/rounds/round-2.md",
        }

    def test_accepts_an_answer_that_leads_outside_the_section_as_the_end(self, repo):
        """H4: a round with an open finding is drawn, its fix is not, and the
        answer `yes` ends at `end`."""
        item = build(repo, phases=[1], rounds={1: round_record(findings=[{}])})
        lines = texts(PATH.section(item))
        assert not any("fix 1" in line for line in lines)
        assert any('|"yes"| e' in line for line in lines), lines
        assert any(line.strip().endswith('(["end"])') for line in lines)

    def test_refuses_a_gate_an_inspection_a_mark_and_a_records_prose(self, repo):
        """H4, S16: a work item with its gate and a withheld inspection
        beside it draws the same section as without them, the section marks
        no step, and it holds no prose of a record that no step copies."""
        rounds = {1: round_record()}
        item = build(repo, phases=[1], rounds=rounds)
        before = PATH.section(item)
        write(item, "trail/gate.md", run_block())
        write(item, "inspection.md", verdict("cleared"))
        assert PATH.section(item) == before
        text = "\n".join(texts(before))
        for word in ("gate", "inspection", "now", "Why it matters"):
            assert word not in text

    def test_refuses_a_section_for_a_work_item_with_no_round(self, repo):
        """S17: no round record, no line."""
        assert PATH.section(build(repo, phases=[1])) == []

    def test_accepts_each_question_and_judgment_the_history_places(self, repo):
        """H4, S14: the section holds each question, an open one among them,
        each judgment and each change of the frame at the step the history
        places it, numbered as `agentic path` numbers it, with a question's
        answer under its cell in the list, and none of the rows the command
        lists at no step."""
        item, _commits = Test_flow().placed(repo)
        lines = texts(PATH.section(item))
        steps, _decisions, _backs = shape(lines, True)
        assert steps == [
            (1, "routing"),
            (2, "frame"),
            (3, "question Q1"),
            (4, "judgment"),
            (5, "frame changed"),
            (6, "phase 1"),
            (7, "judgment"),
            (8, "round 1"),
            (9, "question Q2"),
            (10, "judgment"),
        ]
        held = held_in_list(lines)
        assert held[3] == ["Which reader?: **me**"]
        assert held[9] == ["Which cut?: open"]
        assert PATH.QUESTIONS_LINE not in lines
        assert PATH.JUDGMENTS_LINE not in lines

    def test_accepts_the_same_placed_rows_after_the_gate_the_inspection_and_merges(
        self, repo
    ):
        """S16 of #1842, H4, H5: for a work item whose history places a
        question, a judgment and a change of the frame, commits that touch
        only `trail/gate.md` or `inspection.md`, whatever commit either then
        names, one HEAD's history holds or one it does not, a merge of the base into the
        branch, and a merge commit whose first parent is the base, checked
        out as a pull request check whose checkout names no `ref:` checks
        out GitHub's merge ref, leave
        the section as it was, line for line. Seen red with `--first-parent`
        added to `lib/record_history.py#_log`'s `git log`, which moves every
        placed row at the merge ref, and with `section` reading the gate and
        the inspections as `agentic path` does, which takes each placed row
        out once a record names a commit HEAD's history does not hold."""
        item, _commits = Test_flow().placed(repo)
        before = PATH.section(item)
        assert any("question Q1" in line for line, _record in before), before
        head = git(repo, "rev-parse", "HEAD").stdout.strip()[:9]
        for rel, held, unheld in (
            ("trail/gate.md", run_block(head), run_block("abcdef9")),
            ("inspection.md", verdict("withheld", head), verdict("cleared", "abcdef9")),
        ):
            write(repo / ITEM, rel, held)
            commit(repo, f"docs: {rel}")
            assert PATH.section(item) == before, rel
            write(repo / ITEM, rel, held + "\n" + unheld)
            commit(repo, f"docs: {rel} again")
            assert PATH.section(item) == before, rel
        branch = git(repo, "branch", "--show-current").stdout.strip()
        root = git(repo, "rev-list", "--max-parents=0", "HEAD").stdout.strip()
        git(repo, "checkout", "-q", "-b", "the-base", root)
        write(repo, "base.txt", "the base moved\n")
        commit(repo, "the base moves")
        git(repo, "checkout", "-q", branch)
        git(repo, "merge", "-q", "--no-edit", "the-base")
        assert PATH.section(item) == before, "a merge of the base"
        head = git(repo, "rev-parse", "HEAD").stdout.strip()
        git(repo, "checkout", "-q", "the-base")
        write(repo, "base.txt", "the base moved again\n")
        commit(repo, "the base moves again")
        git(repo, "merge", "-q", "--no-ff", "--no-edit", head)
        git(repo, "checkout", "-q", "--detach", "HEAD")
        assert PATH.section(item) == before, "the merge ref"

    def test_refuses_a_row_the_history_does_not_place(self, repo):
        """H4, S7: where HEAD's history does not hold a round's `target:`
        commit, the section holds no question, no judgment and no change of
        the frame, and none of the lines that stand after the command's
        list."""
        item = build(
            repo,
            phases=[1],
            plan_text=plan([(1, "")], [("d", "J")]),
            questions=questions_of(("Q1", "Which?", "open")),
            rounds={1: round_record(target="abcdef1")},
        )
        text = "\n".join(texts(PATH.section(item)))
        for word in ("question", "judgment", "Which", PATH.QUESTIONS_LINE):
            assert word not in text

    def test_accepts_a_change_of_the_frame_with_its_parts_and_no_edge_back(self, repo):
        """H4, S14 of #1842, H3 of #1852: a `frame changed` step has ended,
        so the section holds it with the parts of the frame its commit
        changed, in place of its subject, and no edge back to `frame`,
        numbered as `agentic path` numbers it."""
        item = build(repo, phases=[1])
        write(item, "frame/design.md", "# Design\n\n## Scope\n\nfolded\n")
        git(repo, "commit", "-qam", "docs: fold it")
        folded = git(repo, "rev-parse", "HEAD").stdout.strip()
        write(repo, "built.py", "x = 1\n")
        target = commit(repo, "fix: the build")
        write(item, "trail/rounds/round-1.md", round_record(target=target))
        commit(repo, "round 1")
        lines = texts(PATH.section(item))
        steps, _decisions, backs = shape(lines, True)
        assert (3, "frame changed") in steps
        assert held_in_list(lines)[3] == ["`frame/design.md`: `Scope`"]
        assert backs == []
        assert folded[:7] not in "\n".join(lines)
        assert "fold it" not in "\n".join(lines)


class Test_item_of:
    def test_accepts_the_one_work_item_the_checked_out_branch_names(self, tmp_path):
        """S8: no argument, and the worktree's branch is the `Branch` row of
        one work item."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "agentory/README.md", MARKER)
        item = build(repo)
        git(repo, "switch", "-qc", BRANCH)
        assert PATH.item_of(str(repo)) == (item, None)

    @pytest.mark.parametrize(
        "branch, said",
        [("feat/another", "no work item"), (BRANCH, "2 work items")],
    )
    def test_refuses_no_work_item_and_two(self, tmp_path, branch, said):
        """S8: the branch no work item names, and the one two name, draw
        nothing and say what was found."""
        repo = git_repo(tmp_path / "repo")
        write(repo, "agentory/README.md", MARKER)
        build(repo)
        write(repo, "agentory/threads/1796000001-other/routing.md", routing())
        git(repo, "add", "-A")
        git(repo, "commit", "-qm", "another")
        git(repo, "switch", "-qc", branch)
        found, why = PATH.item_of(str(repo))
        assert found is None
        assert why.startswith(said)

    def test_accepts_a_directory_as_the_argument(self, tmp_path):
        assert PATH.item_of(str(tmp_path), str(tmp_path)) == (str(tmp_path), None)

    def test_refuses_an_argument_that_is_no_directory(self, tmp_path):
        found, why = PATH.item_of(str(tmp_path), str(tmp_path / "none"))
        assert found is None and "is no directory" in why


class Test_main:
    def test_accepts_a_work_item_and_prints_the_drawing_with_exit_0(self, repo, capsys):
        item = build(repo, phases=[1])
        assert PATH.main([item]) == 0
        out = capsys.readouterr().out
        assert out.splitlines()[0].strip() == "1 routing"

    def test_accepts_the_mermaid_flag_before_or_after_the_item(self, repo, capsys):
        item = build(repo)
        assert PATH.main(["--mermaid", item]) == 0
        first = capsys.readouterr().out
        assert PATH.main([item, "--mermaid"]) == 0
        assert capsys.readouterr().out == first
        assert first.startswith("```mermaid\n")

    @pytest.mark.parametrize("argv", [["none"], []], ids=["no directory", "no item"])
    def test_refuses_what_names_no_work_item_with_exit_2_and_no_stdout(
        self, tmp_path, capsys, argv
    ):
        """S8: an argument that is no directory, and no argument where the
        worktree's branch names no work item: the exit code is 2, stdout holds
        nothing and stderr opens `agentic path:`."""
        argv = [str(tmp_path / name) for name in argv]
        assert PATH.main(argv, cwd=str(tmp_path)) == 2
        said = capsys.readouterr()
        assert said.out == ""
        assert said.err.startswith("agentic path: ")

    def test_refuses_an_unknown_flag_with_the_parsers_exit_2(self, repo):
        with pytest.raises(SystemExit) as caught:
            PATH.main(["--nothing"])
        assert caught.value.code == 2


class Test_module:
    def test_accepts_a_run_that_writes_nothing(self, repo):
        """S9: after the command, the work item's directory holds the same
        files with the same bytes and git's status is unchanged."""
        item = build(repo, phases=[1], rounds={1: round_record(findings=[{}])})

        def snapshot():
            held = {}
            for where, _dirs, names in os.walk(str(repo)):
                if ".git" in where.split(os.sep):
                    continue
                for name in names:
                    path = os.path.join(where, name)
                    with open(path, "rb") as handle:
                        held[path] = handle.read()
            return held, git(repo, "status", "--porcelain").stdout

        before = snapshot()
        assert PATH.main([item]) == 0
        assert PATH.main(["--mermaid", item]) == 0
        assert snapshot() == before

    def test_accepts_the_command_through_agentic_with_stderr_for_what_it_missed(
        self, repo
    ):
        """H2: `agentic path` runs this script; a record it cannot read is
        one line on stderr and the exit code stays 0."""
        item = build(repo, phases=[1], rounds={1: "nothing\n"})
        done = subprocess.run(
            [sys.executable, os.path.join(ROOT, *TARGET.split("/")), item],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0
        assert done.stderr.startswith("agentic path: trail/rounds/round-1.md")
        assert "round 1 not read now" in done.stdout

    def test_accepts_a_clean_merge_of_a_moved_base_drawn_by_the_script_itself(
        self, repo
    ):
        """S1, H2, on the real path: the script `agentic path` runs, as a
        subprocess in a repository where round 1's one finding is closed
        `fixed`, a run of the gate and a `withheld` verdict name a base that
        was the base's tip when written, and a clean merge of a base that
        gained a commit follows: the drawing's last step is the inspection to
        come marked `now`, with no round and no run of the gate to come after
        the verdict, and stderr is empty. Seen red against `23ece0501`, which
        drew `round 2 now`, `gate 2` and `inspection 2`."""
        item = Test_flow().repaired(repo, [])
        Test_flow().moved(repo)
        git(repo, "merge", "-q", "--no-edit", "base")
        done = subprocess.run(
            [sys.executable, os.path.join(ROOT, *TARGET.split("/")), item],
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0 and done.stderr == ""
        steps = [name for _n, name in shape(done.stdout.splitlines(), False)[0]]
        assert steps[-3:] == ["gate 1", "inspection 1", "inspection 2 now"], steps


test_census = census_case(TARGET)
