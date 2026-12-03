"""Every `run:` step of the plugin's workflows runs its command through
`lib/stop_commands.py`, or says on the line above it why its output carries
no value (#1770).

GitHub's runner reads each line a step's process prints as a workflow command
where the line opens with `::` or holds `##[<command>`, so a step that prints
a value it does not control, a file name, a version, what `pytest` or `git`
print, prints that value into the runner's reader. `lib/stop_commands.py`
stops the reader for the command it runs, and this census holds each step to
it. A step that is no such step carries `# exempt from stop_commands: <why>`
on the line directly above the line that opens it with `- `, indented as that
line is, and `<why>` names why its output carries no value. A step whose
script, its shell comments off, holds `lib/stop_commands.py` and carries the
line is refused, as is a line above a step that runs nothing, so an exemption
leaves the tree with the step it excused.

The census reads every `run:` step of `.github/workflows/*.yml` and of
`templates/setup/hygiene.yml`, through `tests/workflows.py`. It reads a
script's lines, so a step that names the wrapper on one command and runs a
second command outside it passes, and the proofer reads a multi-line script.
A `uses:` step is out of its reach, since the stop lasts only for the step
that prints it.
"""

import os
import re

from conftest import ROOT, code_lines
from workflows import run_steps

# No TARGET: its cases read every `run:` step of .github/workflows/*.yml and templates/setup/hygiene.yml.

WRAPPER = "lib/stop_commands.py"
EXEMPTION = re.compile(r"^(\s*)# exempt from stop_commands:\s*\S")
TEMPLATE = os.path.join("templates", "setup", "hygiene.yml")
WORKFLOWS = os.path.join(".github", "workflows")


def workflow_paths():
    """The path from the repository root of each workflow file the census
    reads: every `.yml` of `.github/workflows/`, and the template."""
    names = sorted(
        name
        for name in os.listdir(os.path.join(ROOT, WORKFLOWS))
        if name.endswith(".yml")
    )
    return [os.path.join(WORKFLOWS, name) for name in names] + [TEMPLATE]


def census(text):
    """One line for each step of the workflow TEXT that the rule above
    refuses, each naming the line that opens the step and what to do."""
    lines = text.split("\n")
    problems, excused = [], set()
    for at, script in run_steps(text):
        step = lines[at - 1]
        indent = step[: step.index("-")]
        above = EXEMPTION.match(lines[at - 2]) if at > 1 else None
        exempt = above is not None and above.group(1) == indent
        wrapped = any(WRAPPER in line for line in code_lines(script))
        if exempt:
            excused.add(at - 1)
        if wrapped and exempt:
            problems.append(
                f"line {at - 1}: the step at line {at} runs through {WRAPPER}, "
                "so the exemption above it excuses nothing: remove the line"
            )
        elif not wrapped and not exempt:
            problems.append(
                f"line {at}: the step runs no command through {WRAPPER}: run "
                f"its command as `python3 {WRAPPER} <command>`, or put "
                "`# exempt from stop_commands: <why its output carries no "
                "value>` on the line directly above the step, indented as "
                "the step's `- ` is"
            )
    for number, line in enumerate(lines, 1):
        if EXEMPTION.match(line) and number not in excused:
            problems.append(
                f"line {number}: the exemption is not directly above a step "
                "that runs a command, so it excuses nothing: remove the line"
            )
    return problems


def test_every_run_step_runs_through_the_wrapper_or_says_why_not():
    """S13. The workflows as the tree holds them pass: each `run:` step is
    wrapped or carries an exemption, and no exemption stands over a wrapped
    step. Seen red against the workflows at the commit before the wrapper
    reached them."""
    paths = workflow_paths()
    assert len(paths) > 1, paths
    problems = []
    for path in paths:
        with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
            text = handle.read()
        assert run_steps(text), f"{path} holds no `run:` step the census read"
        problems += [f"{path}:{line}" for line in census(text)]
    assert not problems, "\n".join(problems)


def fixture(step, above=""):
    """A workflow holding one `run:` step, STEP, under ABOVE."""
    return (
        "on: push\njobs:\n  j:\n    steps:\n"
        f"{above}      - name: the step\n        run: {step}\n"
    )


def test_refuses_a_step_that_runs_no_command_through_the_wrapper():
    """S13. A step added with neither the wrapper nor an exemption is named
    by the line that opens it."""
    problems = census(fixture("python3 .github/scripts/x.py"))
    assert len(problems) == 1 and problems[0].startswith("line 5:"), problems
    assert "stop_commands" in problems[0], problems


def test_refuses_a_step_that_names_the_wrapper_only_in_a_comment():
    """The script is read with its shell comments off, so a comment that
    names the wrapper above a bare command is no wrapper."""
    text = (
        "on: push\njobs:\n  j:\n    steps:\n"
        "      - name: the step\n        run: |\n"
        "          # python3 lib/stop_commands.py is the rule\n"
        "          python3 .github/scripts/x.py\n"
    )
    assert [p.split(":")[0] for p in census(text)] == ["line 5"], census(text)


def test_refuses_an_exemption_above_a_step_that_runs_through_the_wrapper():
    """S13. The exemption excuses nothing there, and the census names its
    line."""
    above = "      # exempt from stop_commands: it prints nothing\n"
    problems = census(fixture("python3 lib/stop_commands.py git status", above))
    assert len(problems) == 1 and problems[0].startswith("line 5:"), problems
    assert "excuses nothing" in problems[0], problems


def test_refuses_an_exemption_above_a_step_that_runs_nothing():
    """An exemption above a `uses:` step stands over no step the census
    reads."""
    text = (
        "on: push\njobs:\n  j:\n    steps:\n"
        "      # exempt from stop_commands: it prints nothing\n"
        "      - uses: actions/checkout@v4\n"
    )
    problems = census(text)
    assert len(problems) == 1 and problems[0].startswith("line 5:"), problems


def test_accepts_a_step_with_the_exemption_directly_above_it():
    """H3. The line, indented as the step's `- ` is, excuses a step that
    holds no wrapper."""
    above = "      # exempt from stop_commands: it prints only its own text\n"
    assert census(fixture("echo hello", above)) == []


def test_refuses_an_exemption_that_is_not_directly_above_the_step_or_says_nothing():
    """The line must stand directly above the step's line and name why: a
    comment between them, a different indent and an empty reason each leave
    the step unexcused."""
    for above in (
        "      # exempt from stop_commands: it prints nothing\n      #\n",
        "    # exempt from stop_commands: it prints nothing\n",
        "      # exempt from stop_commands:\n",
    ):
        problems = census(fixture("echo hello", above))
        step = 5 + above.count("\n")
        assert any(p.startswith(f"line {step}:") for p in problems), (above, problems)
