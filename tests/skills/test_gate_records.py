"""`skills/verify/scripts/gate_records.py`, one class per function. The memo,
phases and rule-changes reads are driven over a work item written into a
temporary directory; the cases on the records of the #2033 reading hold the
part of each record that makes its fault, copied as the record held it at the
commit its verdict names, Owlery's records among them, which the constants at
the foot of this file carry (#2042, A10). `judged` and `main` run over a
repository one `git fast-import` writes (`history`)."""

import os
import pathlib
import shutil
import subprocess
import sys

import conftest
import pytest
from conftest import census_case, git, load_module, write
from test_gate_base import history

TARGET = "skills/verify/scripts/gate_records.py"

ROOT = pathlib.Path(conftest.ROOT)

records = load_module(ROOT / TARGET, "gate_records_under_test")
R = records.readers()

ITEM = "agentory/threads/1799000002-a-judged-work-item"
OTHER = "agentory/threads/1799000003-another-work-item"


def routing(branch, implementation="crafter"):
    """A `routing.md` naming BRANCH, its `Implementation` row IMPLEMENTATION."""
    return (
        "| Axis | Answer |\n|---|---|\n"
        "| Review | straight to the PR |\n"
        "| Destination | open the pull request |\n"
        f"| Implementation | {implementation} |\n"
        f"| Branch | {branch} |\n"
    )


def item_at(tmp_path, files):
    """`(item path, rel)`: a work item directory under TMP_PATH holding
    FILES, path to text, the rel its `/`-joined path from TMP_PATH."""
    for rel, text in files.items():
        write(tmp_path / ITEM, rel, text)
    (tmp_path / ITEM).mkdir(parents=True, exist_ok=True)
    return str(tmp_path / ITEM), ITEM


def memo_of(text):
    return f"# Closing memo\n\n{text}"


NOTHING = "## Not verified\n\n- nothing\n  why: the fixture verifies nothing\n"
TABLE = "## Not verified\n\n| Item | Who must answer |\n|---|---|\n"


class Test_memo:
    """Each case hands `memo` a work item whose `gaps.md` differs, and reads
    the refusals it returns."""

    def test_refuses_the_rows_of_three_cells_of_the_memo_of_1797363383(self, tmp_path):
        """S1 on the record of G3: Owlery's `1797363383` at the commit its
        `cleared` verdict names, whose rows hold a pipe in a code span."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(MEMO_1797363383)})
        found = records.memo(R, item, rel)
        assert [said for _p, _l, said in found] == ["3 cells, expected 2"] * 2, found
        assert [line for _p, line, _s in found] == [7, 8], found
        assert {path for path, _l, _s in found} == {f"{ITEM}/gaps.md"}

    @pytest.mark.parametrize(
        ("body", "said"),
        [
            (TABLE + "| an item | who | more |\n", "3 cells, expected 2"),
            (TABLE + "| an item |  |\n", "an empty cell"),
            (TABLE + "| closed an item |  |\n", "an empty cell"),
            (TABLE + "| <item> | <who> |\n", "the template's placeholder"),
            (TABLE + "| closed | a run |\n", "a bare `closed`"),
            ("## Not done\n\nnothing\n", "no `## Not verified` section"),
            (NOTHING + "\n" + NOTHING, "more than one `## Not verified` section"),
            (NOTHING + "\n<!-- a comment -->\n", "comment"),
            ("## Not verified\n\nall is verified\n", "found prose"),
        ],
    )
    def test_refuses_each_memo_its_reader_refuses(self, tmp_path, body, said):
        """S1's members: whatever sentence `lib/gaps.py` refuses with is the
        refusal, at the reader's line."""
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        found = records.memo(R, item, rel)
        assert len(found) == 1 and said in found[0][2], found
        assert found[0][0] == f"{ITEM}/gaps.md"

    def test_accepts_open_closed_and_near_closed_rows(self, tmp_path):
        """S2: an open row, a closed row and a row whose first word looks like
        `closed` and is not it give nothing, and no row is named."""
        body = TABLE + (
            "| a run on the real path | the orchestrator |\n"
            "| closed a case | `bin/test` at abc1234 passed |\n"
            "| closed: a row written so | the orchestrator |\n"
        )
        item, rel = item_at(tmp_path, {"gaps.md": memo_of(body)})
        assert records.memo(R, item, rel) == []

    def test_accepts_a_work_item_with_no_memo(self, tmp_path):
        """S3."""
        item, rel = item_at(tmp_path, {})
        assert records.memo(R, item, rel) == []

    def test_refuses_a_memo_that_is_no_utf8_text(self, tmp_path):
        """S11: a memo that is no UTF-8 text is refused, never read as no
        memo."""
        item, rel = item_at(tmp_path, {})
        (tmp_path / ITEM / "gaps.md").write_bytes(b"## Not verified\n\n\xff\xfe\n")
        found = records.memo(R, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]


def plan_of(phases):
    return f"# Implementation Plan: a fixture\n\n{phases}"


HEADER = (
    "## Phases\n\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
)


class Test_phases:
    """Each case hands `phases` a work item whose plan, phase records and
    `routing.md` differ, and reads the refusals it returns."""

    def test_refuses_the_table_of_bff8bbe4_that_lost_a_separator(self, tmp_path):
        """S4 on the record of G5, Owlery's `1797234242` at the target of
        `bff8bbe4`: phase 1's row lost a cell separator."""
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(PHASES_BFF8BBE4)})
        found = records.phases(R, item, rel)
        assert len(found) == 1, found
        path, line, said = found[0]
        assert (path, line) == (f"{ITEM}/frame/plan.md", 0)
        assert "table that stops at `| 1 | nothing |" in said, said

    @pytest.mark.parametrize(
        ("plan", "said"),
        [
            (HEADER + "| 1 | nothing | a | b |\n", "stops at"),
            (HEADER + "| 1 | nothing | a | b | |\n\n" + HEADER, "two `## Phases`"),
        ],
    )
    def test_refuses_each_table_the_reader_of_agentic_path_refuses(
        self, tmp_path, plan, said
    ):
        """S4's members: a row of too few cells, and a second section."""
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(plan)})
        found = records.phases(R, item, rel)
        assert len(found) == 1 and said in found[0][2], found

    def test_refuses_the_record_of_dd24fcfd_whose_status_cell_is_empty(self, tmp_path):
        """S5 on the record of G6, Owlery's `1797542348` at the target of
        `dd24fcfd`: `trail/phases/phase-1.md` stands, and the commit stands in
        the `Verified by` cell with the `Status` cell empty."""
        item, rel = item_at(
            tmp_path,
            {
                "frame/plan.md": plan_of(PHASES_DD24FCFD),
                "trail/phases/phase-1.md": "# Phase 1\n",
                "routing.md": routing("fix/1351"),
            },
        )
        assert records.phases(R, item, rel) == [
            (
                f"{ITEM}/frame/plan.md",
                0,
                records.EMPTY_STATUS.format(number=1, record="trail/phases/phase-1.md"),
            )
        ]

    @pytest.mark.parametrize("status", ["deferred #12", "built in two commits"])
    def test_accepts_a_status_cell_of_another_shape_beside_its_record(
        self, tmp_path, status
    ):
        """S5: a cell reading `deferred #N`, or holding text of another
        shape, is not refused, whether or not its record stands."""
        plan = HEADER + f"| 1 | nothing | a | b | {status} |\n"
        item, rel = item_at(
            tmp_path,
            {"frame/plan.md": plan_of(plan), "routing.md": routing("b")},
        )
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "trail/phases/phase-1.md", "# Phase 1\n")
        assert records.phases(R, item, rel) == []

    def test_accepts_the_status_cell_of_402765c4_as_no_commit(self, tmp_path):
        """S6 on the record of G6, Owlery's `1797310251` at the target of
        `402765c4`, under a `crafter` route with no phase record: its cell
        reads ``built `fd8fc6af8`, fixed `de4760825` ``, which `agentic path`
        reads as no commit, so S6 refuses nothing there."""
        item, rel = item_at(
            tmp_path,
            {
                "frame/plan.md": plan_of(PHASES_402765C4),
                "routing.md": routing("fix/1281"),
            },
        )
        assert records.phases(R, item, rel) == []

    def test_refuses_a_commit_with_no_record_under_a_crafter_route(self, tmp_path):
        """S6: the row of `402765c4` with its cell as `agentic path` reads a
        commit, under a `crafter` route with no phase record, is refused, and
        under `the session` it is not."""
        plan = PHASES_402765C4.replace(
            "built `fd8fc6af8`, fixed `de4760825`", "de4760825"
        )
        item, rel = item_at(
            tmp_path,
            {"frame/plan.md": plan_of(plan), "routing.md": routing("fix/1281")},
        )
        said = records.NO_RECORD.format(
            number=1, commit="de4760825", record="trail/phases/phase-1.md"
        )
        assert records.phases(R, item, rel) == [(f"{ITEM}/frame/plan.md", 0, said)]
        write(tmp_path / ITEM, "routing.md", routing("fix/1281", "the session"))
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "routing.md", "not a declaration\n")
        assert records.phases(R, item, rel) == []

    def test_accepts_a_work_item_with_no_plan_or_no_phases_section(self, tmp_path):
        item, rel = item_at(tmp_path, {"routing.md": routing("b")})
        assert records.phases(R, item, rel) == []
        write(tmp_path / ITEM, "frame/plan.md", plan_of("## Judgments of the run\n"))
        assert records.phases(R, item, rel) == []

    def test_refuses_a_plan_that_is_no_utf8_text(self, tmp_path):
        """S11."""
        item, rel = item_at(tmp_path, {})
        (tmp_path / ITEM / "frame").mkdir()
        (tmp_path / ITEM / "frame" / "plan.md").write_bytes(b"## Phases\n\xff\n")
        found = records.phases(R, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]

    def test_refuses_a_routing_md_that_is_no_utf8_text(self, tmp_path):
        """S11: a `routing.md` that is no UTF-8 text is refused beside a plan
        that reads, never read as an `Implementation` row of another answer."""
        item, rel = item_at(tmp_path, {"frame/plan.md": plan_of(HEADER)})
        (tmp_path / ITEM / "routing.md").write_bytes(b"| Implementation | \xff |\n")
        found = records.phases(R, item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/routing.md", 0)]
        assert "cannot be read as UTF-8 text" in found[0][2]


def design_of(rule_changes):
    return f"# Design: a fixture\n\n{rule_changes}"


def repository(tmp_path, design, docs):
    """`(root, item, rel)`: a git repository at TMP_PATH with an `agentory/`
    root, the design DESIGN in its work item, and DOCS, path to text."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    write(root, "agentory/README.md", conftest.ROOT_MARKER + "\n")
    for rel, text in docs.items():
        write(root, rel, text)
    write(root / ITEM, "frame/design.md", design)
    return str(root), str(root / ITEM), ITEM


class Test_rule_changes:
    """Each case hands `rule_changes` a design and the documents its
    operations name, and reads the refusals it returns."""

    def test_refuses_the_change_of_11e1c187_its_section_does_not_hold(self, tmp_path):
        """S7 on the record of G7, Owlery's `1797483315` at the target of
        `11e1c187`: the first of the eight operations its reason names, with
        the section of `docs/iadd.md` as the record's commit held it."""
        root, item, rel = repository(
            tmp_path,
            design_of(OP_11E1C187),
            {"docs/iadd.md": f"# IADD\n\n{SECTION_11E1C187}"},
        )
        found = records.rule_changes(R, root, item, rel)
        assert found == [
            (
                f"{ITEM}/frame/design.md",
                5,
                "`change`: its `to` is not in `docs/iadd.md` section `What holds "
                "for every workflow`" + records.WOULD_WRITE,
            )
        ], found

    def test_refuses_the_add_of_642b134d_its_section_does_not_hold(self, tmp_path):
        """S7 on the record of G7, Owlery's `1797642901` at the target of
        `642b134d`: the first of the two `to` lines its reason names, with
        the section of `docs/testing.md` as the record's commit held it."""
        root, item, rel = repository(
            tmp_path,
            design_of(OP_642B134D),
            {"docs/testing.md": f"# Testing\n\n{SECTION_642B134D}"},
        )
        found = records.rule_changes(R, root, item, rel)
        assert [(line, said) for _p, line, said in found] == [
            (
                5,
                "`add`: its `to` is not in `docs/testing.md` section ``check` on "
                "GitHub`" + records.WOULD_WRITE,
            )
        ], found

    def test_accepts_the_change_of_11e1c187_once_its_to_stands(self, tmp_path):
        """S7: the same operation over the section with its `to` written into
        it, rewrapped, gives nothing. The record's section holds no text its
        `from` quotes, so the `to` stands at the section's end."""
        op = R.rules.parse(design_of(OP_11E1C187), "docs").ops[0]
        rewrapped = op.new.replace(", ", ",\n")
        assert rewrapped != op.new
        written = f"{SECTION_11E1C187}\n{rewrapped}\n"
        root, item, rel = repository(
            tmp_path, design_of(OP_11E1C187), {"docs/iadd.md": f"# IADD\n\n{written}"}
        )
        assert records.rule_changes(R, root, item, rel) == []

    @pytest.mark.parametrize(
        ("ops", "doc", "said"),
        [
            (
                "- remove\n  file: docs/a.md\n  section: S\n  from: the old words\n",
                "# A\n\n## S\n\nthe old words stand\n",
                records.FROM_STANDS.format(place="`docs/a.md` section `S`"),
            ),
            (
                "- remove\n  file: docs/a.md\n  section: S\n",
                "# A\n\n## S\n\ntext\n",
                records.SECTION_STANDS.format(section="S", file="docs/a.md"),
            ),
            (
                "- add\n  file: docs/new.md\n  to: a new document\n",
                None,
                records.TO_ABSENT.format(
                    kind="add",
                    place="`docs/new.md`",
                    why=": the document is not in the tree",
                ),
            ),
            (
                "- add\n  file: docs/a.md\n  section: Gone\n  to: a rule\n",
                "# A\n\n## S\n\ntext\n",
                records.TO_ABSENT.format(
                    kind="add",
                    place="`docs/a.md` section `Gone`",
                    why=": no heading `Gone`",
                ),
            ),
        ],
    )
    def test_refuses_each_operation_the_dry_run_would_still_write(
        self, tmp_path, ops, doc, said
    ):
        """S7's members: a `remove` whose `from` text still stands, a `remove`
        whose section still stands, an `add` to a document not in the tree,
        and an `add` to a section that is not there."""
        docs = {} if doc is None else {"docs/a.md": doc}
        root, item, rel = repository(
            tmp_path, design_of("## Rule changes\n\n" + ops), docs
        )
        found = records.rule_changes(R, root, item, rel)
        assert [said for _p, _l, said in found] == [said + records.WOULD_WRITE], found

    @pytest.mark.parametrize(
        ("ops", "doc"),
        [
            (
                "- remove\n  file: docs/a.md\n  section: S\n  from: gone words\n",
                "## S\n\nx\n",
            ),
            ("- remove\n  file: docs/a.md\n  section: Gone\n", "## S\n\nx\n"),
            ("- remove\n  file: docs/gone.md\n  section: S\n", "## S\n\nx\n"),
            (
                "- add\n  file: docs/a.md\n  section: S\n  to: a  rule\n",
                "## S\n\na rule\n",
            ),
            ("- nothing\n  why: no rule changes\n", "## S\n"),
            ("- frobnicate\n  file: docs/a.md\n", "## S\n"),
        ],
    )
    def test_accepts_what_the_tree_holds_and_what_the_chain_arm_owns(
        self, tmp_path, ops, doc
    ):
        """S7: a `from` gone, a section gone, a document a `remove` empties
        gone, a `to` that stands with its whitespace collapsed, the no-change
        block, and a section the parser refuses, which the chain arm refuses,
        give nothing."""
        root, item, rel = repository(
            tmp_path,
            design_of("## Rule changes\n\n" + ops),
            {"docs/a.md": "# A\n\n" + doc},
        )
        assert records.rule_changes(R, root, item, rel) == []

    def test_refuses_an_operation_a_later_one_of_its_design_rewrites(self, tmp_path):
        """S7: each operation is read against the tree alone, so an `add`
        whose `to` a later `change` rewrote is refused though the later one
        stands."""
        ops = (
            "## Rule changes\n\n"
            "- add\n  file: docs/a.md\n  section: S\n  to: first words\n"
            "- change\n  file: docs/a.md\n  section: S\n"
            "  from: first words\n  to: second words\n"
        )
        root, item, rel = repository(
            tmp_path, design_of(ops), {"docs/a.md": "# A\n\n## S\n\nsecond words\n"}
        )
        found = records.rule_changes(R, root, item, rel)
        assert [(line, said.split(":")[0]) for _p, line, said in found] == [
            (5, "`add`")
        ], found

    def test_accepts_a_work_item_with_no_design_or_no_section(self, tmp_path):
        root, item, rel = repository(tmp_path, design_of("## Scope\n"), {})
        assert records.rule_changes(R, root, item, rel) == []
        os.remove(os.path.join(item, "frame", "design.md"))
        assert records.rule_changes(R, root, item, rel) == []

    def test_refuses_a_design_or_a_document_that_is_no_utf8_text(self, tmp_path):
        """S11: neither is read as absent."""
        ops = "## Rule changes\n\n- add\n  file: docs/a.md\n  section: S\n  to: x\n"
        root, item, rel = repository(tmp_path, design_of(ops), {})
        pathlib.Path(root, "docs").mkdir()
        pathlib.Path(root, "docs", "a.md").write_bytes(b"## S\n\xff\n")
        found = records.rule_changes(R, root, item, rel)
        assert len(found) == 1 and "`docs/a.md` cannot be read as UTF-8" in found[0][2]
        pathlib.Path(item, "frame", "design.md").write_bytes(b"\xff\n")
        found = records.rule_changes(R, root, item, rel)
        assert len(found) == 1 and "cannot be read as UTF-8 text" in found[0][2]


# --- the work items, and the run --------------------------------------------


@pytest.fixture(scope="module")
def _judged_template(tmp_path_factory):
    """A repository on `feature`, cut from `base`, whose commits add the
    `routing.md` of ITEM naming `feature`, change OTHER's, which names
    `elsewhere`, and remove a third work item's, which stood at `base`."""
    repo = tmp_path_factory.mktemp("judged") / "repo"
    gone = "agentory/threads/1799000004-a-settled-work-item"
    history(
        repo,
        (
            "base",
            None,
            {
                "agentory/README.md": conftest.ROOT_MARKER + "\n",
                f"{OTHER}/routing.md": routing("elsewhere"),
                f"{gone}/routing.md": routing("gone"),
            },
        ),
        (
            "feature",
            "base",
            {
                f"{ITEM}/routing.md": routing("feature"),
                f"{OTHER}/routing.md": routing("elsewhere", "the session"),
            },
        ),
        head="feature",
    )
    git(repo, "rm", "-q", "-r", gone)
    git(
        repo,
        "-c",
        "user.email=e@example.com",
        "-c",
        "user.name=e",
        "commit",
        "-qm",
        "settle",
    )
    return repo


@pytest.fixture
def judged_repo(tmp_path, _judged_template):
    repo = tmp_path / "repo"
    shutil.copytree(_judged_template, repo)
    return repo


class Test_judged:
    """Both cases read the same repository; they differ by the base, which
    decides which declarations the branch's own commits changed."""

    def test_accepts_the_branchs_own_item_and_each_its_commits_changed(
        self, _judged_template
    ):
        """S9: several judged work items are each read, and one a settle
        removed, which git does not carry at HEAD, is not."""
        items, why = records.judged(R, str(_judged_template), "base")
        assert items == [ITEM, OTHER], items
        assert why == ""

    def test_refuses_every_item_where_no_declaration_names_the_branch(
        self, judged_repo
    ):
        """S9: on a branch no `routing.md` names, against HEAD, none is judged,
        and the chain check's sentence says why."""
        git(judged_repo, "checkout", "-q", "-b", "unnamed")
        items, why = records.judged(R, str(judged_repo), "HEAD")
        assert items == [] and "declared neither way" in why, (items, why)

    def test_refuses_a_base_git_gives_no_diff_against(self, _judged_template):
        with pytest.raises(records.Unread) as raised:
            records.judged(R, str(_judged_template), "0" * 40)
        assert str(raised.value) == records.NO_DIFF.format(base="0" * 40)


class Test_main:
    """Each case runs the arm over a copy of one repository, whose records
    differ."""

    def test_accepts_judged_items_with_nothing_refused(self, judged_repo, capsys):
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out
        assert code == 0, out
        assert out.splitlines() == [
            records.READ.format(item=ITEM),
            records.READ.format(item=OTHER),
        ]

    def test_refuses_each_record_of_each_judged_item_and_exits_1(
        self, judged_repo, capsys
    ):
        """H1: one line for each refusal, naming the record by its path and
        the reader's line where it gives one; exit 1."""
        write(judged_repo / ITEM, "gaps.md", memo_of(TABLE + "| a | b | c |\n"))
        write(judged_repo / OTHER, "frame/plan.md", plan_of(HEADER + "| 1 | x |\n"))
        code = records.main(["--base", "base", "--root", str(judged_repo)])
        out = capsys.readouterr().out.splitlines()
        assert code == 1, out
        assert out[0] == f"{ITEM}/gaps.md:7: 3 cells, expected 2", out
        assert out[1].startswith(f"{OTHER}/frame/plan.md: has a "), out
        assert len(out) == 2, out

    def test_accepts_a_branch_with_no_judged_item(self, judged_repo, capsys):
        """S9: the arm passes and says it judged none."""
        git(judged_repo, "checkout", "-q", "-b", "unnamed")
        assert records.main(["--base", "HEAD", "--root", str(judged_repo)]) == 0
        out = capsys.readouterr().out
        assert out.startswith("no work item is judged: "), out

    def test_refuses_a_git_that_does_not_answer(self, judged_repo, capsys, monkeypatch):
        """S11: a git command that does not answer fails the arm with its
        line; nothing passes on a record it did not read."""

        def unanswered(_root, _base):
            raise R.gitcmd.Unrun(["git", "diff"], "`git diff` did not finish")

        monkeypatch.setattr(R.chain, "changed", unanswered)
        assert records.main(["--base", "base", "--root", str(judged_repo)]) == 1
        assert capsys.readouterr().out == "`git diff` did not finish\n"

    def test_refuses_a_root_that_is_no_repository(self, tmp_path, capsys):
        assert records.main(["--base", "base", "--root", str(tmp_path)]) == 1
        assert "is not in a git repository" in capsys.readouterr().out


class Test_readers:
    """Both cases ask `readers` for the modules of `READERS`, which differ by
    one path."""

    def test_accepts_every_reader_the_arm_reads(self):
        for key in records.READERS:
            assert getattr(R, key) is not None, key

    def test_refuses_a_reader_that_does_not_load(self, monkeypatch, capsys):
        """S11: an absent reader is the arm's line, exit 1, and no record is
        read; the loader's own sentence is not written."""
        absent = "lib/no_such_reader.py"
        monkeypatch.setitem(records.READERS, "absent", absent)
        with pytest.raises(records.Unread) as raised:
            records.readers()
        assert str(raised.value).startswith(f"{absent} would not load ("), raised
        assert records.main(["--base", "base"]) == 1
        captured = capsys.readouterr()
        assert captured.out.startswith(f"{absent} would not load ("), captured
        assert "Nothing was read." not in captured.err


class Test_module:
    def test_the_arm_runs_as_a_script_the_gate_starts(self, _judged_template):
        """The gate starts the arm as a process: run so, it reads the
        records, prints a line for each work item read and exits 0 over a
        branch whose records pass."""
        done = subprocess.run(
            [
                sys.executable,
                str(ROOT / TARGET),
                "--base",
                "base",
                "--root",
                str(_judged_template),
            ],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        assert done.returncode == 0, done.stdout + done.stderr
        assert done.stdout.splitlines()[0] == records.READ.format(item=ITEM)


# --- the parts of the reading's records, copied as each record held them ------

# Owlery `agentory/threads/1797363383-stage-and-work-item-budget/gaps.md` at `0a1bcda9c`, lines 3 to 6, 8 and 11.
MEMO_1797363383 = (
    "## Not verified\n"
    "\n"
    "| Item | Who must answer |\n"
    "|---|---|\n"
    "| closed The two launch options on Claude Code 2.1.329, the oldest version the daemon runs: only 2.1.347 was run with them, and no older binary stood on the machine of the build | executed by the orchestrator on 2026-12-16 at `e1a9cca59` with Claude Code 2.1.329 fetched into a scratch folder by `npm pack` (`--version` reads `2.1.329 (Claude Code)`): its `--help` lists `--include-partial-messages` and `--max-budget-usd <amount>`; a launch with both, a key that is no key and a closed port reached the stream's `init`, where an unknown option is refused (`error: unknown option`); and `OWLERY_ROLE_CLI=<that binary> OWLERY_ROLE_REFUSAL=1 node scripts/test-in-electron.mjs test/role-session.test.ts` passed (`Tests  1 passed | 5 skipped`), its role launch carrying `--include-partial-messages`. The end at the cap, `error_max_budget_usd`, was read on 2.1.347 alone |\n"
    "| closed The stand-in case of `test/pane-first-start.test.ts`, which needs the CLI and no login | executed by the orchestrator at `adc96753b`: `OWLERY_PANE_FIRST_START=1 OWLERY_TEST_ALONE=1 node scripts/test-in-electron.mjs test/pane-first-start.test.ts` in `apps/desktop` with the session's own variables taken out, `Tests  1 passed | 1 skipped (2)`, the skipped case being the one that needs `OWLERY_PANE_ACCOUNT` |\n"
)

# Owlery `agentory/threads/1797234242-the-inbox-does-not-show-a-release-whose-github-release-still-waits-as-a-draft/frame/plan.md` at `63dff25bd`, its `## Phases` section.
PHASES_BFF8BBE4 = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | The daemon reads each repository's draft releases through the person's `gh` and sends them to every window with the repositories: the read and its failures, when it reads and what it holds, the switch the daemon's entry turns on, and the comment that lists the calls of `gh`. *Scope* items 1, 2, 3 and 7. Delivers H1, H2 and H3. | In `apps/desktop`: `node scripts/test-in-electron.mjs` with the test files `node apps/desktop/scripts/tests-reading.mjs <the phase's paths>` prints, `apps/desktop/test/draft-releases.test.ts` and `apps/desktop/test/daemon-drafts.test.ts` among them, each added file of the layers `process` and `daemon` once more under `OWLERY_TEST_SLOW=1`, and `pnpm run typecheck`. The *Done when* item on the real path: a probe under the crafter's scratch folder starts the daemon this phase built, with the switch on and the person's `gh`, adds a clone of this repository, connects as a client, and reads the `drafts` of the repository in the `ready` or the `inbox` it sends, which names the drafts `gh release list` lists at that time.  b9cf7e3b1 |\n"
    "| 2 | H1, H2, H3 | A person sees in the inbox each draft that waits to be published, and opens it on GitHub with a press: the group after the states' groups, its rows, its sentence where a read failed, the forms in both editions of `docs/design.md`, and the scene's stand-in that answers the read so the shots show the group. *Scope* items 4, 5 and 6. | In `apps/desktop`: `node scripts/test-in-electron.mjs` with the listed test files, `apps/desktop/test/view-drafts.test.ts` and the built-app file of D1 and D2 among them, each added file of the layer `app` once more under `OWLERY_TEST_SLOW=1`, `pnpm run typecheck`, and `pnpm --filter @owlery/desktop run screenshots`, each heavy command through the runner where the session has one. The *Done when* item on the real path: the built app started in the background as the screenshot command starts it, on a clone of this repository with the person's `gh` and its daemon's switch on, with its inbox's page captured; the capture shows a row for each draft `gh release list` lists at that time. |  50cf6a1f2 |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/frame/plan.md` at `1c2e0af31`, its `## Phases` section.
PHASES_DD24FCFD = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | The watch stops rewriting a pull request's body for a head that is no longer the branch's head, so it no longer stores an earlier head as the commit it sent; the short-wait case of `chain-pull-request` waits on the watch's reads instead of a fixed time; the app's version and the pull request check's pin move to the release's version. *Scope* items 1 to 4; H1. The commit that closes the phase adds `changelog.md` with the version move. | The test files `node apps/desktop/scripts/tests-reading.mjs <paths>` prints for the code and test paths the phase changes, `test/chain-pull-request.test.ts`, `test/pull-request-watch.test.ts`, `test/daemon-open-pull-request.test.ts` and `test/daemon-pull-request.test.ts` among them, with `test/records-place-workflow-text.test.ts`, run in `apps/desktop` as `node scripts/test-in-electron.mjs <files>`. For `apps/desktop/package.json` the listing prints every test file (G12), which is the broad gate's run, the orchestrator's (contract rule 2). `test/chain-pull-request.test.ts` once more as `OWLERY_TEST_SLOW=1 node scripts/test-in-electron.mjs test/chain-pull-request.test.ts`. `pnpm run typecheck` in `apps/desktop`; `node scripts/documents-check.mjs` at the repository's top. The heavy commands `install` and `test:app` of `Heavy commands`, which `Check inputs` in `agentory/config.json` owes for `apps/desktop/package.json` and `apps/desktop/src/` (G12). Red: the case of *Scope* item 3 with the branch's head check removed (`agentic mutate`), and the short-wait case once with the held read's own wait set over the stage's and once with the held read storing what it gave; a slowed run gives no red of the old case (G14). The run on the real path of the issue's *Done when* item, a case that passes under the load of the launcher's slots: the short-wait case run through the launcher in the slowed run above and in the broad gate beside other runs. The run on the real path of the pin, at most 1 minute: the two clone commands of H1 run in the crafter's scratch directory against GitHub, where the clone of the tag fails while no tag `v0.10.2` stands (G10) and the clone of the release branch succeeds. The clone of the tag is a later act: the orchestrator runs it at the close of release 0.10.2, after it pushes the tag `v0.10.2`, and reads exit 0 and a tree holding `agentory`, `apps` and `docs`. b7df4b0a9044b109ed3222b5d4aa7f5601027a98 | |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797310251-a-pass-leaves-the-screenshots-it-took-again-uncommitted/frame/plan.md` at `5eb0d3d29b`, its `## Phases` section.
PHASES_402765C4 = (
    "## Phases\n"
    "\n"
    "| Phase | Stands on | Delivers | Verified by | Status |\n"
    "|---|---|---|---|---|\n"
    "| 1 | nothing | A pass's record commit takes the shots it took again, and the definition and the prompts say so: S1, S2 | `node scripts/test-in-electron.mjs` over the files of S1 and S2; the broad gate; S3 by its cases, as the issue's second *Done when* line, read and not run on the real path, since the link was not what failed | built `fd8fc6af8`, fixed `de4760825` |\n"
    "\n"
    "## Overlap with the release\n"
)

# Owlery `agentory/threads/1797483315-merge-offered-while-the-pull-request-stage-stopped/frame/design.md` at `75a8837f8`, lines 87 to 93.
OP_11E1C187 = (
    "## Rule changes\n"
    "\n"
    "- change\n"
    "  file: docs/iadd.md\n"
    "  section: What holds for every workflow\n"
    "  from: and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and the inspection is cleared at that head or the branch is a hotfix branch\n"
    "  to: and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and either the inspection is cleared at that head, the work item's chain does not stand stopped where its pull request stage failed, and that head is the commit Owlery last sent with the pull request's body, so the body carries that inspection, or no inspection is cleared at that head and the branch is a hotfix branch\n"
)

# Owlery `docs/iadd.md` at `75a8837f8`, lines 236 to 248 less 238 and 239: line
# 238 links the specification by its old repository and file, which
# `tests/text/test_the_plugin_names_the_method_aicd.py` refuses in any file
# outside the records, and the operation's `to` is absent from the section
# with or without it.
SECTION_11E1C187 = (
    "### What holds for every workflow\n"
    "\n"
    "1. **Whoever made it does not clear it.** The session that inspects built none of the work. Owlery writes no verdict where the inspecting session is one of the building sessions, and the check refuses such a block. Under a repository's own inspector module, Owlery runs neither the broad gate nor the inspection where the branch changed the module's file or a file of its folder since the commit it last shared with its base, and names each such path: those files are the inspector's rules, and a session that built would otherwise write the rules of the party that judges its work.\n"
    "2. **One commit.** An inspection names one commit. It is cleared at a branch's head only where nothing but the closing records changed after that commit, a merge of the base whose resolution git made aside, and it lapses otherwise. The answer is read from the head's committed records alone. [The three states, as Owlery reads them](#the-three-states-as-owlery-reads-them) gives how Owlery reads it.\n"
    "3. **The judging party does not change what it judges.** Owlery's code writes and commits each record, and a stage that reviews or inspects holds no tool that writes a file. In the daemon's chain a stage's session runs in the sandbox its grant names. In a pane a role is a subagent whose definition names its tools, and the person's own permission settings answer it, which issue #286 holds.\n"
    "4. **The links no party skips are held by code.** The step owed comes from the committed records through the skeleton's function. No document and no agent starts, orders or skips a stage.\n"
    "5. **The declared checks hold at the inspected commit.** The Owl Chain's inspector module names the repository's `Broad gate` command as its one check, and a repository's own module may name more. Owlery's code runs each, and each passed run stands in `trail/gate.md`. A check's run holds at the inspected commit where it ran there, or where it ran at an earlier commit, no path of that check's input, as `Check inputs` of `config.json` names it, differs between the two, and no commit of the branch's own between them changed one.\n"
    "6. **The inspection names what produced it.** The verdict block names the workflow, the inspector module, each session that built, the session that inspected, its model and Owlery's version.\n"
    "7. **No pull request without a cleared inspection but on a hotfix branch, and the verdict is a check.** Owlery's chain opens a pull request only at a cleared head, and the close of a release opens one more: the release's pull request from the release branch into the default branch, which declares no work item, so the check passes it as `Not judged: no work item is declared` ([Code runs the order, the orchestrator judges](architecture.md#code-runs-the-order-the-orchestrator-judges)). A person's press in a work item's view opens one at a cleared head too, or, without an inspection, on a branch whose name starts with the repository's hotfix prefix ([The inspection and its check](#the-inspection-and-its-check)), and Owlery records each pull request it opens that way and shows how many there have been. An urgent fix cannot wait for an inspection, and the owner settled the exception on 2026-11-19. Owlery posts the check `inspection` and writes no review. It merges a pull request only where the person chose the merge destination for its work item, only into the base the person chose it into, only where that base is none of the branches the person merges, which are the repository's default branch, whatever its settings hold, and the branches the patterns its settings list match, only while no change of the work item's route that the person made waits for its commit and no chain of the work item runs, since that commit moves the head and that chain judges the head again (#705), and only while the inspection is cleared at the pull request's head, that head holds the tip of the base as GitHub holds it, the newest run of every check GitHub lists on that head has passed, concluded neutral or was skipped, the check `inspection` having concluded `SUCCESS`, and the newest run of each workflow of GitHub's Actions on that head has ended and passed, concluded neutral or was skipped: an `inspection` concluded `NEUTRAL` or `SKIPPED` judged nothing and does not pass, and a run of a check that a later run of the same check by the same workflow for the same event on that head replaced is read nowhere, except where Owlery cannot read the event of a run, where every run of that check is read. Owlery reads the check `inspection` by its newest run under that name alone, whatever workflow and event GitHub files the run under. It merges into one base one pull request at a time, the work item made first going first where the merges of several are owed at once, with the method that both the repository and the base's rules on GitHub allow, the person's default method where it is among them. Its one merge into a branch the person merges is a release's pull request into the default branch, in the close of a release the person opened in the dialog \"Open a release\" with the answer there that gave Owlery the release's merge and its tag, under the conditions [Code runs the order, the orchestrator judges](architecture.md#code-runs-the-order-the-orchestrator-judges) states. A pull request whose head lacks the base's tip waits, since GitHub runs no check again when a base moves. A work item's pull request waits too while a review requests changes that no later review of the same login approves and that nobody dismissed on GitHub, a bot's among them, a review that only comments changing nothing, and the work item's line says so, naming who requested the changes. Owlery reads every review of the pull request for that in the merge's turn, right before it asks GitHub to merge, and it holds the merge where that read fails. A request submitted after that read is not seen. A colleague's request for changes is the one hold a person does not want a merge they delegated earlier to override. The release's merge reads no review. A person's press of \"Merge\" in a work item's view is the person's own merge, made through their `gh` with the method above and one merge into a base at a time, and none of the conditions above holds it but these. At the press the daemon reads the branch's head, the inspection at that head and the pull request again, and merges only where the pull request is open and no draft, its head on GitHub is the branch's head, and either the inspection is cleared at that head, the work item's chain does not stand stopped where its pull request stage failed, and that head is the commit the pull request stores as sent: the commit Owlery last sent with the pull request's body, or, for a pull request a person or a pane's session opened and Owlery found open, the head it was found at, whose body Owlery did not write and rewrites only once that head moves (issue #1463), or no inspection is cleared at that head and the branch is a hotfix branch ([The inspection and its check](#the-inspection-and-its-check)). It names that head to GitHub, so GitHub refuses a head that moved after the read. GitHub's own rules on the base, its required checks among them, decide the rest: the view says beside the button where GitHub reports a conflict, a blocked merge or a head out of date, and shows GitHub's reason where it refuses. A review that requests changes does not hold the press: the view names, beside the button, each login whose request for changes stands, as the last read of the pull request's comments gave them, and the press merges over them. Owlery records each merge a press makes on a hotfix branch without a cleared inspection and shows how many there have been.\n"
    "check: apps/desktop/test/chain.test.ts apps/desktop/test/chain-judgments.test.ts apps/desktop/test/chain-gate.test.ts apps/desktop/test/chain-inspection.test.ts apps/desktop/test/chain-pull-request.test.ts apps/desktop/test/pr-check.test.ts apps/desktop/test/pr-check-records.test.ts apps/desktop/test/pr-check-gate.test.ts apps/desktop/test/pr-check-post.test.ts apps/desktop/test/inspection-state.test.ts apps/desktop/test/claude-role-launch.test.ts apps/desktop/test/gate.test.ts apps/desktop/test/pull-request.test.ts apps/desktop/test/chain-skeletons.test.ts apps/desktop/test/daemon-open-pull-request.test.ts apps/desktop/test/pr-check-hotfix.test.ts apps/desktop/test/daemon-merge-pull-request.test.ts apps/desktop/test/merge-offer.test.ts apps/desktop/test/pull-request-owed.test.ts apps/desktop/test/merge-method.test.ts apps/desktop/test/head-runs.test.ts apps/desktop/test/base-tip.test.ts apps/desktop/test/merge-turns.test.ts apps/desktop/test/pull-request-checks.test.ts apps/desktop/test/release-close.test.ts apps/desktop/test/daemon-release-close.test.ts apps/desktop/test/changes-requested.test.ts apps/desktop/test/merge-reviews.test.ts apps/desktop/test/watch-merge.test.ts\n"
    "\n"
)

# Owlery `agentory/threads/1797642901-built-app-files-run-only-at-the-owners-display-scale/frame/design.md` at `9dd3f609f`, lines 93 to 99.
OP_642B134D = (
    "## Rule changes\n"
    "\n"
    "- add\n"
    "  file: docs/testing.md\n"
    "  section: `check` on GitHub\n"
    "  to: **Every start of the built app in the suite draws its page at one pixel to the point, unless `OWLERY_TEST_SCALE` in the run's environment names another scale, so a case reads the same page on every display.** `BuiltApp.start` passes Chromium's switch `--force-device-scale-factor` to the app with the scale. Where the variable is absent or empty the scale is 1. A decimal number greater than 0 sets it, and the start refuses any other value before the app starts, naming the variable and the value. Without the switch, the app drew at the scale of whichever display stood first. On the owner's Mac that was two pixels to the point on 2026-11-26 and one on 2026-12-19, and on the hosted runner's display of 1024 by 768 it is one. So a case that read within a device pixel passed one run and failed another of the same tree. #1377's case of `dialog-foot.test.ts` passed every gate of release 0.10.0 on the Mac at two and failed both `app` jobs of #1415 at one. Of the 7 hosted `app` jobs that failed between issue #1334 and 2026-12-19, it failed 2 (issue #1445). One pixel to the point is the scale the runner draws at, so the hosted run draws as each gate did. A run that reads how the page is drawn on a display of two pixels to the point sets `OWLERY_TEST_SCALE=2`. The measurement runs and the screenshot run take the scale too, and a measurement's row names the scale it read.\n"
    "    check: apps/desktop/test/page-scale.test.ts apps/desktop/test/page-scale-setting.test.ts\n"
)

# Owlery `docs/testing.md` at `9dd3f609f`, lines 209 to 245.
SECTION_642B134D = (
    "## `check` on GitHub\n"
    "\n"
    "**`check` runs the documents' leg for every pull request and reports one result, and it runs the suite, in shards beside the built-app files, for a code change into `main` alone; for a pull request into a release branch the run of the suite is its work item's broad gate on the owner's Mac.** A work item's first broad gate runs every test file (*The runs of a work item*), and the job `records` of the check `inspection` fails a work item whose gate record does not stand at its head, so a hosted run on a pull request into a release branch repeated a run the owner's Mac had made, and waited on GitHub's macOS capacity to make it: on 2026-12-15 the first attempt of `check` on #1331 lost all four of its macOS jobs, each cancelled with no runner after about 15 minutes (issue #1334). The release's pull request into `main` keeps the hosted run, the run of the suite on the slower machine with all of the release's work items merged together. The owner set this on 2026-12-16: \"맥os가문제라면 어차피 브로드게이트로 로컬에서전체테스트하니까 리눅스 윈도우만 둘까?\", then, on keeping the hosted run for the release's pull request alone, \"그렇게하자\". `.github/workflows/check.yml` holds these jobs:\n"
    "\n"
    "| Job | Runner | Runs | When |\n"
    "|---|---|---|---|\n"
    "| `changes` | `ubuntu-latest` | `node scripts/gate.mjs --decide --base origin/<base>`, which prints `documents` or `suite`, the documents' leg, and `node scripts/file-sizes-notice.mjs --grew origin/<base>`, whose line for each file is a notice annotation on the pull request and which fails the job only where the command itself fails | always |\n"
    "| `unit`, one job for each shard | `macos-latest` | the install, Python 3.12 for the pull request check's cases, and the files `changes` dealt to the shard through `pnpm --filter @owlery/desktop run test:unit`, or `--shard=<n>/<count>` where `changes` read no records, with the typecheck before it in the first shard; each `unit` job and `app` keep their times record as an artifact | `changes` printed `suite` and the pull request's base is `main` |\n"
    "| `app` | `macos-latest` | the install and `pnpm --filter @owlery/desktop run test:app` | `changes` printed `suite` and the pull request's base is `main` |\n"
    "| `check` | `ubuntu-latest` | one step that succeeds where `changes` succeeded, and `unit` and `app` either both succeeded under `suite` into `main`, or were both skipped under `documents` or under `suite` into a release branch | always, after the others |\n"
    "| `slowdowns` | `ubuntu-latest` | `node apps/desktop/scripts/slowdowns.mjs`, which reads the times records of this run's `unit` shards and `app` and of the newest earlier runs, and writes to the job's summary each file and case that ran slower than its usual time by more than the hosted runner's share (*The budget*); its steps fail nothing, so the job fails only where checking out or setting up Node fails | `changes` printed `suite` and the pull request's base is `main`, after `unit` and `app`, whatever they gave |\n"
    "\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/check-workflow-result.test.ts\n"
    "\n"
    "**The `changes` job deals the shards' files by each file's time in the newest earlier run of `check` that kept its records, and no file of the repository stores a duration.** `apps/desktop/scripts/shards.mjs` deals each test file of the layers before the built app at the head, longest first, to the shard whose files' times sum least so far, and a file the records do not hold at its layer's mean time, so each file runs in one shard. The deal finds that run among the runs the repository's list of artifacts names, the run of the highest id first, and not among a count of the newest runs of `check`, since only a run on a pull request into `main` keeps records: on 2026-12-16 the runs of seven releases' pull requests stood 9 to 144 runs of `check` apart (issues #1334 and #1338). Where no run's records can be read, vitest sorts those files by the SHA-1 of each file's path and gives each shard one slice, and `changes` says so. On 2026-12-08 vitest's slices of run 47987448349 held 1,291 s, 859 s and 664 s of files, and the same files dealt by their times would have held 938 s each (issue #1030). The count stands in the matrix of `check.yml`. Among the counts whose shards and the `app` job stay within the five macOS jobs GitHub runs at once for the repository's plan, it is the smallest whose largest shard runs shorter than the `app` job, and where none does, the matrix keeps the count it holds. The shards share those five jobs with every other run that asks for a macOS runner, a run of `check` on another pull request into `main` and a run of `package` among them, so a count that fills them makes the next such run wait for a runner. On 2026-12-09 the draft pull request of issue #1030 dealt 3 shards that spanned 503 s, 496 s and 535 s against the `app` job's 352 s. Dealt into 4 its largest shard would have run about 375 s, and into 5 about 300 s, which makes six macOS jobs. Its dealt run waited about 11 minutes for runners with four jobs, so the count stayed 3. The count is the one figure a later change moves. A stored file of durations ages and fails runs on itself, as AgenticSeal#1486 counted. A time read from a run's records only weighs the deal: a time that aged unbalances the shards and fails no run, and the next run's records replace it. A shard that grows shows in its job's time and in the reporter's step summary.\n"
    "check: apps/desktop/test/shards.test.ts apps/desktop/test/artifact-runs.test.ts apps/desktop/test/check-workflow.test.ts\n"
    "\n"
    "**A pull request into a release branch, and a pull request of documents alone, asks for no macOS runner and still has its `check` report, and each macOS job of a pull request into `main` is a job of its own, so `rerun-unstarted.yml` reruns a shard or `app` that no runner took, as it reruns any job.** A pull request that waits on `check` never waits on a job that does not run. The suite's jobs run on macOS, the one platform the app is built for.\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/check-workflow-result.test.ts\n"
    "\n"
    "**A case holds on GitHub's runner as it holds on the owner's Mac: it reads no fact of the machine it runs on that its own fact does not name, and a case that builds or starts processes carries a bound that leaves room for the runner's time.** The suite runs on the runner only in `check` of a pull request into `main`, and the release's pull request runs it after every work item of the release has merged, so a case that holds on the Mac alone holds the whole release, as the paragraph that opens **A job that fails in the hosted run of the release's pull request into `main` holds the release** states. A case whose fact is one machine's environment builds each environment it checks. In release 0.2.2 two of three work items went back that way. A case of `suite-environment.test.ts` read the run's own `PATH`, whose first git on the runner was not Apple's shim (issue #200, run 46172049317), and now builds each `PATH` it checks. The bundle case, which stands in `role-bundle-app.test.ts`, made two builds under vitest's default bound of 5 s, which took 373 ms to 470 ms on the owner's Mac and 5306 ms on the runner (issue #376, run 46213275662), and now carries 30 s. Issue #295 was a case of the same kind in release 0.0.5, eight shapes of `gh` in series near a limit of 60 s. In release 0.10.0 the case of `dialog-foot.test.ts` that reads the card's edge beside a dialog's foot asked what stood at a point half a point inside the card's side, where the foot begins one point inside it. On a page of two pixels to the point that point stood on the card, and on a page of one pixel to the point it stood on the foot, as the app started at one pixel to the point on the owner's Mac showed on 2026-12-17. The case failed both `app` jobs of pull request #1415 on the runner (issue #1416), and now reads the edge from the boxes of the card and the foot.\n"
    "\n"
    "**Every start of the built app in the suite draws its page at one pixel to the point, unless `OWLERY_TEST_SCALE` in the run's environment names another scale, so a case reads the same page on every display.** `BuiltApp.start` passes Chromium's switch `--force-device-scale-factor` to the app with the scale. Where the variable is absent or empty the scale is 1. A decimal number greater than 0 sets it, and the start refuses any other value before the app starts, naming the variable and the value. Without the switch, the app drew at the scale of whichever display stood first. On the owner's Mac that was two pixels to the point on 2026-11-26 and one on 2026-12-19, and on the hosted runner's display of 1024 by 768 it is one. So a case that read within a device pixel passed one run and failed another of the same tree. #1377's case of `dialog-foot.test.ts` passed every gate of release 0.10.0 on the Mac at two and failed both `app` jobs of #1415 at one. Of the 7 hosted `app` jobs that failed between issue #1334 and 2026-12-19, it failed 2 (issue #1445). One pixel to the point is the scale the runner draws at, so the hosted run draws as each gate did. A run that reads how the page is drawn on a display of two pixels to the point sets `OWLERY_TEST_SCALE=2`. The measurement runs and the screenshot run take the scale too. The memory measurement's row names the scale it read (`apps/desktop/test/memory.ts`).\n"
    "check: apps/desktop/test/page-scale.test.ts apps/desktop/test/page-scale-setting.test.ts\n"
    "\n"
    "**A case that fails on GitHub's runner and passes on the owner's Mac is read on the runner before the inspection, through a draft pull request into `main` from the branch of the work item that takes the case, which the orchestrator opens, whose `app` job it runs again, and which it closes unmerged.** `check.yml` starts from a pull request's events alone, a draft starts it, and only a pull request into `main` runs the suite there, so a draft into `main` is how a work item's head runs on the runner before its pull request is ready. The case's failure names what it read, so that one failed job names the cause. The reruns stop at a bound the work item's frame states. Where no job fails the case within it, the work item delivers the reads that name what they read, and the case's issue stays open for the next hosted failure, as [docs/roadmap.md *Releases and the tracker*](roadmap.md#releases-and-the-tracker) has an issue keep its case. At the inspection the orchestrator closes the draft unmerged, and the work item's pull request opens into the release branch. On 2026-12-04 the case of issue #653 that reads the keyboard after \"Cancel\" had failed 8 of 67 hosted `app` jobs since 2026-12-02, and passed on the owner's Mac. Twenty jobs of its draft then passed it and none failed, so its work item was folded to the reads alone and closes no issue.\n"
    "\n"
    "**A job that fails in the hosted run of the release's pull request into `main` holds the release until the release branch answers the failure.** Each work item's broad gate ran the suite on the owner's Mac, so a case that fails there holds on the Mac alone, or fails on work items that no gate ran together. A job no runner took is run again by `rerun-unstarted.yml`, as [docs/roadmap.md *Releases and the tracker*](roadmap.md#releases-and-the-tracker) states. A case that fails and then passes when its job runs again gets an issue that keeps the case, as the same section states, and the release merges. A case that fails again in its job's next run takes a work item of its own into the release branch, whose frame names what produces the failure, whose fix is read on the runner through a draft into `main` (the paragraph that opens **A case that fails on GitHub's runner and passes on the owner's Mac is read on the runner before the inspection**), and which merges before the release does. The release's pull request runs `check` again at that merge. Until issue #1334 every pull request ran the suite on the hosted runner, and a work item's own pull request, not the release's, was where such a case first failed.\n"
    "\n"
    "**A record of a hosted run reads each job of each attempt from GitHub's list of that attempt's jobs, and counts a job as run in an attempt only where its start and end are not those the same job had in an earlier attempt.** A rerun of some jobs, by a person or by `rerun-unstarted.yml`, carries every other job of the run into the new attempt with its result, its start and its end unchanged, so the new attempt lists jobs it never ran. An attempt that no runner took ran no case, and breaks no count of passes in a row. In release 0.6.0 three records misread attempts, and the inspector withheld each. The row on #1170 said the `app` job of a run failed in four attempts, where the job ran once and the three later attempts carried it over. #1142's record gave its four attempts about 45 minutes each, where they took 11, 16, 7 and 16 minutes. #1160's record counted an attempt no runner took as a break in its passes.\n"
    "\n"
    "**The step `install` of each macOS job of `check.yml` ends at a timeout of its own, under its job's, and `rerun-unstarted.yml` reruns once a job of a run's first attempt whose `install` failed or ran out its time.** A download that stalls keeps `pnpm install` waiting while its connection stays open: on 2026-12-03 the step printed nothing for 20 minutes until a person cancelled it, and on 2026-12-02 the rebuild of `node-pty` failed to fetch Node's headers (#719). GitHub starts the rerun's workflow from the default branch's copy, so the rerun takes effect once the default branch holds it.\n"
    "check: apps/desktop/test/check-workflow.test.ts apps/desktop/test/rerun-unstarted.test.ts\n"
    "\n"
    "**Each `unit` shard and the job `app` write the record of each case's, hook's and wait's time, and keep it as an artifact of its own for the run's attempt, `case-times-unit-<shard>-<attempt>` or `case-times-app-<attempt>`, whether the job's test step passed or failed.** Each hosted run is then a record of the slower machine's times, at no cost of a run of its own. The record is kept apart from the times record, since the deal of the shards reads the first `.json` file of each times artifact it downloads.\n"
    "check: apps/desktop/test/check-workflow.test.ts\n"
    "\n"
)


test_census = census_case(TARGET)
