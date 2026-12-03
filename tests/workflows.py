"""The suite's one reading of a YAML text (#1486).

A case that reads a job, a step or a key of `.github/workflows/*.yml` or
`templates/setup/hygiene.yml` reads what `load` returns, a case that reads
an eval case's `case.yaml` does too, and a case that reads a grader's front
matter reads what `front_matter` returns. Each text is parsed by PyYAML,
pinned in `tests/requirements.txt`, through `parse`, so no case reads a
YAML structure by indentation or by a regular expression over lines.
`pytest_jobs` is the suite's one reading of which jobs of a loaded workflow
run the suite. `run_steps` is its one reading of where each `run:` step
stands in the file's text, which the census of `lib/stop_commands.py`
(`tests/behaviour/test_every_run_step_runs_through_the_stop.py`) needs for the
comment above a step; `bare` is what a case that reads the command a step
runs reads it through, so that the wrapper is that census's and no other
case's; `stopped` splits what a wrapped step printed at the stop and the
resume line.

**`yaml.BaseLoader`, not `yaml.safe_load`.** PyYAML reads YAML 1.1, where a
bare `on` is a boolean, so `safe_load` returns the trigger key of every
workflow as `True`, and `15` as an integer. GitHub reads `on` as a key. The
base loader resolves no scalar: every value is a string as it is written,
`''` for an empty one, so the trigger key is `"on"` and a case compares
strings.

A parser drops comments, so a case whose subject is a comment reads it from
the file's text.

This module sits beside `tests/commonmark_oracle.py` and imports PyYAML at
its top, so a missing PyYAML fails the modules that import this one and
leaves `tests/conftest.py` importable.
"""

import os
import re

import yaml
from conftest import ROOT, code_lines


def parse(text):
    """The mapping the YAML TEXT parses to, every scalar a string."""
    return yaml.load(text, Loader=yaml.BaseLoader)


def load(path):
    """The mapping the YAML file at PATH parses to, every scalar a string.
    PATH is absolute, or relative to the repository root."""
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return parse(handle.read())


def front_matter(text):
    """The mapping the front matter of TEXT parses to: the lines between its
    first line, `---`, and the next line that is `---`, as
    `evals/scripts/behaviour.py#grader` writes a grader file. A text that
    does not open and close its front matter raises ValueError."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"no front matter: {lines[0][:40]!r}")
    return parse("\n".join(lines[1 : lines.index("---", 1)]))


def job_scripts(job):
    """Each `run:` script of JOB's steps, with its shell comments off.

    The parser keeps a comment inside a script, where the shell does not run
    it, so each script's comments come off through `tests/conftest.py#code_line`.
    """
    return [
        "\n".join(code_lines(step["run"]))
        for step in job.get("steps", [])
        if "run" in step
    ]


# A job runs pytest where a line of one of its `run:` scripts names it as a
# word: `run: pytest …`, `uvx --with pytest pytest`, `uv run pytest`,
# `PYTHONPATH=x pytest`, `cd sub && pytest`, `python -m pytest`, a line of a
# `run: |` block. Only the scripts are read, so `needs: pytest`, which names
# the job of that name and runs nothing (the `durations` job and the
# `release-report` job, neither of which runs the suite), is not; a script's
# comments are off before a line is read.
RUNS_PYTEST = re.compile(r"(?<![\w.-])pytest(?:\s|$)")


def pytest_jobs(workflow):
    """{job name: job} for each job of a loaded WORKFLOW whose scripts run
    pytest, in the file's order. The suite's legs stand in more than one job
    (#1516), so a case that holds a property of every leg reads every job
    this returns rather than one job by its name."""
    return {
        name: job
        for name, job in workflow["jobs"].items()
        if any(
            RUNS_PYTEST.search(line)
            for script in job_scripts(job)
            for line in script.splitlines()
        )
    }


# The wrapper's prefix on a step's command line, as the steps of this
# repository's workflows spell it: `python3` where the job runs on Linux, and
# `python` in the steps of the `pytest` job, which also runs on Windows.
WRAPPER = re.compile(r"\bpython3? lib/stop_commands\.py ")


def bare(script):
    """SCRIPT, a step's `run:` text or one line of it, with the wrapper's
    prefix taken off each command it holds, so a case that compares the
    command a step runs reads the command alone."""
    return WRAPPER.sub("", script)


def stopped(out):
    """`(before, inside, after)` of OUT, what a wrapped command printed on
    stdout: the text before the stop line, the text between it and the
    resume line, and the text after the resume line. The stop line is
    `::stop-commands::` and 32 lowercase hexadecimal characters, and the
    resume line is `::<token>::` on a line of its own, behind the line break
    the wrapper always writes. A text with no stop line, or no resume line
    for its token, fails the case that reads it."""
    found = re.search(r"^::stop-commands::([0-9a-f]{32})\n", out, re.M)
    assert found, f"no stop line in {out!r}"
    token = found.group(1)
    inside, resume, after = out[found.end() :].partition(f"\n::{token}::\n")
    assert resume, f"no resume line for {token} in {out!r}"
    return out[: found.start()], inside, after


def run_steps(text):
    """`[(line, script)]` for each `run:` step of the workflow TEXT, in the
    file's order: LINE is the 1-based line of the text that opens the step
    with `- `, and SCRIPT is its `run:` value as written, comments among it.
    A step two jobs share through a YAML alias is read once, at the line the
    file holds it. A text with no `jobs:` raises ValueError."""
    seen, found = set(), []

    def value(mapping, key):
        for name, node in mapping.value:
            if name.value == key:
                return node
        return None

    root = yaml.compose(text, Loader=yaml.BaseLoader)
    jobs = value(root, "jobs") if isinstance(root, yaml.MappingNode) else None
    if jobs is None:
        raise ValueError("no `jobs:` in the workflow text")
    for _, job in jobs.value:
        steps = value(job, "steps")
        for step in steps.value if steps is not None else []:
            script = value(step, "run")
            if script is not None and id(step) not in seen:
                seen.add(id(step))
                found.append((step.start_mark.line + 1, script.value))
    return found
