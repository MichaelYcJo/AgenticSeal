"""`skills/implement/scripts/close_blocks.py`, `agentic close`, one class per
function.

A case writes a round record and a closes file under its `tmp_path`, runs the
command's `main` over them, and reads the record back through the pull
request check's own reader, `chain_check.py#round_read`, so a placement is
judged by the reader the check uses and by no spelling this file chose
(#1867, S1 to S12). The oracle for where a block stands is the record's own
text: every line outside the placed blocks is compared with the line the
record held.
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
