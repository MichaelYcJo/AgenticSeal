"""`tests/workflows.py`'s own cases (#1486).

`load` is the suite's one reading of a workflow file and of an eval case's
`case.yaml`, and `front_matter` of a grader's fields; both parse through
`parse`, and the cases that read a job, a step or a key compare what they
return with strings. So the loader's two properties are pinned here over a
fixture: the trigger key comes back as the key `on`, and every scalar comes
back as a string. A path is read from the repository root, wherever pytest
runs, and a path that names no file fails rather than reading as an empty
workflow. A front matter ends at its second `---` line, and a text that
does not open and close one fails.

Seen red before it was committed (contract rule 15): with `yaml.SafeLoader`
in place of `yaml.BaseLoader`, the fixture's `on` came back as the key
`True` and its `timeout-minutes` as the integer 15.
"""

import os

import pytest
import workflows
import yaml
from conftest import census_case

TARGET = "tests/workflows.py"

FIXTURE = """\
name: fixture
on:
  pull_request:
  push:
    branches: [main]
jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    strategy:
      matrix:
        python: ['3.12', 3.14]
    steps:
      - if: true
        run: echo yes
"""


class Test_load:
    def test_accepts_a_workflow_and_keeps_on_as_the_key_and_every_scalar_a_string(
        self, tmp_path
    ):
        """YAML 1.1 reads a bare `on`, `true` and `15` as a boolean, a
        boolean and an integer. A workflow case compares strings, and GitHub
        reads `on` as the trigger key, so the loader keeps every scalar as it
        is written."""
        path = tmp_path / "fixture.yml"
        path.write_text(FIXTURE, encoding="utf-8")
        loaded = workflows.load(str(path))
        assert "on" in loaded and True not in loaded, list(loaded)
        assert loaded["on"] == {"pull_request": "", "push": {"branches": ["main"]}}
        job = loaded["jobs"]["build"]
        assert job["timeout-minutes"] == "15", job
        assert job["strategy"]["matrix"]["python"] == ["3.12", "3.14"], job
        assert job["steps"] == [{"if": "true", "run": "echo yes"}], job

    def test_accepts_a_path_relative_to_the_repository_root(
        self, tmp_path, monkeypatch
    ):
        """The cases name a workflow by its path in the repository, and
        pytest may run from any directory."""
        monkeypatch.chdir(tmp_path)
        loaded = workflows.load(os.path.join(".github", "workflows", "test.yml"))
        assert loaded["name"] == "tests", loaded["name"]
        assert "on" in loaded and True not in loaded, list(loaded)

    def test_refuses_a_path_that_names_no_file(self, tmp_path):
        """A mistyped path fails the case that names it, so no case reads an
        empty workflow and passes over nothing."""
        with pytest.raises(FileNotFoundError):
            workflows.load(str(tmp_path / "missing.yml"))


# A grader's front matter as `evals/scripts/behaviour.py#grader` writes it: a
# flow map, a single-quoted scalar with a quote doubled inside, and a bound.
GRADER = "type: 'tool_used'\ntarget: {source: 'file', path: 'it''s, {a}.md'}\nmax: 0\n"


class Test_parse:
    def test_accepts_a_graders_fields_and_keeps_every_scalar_a_string(self):
        """An eval case and a grader are read by the parser `load` uses, so a
        bound such as `max: 0` comes back as the string a case compares, and
        a quoted path keeps the comma and the braces it holds."""
        assert workflows.parse(GRADER) == {
            "type": "tool_used",
            "target": {"source": "file", "path": "it's, {a}.md"},
            "max": "0",
        }

    def test_refuses_a_text_of_two_documents_such_as_a_whole_grader_file(self):
        """A grader file is front matter, a `---` line and a body, which YAML
        reads as two documents. `parse` reads one, so a case that hands it
        the whole file fails rather than reading the front matter alone and
        dropping what follows; `front_matter` is the reading of a grader."""
        with pytest.raises(yaml.YAMLError, match="expected a single document"):
            workflows.parse(f"{GRADER}---\nA defect.\n")


class Test_front_matter:
    def test_accepts_the_lines_between_the_first_two_rules_and_leaves_the_body_out(
        self,
    ):
        """The front matter ends at the first line that is `---` alone, so a
        pattern holding `---` stays whole, and a body that reads like a field
        is not one."""
        text = f"---\n{GRADER}pattern: 'a---b'\n---\nbody: not a field\n---\n"
        fields = workflows.front_matter(text)
        assert fields == {**workflows.parse(GRADER), "pattern": "a---b"}, fields

    @pytest.mark.parametrize(
        "text",
        ["A defect.\n", "type: 'regex'\n---\nA defect.\n", "---\ntype: 'regex'\n"],
        ids=["no rule", "no opening rule", "no closing rule"],
    )
    def test_refuses_a_text_whose_front_matter_does_not_open_and_close(self, text):
        """A grader file with no front matter fails the case that reads it,
        rather than reading as a grader with no fields."""
        with pytest.raises(ValueError, match=r"^no front matter"):
            workflows.front_matter(text)


# Two jobs that run the suite, each in a way a job here calls pytest, and
# two that name it and run nothing: `needs:` names a job, and a shell
# comment is not run.
SUITE_JOBS = """\
on: push
jobs:
  first:
    steps:
      - run: pytest tests/ -q
  reads-a-part:
    needs: first
    steps:
      - run: echo needs-names-a-job
  second:
    steps:
      - run: |
          git config --global user.name ci
          python -m pytest tests/ -q
  comments-on-it:
    needs: pytest
    steps:
      - run: echo a-comment-runs-nothing  # pytest -q
"""


class Test_pytest_jobs:
    def test_accepts_each_job_whose_script_runs_pytest_in_the_file_s_order(
        self, tmp_path
    ):
        """The jobs that run the suite are read by what their scripts run,
        so a leg moved into a job of another name is still read (#1516), and
        a job that names pytest in `needs:` or in a shell comment is not."""
        path = tmp_path / "fixture.yml"
        path.write_text(SUITE_JOBS, encoding="utf-8")
        loaded = workflows.load(str(path))
        found = workflows.pytest_jobs(loaded)
        assert list(found) == ["first", "second"], list(found)
        assert found["second"] is loaded["jobs"]["second"]

    def test_refuses_a_job_whose_script_names_a_plugin_or_a_file_of_pytest(
        self, tmp_path
    ):
        """`pytest` is read as a word: a plugin installed by its package
        name, the config file and the cache directory run no suite. The
        install line of `test.yml` names `pytest-split`, and an install line
        may name `pytest-xdist` too, so a substring reading would select a
        job that only installs them."""
        path = tmp_path / "fixture.yml"
        path.write_text(
            "on: push\n"
            "jobs:\n"
            "  installs:\n"
            "    steps:\n"
            "      - run: pip install pytest-xdist pytest-split==0.11.0 allure-pytest\n"
            "      - run: |\n"
            "          cat pytest.ini\n"
            "          rm -rf .pytest_cache\n",
            encoding="utf-8",
        )
        assert workflows.pytest_jobs(workflows.load(str(path))) == {}


# A workflow as the steps of this repository's jobs are written: a `uses:`
# step, a `run:` step the stop wraps, a step two jobs share through an alias,
# and a script that holds a comment.
STEPS = """\
on: push
jobs:
  one:
    steps: &shared
      - uses: actions/checkout@v4
      # a comment between steps
      - name: wrapped
        run: python3 lib/stop_commands.py git status
      - run: |
          # a comment in a script
          echo done
  two:
    steps: *shared
"""


class Test_run_steps:
    def test_accepts_each_run_step_at_the_line_that_opens_it_and_reads_a_shared_step_once(
        self,
    ):
        """The census holds each step by the line above the line that opens
        it with `- `, so the line is where the step stands in the text, a
        `uses:` step is no `run:` step, and the steps a second job reaches
        through an alias are the file's one copy."""
        found = workflows.run_steps(STEPS)
        assert found == [
            (7, "python3 lib/stop_commands.py git status"),
            (9, "# a comment in a script\necho done\n"),
        ], found
        lines = STEPS.split("\n")
        assert [lines[line - 1].lstrip()[:5] for line, _ in found] == [
            "- nam",
            "- run",
        ]

    def test_refuses_a_text_that_holds_no_jobs(self):
        """A text that is no workflow fails the case that reads it, so the
        census never passes over a file it read nothing of."""
        for text in ("on: push\n", "- a\n- b\n", ""):
            with pytest.raises(ValueError, match="no `jobs:`"):
                workflows.run_steps(text)


class Test_bare:
    def test_accepts_a_script_and_takes_the_wrapper_off_each_command_of_it(self):
        """A case that compares the command a step runs reads it without the
        wrapper, in either interpreter the jobs spell it with, and leaves a
        line that holds none as it is."""
        script = (
            "python3 lib/stop_commands.py pytest -q\n"
            "python lib/stop_commands.py pip install x\n"
            "git status"
        )
        assert workflows.bare(script) == "pytest -q\npip install x\ngit status"

    def test_refuses_to_take_off_a_command_that_only_ends_like_the_interpreter(self):
        """The wrapper is run by `python3` or `python` as a word, so a
        command whose name ends in one of them is left as written."""
        line = "mypython3 lib/stop_commands.py x"
        assert workflows.bare(line) == line


TOKEN = "0123456789abcdef" * 2


class Test_stopped:
    def test_accepts_what_a_wrapped_command_printed_and_splits_it_at_the_two_lines(
        self,
    ):
        """The text before the stop line, the text between the two lines and
        the text after the resume line come back apart, the line break the
        wrapper writes before the resume line being the inside's last."""
        out = f"x\n::stop-commands::{TOKEN}\nin\n\n::{TOKEN}::\n::notice::n\n"
        assert workflows.stopped(out) == ("x\n", "in\n", "::notice::n\n")

    def test_refuses_a_text_with_no_stop_line_or_no_resume_line(self):
        """A run whose wrapper printed neither line, or never resumed, fails
        the case that reads it rather than reading as an empty inside."""
        with pytest.raises(AssertionError, match="no stop line"):
            workflows.stopped("plain\n")
        with pytest.raises(AssertionError, match="no resume line"):
            workflows.stopped(f"::stop-commands::{TOKEN}\nin\n")


test_census = census_case(TARGET)
