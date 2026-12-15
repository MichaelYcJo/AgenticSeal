"""`skills/verify/scripts/gate_file.py`, one class per function. The cases
stood in `tests/skills/test_broad_gate.py` until #1751's phase 3 moved the
units with them. `a_reading` builds the reading of `lib/file_length.py` that
`grew_value` and, in the report's test file, `grew_lines` take."""

import argparse
import os
import pathlib

import conftest
import pytest
from conftest import (
    census_case,
    load_module,
)

TARGET = "skills/verify/scripts/gate_file.py"

ROOT = pathlib.Path(conftest.ROOT)
CHAIN = ROOT / "skills" / "code-review" / "scripts" / "chain_check.py"

gate = load_module(ROOT / TARGET, "gate_file_under_test")
chain = load_module(CHAIN, "chain_check_beside_gate_file")


class Test_module:
    def test_a_file_the_gate_wrote_is_read_by_the_check(self, tmp_path):
        """#1198, *Scope* item 2: the run block the gate appends is the one
        `chain_check.py#broad_gate` reads, through the same reader."""
        path = gate.write_gate_file(str(tmp_path), "abc1234", "def5678")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        (run,) = found.blocks
        assert run.fields[chain.FIELDS.RUN].match["commit"] == "abc1234"


SAME_RUN = "`" * 3 + "iadd\nrun: aaa1111 against bbb2222\n" + "`" * 3 + "\n"


class Test_write_gate_file:
    def test_accepts_a_second_run_appended_below_the_first(self, tmp_path):
        """#1198, *Scope* item 2: each green run appends one run block below
        the blocks already there, so the last is the newest, and a file the
        record had no block in keeps its text above the first one."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        old = "| Field | Value |\n|---|---|\n| Broad gate | aaa1111 against base1 |\n"
        record.write_text(old, encoding="utf-8")
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        path = gate.write_gate_file(str(tmp_path), "ccc3333", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert path == os.path.join(str(tmp_path), "trail", "gate.md")
        assert text.startswith(old), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222",
            "ccc3333 against bbb2222",
        ]

    def test_accepts_a_first_run_under_the_work_items_heading(self, tmp_path):
        item = tmp_path / "1799000000-an-item"
        item.mkdir()
        path = gate.write_gate_file(str(item), "aaa1111", "bbb2222")
        assert pathlib.Path(path).read_text(encoding="utf-8") == (
            "# 1799000000-an-item \u2014 broad gate\n\n"
            "```iadd\nrun: aaa1111 against bbb2222\n```\n"
        )

    def test_refuses_to_record_one_run_twice(self, tmp_path):
        """A re-run over an unchanged checkout appends nothing where the last
        block names the same run; the same commit against another base is
        another run."""
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        once = pathlib.Path(path).read_text(encoding="utf-8")
        assert once.count("run: ") == 1, once
        gate.write_gate_file(str(tmp_path), "aaa1111", "ccc3333")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("run: aaa1111") == 2, text
        # The last block is the one asked: a re-run of the newest run appends
        # nothing, and a run an earlier block names is appended again.
        gate.write_gate_file(str(tmp_path), "aaa1111", "ccc3333")
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("run: aaa1111 against ccc3333") == 1, text
        assert text.count("run: aaa1111 against bbb2222") == 2, text

    @pytest.mark.parametrize(
        "held",
        [
            "# x\n\na note\n\n" + "`" * 3 + "\n",
            "<!-- a note -->\n\n# x\n",
            "# x\n\n" + SAME_RUN + "\n<!-- a note -->\n",
            "# x\n\n" + SAME_RUN + "\na note\n\n" + "`" * 3 + "\n",
        ],
        ids=[
            "a fence nobody closed",
            "a comment line",
            "a comment line below the same run",
            "a fence nobody closed below the same run",
        ],
    )
    def test_refuses_a_file_whose_new_run_the_reader_would_not_read(
        self, tmp_path, held
    ):
        """Round 1 of #1198, finding 2, and round 2, finding 1: the file as
        it will stand is read back, the held file itself where its last block
        already names the run. Below a fence nobody closed the new block's
        closer closes that fence and no run block reads; a comment line is
        refused at the pull request. Each is refused here, where a person can
        fix the file, and the file is left as it was."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        record.write_text(held, encoding="utf-8")
        with pytest.raises(gate.gate_pieces.Refused, match="was not written"):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")
        assert record.read_text(encoding="utf-8") == held

    def test_accepts_a_grew_line_after_the_run_line(self, tmp_path):
        """A5 and H4 of #1727: a run given the files it read grown past the
        guide writes them as one `grew:` line after its `run:` line, in the
        block it appends, and the reader reads the line back. Seen red
        against `write_gate_file` before #1727, which took no such line."""
        grew = "past 3: `src/a.py` 4, `src/b c.py` 5"
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            f"```iadd\nrun: aaa1111 against bbb2222\ngrew: {grew}\n```\n"
        ), text
        (found,) = chain.FIELDS.read(text, chain.FIELDS.GATE).blocks
        assert found.fields[chain.FIELDS.GREW].value == grew

    def test_refuses_a_second_grew_line_for_one_run(self, tmp_path):
        """A15 of #1727: a second run of the tree and base the last block
        names appends nothing, so the record holds one `grew:` line for the
        run. Seen red with the reading of the last block's run taken out of
        `write_gate_file`, which appended a second block."""
        grew = "past 3: `src/a.py` 4"
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", grew)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.count("grew: ") == 1, text

    def test_accepts_a_plugin_line_last_in_the_block(self, tmp_path):
        """S1 of #1584, H1: a run given the release whose gate took it writes
        `plugin: <version>` as the block's last line, after `grew:` where that
        line stands, and the reader reads it back. Seen red against
        `write_gate_file` before #1584, which took no such argument."""
        grew = "past 3: `src/a.py` 4"
        path = gate.write_gate_file(
            str(tmp_path), "aaa1111", "bbb2222", grew, plugin="1.2.3"
        )
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\ngrew: " + grew + "\n"
            "plugin: 1.2.3\n```\n"
        ), text
        (found,) = chain.FIELDS.read(text, chain.FIELDS.GATE).blocks
        assert found.fields[chain.FIELDS.PLUGIN].value == "1.2.3"

    def test_refuses_a_plugin_line_the_reader_would_refuse(self, tmp_path):
        """H1: a version that is not three whole numbers is refused here, as a
        `run:` value the reader refuses is, and nothing is written."""
        with pytest.raises(gate.gate_pieces.Refused, match="was not written"):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", plugin="v1.2.3")
        assert not (tmp_path / "trail" / "gate.md").exists()

    def test_appends_one_run_once_per_release_it_names(self, tmp_path):
        """S4 of #1584: the last block is appended below where the run is
        the same and the two blocks differ in the `plugin:` line, that is
        where one holds a line the other lacks or the two name different
        versions, and nothing is appended where both name the same release or
        both name none. Seen red with the comparison of the last block's
        `plugin:` line taken out, which appended no block at the third
        step."""
        record = tmp_path / "trail" / "gate.md"

        def runs(**kwargs):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", **kwargs)
            text = record.read_text(encoding="utf-8")
            found = chain.FIELDS.read(text, chain.FIELDS.GATE)
            return [
                b.fields[chain.FIELDS.PLUGIN].value
                if chain.FIELDS.PLUGIN in b.fields
                else None
                for b in found.blocks
            ]

        assert runs() == [None]
        assert runs() == [None]
        assert runs(plugin="1.2.3") == [None, "1.2.3"]
        assert runs(plugin="1.2.3") == [None, "1.2.3"]
        assert runs(plugin="1.2.4") == [None, "1.2.3", "1.2.4"]
        assert runs() == [None, "1.2.3", "1.2.4", None]
        assert runs() == [None, "1.2.3", "1.2.4", None]

    def test_accepts_a_line_per_file_of_one_run_of_two_below_the_run_block(
        self, tmp_path
    ):
        """H2 and S10 of #1716: a run that passed on its second run here
        appends, directly below its run block, one line per file its first
        run failed, outside every block. The reader reads one run block per
        run and refuses no line, also where a later run is appended below
        those lines, and a re-run of the same run appends nothing."""
        once = ["tests/b.py", "tests/a`b.py"]
        gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", once=once)
        path = gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222", once=once)
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\n```\n"
            "`tests/b.py` failing in one run of two\n"
            '"tests/a`b.py" failing in one run of two\n'
        ), text
        gate.write_gate_file(str(tmp_path), "ccc3333", "bbb2222")
        text = pathlib.Path(path).read_text(encoding="utf-8")
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222",
            "ccc3333 against bbb2222",
        ]
        assert text.count("failing in one run of two") == 2, text

    def test_refuses_a_run_the_reader_would_refuse(self, tmp_path):
        with pytest.raises(
            gate.gate_pieces.Refused, match="does not read whole as `run: <value>`"
        ):
            gate.write_gate_file(str(tmp_path), "HEAD", "main")
        assert not (tmp_path / "trail" / "gate.md").exists()

    def test_refuses_a_file_that_cannot_be_written_or_read(self, tmp_path):
        with pytest.raises(gate.gate_pieces.Refused, match="could not be written"):
            gate.write_gate_file(str(tmp_path / "no-such-item"), "aaa1111", "bbb2222")
        (tmp_path / "trail").mkdir()
        (tmp_path / "trail" / "gate.md").write_bytes(b"\xff\xfe")
        with pytest.raises(gate.gate_pieces.Refused, match="could not be read"):
            gate.write_gate_file(str(tmp_path), "aaa1111", "bbb2222")

    def test_accepts_the_two_lines_between_the_run_and_the_plugin_line(self, tmp_path):
        """#1985, S1, S5 and H1: a run that failed only at the base appends
        its block with an `on-base:` line and an `on-base-by-hand:` line, the
        reader refuses nothing and hands back each file, and a run with
        neither writes the block as before."""
        path = gate.write_gate_file(
            str(tmp_path),
            "aaa1111",
            "bbb2222",
            plugin="1.2.3",
            on_base=["a.py", "b c.py"],
            by_hand=["d.py"],
        )
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\n"
            "on-base: `a.py`, `b c.py`\non-base-by-hand: `d.py`\n"
            "plugin: 1.2.3\n```\n"
        ), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert found.refusals == []
        (run,) = found.blocks
        assert run.fields[chain.FIELDS.ON_BASE].value == "`a.py`, `b c.py`"
        assert run.fields[chain.FIELDS.ON_BASE_BY_HAND].value == "`d.py`"

    def test_accepts_a_new_block_where_only_the_files_differ(self, tmp_path):
        """#1985, S10: the last block names the same run and release, and
        differs in either line, so a block is appended; where it names the
        same files nothing is. Seen red with the lines left out of the
        comparison."""
        item = str(tmp_path)
        gate.write_gate_file(item, "aaa1111", "bbb2222", on_base=["a.py"])
        path = gate.write_gate_file(item, "aaa1111", "bbb2222", on_base=["a.py"])

        def count():
            text = pathlib.Path(path).read_text(encoding="utf-8")
            return len(chain.FIELDS.read(text, chain.FIELDS.GATE).blocks)

        assert count() == 1
        gate.write_gate_file(
            item, "aaa1111", "bbb2222", on_base=["a.py"], by_hand=["b.py"]
        )
        assert count() == 2
        gate.write_gate_file(
            item, "aaa1111", "bbb2222", on_base=["c.py"], by_hand=["b.py"]
        )
        assert count() == 3
        gate.write_gate_file(item, "aaa1111", "bbb2222")
        assert count() == 4

    def test_refuses_a_path_the_reader_refuses(self, tmp_path):
        with pytest.raises(gate.gate_pieces.Refused, match="was not written"):
            gate.write_gate_file(
                str(tmp_path), "aaa1111", "bbb2222", on_base=["a`b.py"]
            )


class Test_files_value:
    def test_accepts_each_path_in_backticks_joined_by_a_comma_and_a_space(self):
        assert gate.files_value(["a.py", "b c.py"]) == "`a.py`, `b c.py`"

    def test_refuses_a_value_for_no_file(self):
        assert gate.files_value([]) is None


class Test_write_failed_lines:
    def test_accepts_a_line_per_file_at_the_files_end_and_no_run_block(self, tmp_path):
        """H2, D10 and S14 of #1716: a run that failed appends no run block
        and, at the end of the file, one line per file it read `failing in
        one run of two`, naming the failed run. A file that was not opens
        with the work item's heading. A run that passes later appends its
        block below the lines, and the reader reads that block alone and
        refuses no line; a failed run after it appends below the block."""
        item = tmp_path / "1799000000-an-item"
        item.mkdir()
        files = ["tests/b.py", "tests/a`b.py"]
        path = gate.write_failed_lines(str(item), "aaa1111", "bbb2222", files)
        assert pathlib.Path(path).read_text(encoding="utf-8") == (
            "# 1799000000-an-item — broad gate\n\n"
            "`tests/b.py` failing in one run of two, in a failed run at "
            "aaa1111 against bbb2222\n"
            '"tests/a`b.py" failing in one run of two, in a failed run at '
            "aaa1111 against bbb2222\n"
        )
        gate.write_gate_file(str(item), "aaa1111", "bbb2222")
        gate.write_failed_lines(str(item), "ccc3333", "bbb2222", ["tests/c.py"])
        text = pathlib.Path(path).read_text(encoding="utf-8")
        assert text.endswith(
            "```iadd\nrun: aaa1111 against bbb2222\n```\n\n"
            "`tests/c.py` failing in one run of two, in a failed run at "
            "ccc3333 against bbb2222\n"
        ), text
        found = chain.FIELDS.read(text, chain.FIELDS.GATE)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.fields[chain.FIELDS.RUN].value for b in found.blocks] == [
            "aaa1111 against bbb2222"
        ]

    def test_refuses_to_write_where_no_file_reads_one_run_of_two(self, tmp_path):
        """A failed run that read no file `failing in one run of two`
        writes nothing, and makes no file."""
        assert gate.write_failed_lines(str(tmp_path), "aaa1111", "bbb2222", []) is None
        assert not (tmp_path / "trail").exists()

    @pytest.mark.parametrize(
        "held",
        ["<!-- a note -->\n\n# x\n", "# x\n\n" + "`" * 3 + "iadd\n"],
        ids=["a comment line", "a block nobody closed"],
    )
    def test_refuses_a_file_the_reader_would_refuse(self, tmp_path, held):
        """The file as it will stand is read back: a line the reader refuses
        is refused at the pull request, and a block nobody closed hides the
        lines below it from the reader. Each is refused here, where a person
        can fix the file, and the file is left as it was."""
        record = tmp_path / "trail" / "gate.md"
        record.parent.mkdir()
        record.write_text(held, encoding="utf-8")
        with pytest.raises(gate.gate_pieces.Refused, match="was not written"):
            gate.write_failed_lines(str(tmp_path), "aaa1111", "bbb2222", ["t.py"])
        assert record.read_text(encoding="utf-8") == held


def a_reading(*grew, guide=3):
    """A reading of `lib/file_length.py` naming GREW, `(path, count, count
    at the base)` each, grown past GUIDE."""
    return argparse.Namespace(grew=list(grew), guide=guide)


class Test_grew_value:
    def test_accepts_each_grown_file_in_the_readings_order(self):
        """H4 of #1727: `past <guide>: ` then each file as a backticked path
        and its count, joined by `, `, in the order the reading gives."""
        found = a_reading(("src/b.py", 5, 2), ("src/a b.py", 4, 0))
        assert gate.grew_value(found) == "past 3: `src/b.py` 5, `src/a b.py` 4"

    def test_refuses_a_path_holding_a_backtick_or_a_line_break(self):
        """H4 of #1727: a path that holds a backtick or a line break is left
        out of the line, and a reading whose every grown path is left out,
        like one that names none, gives no line. Seen red with the test of
        the path taken out, where the value held the path and the reader
        refused it."""
        found = a_reading(("src/a`b.py", 5, 0), ("src/ok.py", 4, 0), ("src/a\nb", 6, 0))
        assert gate.grew_value(found) == "past 3: `src/ok.py` 4"
        assert gate.grew_value(a_reading(("src/a\rb", 6, 0))) is None
        assert gate.grew_value(a_reading()) is None


test_census = census_case(TARGET)
