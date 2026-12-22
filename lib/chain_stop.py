"""Whether the stop at a chain's third finding forbids a close block, and in
which words.

`skills/code-review/orchestration.md` *Orchestrator: the rounds end with a
verifying round*, the paragraph opening **A chain of findings that reaches
its third finding**, states the stop. `agentic close`
(`skills/implement/scripts/close_blocks.py`) asks `judge` before it places a
block, and hands it the work item's round records as `chain_check.py`'s
round reader returns them, the closes it would place, and the rows of
`frame/plan.md` *Judgments of the run* as the settle's reader of that table
returns them.

**The count.** A counted round is one numbered at or above the round that
the highest `RESTART_OPEN` row names, or every round where no such row
stands. A row is one whose `Judgment` cell, with blanks at its start
dropped, opens with `RESTART_OPEN`, and the first `` `round-<N>` `` the
cell holds between backticks is the round it names. A row that opens so and
names no round is named as not read and starts no count. The chain a
counted finding ends is `lib/finding_chain.py#chains`'s over the counted
rounds alone, so a counted finding joined only to a finding of an earlier
round ends a chain of one.

**The stop round** is the lowest counted round holding a finding that ends
a chain of `finding_chain.THIRD` counted findings or more. A finding of a
record numbered at or above it is bound where its `severity:` word is
`SHOULD`, spelt so. A `MUST` is never bound, and a word that is neither is
named as not read and binds nothing.

**What is refused.** A `fixed` close of a bound finding, whether or not a
stop row stands (`FIX`). Any other close of a bound finding while no stop
row stands (`ROW`), where the plan is there; where no plan is there, no row
is demanded. A stop row is a row whose `Judgment` cell, with blanks at its
start dropped, opens with `STOP_OPEN` and holds between backticks the
reference `round-<N>#<n>` of a finding of the stop round that ends such a
chain. Where the plan's section was not read, no row stands, and the
refusal says why.

The plan is asked for only where the record is numbered at or above the
stop round read over every round, since a count that starts later only
moves the stop round up: a record below it reads no row.

Standard library only, and Python 3.9 syntax, as every module under `lib/`.
"""

import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import finding_chain

# The openings of the two rows of *Judgments of the run* this module reads,
# as `templates/records/sdd-plan.md` and the orchestrator's paragraph spell
# them.
STOP_OPEN = "Which chain of findings stops the fixes:"
RESTART_OPEN = "Which round starts the chain's count again:"
# The two `severity:` words the round record's form gives.
MUST = "must"
SHOULD = "should"
# The verdict word the stop refuses for a bound finding.
FIXED = "fixed"

FINDING_REF = re.compile(r"`round-([1-9][0-9]*)#([1-9][0-9]*)`")
ROUND_REF = re.compile(r"`round-([1-9][0-9]*)`")

PAST = (
    "finding {number}: `round-{round}#{number}` is a `should` at or after "
    "round {stop}, where a chain of findings joined by reopens: or recurs: "
    "lines reached its third finding ({chain})"
)
FIX = (
    PAST + ", so it takes `deferred #<N>` and no fix, and a commit made for it "
    "is reverted by a new commit"
)
ROW = (
    PAST + ", so its close waits for the stop row: a row of `{plan}` "
    f"*Judgments of the run* whose `Judgment` cell opens with `{STOP_OPEN}` "
    "and holds `{end}` between backticks"
)
ROW_UNREAD = ROW + "; the plan's *Judgments of the run* was not read: {why}"
WORD = (
    "finding {number}: `severity: {word}` is neither `must` nor `should`, so "
    "the stop of a chain's third finding did not read it and decides nothing "
    "on it"
)
NO_ROUND = (
    f"{{plan}}:{{line}}: the row opens with `{RESTART_OPEN}` and holds no "
    "`round-<N>` between backticks, so it was not read and starts no count"
)

# One close the command would place: the finding's number, its `severity:`
# word as the record holds it, and the close's verdict word.
Close = collections.namedtuple("Close", "number severity verdict")
# A plan as the command read it: its path as named on stderr, each row of
# *Judgments of the run* as `(line, Judgment cell)`, and why its section was
# not read, None where it was.
Plan = collections.namedtuple("Plan", "name rows why")
# The stop: its round, the chain the first finding of that round ending one
# sets, oldest first, and each finding of that round that ends one.
Stop = collections.namedtuple("Stop", "round chain ends")


def _ref(n, m):
    return f"`round-{n}#{m}`"


def start(plan):
    """`(round or None, notices)`: the highest round a `RESTART_OPEN` row of
    PLAN names, and one notice for each such row that names none."""
    named, notices = [], []
    for line, cell in plan.rows:
        if not cell.lstrip().startswith(RESTART_OPEN):
            continue
        found = ROUND_REF.search(cell)
        if found is None:
            notices.append(NO_ROUND.format(plan=plan.name, line=line))
        else:
            named.append(int(found.group(1)))
    return (max(named) if named else None), notices


def stop(rounds, first=None):
    """The `Stop` of ROUNDS counted from round FIRST, every round where it
    is None, or None where no counted chain reaches its third finding."""
    counted = [r for r in rounds if first is None or r.number >= first]
    ended = finding_chain.chains(counted)
    ends = sorted(
        key for key, chain in ended.items() if len(chain) >= finding_chain.THIRD
    )
    if not ends:
        return None
    at = ends[0][0]
    ends = [key for key in ends if key[0] == at]
    return Stop(at, ended[ends[0]], ends)


def stands(plan, found):
    """Whether a `STOP_OPEN` row of PLAN names a finding of FOUND's ends."""
    return any(
        cell.lstrip().startswith(STOP_OPEN)
        and any((int(n), int(m)) in found.ends for n, m in FINDING_REF.findall(cell))
        for _line, cell in plan.rows
    )


def judge(rounds, number, closes, plan):
    """`(refusals, notices)` for CLOSES, the `Close`s of the record numbered
    NUMBER among ROUNDS, the work item's records in number order. PLAN is
    called once, where a row is to be read, and returns a `Plan`, or None
    where the work item holds no plan. Each refusal and notice is one line."""
    found = stop(rounds)
    if found is None or number < found.round:
        return [], []
    read = plan()
    notices = []
    if read is not None:
        # A plan whose section was not read holds no row, so it names no
        # start and no stop row stands in it.
        first, notices = start(read)
        found = stop(rounds, first)
        if found is None or number < found.round:
            return [], notices
    refusals = []
    for close in closes:
        if close.severity == MUST:
            continue
        if close.severity != SHOULD:
            notices.append(WORD.format(number=close.number, word=close.severity))
            continue
        said = {
            "number": close.number,
            "round": number,
            "stop": found.round,
            "chain": ", ".join(_ref(n, m) for n, m in found.chain),
        }
        if close.verdict == FIXED:
            refusals.append(FIX.format(**said))
            continue
        if read is None or stands(read, found):
            continue
        said.update(plan=read.name, end=_ref(*found.ends[0]).strip("`"))
        if read.why is None:
            refusals.append(ROW.format(**said))
        else:
            refusals.append(ROW_UNREAD.format(why=read.why, **said))
    return refusals, notices
