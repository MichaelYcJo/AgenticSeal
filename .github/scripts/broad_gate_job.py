#!/usr/bin/env python3
"""broad-gate-job -- the one result the `broad gate` job of
`.github/workflows/test.yml` reports for the checks it needs (#2067).

  broad_gate_job.py

The job runs on every run of the workflow, a cancelled one among them, and
this script judges the results of the jobs it needs, which the step passes in
the environment: `LINT`, `PYTEST` and `PYTEST_WIDE`, each a job's `result`
(`success`, `failure`, `cancelled` or `skipped`), `VERSION_SKIP`, the
`skip` output of the `version-only` job (`true` where it judged a version
move, otherwise empty or `false`), and `BASE_REF`, the pull request's base
branch, empty on any other event. The branch name is read from the
environment and never written into the step's command line, since a name is
a value the pull request's author chose.

The run passes exactly where `lint` succeeded, `pytest` succeeded or was
skipped on a run where `VERSION_SKIP` is `true`, and `pytest-wide` succeeded
or was skipped on a pull request whose base starts with `release/`. Every
other result fails it, a leg that failed, timed out or was cancelled among
them, and so does a result the environment does not hold. The result of
`version-only` itself decides nothing: where it failed, its output is empty,
the `pytest` legs run, and they decide.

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


def failing(lint, pytest, pytest_wide, version_skip, base_ref):
    """The lines naming each check whose result keeps the run from passing,
    `[]` where the broad gate holds. Each argument is the string the step
    passed, "" where it passed none."""
    why = []
    if lint != "success":
        why.append(f"lint: {lint or 'no result'}")
    if not (pytest == "success" or (pytest == "skipped" and version_skip == "true")):
        why.append(f"pytest: {pytest or 'no result'}")
    if not (
        pytest_wide == "success"
        or (pytest_wide == "skipped" and base_ref.startswith(RELEASE_BASES))
    ):
        why.append(f"pytest-wide: {pytest_wide or 'no result'}")
    return why


def main(environ=None):
    env = os.environ if environ is None else environ
    why = failing(
        env.get("LINT", ""),
        env.get("PYTEST", ""),
        env.get("PYTEST_WIDE", ""),
        env.get("VERSION_SKIP", ""),
        env.get("BASE_REF", ""),
    )
    if why:
        print("broad gate: not passed")
        for line in why:
            print(f"  {line}")
        return 1
    print("broad gate: lint and the suite passed, or were skipped as a version move")
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
