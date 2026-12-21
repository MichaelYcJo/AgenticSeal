"""The SDD file set was read two ways at once, and the counts said so.

`agentory/threads/` is the root for a work item — its whole lifetime, its whole
contract.
`frame/design.md` was a file on a ladder keyed to how many files the work touched. Both
readings live in `skills/implement/SKILL.md`, neither is wrong on its own
terms, and under the second one 33 of 35 work items here carry only a closing
memo. That is either correct or a set that quietly fell apart, depending on
which reading a session happens to hold.

Three things settle it.

  the condition   `frame/design.md` is owed when the work alters observable
                  behaviour, not when it touches six files. A count also
                  never said WHEN it was taken (issue #54), and a test with
                  no number has no such moment
  the status      `plan.md` absorbs the task list nobody ever wrote, as a
                  column whose closed value is the commit that closed the
                  phase — a past state, which is what lets it sit inside the
                  contract at all
  the home        `.specseal/tasks/` is described in no shipped document,
                  because no code has ever read it and it has never once been
                  created

The cases below hold the paths, the tables and the cells the set's
documents give a reader. How the skill words the condition and the status
column is the proofer's to read.
"""

from conftest import load_lib_module, read, section

# `lib/lines.py`, whose list of headings tells which heading follows another.
LINES = load_lib_module("lines.py", "lines_for_the_set_a_work_item_always_has")

# No TARGET: its cases hold the set a work item always has across skills/implement/orchestration.md, skills/implement/SKILL.md and templates/records/sdd-plan.md.


# --- the status column ------------------------------------------------------


def test_the_plan_template_carries_a_status_column():
    """S7. The column has to be in the shipped template, not only in prose:
    a session bootstraps from the template and never reads the argument."""
    tpl = read("templates", "records", "sdd-plan.md")
    # The header of the Phases table, which `evals/scripts/rule_cases.py`
    # matches and the session reads the Status column by. #1712 put the
    # `Stands on` column before *Delivers* (design *Data & interfaces* H1).
    assert "| Phase | Stands on | Delivers | Verified by | Status |" in tpl


def test_the_grounding_template_asks_for_the_files_and_no_line_number():
    """#1702, design *Scope* items 3 and 4, moved by #2069. The clauses the
    work stands on are named by file and heading, and a line number is found
    by opening the file. What else the placeholder asks is the proofer's to
    read."""
    tpl = read("templates", "records", "sdd-grounding.md")
    clauses = section(tpl, "## Policy clauses")
    # The coordinate form the placeholder asked for, a file and a line.
    assert "file:line" not in clauses, clauses
    assert "no line number" in clauses, clauses


def test_the_plan_template_carries_the_judgments_table():
    """#1167, *Scope* item 11. The orchestrator writes its judgments of the
    run to the plan, and `agentic settle` reads them by this heading and this
    header (`skills/settle/scripts/settle.py#JUDGMENTS_HEADER`), so the
    shipped template carries both, with an empty row the settle reads as no
    judgment."""
    tpl = read("templates", "records", "sdd-plan.md")
    judgments = section(tpl, "## Judgments of the run")
    # The header row `settle.py#JUDGMENTS_HEADER` matches, with the delimiter
    # row under it, as the orchestrator fills it in.
    assert (
        "\n| Date | Judgment | Grounds | Judged against |\n|---|---|---|---|\n"
        in judgments
    ), judgments


def test_the_judgments_placeholder_names_the_readings_row_and_the_departures():
    """#1723, *Scope* item 8 and A8 of its work item's design. The
    orchestrator fills *Judgments of the run* from the template, whose
    placeholder lists the rows it writes, and a reading that proposed
    nothing took none. The placeholder names the row of each reading, one
    that proposed nothing among them, and the row of a defect found after
    the spawn whose cause is the frame departing from the issue, by the
    section that gives both rows their cells. Seen red against the
    placeholder before the change. The rest of the placeholder is the
    proofer's to read."""
    tpl = read("templates", "records", "sdd-plan.md")
    judgments = " ".join(section(tpl, "## Judgments of the run").split())
    missing = [
        fact
        for fact in (
            # The section the orchestrator resolves for both rows' cells.
            "`skills/implement/frame-reading.md` *The frame is read against "
            "the issue at the spawn*",
            # A reading with no proposal, which takes a row too.
            "one that proposed nothing among them",
            # The departure's row.
            "a frame that departs from the issue",
        )
        if fact not in judgments
    ]
    assert not missing, f"the judgments placeholder no longer names {missing}"


def test_the_plan_template_carries_the_overlap_table():
    """#1443, *Scope* items 1 and 6. The framer writes where its work meets
    the release's other work items and which merges first, and the
    orchestrator merges in the order these sections state
    (`skills/implement/merge-order.md` *Orchestrator: the order the work
    items of a release merge in*), so the shipped template carries the heading and the header,
    immediately before `## Operational impact`, where the orchestrator reads
    the version move beside it."""
    tpl = read("templates", "records", "sdd-plan.md")
    overlap = section(tpl, "## Overlap with the release")
    # The table's header row, whose columns the framer fills and the
    # orchestrator reads `Merges first` from to order the merges.
    assert (
        "\n| Work item | Where both change | Merges first | Grounds |\n|---|---|---|---|\n"
        in overlap
    ), overlap
    # The heading that follows the overlap table, which the orchestrator reads
    # the version move under.
    headings = [line for _, line in LINES.headings(LINES.readable(tpl))]
    after = headings[headings.index("## Overlap with the release") + 1]
    assert after == "## Operational impact", headings


# --- who writes each member of the set --------------------------------------
#
# #1148 removed `plan.md`'s approval line, which no code read and whose whole
# record in the round records was findings about its own shape: reading the
# plan and spawning the build is the approval, and the phase's Status cell is
# its record. The cases that pinned the line's shape left with it.


def test_the_file_set_names_who_writes_each_file():
    """The table listed what each member holds and never whose it is.

    That was true while one agent wrote all of them. With the frame drawn by
    `framer` and the records written by the builder, a table with no author
    column reads as a list one session works through, which is the shape the
    split exists to end. How the table says the plan is approved, who it
    says writes the closing memo and the phase record, and when `gaps.md` is
    written are the proofer's to read.
    """
    skill = read("skills", "implement", "SKILL.md")
    header = [
        line for line in skill.splitlines() if line.startswith("| File | Starts from |")
    ]
    assert len(header) == 1, (
        "the SDD file-set table changed shape -- re-read *3. The SDD file set*"
    )
    # The column `Written by`, which a session reads to learn whose each file
    # of the set is, and whose cells the rest of this case reads.
    assert "| Written by |" in header[0], (
        "the file table of *3. The SDD file set* does not say who writes each "
        "member of the set. "
        "`frame/design.md` written by whoever then builds to it is an account of "
        "what got built, and the table is where a session learns otherwise"
    )

    def cells_of(line):
        return [cell.strip() for cell in line.strip().strip("|").split("|")]

    columns = cells_of(header[0])
    rows = {}
    for line in skill[skill.index(header[0]) :].splitlines()[2:]:
        if not line.startswith("| `"):
            break
        # `strict=True`: a row with a cell too few renders with its columns
        # shifted, and a dict built from a short zip would silently read the
        # wrong cell rather than say the table is malformed.
        cells = cells_of(line)
        rows[cells[0]] = dict(zip(columns, cells, strict=True))
    for name in ("`frame/design.md`", "`frame/plan.md`", "`frame/questions.md`"):
        # The agent `framer`, which the orchestrator spawns to write the
        # three frame files.
        assert "framer" in rows[name]["Written by"], (
            f"{name} is no longer the framer's in the file table, which is the "
            "one place a session reads the set as a whole"
        )


def test_the_questions_row_holds_the_open_questions_and_names_both_writers():
    """#1702, design *Scope* item 34, round 3's finding 2. The table gave
    `frame/questions.md` decisions only a human can make, and the framer as
    its one writer, where the file also holds a run on the real path that
    no machine of the run has and an act that leaves the machine, and the
    orchestrator writes the rows the run adds (`docs/running/the-run.md`
    *The run*). The cell names the rows as `agents/framer.md` *Job* does,
    and says what stands open in one. Whether the two sentences read as the
    value `a person` does is the proofer's to read."""
    skill = read("skills", "implement", "SKILL.md")
    (header,) = (
        line for line in skill.splitlines() if line.startswith("| File | Starts from |")
    )
    (line,) = (
        line
        for line in skill.splitlines()
        if line.startswith("| `frame/questions.md` |")
    )
    columns = [cell.strip() for cell in header.strip().strip("|").split("|")]
    cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
    row = dict(zip(columns, cells, strict=True))
    holds = row["Holds"]
    # The name `agents/framer.md` *Job* gives the rows, and what a row holds
    # open beside a question: a run and an act a person takes.
    for fact in (
        "the open questions",
        "a run on the real path",
        "an act that leaves the machine",
        "a silent assumption",
    ):
        assert fact in holds, f"the `frame/questions.md` row no longer holds {fact!r}"
    assert "decisions only a human can make" not in holds, (
        "the `frame/questions.md` row still holds decisions only a human can make"
    )
    # The orchestrator beside the framer, and the section whose rows it adds.
    for fact in ("framer", "orchestrator", "`docs/running/the-run.md` *The run*"):
        assert fact in row["Written by"], (
            f"the `frame/questions.md` row no longer names {fact!r} as its writer"
        )
    # The sentence on a row that arrives after the batch.
    ladder = " ".join(
        skill[skill.index("`questions.md` is not on that ladder") :]
        .split("\n\n", 1)[0]
        .split()
    )
    assert "a decision only a human can make" not in ladder, (
        "a row after the batch is still a decision only a human can make"
    )
    # The same name as the cell, and the cell it reads what stands open from.
    for fact in ("an open question", "*Holds* cell"):
        assert fact in ladder, f"a row after the batch no longer names {fact!r}"
