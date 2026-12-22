"""#2101, A10. The crafter's close step and the task-list paragraph name
`agentic status-cell` as the way a Status cell is written, so no party is told
to type a row's pipes."""

from conftest import flattened, read

CRAFTER = "agents/crafter.md"
SKILL = "skills/implement/SKILL.md"


def passage(path, start, end):
    """The text of PATH from the first START to the next END, on one line."""
    text = read(path)
    at = text.index(start)
    return flattened(text[at : text.index(end, at)])


def test_the_crafters_close_step_writes_the_cell_with_the_command():
    step = passage(CRAFTER, "\n8. Close the phase", "\n9. In a fix pass")
    assert "write the phase's Status cell with `agentic status-cell" in step
    assert step.index("agentic status-cell") < step.index("Commit the Status cell")


def test_the_task_list_paragraph_has_every_party_write_the_cell_with_it():
    paragraph = passage(SKILL, "**`plan.md`'s Phases table is the task list", "\n\n")
    assert "Each writes the cell with `agentic status-cell <item> --phase <N>`" in (
        paragraph
    )
    assert "`--commit <rev>` or `--deferred <issue>`, never by hand" in paragraph
    assert "repairs the row the refusal names and runs the command again" in paragraph
