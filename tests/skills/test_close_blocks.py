"""`skills/implement/scripts/close_blocks.py`, `agentic close`, one class per
function.

A case writes a round record and a closes file under its `tmp_path`, runs the
command's `main` over them, and reads the record back through the pull
request check's own reader, `chain_check.py#round_read`, so a placement is
judged by the reader the check uses and by no spelling this file chose
(#1867, S1 to S12). The oracle for where a block stands is the record's own
text: every line outside the placed blocks is compared with the line the
record held. Since #2056, `Test__stop` writes a work item's round records
and plan under `tmp_path` and holds the stop at a chain's third finding,
which `lib/chain_stop.py` judges, through the same entry point.
"""

import collections
import os
import pathlib

import conftest
import pytest
from conftest import census_case, load_module

TARGET = "skills/implement/scripts/close_blocks.py"

ROOT = pathlib.Path(conftest.ROOT)
CLOSE = load_module(ROOT / TARGET, "close_blocks_under_test")
CHAIN = CLOSE.CHAIN
FIELDS = CLOSE.FIELDS

FENCE = "`" * 3


def block(*lines):
    """An `iadd` block of LINES."""
    return "\n".join([FENCE + "iadd", *lines, FENCE]) + "\n"


def written(*lines):
    """The block `agentic close` writes for LINES: it opens with `aicd`."""
    return block(*lines).replace(FENCE + "iadd", FENCE + "aicd", 1)


def finding(number, closed=None, tail=""):
    """The section of finding NUMBER: its heading, its finding block, prose, a
    paste-ready fix, and CLOSED, a close block's lines, where it has one."""
    text = (
        f"### {number}. a symptom of {number}\n\n"
        + block("severity: must", "location: `a.py:1`", "evidence: read `a.py:1`")
        + f"\nWhy it matters {number}.\n\n"
        + FENCE
        + f"python\nfix_{number}()\n"
        + FENCE
        + "\n"
    )
    if closed:
        text += "\n" + block(*closed)
    return text + tail


HEAD = (
    "# Review round 1: item\n\n"
    + block("target: 1a2b3c4 against main")
    + "\n## Findings\n\n"
)
CONFIRMATIONS = "\n## Confirmations\n\nWhat holds: it holds.\n"
FIXED = ["verdict: fixed 1a2b3c4", "answer: done", "location: `b.py:2`"]


def record(*sections, tail=CONFIRMATIONS):
    return HEAD + "\n".join(sections) + tail


def closes(*blocks):
    """A closes file: each of BLOCKS, `(number, lines)`, as a block."""
    return "Prose the command does not read.\n\n" + "\n".join(
        block(f"closes: {number}", *lines) for number, lines in blocks
    )


def run(tmp_path, record_text, closes_text, capsys=None):
    """(exit code, record text after, stderr) of the command over the two
    files written under TMP_PATH."""
    path, other = tmp_path / "round-1.md", tmp_path / "closes.md"
    path.write_text(record_text, encoding="utf-8", newline="")
    other.write_text(closes_text, encoding="utf-8", newline="")
    code = CLOSE.main([str(path), str(other)])
    err = capsys.readouterr().err if capsys else ""
    return code, path.read_bytes().decode("utf-8"), err


def verdicts(text):
    """{number: verdict tuple} the check's round reader returns for TEXT,
    and its errors."""
    parsed = CHAIN.round_read(text, "round-1.md")
    return {f.number: f.verdict for f in parsed.findings}, parsed.errors


class Test_place:
    def test_accepts_a_close_after_the_last_line_of_its_findings_section(
        self, tmp_path, capsys
    ):
        """S1: the block stands after the last line of the section that is
        not blank, the record's other lines are as they were, and the check's
        reader returns the finding with the block's verdict."""
        before = record(finding(1), finding(2))
        code, after, err = run(tmp_path, before, closes((2, FIXED)), capsys)
        assert (code, err) == (0, "")
        added = "\n" + written(*FIXED)
        assert after == before.replace(
            "fix_2()\n" + FENCE + "\n" + CONFIRMATIONS,
            "fix_2()\n" + FENCE + "\n" + added + CONFIRMATIONS,
        )
        found, errors = verdicts(after)
        assert errors == []
        assert found == {1: ("open", None), 2: ("fixed", "1a2b3c4")}

    def test_the_last_finding_at_the_end_of_the_file_takes_its_block_there(
        self, tmp_path, capsys
    ):
        """S1: no `## ` heading follows the last finding, and the file's last
        line has no line end: the block follows it on a line of its own."""
        before = record(finding(1), tail="").rstrip("\n")
        code, after, _ = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert code == 0
        assert after == before + "\n\n" + written(*FIXED)
        assert verdicts(after) == ({1: ("fixed", "1a2b3c4")}, [])

    def test_a_block_stands_in_its_section_not_after_a_blank_run(
        self, tmp_path, capsys
    ):
        """S1: blank lines that end a section stay below the block."""
        before = record(finding(1, tail="\n\n"), finding(2))
        code, after, _ = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert code == 0
        assert after.index("verdict: fixed") < after.index("### 2.")
        assert verdicts(after)[0] == {1: ("fixed", "1a2b3c4"), 2: ("open", None)}
        assert after == before.replace(
            "fix_1()\n" + FENCE + "\n",
            "fix_1()\n" + FENCE + "\n\n" + written(*FIXED),
        )

    def test_the_lines_are_the_close_blocks_in_the_close_blocks_order(
        self, tmp_path, capsys
    ):
        """S1: `answer:` and `location:` written before `verdict:` in the
        closes file stand after it in the record, and the block holds no
        `closes:` line."""
        code, after, _ = run(
            tmp_path,
            record(finding(1)),
            closes((1, ["location: `b.py:2`", "answer: done", "verdict: rejected"])),
            capsys,
        )
        assert code == 0
        assert (
            written("verdict: rejected", "answer: done", "location: `b.py:2`") in after
        )
        assert "closes:" not in after

    def test_several_blocks_each_stand_in_their_own_section_in_one_write(
        self, tmp_path, capsys, monkeypatch
    ):
        """S2: blocks in any order, one write."""
        writes = []
        real = CLOSE._replace
        monkeypatch.setattr(
            CLOSE,
            "_replace",
            lambda path, text: writes.append(path) or real(path, text),
        )
        before = record(finding(1), finding(2), finding(3))
        code, after, _ = run(
            tmp_path,
            before,
            closes(
                (3, ["verdict: rejected"]),
                (1, ["verdict: fixed aaaaaaa"]),
                (2, ["verdict: deferred #5", "answer: later"]),
            ),
            capsys,
        )
        assert code == 0
        assert len(writes) == 1
        found, errors = verdicts(after)
        assert errors == []
        assert found == {
            1: ("fixed", "aaaaaaa"),
            2: ("deferred", "#5"),
            3: ("rejected", None),
        }
        for number in (1, 2, 3):
            start = after.index(f"### {number}.")
            end = after.find("### ", start + 1)
            end = len(after) if end < 0 else end
            assert after[start:end].count("verdict:") == 1

    def test_refuses_a_second_close_and_writes_nothing(self, tmp_path, capsys):
        """S3: the finding is named and said closed, and the record's bytes
        are as they were."""
        before = record(finding(1, closed=["verdict: rejected"]), finding(2))
        code, after, err = run(tmp_path, before, closes((1, FIXED), (2, FIXED)), capsys)
        assert code == 1
        assert after == before
        assert "finding 1" in err and "closed already" in err
        assert "rejected" in err

    def test_a_finding_the_record_does_not_hold_is_refused(self, tmp_path, capsys):
        """S4: a number with no `### <n>.` heading."""
        before = record(finding(1))
        code, after, err = run(tmp_path, before, closes((7, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 7" in err and "no `### 7.` finding" in err

    def test_a_record_with_no_findings_section_holds_no_finding(self, tmp_path, capsys):
        """S4: no `## Findings` section."""
        before = "# Review round 1\n\n" + block("target: 1a2b3c4 against main")
        code, after, err = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 1" in err and "no `### 1.` finding" in err

    def test_two_blocks_for_one_finding_are_refused(self, tmp_path, capsys):
        """S5: both lines of the closes file are named."""
        before = record(finding(1))
        text = closes((1, FIXED), (1, ["verdict: rejected"]))
        code, after, err = run(tmp_path, before, text, capsys)
        assert (code, after) == (1, before)
        assert "finding 1" in err and "both close it" in err
        assert "lines 4 and 11" in err

    def test_a_block_the_grammar_refuses_is_named_by_its_line(self, tmp_path, capsys):
        """S6: no `verdict:` line, a verdict of another shape, a key the kind
        does not take, a blank line, and no `closes:` line first."""
        before = record(finding(1))
        cases = {
            "no verdict": (block("closes: 1", "answer: x"), "no `verdict:`", 3),
            "a verdict of another shape": (
                block("closes: 1", "verdict: done"),
                "verdict",
                5,
            ),
            "a key of another kind": (
                block("closes: 1", "verdict: rejected", "severity: must"),
                "no field of a closes block",
                6,
            ),
            "a blank line": (
                block("closes: 1", "verdict: rejected", "", "answer: x"),
                "blank line",
                6,
            ),
            "no closes line": (
                block("verdict: rejected"),
                "opens no `aicd` block",
                4,
            ),
            "a number from 0": (block("closes: 0", "verdict: rejected"), "closes:", 4),
        }
        for name, (text, why, line) in cases.items():
            code, after, err = run(tmp_path, before, "Prose.\n\n" + text, capsys)
            assert (code, after) == (1, before), name
            assert f"closes.md:{line}: " in err, (name, err)
            assert why in err, (name, err)
            assert "nothing was placed" not in err, name

    def test_a_refused_block_stops_the_placement_of_the_blocks_beside_it(
        self, tmp_path, capsys
    ):
        before = record(finding(1), finding(2))
        text = closes((1, FIXED)) + "\n" + block("closes: 2", "answer: x")
        code, after, _ = run(tmp_path, before, text, capsys)
        assert (code, after) == (1, before)

    def test_a_finding_the_reader_cannot_read_is_refused_with_its_reason(
        self, tmp_path, capsys
    ):
        """S7: a finding with no finding block."""
        bare = "### 2. a symptom\n\nProse only.\n"
        before = record(finding(1), bare)
        code, after, err = run(tmp_path, before, closes((2, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 2" in err and "no finding block" in err

    def test_a_bare_finding_gets_its_own_reason_beside_another_refused_block(
        self, tmp_path, capsys
    ):
        """S7: the round block is refused, and the reason printed for the
        finding with no finding block is the finding's own."""
        bare = "### 2. a symptom\n\nProse only.\n"
        before = record(finding(1), bare).replace(
            "target: 1a2b3c4 against main", "target: nonsense"
        )
        code, after, err = run(tmp_path, before, closes((2, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 2" in err and "no finding block" in err

    def test_a_finding_below_a_fence_that_never_closes_is_refused(
        self, tmp_path, capsys
    ):
        """S7: the reader reads no block below an unclosed fence."""
        before = record(
            finding(1), "### 2. a symptom\n\n" + FENCE + "iadd\nseverity: must\n"
        )
        code, after, err = run(tmp_path, before, closes((2, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 2" in err

    def test_a_record_with_no_round_block_is_refused_with_the_readers_reason(
        self, tmp_path, capsys
    ):
        """S7: a record of an older shape, whose findings the reader returns
        none of."""
        before = "# Review round 1\n\n## Findings\n\n" + finding(1)
        code, after, err = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 1" in err and "no round block" in err

    def test_two_headings_with_one_number_are_refused(self, tmp_path, capsys):
        before = record(finding(1), finding(1))
        code, after, err = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert (code, after) == (1, before)
        assert "finding 1" in err and "2 headings" in err

    def test_a_closes_file_with_no_block_places_nothing(self, tmp_path, capsys):
        """S8."""
        before = record(finding(1))
        code, after, err = run(tmp_path, before, "Only prose.\n", capsys)
        assert (code, after) == (1, before)
        assert "holds no `closes:` block, so nothing was placed" in err

    def test_a_fence_that_is_almost_a_block_is_named_and_decides_nothing(
        self, tmp_path, capsys
    ):
        """S11: the line is named on stderr as not read, and the exit is the
        other blocks'."""
        near = FENCE + "iadd extra\ncloses: 1\nverdict: rejected\n" + FENCE + "\n"
        before = record(finding(1), finding(2))
        code, after, err = run(
            tmp_path, before, near + "\n" + closes((2, FIXED)), capsys
        )
        assert code == 0
        assert "closes.md:1: not read:" in err
        assert verdicts(after)[0] == {1: ("open", None), 2: ("fixed", "1a2b3c4")}

    def test_a_closes_file_opened_with_aicd_closes_as_one_opened_with_iadd(
        self, tmp_path, capsys
    ):
        """S6: the closes file's blocks open with `aicd`; the finding closes
        as for `iadd` blocks, and the close block the command writes opens
        with `aicd`."""
        before = record(finding(1))
        text = closes((1, FIXED)).replace(FENCE + "iadd", FENCE + "aicd")
        code, after, err = run(tmp_path, before, text, capsys)
        assert (code, err) == (0, "")
        assert verdicts(after)[0] == {1: ("fixed", "1a2b3c4")}
        assert after.count(FENCE + "aicd") == before.count(FENCE + "aicd") + 1
        assert after.count(FENCE + "iadd") == before.count(FENCE + "iadd")

    def test_a_near_block_alone_leaves_nothing_to_place(self, tmp_path, capsys):
        """S11: a notice decides no exit, so a file of near blocks only is the
        file S8 refuses."""
        near = FENCE + "iadd extra\ncloses: 1\nverdict: rejected\n" + FENCE + "\n"
        before = record(finding(1))
        code, after, err = run(tmp_path, before, near, capsys)
        assert (code, after) == (1, before)
        assert "not read:" in err and "nothing was placed" in err

    def test_a_record_an_earlier_release_closed_by_hand_is_read_as_it_stands(
        self, tmp_path, capsys
    ):
        """S12: the finding closed by hand stays as it was, and the open one
        takes its block; the oracle is the reader."""
        before = record(
            finding(1, closed=["verdict: fixed abc1234", "answer: by hand"]),
            finding(2),
        )
        code, after, _ = run(
            tmp_path, before, closes((2, ["verdict: rejected"])), capsys
        )
        assert code == 0
        assert verdicts(after) == (
            {1: ("fixed", "abc1234"), 2: ("rejected", None)},
            [],
        )
        assert after.startswith(before[: before.index("### 2.")])

    def test_crlf_ends_are_kept(self, tmp_path, capsys):
        """S1: a record whose lines end `\\r\\n` gets a block whose lines do."""
        before = record(finding(1)).replace("\n", "\r\n")
        code, after, _ = run(tmp_path, before, closes((1, FIXED)), capsys)
        assert code == 0
        assert after.replace("\r\n", "").count("\n") == 0
        assert verdicts(after)[0] == {1: ("fixed", "1a2b3c4")}


# The chain of #2053's records as its round 3 left them (#2056, S1 to S4):
# the `severity:`, `reopens:`, `regression:` and `recurs:` lines of each
# round's first finding, with a `location:` line the reader needs. Rounds 1
# and 2 hold their close blocks, round 3's finding stands open, and round 4
# is the record that followed it. The commits the close blocks name are
# stand-ins: the reader reads their shape alone.
CHAIN_2053 = {
    1: ["severity: should", "location: `close_row.py:1`"],
    2: [
        "severity: should",
        "location: `close_row.py:2`",
        "reopens: round-1#1",
        "recurs: round-1#1",
    ],
    3: [
        "severity: should",
        "location: `close_row.py:391-398`",
        "regression: round-2#1",
        "recurs: round-2#1",
    ],
    4: [
        "severity: should",
        "location: `close_row.py:3`",
        "reopens: round-3#1",
        "recurs: round-3#1",
    ],
}
CLOSED_2053 = {
    1: ["verdict: fixed 2b3c4d5", "answer: fixed."],
    2: ["verdict: fixed 3c4d5e6", "answer: fixed."],
}
STOP_OPEN = "Which chain of findings stops the fixes:"
RESTART_OPEN = "Which round starts the chain's count again:"
PREFIX_ROW = "Which prefix the pull request's title takes: `feat:`."
STOP_ROW = f"{STOP_OPEN} `round-3#1`, the chain of `round-1#1` and `round-2#1`."
DEFERRED = ["verdict: deferred #2056", "answer: past the stop."]
REJECTED = ["verdict: rejected", "answer: it does not hold."]
FIXED_2053 = ["verdict: fixed 4d5e6f7", "answer: fixed."]


def chained(*findings):
    """The sections of FINDINGS, each `(lines, closed)`: the finding block's
    LINES and CLOSED, a close block's lines or None, numbered from 1."""
    return [
        f"### {n}. a symptom of {n}\n\n"
        + block(*lines)
        + f"\nWhy it matters {n}.\n"
        + ("\n" + block(*closed) if closed else "")
        for n, (lines, closed) in enumerate(findings, 1)
    ]


def plan_text(*judgments):
    """A plan whose *Judgments of the run* holds a row for each of
    JUDGMENTS."""
    rows = "".join(f"| 2026-12-20 | {j} | grounds | `x` |\n" for j in judgments)
    return (
        "# Implementation Plan: item\n\n## Judgments of the run\n\n"
        "| Date | Judgment | Grounds | Judged against |\n|---|---|---|---|\n" + rows
    )


def work_item(tmp_path, records, plan=None):
    """The `trail/rounds/` of a work item under TMP_PATH holding RECORDS,
    `{name: text}`, and PLAN as its `frame/plan.md` where it is not None."""
    where = tmp_path / "item" / "trail" / "rounds"
    where.mkdir(parents=True)
    for name, text in records.items():
        (where / name).write_text(text, encoding="utf-8", newline="")
    if plan is not None:
        (tmp_path / "item" / "frame").mkdir()
        (tmp_path / "item" / "frame" / "plan.md").write_text(
            plan, encoding="utf-8", newline=""
        )
    return where


def as_2053_left_them(*more):
    """`{name: text}` of #2053's records 1 to 3 as its round 3 left them,
    then MORE, `(lines, closed)` for round 4's findings."""
    records = {
        f"round-{n}.md": record(*chained((CHAIN_2053[n], CLOSED_2053.get(n))))
        for n in (1, 2, 3)
    }
    if more:
        records["round-4.md"] = record(*chained(*more))
    return records


def close_in(where, name, closes_text, capsys):
    """(exit code, whether the record NAME under WHERE is unchanged, the
    record's text after, stderr) of the command given CLOSES_TEXT."""
    path, other = where / name, where.parents[2] / "closes.md"
    other.write_text(closes_text, encoding="utf-8", newline="")
    before = path.read_bytes()
    code = CLOSE.main([str(path), str(other)])
    after = path.read_bytes()
    return code, before == after, after.decode("utf-8"), capsys.readouterr().err


def plan_path(tmp_path):
    return tmp_path / "item" / "frame" / "plan.md"


PAST = (
    "agentic close: finding {n}: `round-{r}#{n}` is a `should` at or after "
    "round 3, where a chain of findings joined by reopens: or recurs: lines "
    "reached its third finding (`round-1#1`, `round-2#1`, `round-3#1`)"
)
FIX_REFUSED = PAST + (
    ", so it takes `deferred #<N>` and no fix, and a commit made for it is "
    "reverted by a new commit\n"
)


def row_refused(tmp_path, n=1, r=3):
    return PAST.format(n=n, r=r) + (
        f", so its close waits for the stop row: a row of `{plan_path(tmp_path)}` "
        f"*Judgments of the run* whose `Judgment` cell opens with `{STOP_OPEN}` "
        "and holds `round-3#1` between backticks"
    )


class Test__stop:
    def test_refuses_a_fixed_close_past_the_stop_with_or_without_the_stop_row(
        self, tmp_path, capsys
    ):
        """S1, H3: #2053's round 3 finding 1, a `should` that ends a chain of
        three, takes no `fixed` close: exit 1, the record unchanged, one
        stderr line, whether or not the stop row stands. Seen red against
        the command before the change, which placed the block."""
        for k, plan in enumerate((plan_text(PREFIX_ROW), plan_text(STOP_ROW))):
            where = work_item(tmp_path / str(k), as_2053_left_them(), plan)
            code, same, _, err = close_in(
                where, "round-3.md", closes((1, FIXED_2053)), capsys
            )
            assert (code, same) == (1, True)
            assert err == FIX_REFUSED.format(n=1, r=3)

    @pytest.mark.parametrize(
        "closed", [DEFERRED, REJECTED], ids=["deferred", "rejected"]
    )
    def test_refuses_any_other_close_past_the_stop_while_no_stop_row_stands(
        self, tmp_path, capsys, closed
    ):
        """S2, H3: with no row opening `Which chain of findings stops the
        fixes:` that names `round-3#1`, a `deferred` or `rejected` close is
        refused, naming the opening and the reference the row is to hold.
        Seen red against the command before the change."""
        where = work_item(tmp_path, as_2053_left_them(), plan_text(PREFIX_ROW))
        code, same, _, err = close_in(where, "round-3.md", closes((1, closed)), capsys)
        assert (code, same) == (1, True)
        assert err == row_refused(tmp_path) + "\n"

    @pytest.mark.parametrize(
        "closed", [DEFERRED, REJECTED], ids=["deferred", "rejected"]
    )
    def test_accepts_any_other_close_past_the_stop_once_the_stop_row_stands(
        self, tmp_path, capsys, closed
    ):
        """S3: with the stop row, the close is placed as any close is."""
        plan = plan_text(PREFIX_ROW, "  " + STOP_ROW)
        where = work_item(tmp_path, as_2053_left_them(), plan)
        code, _, after, err = close_in(where, "round-3.md", closes((1, closed)), capsys)
        assert (code, err) == (0, "")
        found, errors = CHAIN.round_read(after, "round-3.md")[:2]
        assert errors == []
        assert found[0].verdict[0] == closed[0].split()[1]

    def test_refuses_a_fix_in_a_later_round_and_names_the_chain_that_set_the_stop(
        self, tmp_path, capsys
    ):
        """S4: #2053's round 4 finding 1, a `should` reopening round 3's, is
        bound by the chain that set round 3 as the stop round; with the stop
        row its `deferred` close is placed. Seen red against the command
        before the change."""
        records = as_2053_left_them((CHAIN_2053[4], None))
        records["round-3.md"] = record(*chained((CHAIN_2053[3], FIXED_2053)))
        where = work_item(tmp_path, records, plan_text(STOP_ROW))
        code, same, _, err = close_in(
            where, "round-4.md", closes((1, FIXED_2053)), capsys
        )
        assert (code, same) == (1, True)
        assert err == FIX_REFUSED.format(n=1, r=4)
        code, _, _, err = close_in(where, "round-4.md", closes((1, DEFERRED)), capsys)
        assert (code, err) == (0, "")

    def test_accepts_a_fixed_close_of_a_must_past_the_stop(self, tmp_path, capsys):
        """S5: a `must` at the stop round takes its fix, with or without the
        stop row."""
        must = ["severity: must", "location: `a.py:1`"]
        records = as_2053_left_them()
        records["round-3.md"] = record(*chained((CHAIN_2053[3], None), (must, None)))
        where = work_item(tmp_path, records, plan_text(PREFIX_ROW))
        code, _, _, err = close_in(where, "round-3.md", closes((2, FIXED)), capsys)
        assert (code, err) == (0, "")

    def test_accepts_a_close_below_the_stop_round_and_reads_no_row(
        self, tmp_path, capsys
    ):
        """S6: a record numbered below the stop round, and a work item whose
        longest chain holds two findings, read no row: the plan's restart
        row that names no round is not named."""
        plan = plan_text(f"{RESTART_OPEN} no round.")
        records = as_2053_left_them()
        records["round-2.md"] = record(*chained((CHAIN_2053[2], None)))
        where = work_item(tmp_path / "below", records, plan)
        code, _, _, err = close_in(where, "round-2.md", closes((1, FIXED)), capsys)
        assert (code, err) == (0, "")
        del records["round-3.md"]
        records["round-2.md"] = record(*chained((CHAIN_2053[2], None)))
        where = work_item(tmp_path / "two", records, plan)
        code, _, _, err = close_in(where, "round-2.md", closes((1, FIXED)), capsys)
        assert (code, err) == (0, "")

    def test_accepts_a_fix_once_a_restart_row_starts_the_count_after_the_chain(
        self, tmp_path, capsys
    ):
        """S7: the highest round the restart rows name starts the count, and
        a chain with fewer than three findings from it binds nothing."""
        plan = plan_text(f"{RESTART_OPEN} `round-3`.", f"{RESTART_OPEN} `round-2`.")
        where = work_item(tmp_path, as_2053_left_them(), plan)
        code, _, _, err = close_in(where, "round-3.md", closes((1, FIXED_2053)), capsys)
        assert (code, err) == (0, "")

    def test_refuses_each_block_on_its_own_line_and_places_none(self, tmp_path, capsys):
        """S8: a block the stop refuses, a block for no finding and a block
        the command would place: exit 1, nothing placed, one line each."""
        must = ["severity: must", "location: `a.py:1`"]
        records = as_2053_left_them()
        records["round-3.md"] = record(*chained((CHAIN_2053[3], None), (must, None)))
        where = work_item(tmp_path, records, plan_text(STOP_ROW))
        text = closes((1, FIXED_2053), (2, FIXED), (9, FIXED))
        code, same, _, err = close_in(where, "round-3.md", text, capsys)
        assert (code, same) == (1, True)
        assert err.splitlines() == [
            "agentic close: finding 9: the record holds no `### 9.` finding",
            FIX_REFUSED.format(n=1, r=3).rstrip("\n"),
        ]

    def test_accepts_a_severity_word_the_form_does_not_give_and_names_it(
        self, tmp_path, capsys
    ):
        """S9: a word neither `must` nor `should` is named as not read, and
        the block is placed."""
        records = as_2053_left_them()
        lines = ["severity: must, before merge", *CHAIN_2053[3][1:]]
        records["round-3.md"] = record(*chained((lines, None)))
        where = work_item(tmp_path, records, plan_text(PREFIX_ROW))
        code, _, _, err = close_in(where, "round-3.md", closes((1, FIXED)), capsys)
        assert code == 0
        assert err == (
            "agentic close: finding 1: `severity: must, before merge` is "
            "neither `must` nor `should`, so the stop of a chain's third "
            "finding did not read it and decides nothing on it\n"
        )

    def test_refuses_a_row_that_opens_like_a_stop_or_restart_row_and_is_not_one(
        self, tmp_path, capsys
    ):
        """S10: a stop row naming no finding that ends the chain stands for
        none, and a restart row naming no round is named and starts no
        count."""
        plan = plan_text(
            f"{STOP_OPEN} `round-2#1`, the chain's second finding.",
            f"{RESTART_OPEN} round 3.",
        )
        where = work_item(tmp_path, as_2053_left_them(), plan)
        code, same, _, err = close_in(
            where, "round-3.md", closes((1, DEFERRED)), capsys
        )
        assert (code, same) == (1, True)
        assert err.splitlines() == [
            f"agentic close: {plan_path(tmp_path)}:8: the row opens with "
            f"`{RESTART_OPEN}` and holds no `round-<N>` between backticks, so "
            "it was not read and starts no count",
            row_refused(tmp_path),
        ]

    def test_accepts_any_other_close_where_no_plan_is_there_and_refuses_a_fix(
        self, tmp_path, capsys
    ):
        """S11: a record in a directory that is no work item's
        `trail/rounds/`, and a work item with no `frame/plan.md`, demand no
        row, and a fix past the stop is still refused. A plan two directories
        above the bare directory, where a work item's would stand, is none."""
        bare = tmp_path / "x" / "bare"
        bare.mkdir(parents=True)
        (tmp_path / "frame").mkdir()
        (tmp_path / "frame" / "plan.md").write_text(
            plan_text(PREFIX_ROW), encoding="utf-8", newline=""
        )
        for name, text in as_2053_left_them().items():
            (bare / name).write_text(text, encoding="utf-8", newline="")
        planless = work_item(tmp_path / "noplan", as_2053_left_them())
        for where in (bare, planless):
            other = where / "closes.md"
            other.write_text(closes((1, FIXED_2053)), encoding="utf-8", newline="")
            assert CLOSE.main([str(where / "round-3.md"), str(other)]) == 1
            assert "so it takes `deferred #<N>` and no fix" in capsys.readouterr().err
            other.write_text(closes((1, DEFERRED)), encoding="utf-8", newline="")
            assert CLOSE.main([str(where / "round-3.md"), str(other)]) == 0
            assert capsys.readouterr().err == ""

    @pytest.mark.parametrize(
        "plan, why",
        [
            (
                "# Implementation Plan: item\n\n## Phases\n",
                "it holds no `## Judgments of the run`",
            ),
            (
                plan_text(STOP_ROW) + "| a row | of another width |\n",
                "",
            ),
            (plan_text(STOP_ROW).encode("utf-8") + b"\xff\n", "it could not be read ("),
        ],
        ids=["no section", "a table the reader refuses", "not utf-8"],
    )
    def test_refuses_a_close_where_the_plans_section_is_not_read(
        self, tmp_path, capsys, plan, why
    ):
        """S11: a plan with no *Judgments of the run*, whose table the reader
        refuses, or that cannot be decoded, holds no row, and the line says
        the section was not read."""
        where = work_item(tmp_path, as_2053_left_them(), "")
        if isinstance(plan, bytes):
            plan_path(tmp_path).write_bytes(plan)
        else:
            plan_path(tmp_path).write_text(plan, encoding="utf-8", newline="")
        code, same, _, err = close_in(
            where, "round-3.md", closes((1, DEFERRED)), capsys
        )
        assert (code, same) == (1, True)
        assert err.startswith(row_refused(tmp_path))
        assert "; the plan's *Judgments of the run* was not read: " + why in err

    def test_accepts_the_blocks_where_a_record_of_the_directory_is_not_read(
        self, tmp_path, capsys
    ):
        """S12: a record whose name gives no round number, and another
        record that cannot be decoded, are named and the stop is not read;
        a finding the reader refuses joins no chain and is named by
        nothing."""
        records = as_2053_left_them()
        records["round-3-copy.md"] = records.pop("round-3.md")
        where = work_item(tmp_path / "name", records, plan_text(PREFIX_ROW))
        code, _, _, err = close_in(
            where, "round-3-copy.md", closes((1, FIXED_2053)), capsys
        )
        assert code == 0
        assert err == (
            f"agentic close: `{where / 'round-3-copy.md'}` gives no round number "
            "in its name, so the stop of a chain's third finding was not read\n"
        )
        where = work_item(
            tmp_path / "bytes", as_2053_left_them(), plan_text(PREFIX_ROW)
        )
        (where / "round-2.md").write_bytes(b"\xff\xfe not utf-8\n")
        code, _, _, err = close_in(where, "round-3.md", closes((1, FIXED_2053)), capsys)
        assert code == 0
        assert err.startswith(
            f"agentic close: `{where / 'round-2.md'}` could not be read ("
        )
        assert err.endswith("), so the stop of a chain's third finding was not read\n")
        records = as_2053_left_them()
        records["round-2.md"] = records["round-2.md"].replace(
            "reopens: round-1#1", "reopens: round one"
        )
        where = work_item(tmp_path / "refused", records, plan_text(PREFIX_ROW))
        code, _, _, err = close_in(where, "round-3.md", closes((1, FIXED_2053)), capsys)
        assert (code, err) == (0, "")

    def test_refuses_a_fix_where_a_directory_takes_a_records_name(
        self, tmp_path, capsys
    ):
        """S12: a directory named like a record is no record of the
        directory, so the stop is read over the records and the fix is
        refused."""
        where = work_item(tmp_path, as_2053_left_them(), plan_text(PREFIX_ROW))
        (where / "round-5.md").mkdir()
        code, same, _, err = close_in(
            where, "round-3.md", closes((1, FIXED_2053)), capsys
        )
        assert (code, same, err) == (1, True, FIX_REFUSED.format(n=1, r=3))

    def test_accepts_the_blocks_where_the_directory_cannot_be_listed(
        self, tmp_path, capsys, monkeypatch
    ):
        """S12: a directory the command cannot list is named, the stop is not
        read, and the block is placed."""
        where = work_item(tmp_path, as_2053_left_them(), plan_text(PREFIX_ROW))

        def refused(path):
            raise PermissionError(13, "Permission denied", str(path))

        monkeypatch.setattr(CLOSE.os, "listdir", refused)
        code, _, _, err = close_in(where, "round-3.md", closes((1, FIXED_2053)), capsys)
        assert code == 0
        assert err == (
            f"agentic close: `{where}` could not be listed ([Errno 13] Permission "
            f"denied: {str(where)!r}), so the stop of a chain's third finding was not "
            "read\n"
        )

    def test_refuses_the_next_close_of_an_older_build_until_the_stop_row_stands(
        self, tmp_path, capsys
    ):
        """S13: a `fixed` close an older build placed past the stop stays and
        is refused by nothing, and a stop row in words of its own is no stop
        row: the next close of a bound finding meets S2."""
        records = as_2053_left_them((CHAIN_2053[4], None))
        records["round-3.md"] = record(*chained((CHAIN_2053[3], FIXED_2053)))
        plan = plan_text("Is the run stopped? Yes, at the chain of round 3.")
        where = work_item(tmp_path, records, plan)
        code, same, _, err = close_in(
            where, "round-4.md", closes((1, DEFERRED)), capsys
        )
        assert (code, same) == (1, True)
        assert err == row_refused(tmp_path, r=4) + "\n"
        assert "verdict: fixed 4d5e6f7" in (where / "round-3.md").read_text(
            encoding="utf-8"
        )


class Test__why_not_read:
    Parsed = collections.namedtuple("Parsed", "errors")
    ERRORS = (("r", 3, "outside"), ("r", 8, "inside"), ("r", 9, "later"))

    def test_accepts_the_first_error_inside_the_section(self):
        """The reason is the reader's own: an error standing in the finding's
        section."""
        assert CLOSE._why_not_read(self.Parsed(self.ERRORS), 6, 10) == "inside"

    def test_accepts_an_error_at_the_headings_line_over_an_earlier_one(self):
        """The reader refuses a finding with no finding block at its
        heading's line, index FIRST, and that reason is the finding's own."""
        errors = (("r", 3, "outside"), ("r", 7, "at the heading"))
        assert CLOSE._why_not_read(self.Parsed(errors), 6, 10) == "at the heading"

    def test_refuses_with_the_records_first_error_else_the_commands_sentence(self):
        """The reader named no error in the section: the record's first, and
        where it named none, the command's own."""
        assert CLOSE._why_not_read(self.Parsed(self.ERRORS), 20, 30) == "outside"
        assert CLOSE._why_not_read(self.Parsed([]), 0, 5) == CLOSE.UNREAD


class Test_main:
    def test_refuses_a_missing_record_with_exit_2_naming_the_path(
        self, tmp_path, capsys
    ):
        """S9."""
        other = tmp_path / "closes.md"
        other.write_text(closes((1, FIXED)), encoding="utf-8")
        gone = tmp_path / "none.md"
        assert CLOSE.main([str(gone), str(other)]) == 2
        err = capsys.readouterr().err
        assert str(gone) in err and "could not be read" in err

    def test_a_missing_closes_file_exits_2_and_leaves_the_record(
        self, tmp_path, capsys
    ):
        """S9."""
        path = tmp_path / "round-1.md"
        path.write_text(record(finding(1)), encoding="utf-8")
        gone = tmp_path / "none.md"
        assert CLOSE.main([str(path), str(gone)]) == 2
        assert str(gone) in capsys.readouterr().err
        assert path.read_text(encoding="utf-8") == record(finding(1))

    def test_a_file_that_is_not_utf8_exits_2(self, tmp_path, capsys):
        """S9."""
        path, other = tmp_path / "round-1.md", tmp_path / "closes.md"
        path.write_bytes(b"\xff\xfe")
        other.write_text(closes((1, FIXED)), encoding="utf-8")
        assert CLOSE.main([str(path), str(other)]) == 2
        assert "could not be read" in capsys.readouterr().err

    def test_arguments_argparse_refuses_exit_2(self, capsys):
        """S9."""
        with pytest.raises(SystemExit) as stopped:
            CLOSE.main(["only-one"])
        assert stopped.value.code == 2

    def test_a_record_that_cannot_be_written_exits_2_and_is_unchanged(
        self, tmp_path, capsys, monkeypatch
    ):
        """S9: the write fails, and the record keeps its text."""
        before = record(finding(1))
        path, other = tmp_path / "round-1.md", tmp_path / "closes.md"
        path.write_text(before, encoding="utf-8")
        other.write_text(closes((1, FIXED)), encoding="utf-8")

        def broken(src, dst):
            raise PermissionError("denied")

        monkeypatch.setattr(os, "replace", broken)
        assert CLOSE.main([str(path), str(other)]) == 2
        err = capsys.readouterr().err
        assert str(path) in err and "could not be written" in err
        assert path.read_text(encoding="utf-8") == before
        assert sorted(p.name for p in tmp_path.iterdir()) == [
            "closes.md",
            "round-1.md",
        ]

    def test_an_interrupted_write_leaves_the_old_text_whole(
        self, tmp_path, monkeypatch
    ):
        """S10: the replacement is the last act, and a stop before it leaves
        the record's old text, not part of a block."""
        before = record(finding(1))
        path = tmp_path / "round-1.md"
        path.write_text(before, encoding="utf-8")
        monkeypatch.setattr(
            os, "replace", lambda src, dst: (_ for _ in ()).throw(KeyboardInterrupt())
        )
        with pytest.raises(KeyboardInterrupt):
            CLOSE._replace(str(path), before + "more\n")
        assert path.read_text(encoding="utf-8") == before
        assert [p.name for p in tmp_path.iterdir()] == ["round-1.md"]

    def test_the_record_keeps_its_mode(self, tmp_path, capsys):
        """The file replaced beside the record carries the record's mode."""
        if os.name == "nt":
            pytest.skip("POSIX modes")
        path, other = tmp_path / "round-1.md", tmp_path / "closes.md"
        path.write_text(record(finding(1)), encoding="utf-8")
        path.chmod(0o640)
        other.write_text(closes((1, FIXED)), encoding="utf-8")
        assert CLOSE.main([str(path), str(other)]) == 0
        assert path.stat().st_mode & 0o777 == 0o640

    def test_accepts_blocks_and_prints_how_many_it_placed(self, tmp_path, capsys):
        code, _, _ = run(
            tmp_path,
            record(finding(1), finding(2)),
            closes((1, FIXED), (2, FIXED)),
        )
        assert code == 0
        assert "placed 2 close blocks" in capsys.readouterr().out
        code, _, _ = run(tmp_path, record(finding(1)), closes((1, FIXED)))
        assert "placed 1 close block in" in capsys.readouterr().out


test_census = census_case(TARGET)
