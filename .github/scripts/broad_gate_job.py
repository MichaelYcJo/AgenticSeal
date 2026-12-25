#!/usr/bin/env python3
"""broad-gate-job -- the one result the `broad gate` job of
`.github/workflows/test.yml` reports for the checks it needs (#2067).

  broad_gate_job.py

The job runs on every run of the workflow, a cancelled one among them, and
this script judges the results of the jobs it needs, which the step passes in
the environment: `LINT`, `PYTEST` and `PYTEST_WIDE`, each a job's `result`
(`success`, `failure`, `cancelled`, `skipped` or `abandoned`), `VERSION_SKIP`, the
`skip` output of the `version-only` job (`true` where it judged a version
move, otherwise empty or `false`), `BASE_REF`, the pull request's base
branch, empty on any other event, `EVENT_NAME`, the event's name, `WIDE`, the
`wide` input of a dispatch (`true` where it asked for ubuntu at Python 3.14
and macOS, otherwise `false` or empty), and `REF_NAME`, the branch or tag
the run is at. A branch name is read from the environment and never written
into the step's command line, since a name is a value the pull request's
author chose.

`abandoned` is the value the job has read where no runner took one of a needed
job's jobs. GitHub's documentation does not list it, so only the wording of
that job's line rests on it.

The run passes exactly where `lint` succeeded, `pytest` succeeded or was
skipped on a run where `VERSION_SKIP` is `true`, and `pytest-wide` succeeded
or was skipped where the workflow's condition gives that skip: on a pull
request whose base starts with `release/`, or on a `workflow_dispatch` whose
`WIDE` is not `true` and whose `REF_NAME` does not start with `release/`
(#2154). Every other result fails it, a leg of those jobs that failed, timed
out, was cancelled or was taken by no runner among them, and so does a
result the environment does not hold. The macOS leg runs in `pytest-macos`,
which the job does not need, so its result is none this script reads
(#2160). The result of `version-only` itself decides nothing: where it
failed, its output is empty, the `pytest` legs run, and they decide.

The reason is the rulesets', which cannot require a `pytest` leg by name:
each name carries its matrix values, and a version move reports no leg at
all. This one name carries no matrix value and is reported passed on a
version move (`docs/releasing/branch-and-release.md` *Work accumulates on a
release branch*).

Exit codes: 0 the checks it needs hold the broad gate -- 1 they do not; each
check that does not is named on a line of its own.

Standard library only, and `lib/sibling.py` and `lib/console.py` beside it.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# `lib/` first on `sys.path`, where `lib/sibling.py` is imported from; it
# loads every other module this script reads.
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import sibling  # noqa: E402

console = sibling.load("lib/console.py")

RELEASE_BASES = "release/"
NOT_TAKEN = "abandoned"


def _line(job, result):
    """The line that names JOB and the RESULT that keeps the run from passing."""
    line = f"{job}: {result or 'no result'}"
    if result == NOT_TAKEN:
        line += " (not taken: no runner took at least one of its jobs)"
    return line


def failing(
    lint, pytest, pytest_wide, version_skip, base_ref, event_name, wide, ref_name
):
    """The lines naming each check whose result keeps the run from passing,
    `[]` where the broad gate holds. Each argument is the string the step
    passed, "" where it passed none."""
    why = []
    if lint != "success":
        why.append(_line("lint", lint))
    if not (pytest == "success" or (pytest == "skipped" and version_skip == "true")):
        why.append(_line("pytest", pytest))
    wide_skip_is_due = base_ref.startswith(RELEASE_BASES) or (
        event_name == "workflow_dispatch"
        and wide != "true"
        and not ref_name.startswith(RELEASE_BASES)
    )
    if not (
        pytest_wide == "success" or (pytest_wide == "skipped" and wide_skip_is_due)
    ):
        why.append(_line("pytest-wide", pytest_wide))
    return why


def main(environ=None):
    env = os.environ if environ is None else environ
    why = failing(
        env.get("LINT", ""),
        env.get("PYTEST", ""),
        env.get("PYTEST_WIDE", ""),
        env.get("VERSION_SKIP", ""),
        env.get("BASE_REF", ""),
        env.get("EVENT_NAME", ""),
        env.get("WIDE", ""),
        env.get("REF_NAME", ""),
    )
    if why:
        print("broad gate: not passed")
        for line in why:
            print(f"  {line}")
        return 1
    print("broad gate: each check passed or was skipped as the event allows")
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
