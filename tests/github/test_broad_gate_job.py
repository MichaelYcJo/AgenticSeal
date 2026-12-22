"""`.github/scripts/broad_gate_job.py`, one class per public function (#2067 H3).

The `broad gate` job of `.github/workflows/test.yml` runs this script over the
results of the jobs it needs, and the script decides the one result the job
reports:

  S1  lint, `pytest` and `pytest-wide` succeeded: pass
  S2  a leg failed, timed out, was cancelled or was taken by no runner, or
      `lint` was: fail, naming it
  S3  a version move skips `pytest` with `VERSION_SKIP` `true`, and a pull
      request into a release branch skips `pytest-wide`: pass
  S4  a skipped leg with no such reason fails it, as does a result the
      environment does not hold
  S5  `version-only`'s own result decides nothing: it is not read
  S6  a result of `abandoned` is named as not taken beside the value, and no
      other result is

A case of `Test_main` runs the script as the workflow does, in its own
process with the results in the environment, and reads its exit code.

**Shown red before it was committed (contract rule 15).** Against a `failing`
that reads `skipped` as a pass for every leg, the cases of S4 failed on their
exit code; against one that reads `VERSION_SKIP` for `pytest-wide` too, the
case of a skipped `pytest-wide` on a pull request into `main` failed. The
cases of S6 were shown red against the script before `abandoned` was named.
"""

import os
import subprocess
import sys

import pytest
from conftest import ROOT, census_case

TARGET = ".github/scripts/broad_gate_job.py"

SCRIPT = os.path.join(ROOT, ".github", "scripts", "broad_gate_job.py")

# The variables the script reads, taken out of the runner's own environment.
READ = ("LINT", "PYTEST", "PYTEST_WIDE", "VERSION_SKIP", "BASE_REF")

OK = {"LINT": "success", "PYTEST": "success", "PYTEST_WIDE": "success"}


def run(**env):
    """`(exit code, stdout)` of the script run with only ENV set."""
    held = {k: v for k, v in os.environ.items() if k not in READ}
    done = subprocess.run(
        [sys.executable, SCRIPT],
        env={**held, **env},
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return done.returncode, done.stdout


class Test_main:
    def test_accepts_where_lint_and_both_suites_succeeded(self):
        """S1, scenario 1."""
        code, out = run(**OK, BASE_REF="main")
        assert code == 0, out

    @pytest.mark.parametrize("key", ["LINT", "PYTEST", "PYTEST_WIDE"])
    @pytest.mark.parametrize("result", ["failure", "cancelled"])
    def test_refuses_where_a_job_failed_timed_out_or_was_cancelled(self, key, result):
        """S2, scenario 2: each is named on a line of its own."""
        code, out = run(**{**OK, key: result}, BASE_REF="main")
        assert code == 1, out
        assert f"{key.lower().replace('_', '-')}: {result}" in out, out

    @pytest.mark.parametrize("key", ["LINT", "PYTEST", "PYTEST_WIDE"])
    def test_refuses_an_abandoned_job_and_names_it_as_not_taken(self, key):
        """S6, #2135: the line says what GitHub's own value means."""
        code, out = run(**{**OK, key: "abandoned"}, BASE_REF="main")
        assert code == 1, out
        job = key.lower().replace("_", "-")
        line = (
            f"  {job}: abandoned (not taken: no runner took at least one of its jobs)"
        )
        assert line in out.splitlines(), out

    def test_refuses_with_a_bare_line_for_every_result_but_abandoned(self):
        """S6, #2135: another value, an unknown one among them, is printed as
        it stands, and one abandoned job beside a failed one leaves each its
        own line."""
        for result in ("failure", "cancelled", "skipped", "neutral"):
            code, out = run(**{**OK, "LINT": result}, BASE_REF="main")
            assert code == 1 and f"  lint: {result}" in out.splitlines(), out
            assert "not taken" not in out, out
        code, out = run(
            **{**OK, "PYTEST": "failure", "PYTEST_WIDE": "abandoned"}, BASE_REF="main"
        )
        lines = out.splitlines()
        assert code == 1 and "  pytest: failure" in lines, out
        assert any(x.startswith("  pytest-wide: abandoned (not taken") for x in lines)

    def test_accepts_a_version_move_that_skipped_the_pytest_leg(self):
        """S3, scenario 3: `pytest` skipped where `version-only` gave `skip`,
        and `pytest-wide` skipped on a pull request into a release branch."""
        code, out = run(
            LINT="success",
            PYTEST="skipped",
            PYTEST_WIDE="skipped",
            VERSION_SKIP="true",
            BASE_REF="release/next",
        )
        assert code == 0, out

    def test_refuses_a_skipped_pytest_where_no_version_move_skipped_it(self):
        """S4: a skip with no reason is no pass. Seen red with `skipped`
        read as a pass."""
        for skip in ("", "false"):
            code, out = run(**{**OK, "PYTEST": "skipped"}, VERSION_SKIP=skip)
            assert code == 1 and "pytest: skipped" in out, (skip, out)

    def test_refuses_a_skipped_pytest_wide_on_a_pull_request_into_main(self):
        """S4: the second leg's reason is the base, and the version move's
        `skip` does not stand in for it. Seen red with `VERSION_SKIP` read for
        `pytest-wide` too."""
        code, out = run(
            **{**OK, "PYTEST_WIDE": "skipped"}, VERSION_SKIP="true", BASE_REF="main"
        )
        assert code == 1 and "pytest-wide: skipped" in out, out

    def test_refuses_a_skipped_lint_and_a_result_the_environment_does_not_hold(self):
        """S4: no job but `pytest` and `pytest-wide` is excused, and an absent
        result is named as none."""
        code, out = run(**{**OK, "LINT": "skipped"}, BASE_REF="main")
        assert code == 1 and "lint: skipped" in out, out
        code, out = run(LINT="success", BASE_REF="main")
        assert code == 1 and "pytest: no result" in out, out

    def test_accepts_no_result_of_version_only_itself(self):
        """S5: the script holds no variable for the job's result, so a failed
        `version-only`, whose output is empty, leaves `pytest` to decide."""
        code, out = run(**OK, VERSION_RESULT="failure", BASE_REF="main")
        assert code == 0, out


test_census = census_case(TARGET)
