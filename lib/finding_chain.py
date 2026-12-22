"""The chain each finding of a work item's round records ends, and the
notice for a chain that has reached its third finding.

`skills/code-review/orchestration.md` *Orchestrator: the rounds end with a
verifying round* is where the orchestrator reads the notice, and
`skills/code-review/scripts/chain_check.py#records` prints it under
`--worktree`. This module reads two lines of a finding's block, `reopens:`
and `recurs:`, as the references `chain_check.py#round_of` already read, and
no `severity:`, `verdict:` or `kind:`. It decides nothing: whether a chain
counts, from the last design change on, is the orchestrator's judgment.

A chain joins a finding to the finding its `reopens:` line names and to the
finding its `recurs:` line names, where an earlier round holds that finding.
The chain a finding ends is the finding after the longest chain that ends at
a finding it is joined to, and a finding joined to none ends a chain of one.
Where the two lines name chains of one length, the `reopens:` line's is
taken. A `regression:` line joins nothing, nor a `confirms:` line, nor a
reference that names no finding, a round that is not an earlier one or a
finding the record reader refused, since the reader hands this module no
such finding.

The rounds are given in number order, each with `path`, `number` and
`findings`, and each finding with `number`, `heading_line`, `reopens` and
`recurs`, the last two `(round, finding or None)` or None.

Standard library only, and Python 3.9 syntax, as every module under `lib/`.
"""

# The words of the notice that the orchestrator's paragraph cites, which
# `tests/skills/test_chain_check.py` and `tests/text/test_review_axes.py`
# hold to the one spelling.
REACHED = (
    "a chain of findings joined by reopens: or recurs: lines has reached its "
    "third finding"
)
# The length at which a chain is named.
THIRD = 3


def _ref(n, m):
    return f"`round-{n}#{m}`"


def chains(rounds):
    """`{(round, finding): [(round, finding), ...]}` for each finding of
    ROUNDS: the chain it ends, oldest first and the finding itself last."""
    ended = {}
    for here in rounds:
        for f in here.findings:
            best = []
            for said in (f.reopens, f.recurs):
                if said is None:
                    continue
                # `ended` holds no key without a finding number.
                n, m = said
                joined = ended.get((n, m)) if n < here.number else None
                if joined and len(joined) > len(best):
                    best = joined
            ended[(here.number, f.number)] = [*best, (here.number, f.number)]
    return ended


def notices(rounds):
    """`[(path, line, message)]`: one for each finding that ends a chain of
    `THIRD` findings or more, at its record's path and its heading's line,
    in the order of the rounds. The message holds the finding, `REACHED`
    and the chain's findings, oldest first."""
    ended = chains(rounds)
    out = []
    for here in rounds:
        for f in here.findings:
            found = ended[(here.number, f.number)]
            if len(found) >= THIRD:
                out.append(
                    (
                        here.path,
                        f.heading_line,
                        f"{_ref(here.number, f.number)} {REACHED}: "
                        + ", ".join(_ref(n, m) for n, m in found),
                    )
                )
    return out
