"""The one reader and the one spelling of the `aicd` blocks a work item's
records hold their fields in. An `aicd` block opens with `aicd` or `iadd`,
the method's former name, and a command writes `aicd`.

A field a script reads in a round record, in `inspection.md`, in
`trail/gate.md` or in a closing memo (`gaps.md`) stands inside an `aicd` block and nowhere else. A block is a
fenced code block, by `lib/blocks.py#walk`, outside every other fence
and every HTML comment block, whose opener is a line of three backticks then
`iadd`, or three backticks then `aicd`, with nothing before it and nothing
after it, the two read alike. It closes where
CommonMark closes it. Each line inside it is `<key>: <value>`, or `<key>:`
where the value's shape takes nothing, with the key spelt as `Kind` below
spells it; the first line's key names the block's kind among the kinds the
record holds. This module is the one statement of that grammar, and a
change to it is an edit here.

`read` returns each block whose every line parses, each refusal and each
notice, each refusal and notice at its 1-based line:

  refused   a line of a block that is not a field of its kind, a key over
            its count, a second key of a pair the kind holds one of, a
            line of a key a block holds any number of that stands out of
            its place in the kind's order or names a value a line of the
            block already named, a value that does not match its key's
            shape whole, a blank line,
            and a block lacking a key it holds one of (at its opener) or
            opening with no kind's key: the block is read no further and
            is not returned. Outside every block: a fence that never closes,
            at its opener, since a renderer hides every line after it; a
            line that begins `<!--`, since a record carries no HTML
            comment; and a fence line the walk cannot place, because a line
            above it opens an HTML block or a fence stands in a list item, a
            block quote or an indent, so no block from there on is read
  named     a fence outside every fence whose info string's first word,
            case folded, is `iadd` or `aicd`, and whose line is
            exactly neither opener: no block, and its lines are no fields. A notice changes
            no exit code

Nothing outside a block is a field, so no line of prose is classified, and
where a field is owed, its reader refuses its absence. Where a block stands
in a record and how many a record holds are its reader's rules
(`skills/code-review/scripts/chain_check.py`), since they turn on headings
this module does not read.

A closing memo's rows are `MEMO_BLOCK`s. The checks across its keys, their
order and which keys a row and the `unverified: none` block hold, and across
its blocks, are `lib/gaps.py`'s.

A closes file, which `agentic close` reads, holds `CLOSES_BLOCK`s and
nothing else: the kind stands beside the close block's and takes its lines.

`assemble` is the one way a command writes a block: it builds the block from
`(key, value)` pairs, opens it with `OPENER`, which is `aicd` while the
reader takes both of `OPENERS`, and refuses pairs this reader would refuse.

Standard library only; it imports `blocks` beside it. `chain_check.py`,
`gate_file.py`, `gate_copy.py`, `close_blocks.py` and `checks_release.py` load
it through `lib/sibling.py`; `lib/gaps.py` imports it beside it and reads a memo's
blocks through it; `stamp.py`, which
`agentic stamp` runs, and `pr_body.py` reach it through `chain_check.FIELDS`.
"""

import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import blocks
except ImportError as missing:
    raise ImportError(
        "cannot read "
        + os.path.join(os.path.dirname(os.path.abspath(__file__)), "blocks.py")
        + ", and it is the walk this reader reads a record's fences through. "
        "This file ships beside it under `lib/`; a copy of one taken on its "
        "own is not a plugin"
    ) from missing

# The info string a command writes and the one line it opens a block with.
INFO = "aicd"
FENCE = "`" * 3
OPENER = FENCE + INFO
# The info strings and the lines the reader takes, written as their own
# literals and built from nothing above, so that a change of INFO takes no
# spelling from the reader.
INFOS = ("iadd", "aicd")
OPENERS = (FENCE + "iadd", FENCE + "aicd")

ONE, AT_MOST_ONE, ANY = "one", "at most one", "any number"

# The keys, each spelt as a line opens with it.
TARGET = "target:"
ORIGINAL = "original:"
SEVERITY = "severity:"
KIND = "kind:"
LOCATION = "location:"
EVIDENCE = "evidence:"
REGRESSION = "regression:"
REOPENS = "reopens:"
RECURS = "recurs:"
VERDICT = "verdict:"
CLOSES = "closes:"
ANSWER = "answer:"
CONFIRMS = "confirms:"
INSPECTOR_VERDICT = "Verdict:"
RUN = "run:"
GREW = "grew:"
PLUGIN = "plugin:"
ON_BASE = "on-base:"
ON_BASE_BY_HAND = "on-base-by-hand:"
UNVERIFIED = "unverified:"
ITEM = "item:"
ANSWERER = "answerer:"
STATE = "state:"
CLOSURE = "closure:"
GROUNDS = "grounds:"

# The value of `unverified:` in the block that says the memo holds no row, and
# the two values of `state:`.
NONE_ID = "none"
OPEN = "open"
CLOSED = "closed"

# The inspector's three verdict words.
CLEARED = "cleared"
WITHHELD = "withheld"
UNDECIDED = "undecided"

# The six values of a finding's `kind:` line, each spelt as the line holds it:
# which of a round's reads found the finding (`skills/code-review/SKILL.md`
# *The record*).
FINDING_KINDS = (
    "promise not shown",
    "handover mismatch",
    "decision changed",
    "frame gap",
    "unforeseen defect",
    "acted-on record",
)

COMMIT = r"[0-9a-f]{7,40}"
PATH = r"`[^`\s:/#][^`\s:#]*"
SPAN = r"(?::[0-9]+(?:-[0-9]+)?)?"


class Spec:
    """One key of a kind: the shape its value matches whole, how many a
    block holds, and what a refusal of its value says."""

    def __init__(self, shape, many, says):
        self.shape = re.compile(shape)
        self.many = many
        self.says = says


class Kind:
    """A block's kind: its name, its keys in order, the first opening it,
    and the pairs of keys a block holds one of at most."""

    def __init__(self, name, keys, one_of=()):
        self.name = name
        self.keys = keys
        self.one_of = one_of
        self.opener = next(iter(keys))

    def __repr__(self):
        return f"Kind({self.name!r})"


# The kinds. `verdict:` takes no `open`: a finding with no close block is
# open. A finding's `severity:` and `evidence:` and a close's `answer:` take
# any text, and the last two may be left out: the record's reader decides
# nothing on their values, and `agentic pr-body` copies each block whole.
# `agentic close` reads the `severity:` word for the stop at a chain's third
# finding, in the two spellings `must` and `should` alone
# (`lib/chain_stop.py`). A finding's `kind:`
# takes one of `FINDING_KINDS` and may be left out, since a record written
# before the line holds none; no script decides on which value it holds. A
# finding's `recurs:` names the earlier finding whose unit it stands in, may
# be left out, since a finding in a unit no earlier finding named holds none,
# and may stand beside either reference of the pair: it names no close
# (`skills/code-review/scripts/chain_check.py#channel`).
ORIGINAL_SPEC = Spec(
    rf"(?P<commit>{COMMIT})",
    AT_MOST_ONE,
    "it names the migration config's baseline commit, as 7 to 40 hex digits",
)
ROUND_BLOCK = Kind(
    "round",
    {
        TARGET: Spec(
            rf"(?P<commit>{COMMIT})(?: against [\w./-]*\w|, fixes {COMMIT}\.\.{COMMIT})",
            ONE,
            "it names the reviewed commit as `<sha> against <base>`, or `<sha>, "
            "fixes <a>..<b>` for a verifying round",
        ),
        ORIGINAL: ORIGINAL_SPEC,
    },
)
FINDING_BLOCK = Kind(
    "finding",
    {
        SEVERITY: Spec(r".*", ONE, "a severity is words after the key"),
        KIND: Spec(
            "|".join(re.escape(value) for value in FINDING_KINDS),
            AT_MOST_ONE,
            "a kind is one of "
            + ", ".join(f"`{value}`" for value in FINDING_KINDS[:-1])
            + f" or `{FINDING_KINDS[-1]}`, written exactly so",
        ),
        LOCATION: Spec(
            rf"{PATH}{SPAN}`(?:, {PATH}{SPAN}`)*",
            ONE,
            "a location is one or more of `path`, `path:line` or "
            "`path:first-last`, each backticked, joined by `, `",
        ),
        EVIDENCE: Spec(r".*", AT_MOST_ONE, "evidence is words after the key"),
        REGRESSION: Spec(
            r"round-(?P<round>[1-9][0-9]*)(?:#(?P<finding>[1-9][0-9]*))?",
            AT_MOST_ONE,
            "a reference is `round-<N>#<n>` or `round-<N>`",
        ),
        REOPENS: Spec(
            r"round-(?P<round>[1-9][0-9]*)#(?P<finding>[1-9][0-9]*)",
            AT_MOST_ONE,
            "a reopened close is a finding's, so the reference is `round-<N>#<n>`",
        ),
        RECURS: Spec(
            r"round-(?P<round>[1-9][0-9]*)#(?P<finding>[1-9][0-9]*)",
            AT_MOST_ONE,
            "it names the earlier finding whose unit this one stands in, so the "
            "reference is `round-<N>#<n>`",
        ),
    },
    one_of=((REGRESSION, REOPENS),),
)
CLOSE_BLOCK = Kind(
    "close",
    {
        VERDICT: Spec(
            rf"rejected|fixed (?P<commit>{COMMIT})|deferred (?P<home>\S(?:.*\S)?)",
            ONE,
            "a verdict is `fixed <commit>`, `rejected` or `deferred <home>`",
        ),
        ANSWER: Spec(r".*", AT_MOST_ONE, "an answer is prose after the key"),
        LOCATION: Spec(
            rf"{PATH}{SPAN}`(?:, {PATH}{SPAN}`)*",
            AT_MOST_ONE,
            "a location is one or more of `path`, `path:line` or "
            "`path:first-last`, each backticked, joined by `, `",
        ),
    },
)
# The closes block, the one kind a work item's records do not hold: a block of
# the closes file a writer of close blocks hands `agentic close`
# (`skills/implement/scripts/close_blocks.py`). It names the finding whose
# close it carries by `closes: <n>`, the number of its `### <n>. ` heading,
# and then holds the close block's lines, from the same specs, so a verdict
# one reads is a verdict the other reads. The command places the lines after
# `closes:` as a close block.
CLOSES_BLOCK = Kind(
    "closes",
    {
        CLOSES: Spec(
            r"(?P<finding>[1-9][0-9]*)",
            ONE,
            "it is the number of the finding's `### <n>. ` heading, a whole "
            "number from 1",
        ),
        **CLOSE_BLOCK.keys,
    },
)
CONFIRMATION_BLOCK = Kind(
    "confirmation",
    {
        CONFIRMS: Spec(
            r"round-(?P<round>[1-9][0-9]*)#(?P<finding>[1-9][0-9]*)",
            ONE,
            "it is `round-<N>#<n>`, the earlier finding it confirms",
        ),
    },
)
# A verdict block's `confirms:` lines name each finding of the last round
# record whose close the inspector read in place of a verifying round, and
# held: any number of them, none among them, between the `original:` line
# and the `Verdict:` line, whatever the verdict reads, each naming one
# finding once. `chain_check.py#records` reads them.
VERDICT_BLOCK = Kind(
    "verdict",
    {
        TARGET: Spec(
            rf"(?P<commit>{COMMIT}) against (?P<base>\S+)",
            ONE,
            "it names the audited commit as `<sha> against <base>`, each one word",
        ),
        ORIGINAL: ORIGINAL_SPEC,
        CONFIRMS: Spec(
            r"round-(?P<round>[1-9][0-9]*)#(?P<finding>[1-9][0-9]*)",
            ANY,
            "it is `round-<N>#<n>`, the finding of the last round record whose "
            "close the inspector confirmed",
        ),
        INSPECTOR_VERDICT: Spec(
            rf"{CLEARED}|{WITHHELD} reason: \S.*|{UNDECIDED} question: \S.*",
            ONE,
            f"the verdict reads `{INSPECTOR_VERDICT} {CLEARED}`, `{INSPECTOR_VERDICT} "
            f"{WITHHELD} reason: <reason>` or `{INSPECTOR_VERDICT} {UNDECIDED} "
            "question: <question>`, written exactly so",
        ),
    },
)
# A run block's `grew:` line names each file the run read grown past the
# `File length` key's guide, with its line count, and may be left out, since
# a run that read no such file writes none. It states what the run at its
# `run:` commit read, and no script decides on it: `agentic gate --record`
# writes it and `agentic pr-body` copies the block whole. A path holds no
# backtick, so each entry ends at its closing backtick.
#
# A run block's `on-base:` and `on-base-by-hand:` lines each name test files
# the run failed, and a block that holds either records a run that failed
# only in the files they name; a block that holds neither records a run that
# passed. `on-base:` names the files the record of the gate's own run at the
# base holds failing, `on-base-by-hand:` the files the orchestrator named
# after its own run at the base. Each value is one or more paths in backticks
# joined by `, `, spelt from the repository's top with `/`, and each line may
# be left out. No script decides on the files: `agentic gate --record`
# writes the lines, `agentic pr-body` names the files in the body, and the
# inspector reads them.
#
# A run block's `plugin:` line names the release of the plugin whose gate took
# the run: three whole numbers joined by `.`, each `0` or a run of digits that
# does not open with `0`, the tag `v<version>`'s name without its `v`. It is
# written where the copy that ran is not the gated tree's own and its manifest
# names such a release, and `agentic gate --record` writes it last. The
# pull request's workflow reads it, in the one spelling here, to run its
# checks from that release (`skills/code-review/scripts/checks_release.py`), so
# a later release keeps the spelling.
RELEASE_NUMBER = r"(?:0|[1-9][0-9]*)"
RELEASE = rf"{RELEASE_NUMBER}\.{RELEASE_NUMBER}\.{RELEASE_NUMBER}"
GREW_ENTRY = r"`[^`\r\n]+` [1-9][0-9]*"
FILE_ENTRY = r"`[^`\r\n]+`"
FILES_SAY = (
    "it is one or more paths joined by `, `, each in backticks and spelt from "
    "the repository's top with `/`"
)
RUN_BLOCK = Kind(
    "run",
    {
        RUN: Spec(
            rf"(?P<commit>{COMMIT}) against (?P<base>{COMMIT})",
            ONE,
            "a run is `<tree> against <base commit>`, each a commit's SHA",
        ),
        GREW: Spec(
            rf"past (?P<guide>[1-9][0-9]*): {GREW_ENTRY}(?:, {GREW_ENTRY})*",
            AT_MOST_ONE,
            "it is `past <guide>: ` then one or more entries joined by `, `, "
            "each a path in backticks, a space and its line count, the guide "
            "and each count a whole number in digits",
        ),
        ON_BASE: Spec(rf"{FILE_ENTRY}(?:, {FILE_ENTRY})*", AT_MOST_ONE, FILES_SAY),
        ON_BASE_BY_HAND: Spec(
            rf"{FILE_ENTRY}(?:, {FILE_ENTRY})*", AT_MOST_ONE, FILES_SAY
        ),
        PLUGIN: Spec(
            rf"(?P<version>{RELEASE})",
            AT_MOST_ONE,
            "it is a release's version, three whole numbers in digits joined "
            "by `.`, each `0` or a run of digits that does not open with `0`, "
            "such as `1.2.3`: no `v`, no suffix",
        ),
    },
)

# A closing memo's one kind: a row, or the block that says it holds none. The
# keys stand in this order, and `lib/gaps.py` checks that order, which of them
# a block holds and what the blocks of one memo hold together. A text opens
# with a character that is no white space and is not one placeholder between
# `<` and `>` alone.
MEMO_TEXT = r"(?!<[^<>]*>\s*\Z)\S.*"
MEMO_SAYS = (
    "it is words that open with no white space, and are not a placeholder "
    "between `<` and `>` alone"
)
MEMO_BLOCK = Kind(
    "memo",
    {
        UNVERIFIED: Spec(
            rf"{NONE_ID}|[1-9][0-9]{{0,14}}",
            ONE,
            f"it is a row's number from 1 with no leading zero, or `{NONE_ID}`",
        ),
        ITEM: Spec(MEMO_TEXT, AT_MOST_ONE, MEMO_SAYS),
        ANSWERER: Spec(MEMO_TEXT, AT_MOST_ONE, MEMO_SAYS),
        STATE: Spec(
            rf"{OPEN}|{CLOSED}",
            AT_MOST_ONE,
            f"a state is `{OPEN}` or `{CLOSED}`, written exactly so",
        ),
        CLOSURE: Spec(MEMO_TEXT, AT_MOST_ONE, MEMO_SAYS),
        GROUNDS: Spec(MEMO_TEXT, AT_MOST_ONE, MEMO_SAYS),
    },
)

# The kinds each record holds; within one record, a first key names one kind.
MEMO = (MEMO_BLOCK,)
ROUND_RECORD = (ROUND_BLOCK, FINDING_BLOCK, CLOSE_BLOCK, CONFIRMATION_BLOCK)
INSPECTION = (VERDICT_BLOCK,)
GATE = (RUN_BLOCK,)
CLOSES_FILE = (CLOSES_BLOCK,)

# What each refusal and notice says.
UNCLOSED = (
    "a fence opened here never closes, so every line after it is hidden from the reader"
)
# Every other reader of a record refuses a comment line in this sentence.
COMMENT_LINE = (
    "the line begins with `<!--`, and a record carries no HTML comment: the "
    "check reads one as text, so delete the comment"
)
UNSURE = (
    "the walk cannot place this fence line: a line above it opens an HTML "
    "block, or a fence stands in a list item, a block quote or an indent, so "
    "no `aicd` block from there on is read; write each fence at the start of "
    "its line"
)
EMPTY = "an empty `aicd` block: its first line opens with {openers}"
NO_KIND = (
    "`{line}` opens no `aicd` block this record holds: a block's first line "
    "opens with {openers}"
)
BLANK = (
    "a blank line inside an `aicd` block: its lines are fields, one after "
    "another, and the block is not read past it"
)
NOT_A_FIELD = (
    "`{line}` is no field of a {kind} block, which takes {keys}, each "
    "written `<key>: <value>`"
)
TWICE = "a second `{key}` line: a {kind} block holds one"
SAME = "a second `{key}` line naming `{value}`: a {kind} block names each once"
PLACE = "`{line}` stands after `{other}`: a {kind} block holds {order}, in that order"
ONE_OF = "`{key}` beside `{other}`: a {kind} block holds one of the two"
SHAPE = "`{line}` does not read whole as `{key} <value>`: {says}"
MISSING = "the {kind} block holds no `{key}` line, and it holds one"
NEAR = (
    "not read: `{line}` opens a fence like an `aicd` block and is not one, so "
    "its lines are no fields; an `aicd` block opens with three backticks and "
    "`iadd` or `aicd` alone on the line"
)

Field = collections.namedtuple("Field", "value line match")
# A block's `fields` map each key it holds to its `Field`, and a key the
# kind holds any number of to the list of its `Field`s, in line order.
Block = collections.namedtuple("Block", "kind line end fields")
Read = collections.namedtuple("Read", "blocks refusals notices")


def _listed(words, last="and"):
    quoted = [f"`{w}`" for w in words]
    if len(quoted) < 2:
        return "".join(quoted)
    return f"{', '.join(quoted[:-1])} {last} {quoted[-1]}"


def _key_of(line, keys):
    """The key of KEYS that LINE is written with, or None."""
    return next((k for k in keys if line == k or line.startswith(k + " ")), None)


def _block(lines, first, last, kinds):
    """`(Block, None)` for the block whose opener is FIRST and closer LAST,
    or `(None, (line, why))` at its first refusal."""
    openers = _listed([kind.opener for kind in kinds], "or")
    if last == first + 1:
        return None, (first + 1, EMPTY.format(openers=openers))
    head = lines[first + 1]
    kind = next((k for k in kinds if _key_of(head, [k.opener])), None)
    if kind is None:
        return None, (first + 2, NO_KIND.format(line=head, openers=openers))
    got = {}
    order = list(kind.keys)
    for index in range(first + 1, last):
        line, number = lines[index], index + 1
        if not line.strip():
            return None, (number, BLANK)
        key = _key_of(line, kind.keys)
        if key is None:
            keys = _listed(kind.keys)
            return None, (
                number,
                NOT_A_FIELD.format(line=line, kind=kind.name, keys=keys),
            )
        spec = kind.keys[key]
        if key in got and spec.many != ANY:
            return None, (number, TWICE.format(key=key, kind=kind.name))
        for pair in kind.one_of:
            other = next((k for k in pair if k != key and k in got), None)
            if key in pair and other:
                said = ONE_OF.format(key=key, other=other, kind=kind.name)
                return None, (number, said)
        # A key a block holds any number of stands in its place in the
        # kind's order, so a line of it read after a later key, or a key
        # read after a line of a later one, is refused.
        later = next(
            (
                k
                for k in got
                if order.index(k) > order.index(key)
                and ANY in (spec.many, kind.keys[k].many)
            ),
            None,
        )
        if later:
            said = PLACE.format(
                line=line, other=later, kind=kind.name, order=_listed(order)
            )
            return None, (number, said)
        value = line[len(key) + 1 :]
        match = spec.shape.fullmatch(value)
        if match is None:
            said = SHAPE.format(line=line, key=key, says=spec.says)
            return None, (number, said)
        if spec.many != ANY:
            got[key] = Field(value, number, match)
            continue
        if any(field.value == value for field in got.get(key, ())):
            said = SAME.format(key=key, value=value, kind=kind.name)
            return None, (number, said)
        got.setdefault(key, []).append(Field(value, number, match))
    for key, spec in kind.keys.items():
        if spec.many == ONE and key not in got:
            return None, (first + 1, MISSING.format(kind=kind.name, key=key))
    return Block(kind, first + 1, last + 1, got), None


def read(text, kinds):
    """`Read(blocks, refusals, notices)` of TEXT, a record holding KINDS:
    every block whose lines all parse, in order, and each refusal and notice
    as `(line, why)`, in line order."""
    lines = blocks.gfm_lines(text or "")
    walked = blocks.walk(lines)
    found, refusals, notices = [], [], []
    inside = set()
    for first in sorted(walked.opens):
        last = first + 1
        while last + 1 < len(lines) and (
            walked.kinds[last + 1] == blocks.FENCED and last + 1 not in walked.opens
        ):
            last += 1
        inside.update(range(first, last + 1))
        if lines[first] in OPENERS:
            block, refused = _block(lines, first, last, kinds)
            if block is None:
                refusals.append(refused)
            else:
                found.append(block)
            continue
        words = walked.opens[first].split()
        if words and words[0].casefold() in INFOS:
            notices.append((first + 1, NEAR.format(line=lines[first])))
    refusals.extend((index + 1, UNCLOSED) for index in walked.unclosed)
    for index, line in enumerate(lines):
        if index in inside or index in walked.unclosed:
            continue
        if line.lstrip().startswith(blocks.OPENER):
            refusals.append((index + 1, COMMENT_LINE))
        elif walked.uncertain[index]:
            rest = line[len(blocks.CONTAINER.match(line).group(0)) :]
            if blocks.FENCE_RUN.match(rest):
                refusals.append((index + 1, UNSURE))
    return Read(found, sorted(refusals), notices)


def assemble(pairs, kinds):
    """The text of the block holding PAIRS, `(key, value)` each in order, as
    a record holding KINDS reads it. Raises ValueError with the first
    refusal's sentence where the reader would refuse it."""
    body = [f"{key} {value}" if value else key for key, value in pairs]
    text = "\n".join([OPENER, *body, FENCE]) + "\n"
    refused = read(text, kinds).refusals
    if refused:
        raise ValueError(refused[0][1])
    return text


def verdict_word(block):
    """`cleared`, `withheld` or `undecided` for a verdict block, the first
    word of its `Verdict:` value; None for a block of another kind."""
    said = block.fields.get(INSPECTOR_VERDICT)
    return said.value.split(" ", 1)[0] if said else None
