"""`lib/frame_parts.py`, one class per function.

Which parts of a work item's frame files a commit changed, read from git:
the level-2 headings under which it changed a line, and whole, beside its
id, each handover, question, scenario and phase it changed. The reader is
`skills/code-review/scripts/run_path.py`, whose `frame changed` step holds
the lines in place of the commit's subject (#1852, H3).

The cases build a repository of their own with the real git.
"""

from conftest import census_case, git, git_repo, load_lib_module, write
from test_record_history import commit

TARGET = "lib/frame_parts.py"

PARTS = load_lib_module("frame_parts.py", "frame_parts_under_test")

ITEM = "agentory/threads/1-x"
DESIGN = "frame/design.md"
PLAN = "frame/plan.md"
QUESTIONS = "frame/questions.md"


def design(handovers, scope="1. One thing.", grounding="a fact", scenario="S1 One"):
    """A `frame/design.md` in the template's shape: a grounding table whose
    header opens with `#`, a scope line, a scenarios table with SCENARIO's
    row and a handovers table with one row for each of HANDOVERS, `(id,
    cell)`."""
    out = ["# Design: the work", "", "## Grounding", ""]
    out += ["| # | Fact | Label |", "|---|---|---|", f"| G1 | {grounding} | read |"]
    out += ["", "## Scope", "", scope, ""]
    out += ["## User scenarios & acceptance", ""]
    out += ["| Scenario | Given / When / Then | Verifiable how |", "|---|---|---|"]
    out += [f"| {scenario} | given | a case |", ""]
    out += ["## Data & interfaces", "", "| # | Handover | Read by |", "|---|---|---|"]
    out += [f"| {number} | {cell} | phase 2 |" for number, cell in handovers]
    return "\n".join(out) + "\n"


def questions(question):
    """A `frame/questions.md` in the template's shape with one row, Q1."""
    return (
        "# Questions\n\n"
        "| # | Question | Who can answer | Options & what each implies | "
        "Default until answered | Status |\n|---|---|---|---|---|---|\n"
        f"| Q1 | {question} | a person | a or b | a | open |\n"
    )


def plan(delivers, approach="A1. One way"):
    """A `frame/plan.md` with one row of *Alternatives considered* and phase
    1, whose `Delivers` cell is DELIVERS."""
    return (
        "# Plan\n\n## Alternatives considered\n\n"
        "| Approach | Failure scenario | Verdict |\n|---|---|---|\n"
        f"| {approach} | none | chosen |\n\n## Phases\n\n"
        "| Phase | Stands on | Delivers | Verified by | Status |\n"
        "|---|---|---|---|---|\n"
        f"| 1 | nothing | {delivers} | a suite | |\n"
    )


HANDOVERS = [("H1", "The one."), ("H2", "The two."), ("H3", "The three.")]


def framed(repo, handovers=HANDOVERS):
    """A work item in REPO framed in one commit: design, plan and questions."""
    write(repo / ITEM, DESIGN, design(handovers))
    write(repo / ITEM, PLAN, plan("The slice."))
    write(repo / ITEM, QUESTIONS, questions("Which one?"))
    return commit(repo, "docs: frame it")


def changed(repo, commit_id):
    """`(lines, why)` for the one commit COMMIT_ID of REPO's work item."""
    return PARTS.changed(str(repo), ITEM, [commit_id])[0]


class Test_changed:
    def test_accepts_the_headings_and_each_changed_row_whole_beside_its_id(
        self, tmp_path
    ):
        """S5: a fold that changes a scope line, a grounding row, the
        scenario's row, the handover H3 and the question Q1, and removes
        H2, names `frame/design.md` with the three headings in the file's
        order, the grounding row by its heading alone, the scenario by its
        `Scenario` cell, H2 by its `Handover` cell as the parent held it,
        H3 by its cell as the commit holds it, then `frame/questions.md`,
        which holds no level-2 heading, and Q1 by its `Question` cell. A
        file the commit did not change has no line, and no line holds the
        commit's subject or its id."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        write(
            repo / ITEM,
            DESIGN,
            design(
                [("H1", "The one."), ("H3", "The three, *rewritten*.")],
                scope="1. Another thing.",
                grounding="another fact",
                scenario="S1 One, renamed",
            ),
        )
        write(repo / ITEM, QUESTIONS, questions("Which one now?"))
        folded = commit(repo, "docs: fold the reading")
        lines, why = changed(repo, folded)
        assert why is None
        assert lines == [
            "`frame/design.md`: `Grounding`, `Scope`, "
            "`User scenarios & acceptance`, `Data & interfaces`",
            "S1 One",
            "S1 One, renamed",
            "`H2` The two.",
            "`H3` The three, *rewritten*.",
            "`frame/questions.md`",
            "`Q1` Which one now?",
        ]
        assert not [line for line in lines if "fold the reading" in line]
        assert not [line for line in lines if folded[:7] in line]

    def test_accepts_a_phase_by_its_delivers_cell_and_a_table_no_template_spells_by_its_heading(
        self, tmp_path
    ):
        """S5: in the plan, a changed phase is named by its `Phase` cell and
        its `Delivers` cell, and a changed row of *Alternatives considered*,
        a table no template gives a cell of words for, by its heading
        alone; a line changed above the file's first level-2 heading adds
        no heading, and a `## ` line inside a fence is no heading."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = plan("The slice, wider.", approach="A1. Another way")
        text = text.replace("# Plan\n", "# Plan, renamed\n\n```\n## Not one\n```\n")
        write(repo / ITEM, PLAN, text)
        write(repo / ITEM, DESIGN, design(HANDOVERS, scope="1. More."))
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == [
            "`frame/design.md`: `Scope`",
            "`frame/plan.md`: `Alternatives considered`, `Phases`",
            "`1` The slice, wider.",
        ]

    def test_refuses_a_cell_a_copied_line_is_refused_for_by_its_id_alone(
        self, tmp_path
    ):
        """S5, H3: a `Handover` cell holding a `details` tag and a `Question`
        cell holding a closing keyword, outside a code span, would be
        refused as a line copied from a record, so each row's line holds
        its id alone; a `Scenario` cell, which is its row's id, stands in a
        code span where it would be refused, and as Markdown otherwise; a
        heading holding a tag stands in one too, beside the heading the
        parent gave its line, and nothing the lines hold is refused by
        `lib/closing.py#misread`."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = design(
            [("H1", "The one."), ("H2", "The two."), ("H3", "Ends </details> here.")],
            scenario="S1 Fixes #12",
        )
        text = text.replace("## Scope", "## Scope <details>")
        write(repo / ITEM, DESIGN, text)
        write(repo / ITEM, QUESTIONS, questions("Which one, or closes #4?"))
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == [
            "`frame/design.md`: `Scope`, `Scope <details>`, "
            "`User scenarios & acceptance`, `Data & interfaces`",
            "S1 One",
            "`S1 Fixes #12`",
            "`H3`",
            "`frame/questions.md`",
            "`Q1`",
        ]
        assert not [line for line in lines if any(PARTS.closing.misread(line))]

    def test_refuses_a_scenario_that_would_open_a_fence_by_its_code_span(
        self, tmp_path
    ):
        """H3: a `Scenario` cell that would open a fence where it begins a
        line of the body's list stands in a code span, which opens none."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        write(repo / ITEM, DESIGN, design(HANDOVERS, scenario="~~~ S1"))
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == [
            "`frame/design.md`: `User scenarios & acceptance`",
            "S1 One",
            "`~~~ S1`",
        ]

    def test_refuses_a_heading_whose_span_is_still_read_and_a_wider_handover_table(
        self, tmp_path
    ):
        """H3: a heading whose code span `lib/closing.py#misread` still reads
        a closing keyword in, as one holding a run of two backticks, is left
        out of the file's line; and a table whose header holds a cell after
        `#`, `Handover`, `Read by` is no handovers' table the template
        spells, so its changed row is named by its heading alone."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = design(HANDOVERS) + (
            "\n## a `` b closes #5\n\nx\n\n## Other\n\n"
            "| # | Handover | Read by | Note |\n|---|---|---|---|\n| H9 | a | b | c |\n"
        )
        write(repo / ITEM, DESIGN, text)
        commit(repo, "docs: add")
        write(
            repo / ITEM,
            DESIGN,
            text.replace("\nx\n", "\ny\n").replace("| c |", "| d |"),
        )
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert why is None
        assert lines == ["`frame/design.md`: `Other`"]

    def test_refuses_a_blank_line_as_naming_the_heading_above_it(self, tmp_path):
        """H3, G9: a section appended after the last line of another names
        the appended section's heading alone, though git gives the blank
        line between them as a line under the heading above; and a commit
        that changes blank lines alone, one holding spaces among them,
        gives the file's line with no heading."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        text = design(HANDOVERS) + "\n## Removes\n\nNothing.\n"
        write(repo / ITEM, DESIGN, text)
        lines, why = changed(repo, commit(repo, "docs: append"))
        assert why is None
        assert lines == ["`frame/design.md`: `Removes`"]
        write(repo / ITEM, DESIGN, text.replace("## Scope\n\n", "## Scope\n  \n\n"))
        lines, why = changed(repo, commit(repo, "docs: space"))
        assert why is None
        assert lines == ["`frame/design.md`"]

    def test_refuses_a_commit_whose_parent_git_does_not_show_as_not_read(
        self, tmp_path
    ):
        """S6: a root commit that holds the frame has no parent to compare
        with, so git shows no change of it, and its sentence names the
        file."""
        repo = tmp_path / "repo"
        repo.mkdir()
        git(repo, "init", "-q")
        git(repo, "config", "user.email", "t@t.example")
        git(repo, "config", "user.name", "t")
        root = framed(repo)
        lines, why = changed(repo, root)
        assert lines == []
        assert why == PARTS.NOT_DIFFED.format(path=DESIGN)

    def test_refuses_a_frame_file_that_is_no_utf8_text_as_not_read(self, tmp_path):
        """S6: a commit whose `frame/design.md` is no UTF-8 text gives no
        line and the sentence that says which file and why."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        (repo / ITEM / DESIGN).write_bytes(b"# Design\n\n\xff\xfe\n")
        lines, why = changed(repo, commit(repo, "docs: fold"))
        assert lines == []
        assert why == PARTS.NOT_TEXT.format(path=DESIGN, held="the commit")

    def test_refuses_a_commit_git_does_not_show_as_not_read(self, tmp_path):
        """S6: a commit git cannot show gives no line and the sentence that
        says so."""
        repo = git_repo(tmp_path / "repo")
        framed(repo)
        lines, why = changed(repo, "0" * 40)
        assert lines == []
        assert why == PARTS.NOT_SHOWN


test_census = census_case(TARGET)
