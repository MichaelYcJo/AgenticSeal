"""reading_pull — the pull request a work item's reading is posted on.

`session_cost.py --work-item <dir> --post` writes the run's reading as a
comment on a pull request of the branch the work item's `routing.md` names.
A branch can hold several of them: a pull request closed and opened again,
or one merged and a later one on the same name. This module answers which.

**The newest open one, else the newest merged one, else the newest closed
one.** "Newest" is the highest number, because a pull request's number only
grows. An open pull request is where the work still is. Where none is open,
the merged one is where the work ended, and a closed one is a last resort:
it is the pull request nobody merged, and a reading posted there is still
better placed than none. The listing is `gh pr list --head <branch> --state
all --json number,state`, one call, and it answers every state at once.

The answer is `(state, payload)`, where `state` is one of three words:

  `FOUND`       `payload` is `(number, state)`, the pull request and its
                state as `gh` names it (`OPEN`, `MERGED` or `CLOSED`)
  `NONE`        `payload` is the branch, which holds no pull request: a run
                that hands the branch back opens none, and nothing is wrong
  `UNREADABLE`  `payload` is a sentence: `gh` gave no answer, exited
                non-zero or printed what is not the JSON asked for

The caller treats `NONE` and `UNREADABLE` alike on purpose, as nothing posted
and nothing failed, and says which happened. The module never writes: the
one call it makes is the listing, through the runner it is handed, so the
seam a caller replaces in a case is the caller's own.

Standard library only.
"""

import json

FOUND, NONE, UNREADABLE = "found", "none", "unreadable"

# The states a pull request holds, in the order one is preferred.
PREFERENCE = ("OPEN", "MERGED", "CLOSED")

# `gh pr list` defaults to 30. A branch name reused for more pull requests than
# that is not a case to answer from the first thirty.
LIMIT = 200


def choose(pulls):
    """`(number, state)` of the pull request a reading goes on among PULLS,
    each a `{"number": int, "state": str}`, or None where PULLS holds none.

    An entry without an integer number or a state in `PREFERENCE` names no
    pull request this can post on, and is left out."""
    best = {}
    for pull in pulls:
        if not isinstance(pull, dict):
            continue
        number = pull.get("number")
        state = str(pull.get("state", "")).upper()
        if isinstance(number, bool) or not isinstance(number, int):
            continue
        if state in PREFERENCE:
            best[state] = max(best.get(state, number), number)
    for state in PREFERENCE:
        if state in best:
            return best[state], state
    return None


def select(branch, run_gh):
    """`(state, payload)` for BRANCH, as the head of this module says.

    RUN_GH is called with the argument list of the one listing and answers
    `(exit code, stdout, stderr)`, with `None` for the code where `gh` gave
    no answer, as `session_cost.py#run_gh` does."""
    code, out, err = run_gh(
        [
            "pr",
            "list",
            "--head",
            branch,
            "--state",
            "all",
            "--limit",
            str(LIMIT),
            "--json",
            "number,state",
        ]
    )
    if code is None:
        return UNREADABLE, err
    if code != 0:
        # exempt from splitlines: a tool's output
        first = (err or out or "").strip().splitlines()
        return UNREADABLE, f"exit {code}" + (f": {first[0]}" if first else "")
    try:
        pulls = json.loads(out or "[]")
    except ValueError as exc:
        return UNREADABLE, f"the listing's output is not the JSON it asked for: {exc}"
    if not isinstance(pulls, list):
        return UNREADABLE, "the listing's output is not a list of pull requests"
    chosen = choose(pulls)
    if chosen is None:
        return NONE, branch
    return FOUND, chosen
