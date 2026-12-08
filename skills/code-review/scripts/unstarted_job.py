"""Whether a check's job is one no runner took, as `agentic pr-wait` judges
it where a repository declares `Rerun wait` (`lib/rerun_wait.py`).

GitHub cancels a job it finds no runner for. Such a job's check lands in
`gh pr checks`' `cancel` bucket, the bucket a job a person stopped lands in
too, and the job alone tells them apart: its API answer holds a
`conclusion` of the string `cancelled`, a `steps` that is an empty list and
a `runner_id` that is the number 0. A job that GitHub made without a runner
and that passed answers `runner_id` null, and a job that ran holds steps and
a runner, so each of the three values is read and none is guessed.

The job is found by the check's `link`, which for a check of GitHub Actions
ends `/actions/runs/<run id>/job/<job id>`, both ids digits alone. A link
that is absent, empty, no string or of another form names no job, and no
job is read for it. The job is read with `gh api
repos/{owner}/{repo}/actions/jobs/<job id>`, which `gh` fills from the
checkout. No other field and no annotation is read: a job cancelled while it
was queued, by a person or by a newer run, holds the same three values, and
only an annotation's text tells it from one no runner took, a sentence
GitHub words as it likes, so the wait holds such a job for the declared
seconds too and then answers as it would have.

The asking is the caller's: `unstarted` is handed `ask`, a function that
runs `gh` with the arguments it is given and answers the JSON object it
printed, or raises what the caller raises for a call that did not answer.
This module runs no `gh` itself and imports nothing beside the standard
library.
"""

import re
from urllib.parse import urlsplit

# The path of a check's link to its job, ids as digits alone, the path
# ending there.
JOB_PATH = re.compile(r".*/actions/runs/[0-9]+/job/([0-9]+)")


def job_id(link):
    """The job id the LINK of a check names, or None where LINK is no
    string or its path does not end `/actions/runs/<run id>/job/<job id>`
    with both ids digits alone."""
    if not isinstance(link, str) or not link:
        return None
    found = JOB_PATH.fullmatch(urlsplit(link).path)
    return found.group(1) if found else None


def took_no_runner(job):
    """Whether JOB, the object GitHub's API answers for a job, holds the
    three values of a job no runner took. `False` and `0.0` are no number
    0 here: the value is the JSON integer."""
    runner = job.get("runner_id")
    steps = job.get("steps")
    return (
        job.get("conclusion") == "cancelled"
        and isinstance(steps, list)
        and not steps
        and isinstance(runner, int)
        and not isinstance(runner, bool)
        and runner == 0
    )


def unstarted(link, ask):
    """Whether the check whose `link` is LINK holds a job no runner took.
    ASK runs `gh` with the arguments it is handed and answers the JSON
    object; it is called once, and not at all where LINK names no job."""
    found = job_id(link)
    if found is None:
        return False
    return took_no_runner(ask("api", f"repos/{{owner}}/{{repo}}/actions/jobs/{found}"))
