"""`lib/fields.py`, one class per public function (#1198).

The reader of a work item's `aicd` blocks: `frame/design.md` *Data &
interfaces* Table F of work item 1793437163 is the grammar these cases hold
it to. Each refusal path has a case that names its line and its sentence.
"""

import os
import pathlib
import time
import types

import conftest
import pytest
from conftest import ROOT, census_case, load_lib_module
from conftest import iadd_block as block

TARGET = "lib/fields.py"

fields = load_lib_module("fields.py", "agentic_fields_under_test")
# The inspection template, which the unfilled-template case reads and
# `tests/behaviour/test_the_inspector_inspects.py` imports from here.
TEMPLATE = pathlib.Path(conftest.ROOT, "templates", "records", "sdd-inspection.md")

FENCE = "`" * 3
SHA = "abc1234"
BASE = "def5678"


def verdict(target=SHA, said="cleared", original=None):
    lines = [f"target: {target} against main"]
    if original:
        lines.append(f"original: {original}")
    return block(*lines, f"Verdict: {said}")


def inspection_record(*blocks_):
    """An inspection: a heading, a table for people, then BLOCKS_."""
    head = "# an item -- inspection\n\n| Claim | Result |\n|---|---|\n| x | holds |\n\n"
    return head + "\n".join(blocks_)


def finding_with(line):
    """A finding block holding a severity, a location and its evidence, and
    LINE after them, or LINE in the location's place where it is one."""
    lines = ["severity: must", "location: `a.py`", "evidence: read `a.py:1`"]
    if line.startswith("location:"):
        lines = [lines[0], lines[2], line]
    else:
        lines.append(line)
    return block(*lines)


def line_of(text, line, after=0):
    """The 1-based number of the first line of TEXT equal to LINE, past AFTER."""
    lines = text.split("\n")
    return lines.index(line, after) + 1


class Test_read:
    def test_accepts_stacked_verdict_blocks_in_order(self):
        """Table F, `verdict`: a block per run of the inspector, the last the
        newest; each field's value, line and named parts come back."""
        text = inspection_record(
            verdict("aaa1111", "withheld reason: the gate failed"),
            verdict(SHA, "cleared", original=BASE),
        )
        found = fields.read(text, fields.INSPECTION)
        assert (found.refusals, found.notices) == ([], [])
        first, newest = found.blocks
        assert (first.kind, newest.kind) == (fields.VERDICT_BLOCK,) * 2
        assert fields.verdict_word(first) == fields.WITHHELD
        assert fields.verdict_word(newest) == fields.CLEARED
        target = newest.fields[fields.TARGET]
        assert (target.match["commit"], target.match["base"]) == (SHA, "main")
        assert target.line == line_of(text, f"target: {SHA} against main")
        assert newest.line == target.line - 1
        assert newest.end == target.line + 3
        assert newest.fields[fields.ORIGINAL].match["commit"] == BASE

    def test_accepts_every_kind_of_a_round_record(self):
        """Table F's four kinds of a round record, each with every key its
        kind takes, read through the shapes the grammar table held."""
        text = "\n".join(
            [
                block(f"target: {SHA} against main", f"original: {BASE}"),
                "## Findings\n\n### 1. a symptom\n",
                block(
                    "severity: must",
                    "kind: frame gap",
                    "location: `a/b.py:3-4`, `c.md`",
                    "evidence: read `a/b.py:3`",
                    "regression: round-1#2",
                    "recurs: round-1#2",
                ),
                block("verdict: deferred #12", "answer:", "location: `d.py`"),
                "### 2. another\n",
                block(
                    "severity: should",
                    "location: `e.py`",
                    "evidence: executed `bin/test x -q`, `git log`",
                    "reopens: round-1#1",
                ),
                block(f"verdict: fixed {SHA}", "answer: done"),
                "## Confirmations\n",
                block("confirms: round-1#3"),
            ]
        )
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.kind.name for b in found.blocks] == [
            "round",
            "finding",
            "close",
            "finding",
            "close",
            "confirmation",
        ]
        close = found.blocks[2].fields
        assert close[fields.VERDICT].match["home"] == "#12"
        assert close[fields.ANSWER].value == ""
        assert found.blocks[4].fields[fields.VERDICT].match["commit"] == SHA

    @pytest.mark.parametrize(
        "value",
        [
            "promise not shown",
            "handover mismatch",
            "decision changed",
            "frame gap",
            "unforeseen defect",
            "acted-on record",
        ],
    )
    def test_accepts_a_kind_line_of_each_value_after_the_severity(self, value):
        """#1703, S1 and handover H1: a finding block holds one `kind:` line
        of six values, spelt exactly so, anywhere after the `severity:` line
        that opens it, the template's second line or the last, and the
        reader refuses nothing for it and hands back its value at its line.
        Seen red against the reader as 0.44.0 shipped it, which refused the
        line as no field of a finding block."""
        second = block(
            "severity: must", f"kind: {value}", "location: `a.py`", "evidence: x"
        )
        for text in (second, finding_with(f"kind: {value}")):
            found = fields.read(text, fields.ROUND_RECORD)
            assert (found.refusals, found.notices) == ([], []), text
            (read,) = found.blocks
            said = read.fields[fields.KIND]
            assert (said.value, said.line) == (value, line_of(text, f"kind: {value}"))
        assert value in fields.FINDING_KINDS

    @pytest.mark.parametrize(
        "line",
        [
            "kind: Frame gap",
            "kind: frame gap ",
            "kind: frame-gap",
            "kind: gap",
            "kind: frame gap, acted-on record",
            "kind:",
        ],
    )
    def test_refuses_a_kind_outside_the_six_naming_the_six(self, line):
        """#1703, S2: a `kind:` value that is none of the six, in another
        case, with a space after it or two at once, is refused at its line,
        and the refusal names the six values in the spelling the reader
        holds. Seen red with the key's shape widened to any words, where the
        reader read each line."""
        text = finding_with(line)
        said = fields.SHAPE.format(
            line=line,
            key=fields.KIND,
            says=fields.FINDING_BLOCK.keys[fields.KIND].says,
        )
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])
        for value in (
            "promise not shown",
            "handover mismatch",
            "decision changed",
            "frame gap",
            "unforeseen defect",
            "acted-on record",
        ):
            assert f"`{value}`" in said, said

    def test_refuses_a_second_kind_line_at_its_line(self):
        """#1703, S2: a finding block holds one `kind:` line at most, so a
        second is refused at its line, even where it repeats the first.
        Seen red with the reader's refusal of a second key removed, where it
        read both lines."""
        text = block(
            "severity: must",
            "kind: frame gap",
            "location: `a.py`",
            "kind: frame gap",
        )
        second = line_of(text, "kind: frame gap", line_of(text, "kind: frame gap"))
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == (
            [],
            [(second, fields.TWICE.format(key="kind:", kind="finding"))],
        )

    @pytest.mark.parametrize(
        "lines",
        [
            ("recurs: round-2#3",),
            ("kind: frame gap", "recurs: round-12#10"),
            ("regression: round-2#3", "recurs: round-2#3"),
            ("recurs: round-1#1", "reopens: round-2#1"),
        ],
        ids=["alone", "beside kind", "beside regression", "beside reopens"],
    )
    def test_accepts_a_recurs_line_beside_each_line_a_finding_holds(self, lines):
        """#1724, H1 and S1: a finding block holds one `recurs:` line naming
        an earlier finding as `round-<N>#<n>`, anywhere after the `severity:`
        line, alone, beside a `kind:` line, beside a `regression:` line or
        beside a `reopens:` line, and the reader refuses nothing for it and
        hands back the round and the finding it names at its line. Seen red
        against the reader before #1724, which refused the line as no field
        of a finding block."""
        text = block("severity: must", *lines, "location: `a.py`")
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.refusals, found.notices) == ([], []), text
        (read,) = found.blocks
        said = read.fields[fields.RECURS]
        value = next(ln for ln in lines if ln.startswith("recurs: "))[len("recurs: ") :]
        assert (said.value, said.line) == (value, line_of(text, f"recurs: {value}"))
        number, finding = value[len("round-") :].split("#")
        assert (said.match["round"], said.match["finding"]) == (number, finding)

    def test_refuses_a_second_recurs_line_at_its_line(self):
        """#1724, S4: a finding block holds one `recurs:` line at most, so a
        second is refused at its line, even where it names another finding.
        Seen red with the reader's refusal of a second key removed, where it
        read both lines."""
        text = block(
            "severity: must",
            "location: `a.py`",
            "recurs: round-1#1",
            "recurs: round-1#2",
        )
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == (
            [],
            [
                (
                    line_of(text, "recurs: round-1#2"),
                    fields.TWICE.format(key="recurs:", kind="finding"),
                )
            ],
        )

    def test_accepts_a_finding_block_with_no_kind_line_as_before(self):
        """#1703, S3: a finding block with no `kind:` line, as every record
        written before the field holds, is read with the fields it holds and
        no refusal. Seen red with the key's count turned from at most one to
        one, where the reader refused the block at its opener. The block
        holds no `recurs:` line either, so it is #1724's S5 for the reader
        too, seen red the same way with that key's count turned to one."""
        text = finding_with("regression: round-1#2")
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.refusals, found.notices) == ([], [])
        (read,) = found.blocks
        assert list(read.fields) == [
            fields.SEVERITY,
            fields.LOCATION,
            fields.EVIDENCE,
            fields.REGRESSION,
        ]

    def test_refuses_confirms_none_at_its_line(self):
        """#1576, design S11: a confirmation names the earlier finding it
        confirms, and `none` is no spelling of it, so the line is refused at
        its line with the one shape."""
        text = block("confirms: none")
        said = fields.SHAPE.format(
            line="confirms: none",
            key=fields.CONFIRMS,
            says=fields.CONFIRMATION_BLOCK.keys[fields.CONFIRMS].says,
        )
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == (
            [],
            [(line_of(text, "confirms: none"), said)],
        )

    def test_accepts_run_blocks_of_a_gate_record(self):
        text = "# gate\n\n" + block(f"run: {SHA} against {BASE}") + "\n"
        text += block(f"run: {BASE} against {BASE}")
        found = fields.read(text, fields.GATE)
        assert [b.fields[fields.RUN].match["commit"] for b in found.blocks] == [
            SHA,
            BASE,
        ]

    @pytest.mark.parametrize(
        ("value", "guide"),
        [
            ("past 800: `lib/a.py` 912", "800"),
            ("past 800: `lib/a.py` 912, `tests/test b.py` 1040", "800"),
            ("past 3: `src/a, b.py` 4", "3"),
        ],
        ids=["one file", "two files, a path with a space", "a path with a comma"],
    )
    def test_accepts_a_grew_line_after_the_run_line(self, value, guide):
        """#1727, H4: a run block holds one `grew:` line after its `run:`
        line, `past <guide>: ` then one or more entries joined by `, `, each
        a backticked path, a space and its count, and the reader refuses
        nothing for it and hands back the guide at its line. Seen red
        against the reader before #1727, which refused the line as no field
        of a run block."""
        text = block(f"run: {SHA} against {BASE}", f"grew: {value}")
        found = fields.read(text, fields.GATE)
        assert (found.refusals, found.notices) == ([], []), text
        (read,) = found.blocks
        said = read.fields[fields.GREW]
        assert (said.value, said.line) == (value, line_of(text, f"grew: {value}"))
        assert said.match["guide"] == guide

    @pytest.mark.parametrize(
        "value",
        [
            "past 800:",
            "past 800: lib/a.py 912",
            "past 800: `lib/a.py`",
            "past 800: `lib/a.py` 912,",
            "past 800: `lib/a.py` 912; `b.py` 900",
            "past 0: `lib/a.py` 912",
            "past 800: `lib/a.py` 0912",
            "800: `lib/a.py` 912",
            "past 800: `` 912",
        ],
        ids=[
            "no entry",
            "a path with no backticks",
            "a path with no count",
            "a trailing separator",
            "another separator",
            "a guide of 0",
            "a count with a leading zero",
            "no `past`",
            "an empty path",
        ],
    )
    def test_refuses_a_grew_value_outside_its_shape_with_the_shape(self, value):
        """#1727, H4: a `grew:` value that does not read whole as the line's
        shape is refused at its line with the shape, and the block is not
        read. Seen red with the key's shape turned to any text."""
        line = f"grew: {value}"
        text = block(f"run: {SHA} against {BASE}", line)
        says = fields.RUN_BLOCK.keys[fields.GREW].says
        said = fields.SHAPE.format(line=line, key=fields.GREW, says=says)
        found = fields.read(text, fields.GATE)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    @pytest.mark.parametrize("key", [fields.ON_BASE, fields.ON_BASE_BY_HAND], ids=str)
    @pytest.mark.parametrize(
        "value",
        ["`tests/a.py`", "`tests/a.py`, `tests/b c.py`", "`a, b.py`"],
        ids=["one file", "two files, a path with a space", "a path with a comma"],
    )
    def test_accepts_a_line_naming_files_the_base_fails(self, key, value):
        """#1985, H1: a run block holds an `on-base:` and an
        `on-base-by-hand:` line, each one or more backticked paths joined by
        `, `, and the reader refuses nothing for either and hands back each at
        its line. Seen red against the reader before #1985, which refused
        either line as no field of a run block."""
        text = block(f"run: {SHA} against {BASE}", f"{key} {value}")
        found = fields.read(text, fields.GATE)
        assert (found.refusals, found.notices) == ([], []), text
        (read,) = found.blocks
        said = read.fields[key]
        assert (said.value, said.line) == (value, line_of(text, f"{key} {value}"))

    @pytest.mark.parametrize("key", [fields.ON_BASE, fields.ON_BASE_BY_HAND], ids=str)
    @pytest.mark.parametrize(
        "value",
        [
            "",
            "tests/a.py",
            "`tests/a.py`,",
            "`tests/a.py`; `b.py`",
            "`` ",
            "`a.py` `b.py`",
        ],
        ids=[
            "no value",
            "a path with no backticks",
            "a trailing separator",
            "another separator",
            "an empty path",
            "no separator",
        ],
    )
    def test_refuses_a_files_value_outside_its_shape_with_the_shape(self, key, value):
        """#1985, H1: a value that does not read whole as one or more
        backticked paths is refused at its line with the shape, and the block
        is not read. Seen red with the key's shape turned to any text."""
        line = f"{key} {value}".rstrip() if value else key
        text = block(f"run: {SHA} against {BASE}", line)
        says = fields.RUN_BLOCK.keys[key].says
        said = fields.SHAPE.format(line=line, key=key, says=says)
        found = fields.read(text, fields.GATE)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    def test_refuses_a_second_line_of_either_kind(self):
        """#1985, H1: a run block holds each of the two lines at most once."""
        for key in (fields.ON_BASE, fields.ON_BASE_BY_HAND):
            first, second = f"{key} `a.py`", f"{key} `b.py`"
            text = block(f"run: {SHA} against {BASE}", first, second)
            said = fields.TWICE.format(key=key, kind="run")
            found = fields.read(text, fields.GATE)
            assert found.refusals == [(line_of(text, second), said)]

    def test_accepts_the_two_files_lines_beside_grew_and_plugin(self):
        """#1985, H1: the lines stand among the block's others, and a block
        holding neither is read as before."""
        text = block(
            f"run: {SHA} against {BASE}",
            "grew: past 3: `a.py` 4",
            "on-base: `b.py`",
            "on-base-by-hand: `c.py`",
            "plugin: 1.2.3",
        )
        found = fields.read(text, fields.GATE)
        assert (found.refusals, len(found.blocks)) == ([], 1)

    @pytest.mark.parametrize("value", ["0.0.0", "1.2.3", "0.49.0", "10.20.30"], ids=str)
    def test_accepts_a_plugin_line_naming_a_release(self, value):
        """#1584, H1: a run block holds one `plugin: <version>` line, the
        version three whole numbers joined by `.`, and the reader refuses
        nothing for it and hands back the version at its line, after `run:`
        and after `grew:` alike. Seen red against the reader before #1584,
        which refused the line as no field of a run block."""
        line = f"plugin: {value}"
        for lines in (
            [f"run: {SHA} against {BASE}", line],
            [f"run: {SHA} against {BASE}", "grew: past 3: `a.py` 4", line],
        ):
            text = block(*lines)
            found = fields.read(text, fields.GATE)
            assert (found.refusals, found.notices) == ([], []), text
            (read,) = found.blocks
            said = read.fields[fields.PLUGIN]
            assert (said.value, said.line) == (value, line_of(text, line))

    @pytest.mark.parametrize(
        "value",
        ["v1.2.3", "1.2", "1.2.3-rc1", "01.2.3", "1.2.3.4", "1.2.3 ", "", "latest"],
        ids=[
            "a leading v",
            "two numbers",
            "a pre-release suffix",
            "a leading zero",
            "four numbers",
            "a trailing space",
            "no value",
            "a word",
        ],
    )
    def test_refuses_a_plugin_value_outside_its_shape_with_the_shape(self, value):
        """#1584, H1: a `plugin:` value that does not read whole as three
        whole numbers is refused at its line with the shape, and the block is
        not read. Seen red with the key's shape turned to any text."""
        line = f"plugin: {value}"
        text = block(f"run: {SHA} against {BASE}", line)
        says = fields.RUN_BLOCK.keys[fields.PLUGIN].says
        said = fields.SHAPE.format(line=line, key=fields.PLUGIN, says=says)
        found = fields.read(text, fields.GATE)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    def test_refuses_a_second_plugin_line_at_its_line(self):
        """#1584, S5: a run block holds one `plugin:` line at most, so a
        second is refused at its line. Seen red with the key's count turned
        to any number."""
        first, second = "plugin: 1.2.3", "plugin: 1.2.4"
        text = block(f"run: {SHA} against {BASE}", first, second)
        found = fields.read(text, fields.GATE)
        said = fields.TWICE.format(key=fields.PLUGIN, kind="run")
        assert (found.blocks, found.refusals) == ([], [(line_of(text, second), said)])

    def test_refuses_a_second_grew_line_at_its_line(self):
        """#1727, H4: a run block holds one `grew:` line at most, so a
        second is refused at its line. Seen red with the reader's refusal of
        a second key removed, where it read both lines."""
        first, second = "grew: past 3: `a.py` 4", "grew: past 3: `b.py` 5"
        text = block(f"run: {SHA} against {BASE}", first, second)
        found = fields.read(text, fields.GATE)
        said = fields.TWICE.format(key=fields.GREW, kind="run")
        assert (found.blocks, found.refusals) == ([], [(line_of(text, second), said)])

    @pytest.mark.parametrize(
        "opener",
        [
            FENCE + "Iadd",
            FENCE + "IADD",
            "~~~iadd",
            FENCE + "`iadd",
            FENCE + " iadd",
            FENCE + "iadd finding",
            FENCE + "iadd ",
            FENCE + "Aicd",
            FENCE + "AICD",
            "~~~aicd",
            FENCE + "`aicd",
            FENCE + " aicd",
            FENCE + "aicd notes",
            FENCE + "aicd ",
        ],
    )
    def test_refuses_a_near_opener_and_names_it_as_not_read(self, opener):
        """*Scope* item 1, S5: a fence outside every fence whose info
        string's first word, case folded, is `iadd` or `aicd`, and whose line
        is neither opener, is no block; it is named at its line as not read,
        and nothing is refused for it."""
        closer = opener[: len(opener) - len(opener.lstrip(opener[0]))]
        text = inspection_record(
            f"{opener}\ntarget: {SHA} against main\nVerdict: cleared\n{closer}\n"
        )
        found = fields.read(text, fields.INSPECTION)
        assert (found.blocks, found.refusals) == ([], [])
        assert found.notices == [
            (line_of(text, opener), fields.NEAR.format(line=opener))
        ]

    def test_names_both_openers_in_the_notice_and_quotes_the_line_as_written(self):
        """H4, S5: the notice states both openers a reader takes and quotes
        the near line as the record holds it."""
        said = fields.NEAR.format(line="```AICD")
        assert "`iadd` or `aicd`" in said and "`AICD`" in said

    @pytest.mark.parametrize("info", ["", "markdown", "iadds", "python iadd", "aicds"])
    def test_refuses_to_name_a_fence_whose_first_word_is_not_iadd(self, info):
        found = fields.read(
            inspection_record(f"{FENCE}{info}\nVerdict: cleared\n{FENCE}\n"),
            fields.INSPECTION,
        )
        assert (found.blocks, found.refusals, found.notices) == ([], [], [])

    def test_reads_a_block_opened_with_aicd_as_one_opened_with_iadd(self):
        """H1, S1: an `aicd` opener is read as an `iadd` one, so a record
        whose blocks open either way gives the same blocks, fields and lines."""
        old = inspection_record(verdict(), verdict(said="withheld reason: x"))
        new = old.replace(FENCE + "iadd", FENCE + "aicd")
        assert new != old
        got, want = (fields.read(t, fields.INSPECTION) for t in (new, old))
        assert (got.refusals, got.notices) == (want.refusals, want.notices) == ([], [])
        assert [(b.kind, b.line, b.end) for b in got.blocks] == [
            (b.kind, b.line, b.end) for b in want.blocks
        ]
        assert [b.fields[fields.INSPECTOR_VERDICT].value for b in got.blocks] == [
            "cleared",
            "withheld reason: x",
        ]

    def test_reads_blocks_of_both_openers_in_one_record(self):
        """S2: a record holding an `iadd` block and an `aicd` block reads
        both, and a refusal inside the `aicd` block stands at its line."""
        mixed = inspection_record(
            verdict(),
            block(
                f"target: {SHA} against main", "Verdict: cleared", opener=FENCE + "aicd"
            ),
        )
        assert len(fields.read(mixed, fields.INSPECTION).blocks) == 2
        bad = inspection_record(
            block(
                "Verdict: cleared", f"target: {SHA} against main", opener=FENCE + "aicd"
            )
        )
        found = fields.read(bad, fields.INSPECTION)
        assert found.blocks == []
        assert [line for line, _ in found.refusals] == [
            line_of(bad, "Verdict: cleared")
        ]

    @pytest.mark.parametrize("name", ["sdd-round.md", "sdd-inspection.md"])
    def test_the_templates_open_every_block_with_aicd(self, name):
        """S2: each block a record template holds opens with three backticks
        and `aicd`, none with `iadd`, and the reader reads each block of the round template. Seen
        red against the templates at `4a14bf82`, which opened with `iadd`."""
        path = pathlib.Path(ROOT, "templates", "records", name)
        text = path.read_text(encoding="utf-8")
        lines = text.split("\n")
        assert FENCE + "iadd" not in lines
        assert FENCE + "aicd" in lines
        if name == "sdd-round.md":
            found = fields.read(text, fields.ROUND_RECORD)
            assert found.blocks
            for each in found.blocks:
                assert lines[each.line - 1] == FENCE + "aicd", each

    def test_a_message_that_names_the_form_names_it_the_aicd_block(self):
        """S4, H2: a refusal or a notice that names the form says `aicd`
        block and never `iadd` block, and the one that states the openers a
        reader takes names both, in the order the reader holds them. Seen red against the
        messages at `4a14bf82`, which named the `iadd` block."""
        for message in (
            fields.UNSURE,
            fields.EMPTY,
            fields.NO_KIND,
            fields.BLANK,
            fields.NEAR,
        ):
            assert "`iadd` block" not in message, message
            assert "`aicd` block" in message, message
        assert fields.NEAR.format(line="x").endswith(
            "`iadd` or `aicd` alone on the line"
        )

    def test_refuses_a_fence_that_never_closes_at_its_opener(self):
        """#1122: a fence nobody closed hides every line after it from a
        renderer, so it is refused at its opener, and a block above it is
        still read; an `iadd` block that never closes is refused the same
        way."""
        text = inspection_record(
            verdict(), FENCE + "`\n", verdict(said="withheld reason: the gate failed")
        )
        found = fields.read(text, fields.INSPECTION)
        assert found.refusals == [(line_of(text, FENCE + "`"), fields.UNCLOSED)]
        open_block = inspection_record(f"{FENCE}iadd\ntarget: {SHA} against main\n")
        assert fields.read(open_block, fields.INSPECTION).refusals == [
            (line_of(open_block, FENCE + "iadd"), fields.UNCLOSED)
        ]
        assert fields.read(open_block, fields.INSPECTION).blocks == []

    def test_refuses_a_blank_line_inside_a_block_at_its_line(self):
        text = inspection_record(
            block(f"target: {SHA} against main", "", "Verdict: cleared")
        )
        found = fields.read(text, fields.INSPECTION)
        blank = line_of(text, f"target: {SHA} against main") + 1
        assert (found.blocks, found.refusals) == ([], [(blank, fields.BLANK)])

    @pytest.mark.parametrize(
        "line",
        [
            "verdict: cleared",
            "Verdict : cleared",
            "**Verdict:** cleared",
            "Verdict:cleared",
        ],
    )
    def test_refuses_a_line_that_is_no_field_of_its_kind(self, line):
        """A key is spelt as the module spells it; a line that is not a field
        of its kind is refused at its line with the keys the kind takes, and
        the block is read no further."""
        text = inspection_record(block(f"target: {SHA} against main", line))
        found = fields.read(text, fields.INSPECTION)
        said = fields.NOT_A_FIELD.format(
            line=line,
            kind="verdict",
            keys="`target:`, `original:`, `confirms:` and `Verdict:`",
        )
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    def test_refuses_a_key_over_its_count_and_a_second_of_one_of_two(self):
        text = inspection_record(
            block(f"target: {SHA} against main", "Verdict: cleared", "Verdict: cleared")
        )
        second = line_of(text, "Verdict: cleared") + 1
        assert fields.read(text, fields.INSPECTION).refusals == [
            (second, fields.TWICE.format(key="Verdict:", kind="verdict"))
        ]
        finding = block(
            "severity: must",
            "location: `a.py`",
            "evidence: read `a.py:1`",
            "regression: round-1",
            "reopens: round-1#1",
        )
        said = fields.ONE_OF.format(key="reopens:", other="regression:", kind="finding")
        found = fields.read(finding, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == ([], [(6, said)])

    def test_accepts_confirms_lines_between_the_original_and_the_verdict(self):
        """#1725, H7 of its work item's design: a verdict block holds any
        number of `confirms:` lines, none among them, after its `target:`
        and `original:` lines and before its `Verdict:` line, whatever the
        verdict reads, and each comes back with its line and the finding it
        names. A block with none holds no such key. Seen red against the
        reader before the line, which refused it as no field of a verdict
        block."""
        lines = (
            f"target: {SHA} against main",
            f"original: {BASE}",
            "confirms: round-3#1",
            "confirms: round-3#4",
        )
        for said in ("cleared", "withheld reason: round-3#2 does not hold"):
            text = inspection_record(block(*lines, f"Verdict: {said}"))
            found = fields.read(text, fields.INSPECTION)
            assert (found.refusals, found.notices) == ([], [])
            [newest] = found.blocks
            confirms = newest.fields[fields.CONFIRMS]
            named = [(f.match["round"], f.match["finding"]) for f in confirms]
            assert named == [("3", "1"), ("3", "4")]
            assert [f.line for f in confirms] == [
                line_of(text, "confirms: round-3#1"),
                line_of(text, "confirms: round-3#4"),
            ]
        plain = fields.read(inspection_record(verdict()), fields.INSPECTION)
        assert fields.CONFIRMS not in plain.blocks[0].fields

    @pytest.mark.parametrize(
        ("lines", "at", "said"),
        [
            # Two lines that name one finding.
            (
                ("confirms: round-3#1", "confirms: round-3#1", "Verdict: cleared"),
                1,
                fields.SAME.format(key="confirms:", value="round-3#1", kind="verdict"),
            ),
            # A line after the verdict.
            (
                ("Verdict: cleared", "confirms: round-3#1"),
                1,
                fields.PLACE.format(
                    line="confirms: round-3#1",
                    other="Verdict:",
                    kind="verdict",
                    order="`target:`, `original:`, `confirms:` and `Verdict:`",
                ),
            ),
            # The original after a line.
            (
                ("confirms: round-3#1", f"original: {BASE}", "Verdict: cleared"),
                1,
                fields.PLACE.format(
                    line=f"original: {BASE}",
                    other="confirms:",
                    kind="verdict",
                    order="`target:`, `original:`, `confirms:` and `Verdict:`",
                ),
            ),
        ],
    )
    def test_refuses_a_confirms_line_twice_or_out_of_its_place(self, lines, at, said):
        """#1725, H7: two `confirms:` lines of one block that name one
        finding are refused at the second, and a line standing after the
        `Verdict:` line, or before the `original:` line, at whichever of
        the two stands second. The block is read no further. Seen red
        against the reader before the line."""
        text = inspection_record(block(f"target: {SHA} against main", *lines))
        found = fields.read(text, fields.INSPECTION)
        assert (found.blocks, found.refusals) == (
            [],
            [(line_of(text, f"target: {SHA} against main") + 1 + at, said)],
        )

    @pytest.mark.parametrize(
        ("line", "says"),
        [
            ("Verdict: Cleared", "Verdict:"),
            ("Verdict: withheld", "Verdict:"),
            ("Verdict: cleared ", "Verdict:"),
            ("original: main", "original:"),
            # #1725, H7: a confirmation names one finding of one round.
            ("confirms: round-3", "confirms:"),
        ],
    )
    def test_refuses_a_value_outside_its_shape_with_the_shape(self, line, says):
        text = inspection_record(block(f"target: {SHA} against main", line))
        key = line.split(" ", 1)[0]
        said = fields.SHAPE.format(
            line=line, key=key, says=fields.VERDICT_BLOCK.keys[says].says
        )
        found = fields.read(text, fields.INSPECTION)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    def test_accepts_each_shape_of_a_close_a_location_and_a_reference(self):
        """The values of a round record's blocks the check decides on, each
        read whole with the named part it reads (#1198, moved from the
        `chain_check.py` readers of a labelled line's value)."""
        sha = "1a2b3c4d" * 5
        for value, part in (
            ("rejected", None),
            ("fixed abc1234", "abc1234"),
            (f"fixed {sha}", sha),
            ("deferred #12", "#12"),
            ("deferred the frame", "the frame"),
        ):
            (found,) = fields.read(
                block(f"verdict: {value}", "answer:"), fields.ROUND_RECORD
            ).blocks
            said = found.fields[fields.VERDICT].match
            assert (said["commit"] or said["home"]) == part, value
        for value in (
            "`a.py`",
            "`a.py:12`",
            "`a.py:12-14`",
            "`docs/x/`",
            "`a.py:1`, `docs/b.md:3-4`",
            "`a.py:1`, `b.py`, `c/d.md:9`",
        ):
            assert fields.read(
                finding_with(f"location: {value}"), fields.ROUND_RECORD
            ).blocks
        for value, ref in (
            ("round-2#3", ("2", "3")),
            ("round-2", ("2", None)),
            ("round-12#10", ("12", "10")),
        ):
            (found,) = fields.read(
                finding_with(f"regression: {value}"), fields.ROUND_RECORD
            ).blocks
            said = found.fields[fields.REGRESSION].match
            assert (said["round"], said["finding"]) == ref, value

    @pytest.mark.parametrize(
        ("key", "value"),
        [
            *(
                ("verdict:", value)
                for value in (
                    "Fixed abc1234",
                    "fixed",
                    "fixed abc1234.",
                    "fixed abc123",
                    "fixed " + "1a2b3c4d" * 5 + "0",
                    "fixed ABC1234",
                    "fixed abc1234 · fix pass: done",
                    "fixed abc1234 and more",
                    "deferred",
                    "deferred ",
                    "confirmed",
                    "**fixed** abc1234",
                    "open",
                    "Open",
                    " rejected",
                    "",
                )
            ),
            *(
                ("location:", value)
                for value in (
                    "`:617`",
                    "`a.py:1`, `:617`",
                    "a.py:12",
                    "`https://example.com/a`",
                    "**`a.py:1`**",
                    "`a.py:1`,`b.py`",
                    "`a.py:1` and `b.py`",
                    "`a.py:1`, ",
                    "`a.py:x`",
                    "`a.py:1-`",
                    "`/abs/a.py`",
                    "`a.py`.",
                    "`a b.py`",
                    "`a.py#unit`",
                    "`a.py:1`, `b.py#unit`",
                    "",
                )
            ),
            *(
                ("regression:", value)
                for value in (
                    "round 2's 3",
                    "Round-2#3",
                    "#3",
                    "round-2#3.",
                    "**round-2#3**",
                    "`round-2#3`",
                    "round-02#3",
                    "round-2#03",
                    "round-0#1",
                    "round-2#",
                    "round-2 #3",
                    " round-2#3",
                    "round-2#3, round-2#4",
                    "none",
                    "",
                )
            ),
            *(
                ("recurs:", value)
                for value in (
                    "round-2",
                    "round-2#",
                    "Round-2#3",
                    "#3",
                    "round-2#3.",
                    "`round-2#3`",
                    "round-02#3",
                    "round-2#03",
                    "round-0#1",
                    "round-2#0",
                    "round-2 #3",
                    " round-2#3",
                    "round-2#3, round-2#4",
                    "round-2#3 round-1#1",
                    "none",
                    "",
                )
            ),
        ],
    )
    def test_refuses_a_round_value_outside_its_shape(self, key, value):
        """Every other value of a close's `verdict:`, `open` among them since
        a finding with no close block is open, of a `location:`, the
        `path#unit` coordinate #923 leaked among them, of a `regression:`
        reference, and of a `recurs:` reference, a round with no finding
        among them (#1724, S4), refused at its line with its shape, which for
        `recurs:` states `round-<N>#<n>`."""
        line = f"{key} {value}"
        if key == "verdict:":
            text, kind = block(line, "answer:"), fields.CLOSE_BLOCK
        else:
            text, kind = finding_with(line), fields.FINDING_BLOCK
        said = fields.SHAPE.format(line=line, key=key, says=kind.keys[key].says)
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])
        if key == "recurs:":
            assert "`round-<N>#<n>`" in said, said

    def test_the_verdict_shape_says_the_three_shapes(self):
        says = fields.VERDICT_BLOCK.keys[fields.INSPECTOR_VERDICT].says
        for shape in (
            "`Verdict: cleared`",
            "`Verdict: withheld reason: <reason>`",
            "`Verdict: undecided question: <question>`",
        ):
            assert shape in says, says

    def test_refuses_a_block_lacking_a_key_it_holds_one_of_at_its_opener(self):
        text = inspection_record(block(f"target: {SHA} against main"))
        opener = line_of(text, FENCE + "iadd")
        said = fields.MISSING.format(kind="verdict", key="Verdict:")
        assert fields.read(text, fields.INSPECTION).refusals == [(opener, said)]

    def test_refuses_an_empty_block_and_one_no_kind_of_the_record_opens(self):
        empty = inspection_record(block())
        assert fields.read(empty, fields.INSPECTION).refusals == [
            (line_of(empty, FENCE + "iadd"), fields.EMPTY.format(openers="`target:`"))
        ]
        other = inspection_record(block(f"run: {SHA} against {BASE}"))
        said = fields.NO_KIND.format(
            line=f"run: {SHA} against {BASE}", openers="`target:`"
        )
        assert fields.read(other, fields.INSPECTION).refusals == [
            (line_of(other, f"run: {SHA} against {BASE}"), said)
        ]
        openers = "`target:`, `severity:`, `verdict:` or `confirms:`"
        assert fields.EMPTY.format(openers=openers) in [
            why for _n, why in fields.read(block(), fields.ROUND_RECORD).refusals
        ]

    def test_refuses_a_comment_line_outside_every_fence(self):
        """#1012: a record carries no HTML comment, so a line that begins
        one is refused at its line; one quoted inside a fence is the
        fence's. An indented one is refused too, and the walk claims
        nothing after it."""
        text = inspection_record(
            "<!-- " + verdict().rstrip("\n") + " -->\n",
            block(f"run: {SHA}", "<!-- quoted", opener=FENCE + "text"),
            verdict(),
            "   <!-- a note\n-->\n",
        )
        found = fields.read(text, fields.INSPECTION)
        assert found.refusals == [
            (line_of(text, "<!-- " + FENCE + "iadd"), fields.COMMENT_LINE),
            (line_of(text, "   <!-- a note"), fields.COMMENT_LINE),
        ]
        assert len(found.blocks) == 1

    @pytest.mark.parametrize(
        "above",
        ["- " + FENCE + "iadd", "> " + FENCE, "  " + FENCE + "iadd", "<div>"],
        ids=["list item", "block quote", "indent", "an HTML block"],
    )
    def test_refuses_a_fence_the_walk_cannot_place(self, above):
        """Where `blocks.walk` stops claiming, at a fence in a container or
        an HTML block, an `iadd` block below is not read: each fence line it
        cannot place is refused at its line, so a later run's block is never
        silently dropped behind an earlier one."""
        text = inspection_record(
            verdict(), above + "\n", verdict(said="withheld reason: x")
        )
        found = fields.read(text, fields.INSPECTION)
        assert len(found.blocks) == 1
        unsure = [n for n, why in found.refusals if why == fields.UNSURE]
        assert unsure and min(unsure) >= line_of(text, above), found.refusals
        last = text.split("\n").index(FENCE + "iadd", line_of(text, above)) + 1
        assert last in unsure, found.refusals

    def test_refuses_to_read_a_block_quoted_inside_another_fence(self):
        """An `iadd` block inside a fix's fence belongs to the fix."""
        text = inspection_record(FENCE + "`markdown\n" + verdict() + FENCE + "`\n")
        assert fields.read(text, fields.INSPECTION) == fields.Read([], [], [])

    def test_reads_a_long_line_in_linear_time(self):
        """#941's round 3 met a pattern that backtracked exponentially; each
        shape is matched whole against a long value inside a bound far above
        the linear time and far below a backtracking one."""
        start = time.monotonic()
        for line in (
            "Verdict: withheld reason: " + "x " * 50000,
            "Verdict: undecided question:" + " " * 100000,
            f"target: {SHA} against " + "x" * 100000 + " ",
        ):
            fields.read(
                inspection_record(block(f"target: {SHA} against main", line)),
                fields.INSPECTION,
            )
        for line in (
            "location: `" + "a:1" * 30000 + "`",
            "verdict: deferred " + "x " * 50000,
        ):
            fields.read(block("severity: must", line), fields.ROUND_RECORD)
        assert time.monotonic() - start < 5.0

    def test_the_unfilled_template_is_no_inspection(self):
        found = fields.read(TEMPLATE.read_text(encoding="utf-8"), fields.INSPECTION)
        assert found.blocks == [] and found.refusals, found


class Test_assemble:
    def test_accepts_pairs_and_writes_the_block_the_reader_reads(self):
        text = fields.assemble([(fields.RUN, f"{SHA} against {BASE}")], fields.GATE)
        assert text == f"{FENCE}aicd\nrun: {SHA} against {BASE}\n{FENCE}\n"
        # H1: the block a command writes opens with `aicd`, and the reader
        # takes both of its openers.
        assert fields.OPENER == FENCE + "aicd"
        assert fields.OPENERS == (FENCE + "iadd", FENCE + "aicd")
        (found,) = fields.read(text, fields.GATE).blocks
        assert found.fields[fields.RUN].value == f"{SHA} against {BASE}"

    def test_a_change_of_what_a_command_writes_takes_no_spelling_from_the_reader(self):
        # What a command writes is one statement, and a change of it moves
        # the writer alone: the reader keeps both openers.
        path = os.path.join(ROOT, "lib", "fields.py")
        source = pathlib.Path(path).read_text(encoding="utf-8")
        statement = 'INFO = "aicd"\n'
        assert source.count(statement) == 1
        moved = types.SimpleNamespace()
        scope = {"__file__": path, "__name__": "moved"}
        exec(
            compile(source.replace(statement, 'INFO = "iadd"\n'), "fields", "exec"),
            scope,
        )
        moved.__dict__.update(scope)
        assert moved.OPENER == FENCE + "iadd"
        assert moved.INFOS == ("iadd", "aicd")
        assert moved.OPENERS == (FENCE + "iadd", FENCE + "aicd")

    def test_refuses_pairs_the_reader_would_refuse(self):
        with pytest.raises(ValueError) as refused:
            fields.assemble([(fields.RUN, "HEAD against main")], fields.GATE)
        assert str(refused.value) == fields.SHAPE.format(
            line="run: HEAD against main",
            key="run:",
            says=fields.RUN_BLOCK.keys[fields.RUN].says,
        )


class Test_verdict_word:
    def test_accepts_each_of_the_three_shapes(self):
        for said, word in (
            ("cleared", fields.CLEARED),
            ("withheld reason: x", fields.WITHHELD),
            ("undecided question: y?", fields.UNDECIDED),
        ):
            (found,) = fields.read(verdict(said=said), fields.INSPECTION).blocks
            assert fields.verdict_word(found) == word

    def test_refuses_a_block_of_another_kind(self):
        (found,) = fields.read(block(f"run: {SHA} against {BASE}"), fields.GATE).blocks
        assert fields.verdict_word(found) is None


class Test_module:
    def test_the_round_template_opens_each_block_with_its_kind_and_reads(self):
        """#1198's scenario *The templates parse*, for the round record: the
        template holds a round block, a finding block and its close block,
        and one confirmation block, each opening with its kind's key, and
        the reader refuses no line of it, since every value the template
        writes is one its key's shape reads or prose after `answer:`. Seen
        red against the template in labelled lines, which held no block."""
        path = os.path.join(ROOT, "templates", "records", "sdd-round.md")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        found = fields.read(text, fields.ROUND_RECORD)
        assert (found.refusals, found.notices) == ([], [])
        assert [b.kind for b in found.blocks] == [
            fields.ROUND_BLOCK,
            fields.FINDING_BLOCK,
            fields.CLOSE_BLOCK,
            fields.CONFIRMATION_BLOCK,
        ]
        lines = text.split("\n")
        for b in found.blocks:
            assert lines[b.line].startswith(b.kind.opener + " "), lines[b.line]
        # #1703, H1: the finding block shows its `kind:` line second.
        finding = found.blocks[1]
        assert lines[finding.line + 1].startswith(fields.KIND + " "), lines[
            finding.line + 1
        ]
        # #1724, H1: and its `recurs:` line last, after the `regression:` line.
        last, before = lines[finding.end - 2], lines[finding.end - 3]
        assert last.startswith(fields.RECURS + " "), last
        assert before.startswith(fields.REGRESSION + " "), before

    def test_the_inspection_template_refuses_only_its_placeholders(self):
        """#1198's scenario *The templates parse*, for the inspection: every
        block of the template opens with its kind's key, and every line the
        reader refuses is a field whose value is a placeholder."""
        path = os.path.join(ROOT, "templates", "records", "sdd-inspection.md")
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        found = fields.read(text, fields.INSPECTION)
        lines = text.split("\n")
        assert found.notices == []
        assert found.refusals, "the unfilled template reads as an inspection"
        for number, why in found.refusals:
            line = lines[number - 1]
            _key, _, value = line.partition(" ")
            assert why.startswith(f"`{line}` does not read whole"), (number, why)
            assert value.startswith("<") and value.endswith(">"), line
        firsts = [
            lines[index + 1]
            for index, line in enumerate(lines)
            if line == fields.OPENER
        ]
        assert firsts and all(f.startswith(fields.TARGET + " ") for f in firsts), firsts

    def test_reads_a_number_then_the_close_blocks_lines(self):
        """#1867, H1: a closes block opens with `closes: <n>` and takes the
        close block's `verdict:`, `answer:` and `location:` lines."""
        text = block(
            "closes: 12", f"verdict: fixed {SHA}", "answer: done", "location: `a.py:1`"
        )
        found = fields.read(text, fields.CLOSES_FILE)
        assert (found.refusals, found.notices) == ([], [])
        (closes,) = found.blocks
        assert closes.kind is fields.CLOSES_BLOCK
        assert closes.fields[fields.CLOSES].match["finding"] == "12"
        assert closes.fields[fields.VERDICT].match["commit"] == SHA

    @pytest.mark.parametrize("value", ["0", "01", "-1", "x", "1 2", ""])
    def test_refuses_a_number_that_is_no_finding_heading_number(self, value):
        line = f"closes: {value}".rstrip()
        text = block(line, "verdict: rejected")
        said = fields.SHAPE.format(
            line=line, key="closes:", says=fields.CLOSES_BLOCK.keys[fields.CLOSES].says
        )
        found = fields.read(text, fields.CLOSES_FILE)
        assert (found.blocks, found.refusals) == ([], [(line_of(text, line), said)])

    def test_takes_the_close_blocks_specs_so_both_read_one_verdict(self):
        for key, spec in fields.CLOSE_BLOCK.keys.items():
            assert fields.CLOSES_BLOCK.keys[key] is spec

    def test_a_round_record_holds_no_closes_block(self):
        """The kind is no kind of a record: a round record's reader refuses
        a block opening with `closes:`."""
        found = fields.read(
            block("closes: 1", "verdict: rejected"), fields.ROUND_RECORD
        )
        assert found.blocks == [] and found.refusals


test_census = census_case(TARGET)
