"""The release table's job runs after the suite, into `main` alone, over the
last release tag's whole tree and an older release tag's.

#923 item 3: what a release reads release to release is one table on the
release pull request, printed by `.github/scripts/release_report.py`; the
tests workflow's `release-report` job runs it after the suite, on a pull
request into `main` only. The script's cases stand in
`tests/github/test_release_report.py`; the cases here read the workflow.
"""

import os
import re
import shutil
import subprocess

import pytest
from conftest import census_case, code_lines
from workflows import load

TARGET = ".github/workflows/test.yml"

WORKFLOW = os.path.join(*TARGET.split("/"))


def release_report():
    """The tests workflow's `release-report` job, loaded."""
    return load(WORKFLOW)["jobs"]["release-report"]


def scripts(job):
    """JOB's `run:` scripts, joined, each with its shell comments off."""
    return "\n".join(
        "\n".join(code_lines(step["run"])) for step in job["steps"] if "run" in step
    )


def test_the_tests_workflow_prints_the_table_only_into_main_after_the_suite():
    """S9's job: after every leg of the suite and the union whatever their
    verdicts, on a pull request into `main` alone, with the whole history to
    find the tag in, and its output appended to the step summary. The legs
    stand in two jobs (#1516), and a leg the table reads before its job ends
    has no minutes yet."""
    job = release_report()
    assert job["needs"] == ["pytest", "pytest-wide", "durations"], job["needs"]
    assert job["if"] == "${{ !cancelled() && github.base_ref == 'main' }}", job["if"]
    checkouts = [
        step
        for step in job["steps"]
        if step.get("uses", "").startswith("actions/checkout")
    ]
    assert [step.get("with", {}).get("fetch-depth") for step in checkouts] == ["0"], (
        checkouts
    )
    script = scripts(job)
    # The step's command and its redirection into the step summary, which
    # the runner runs.
    assert "python .github/scripts/release_report.py" in script, script
    assert '>> "$GITHUB_STEP_SUMMARY"' in script, script


def test_the_table_reads_the_last_tag_s_whole_tree():
    """`--at` is the tag's tree checked out whole: `release_report.py` reads
    `CLAUDE.md` there, and an archive of the tag leaves out every path
    `.gitattributes` marks `export-ignore`."""
    script = scripts(release_report())
    # The step's command that checks the tag's whole tree out.
    assert 'git worktree add --detach "$RUNNER_TEMP/at" "$tag"' in script, script


def test_the_table_reads_an_older_tag_s_whole_tree_a_count_of_releases_back():
    """#1749 S6: the step lists the `v` tags `origin/main` holds in
    descending version order, checks the tag it picks out whole beside the
    last tag's, and hands the script both, only where it picked one; where
    it picked none, the table keeps its four columns. Which tag it picks is
    the next case's."""
    script = scripts(release_report())
    # The command that lists the tags in the order the count reads them.
    assert "git tag --merged origin/main --list 'v*' --sort=-v:refname" in script, (
        script
    )
    # The step's lines that check the older tag's whole tree out, and hand
    # it and its name to the script, only where the count found one.
    assert 'if [ -n "$older" ]; then' in script, script
    assert 'git worktree add --detach "$RUNNER_TEMP/older" "$older"' in script, script
    assert 'since=(--older "$older" --older-at "$RUNNER_TEMP/older")' in script, script
    assert '"${since[@]}"' in script, script


# The step's pick: its count, and the tag list piped into the awk program
# whose text the group captures.
BACK = re.compile(r"^back=(\S*)$", re.M)
PICK = re.compile(
    r"older=\$\(git tag --merged origin/main --list 'v\*' --sort=-v:refname \\\n"
    r"\| awk -v tag=\"\$tag\" -v back=\"\$back\" '([^']*)'\)$",
    re.M,
)
TAGS = ["v0.5.0", "v0.4.1", "v0.4.0", "v0.3.0", "v0.2.0", "v0.1.0", "v0.0.1"]


def test_the_step_picks_the_tag_its_count_of_releases_after_the_last_one():
    """#1749 H2, round 1 finding 1: the count is 4, set once in the step,
    and the tag list goes into one awk program that prints the tag that many
    lines after the last tag, wherever the last tag stands in the list, and
    nothing where the list ends sooner or lacks the last tag. The program
    runs here where `awk` is on PATH; a leg without it holds the text
    alone."""
    script = "\n".join(line.strip() for line in scripts(release_report()).split("\n"))
    counts = BACK.findall(script)
    assert counts == ["4"], counts
    (program,) = PICK.findall(script) or [None]
    assert program, script
    awk = shutil.which("awk")
    if awk is None:
        pytest.skip("no awk on PATH to run the step's pick with")

    def pick(tag):
        done = subprocess.run(
            [awk, "-v", f"tag={tag}", "-v", f"back={counts[0]}", program],
            input="".join(t + "\n" for t in TAGS),
            capture_output=True,
            encoding="utf-8",
        )
        assert done.returncode == 0, done.stderr
        return done.stdout

    assert pick("v0.4.1") == "v0.1.0\n"
    assert pick("v0.5.0") == "v0.2.0\n"
    assert pick("v0.2.0") == ""
    assert pick("v9.9.9") == ""


def test_the_table_reads_this_run_s_union_and_the_tag_s_push_run_s():
    """S5 of #1486: the unions are run artifacts, not tree files. This run's
    comes from the `durations` job's `test-durations` artifact, and a step
    that finds none goes on, since a refused union uploads nothing. The tag's
    comes from the push run the job lists are read from, and a download that
    finds none goes on as well. The script reads each as `--durations` and
    `--durations-at`, an absent one as no reading."""
    job = release_report()
    (download,) = [
        step
        for step in job["steps"]
        if step.get("uses", "").startswith("actions/download-artifact@")
    ]
    assert download["with"].get("name") == "test-durations", download
    assert download["with"].get("path") == "${{ runner.temp }}/durations", download
    assert download.get("continue-on-error") == "true", download
    script = scripts(job)
    # The command that downloads the tag's union and goes on where there is
    # none, which the runner runs.
    assert (
        'gh run download "$run" -n test-durations -D "$RUNNER_TEMP/durations-at"'
        " || true"
    ) in script, script
    # The two flags of the script's command with the paths the unions are
    # downloaded to, which the runner hands `release_report.py`.
    assert '--durations "$RUNNER_TEMP/durations/.test_durations"' in script, script
    assert '--durations-at "$RUNNER_TEMP/durations-at/.test_durations"' in script, (
        script
    )


test_census = census_case(TARGET)
