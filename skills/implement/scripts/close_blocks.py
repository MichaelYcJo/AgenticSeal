#!/usr/bin/env python3
"""agentic close: place the close blocks a writer closes a round's findings
with into the round record, so that no close block is written into it by hand.

  agentic close <round record> <closes file>

`<round record>` is a `trail/rounds/round-N.md`, `<closes file>` a text file
outside the working tree that holds one `aicd` block for each finding the
writer closes. A block opens with `closes: <n>`, `<n>` the number of the
finding's `### <n>. <symptom>` heading, and then holds the close block's
lines: one `verdict:` line (`fixed <commit>`, `rejected` or `deferred
<home>`), at most one `answer:` line and at most one `location:` line, as
`lib/fields.py#CLOSES_BLOCK` spells them. A line outside every block is
prose and decides nothing, except a line that `lib/fields.py#read` refuses
outside every block in every file it reads, as the `refused` entry of
`lib/fields.py`'s docstring lists them, such as a line opening with `<!--`;
each is refused at its line.

For each block the command writes, at the end of the section of the finding
`closes:` names, after the last line of the section that is not blank, a
blank line and the close block: the block's lines in the order `verdict:`,
`answer:`, `location:`, built by `lib/fields.py#assemble`, with no `closes:`
line. Every other line of the record is as it was. It reads the record from
the disk, never from a commit, and makes no commit: the orchestrator commits
the round record as the writer left it.

The record is read through `chain_check.py`'s round reader, the one the pull
request check reads it through, so a finding is open here exactly where the
check holds it open. The command refuses, each refusal on its own stderr
line naming the finding's number, the closes file's line, or the closes file
where it holds no block, and writes nothing:

  - a block or a line outside every block that the grammar refuses, at its
    line of the closes file with the reader's reason;
  - a `closes:` number the record holds no `### <n>.` finding for, and a
    record with no `## Findings` section;
  - a finding the reader does not return as open, with its reason: it is
    closed already, or its section is one the reader refuses;
  - a number that two `### <n>.` headings of the record carry;
  - two blocks that name one finding;
  - a closes file that holds no block.

A fence whose info string is `iadd` or `aicd` and whose line is neither opener
is named on stderr as not read, and decides nothing.

The record is replaced whole, through a file beside it, so a run that stops
leaves the record's old text or its new text, never part of a block.

Exit codes: 0 every block placed, 1 a refusal, 2 a file that cannot be read
or written, or arguments argparse refuses. The record is unchanged at 1 and
at 2.
"""

import argparse
import os
import stat
import sys
import tempfile

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib")

# `lib/sibling.py` loads every other module this command reads. Where it is
# absent, the refusal is its own sentence about itself, spelt here because
# the file that holds the sentence is the one missing.
sys.path.insert(0, LIB)
try:
    import sibling
except ImportError:
    sys.stderr.write(
        "cannot read "
        + os.path.normpath(os.path.join(LIB, "sibling.py"))
        + ", which this command loads. It ships in the plugin beside this "
        "script; a copy of one script taken on its own is not a plugin. "
        "Nothing was read.\n"
    )
    raise SystemExit(2) from None

console = sibling.load("lib/console.py")
FIELDS = sibling.load("lib/fields.py")
BLOCKS = sibling.load("lib/blocks.py")
# The pull request check's reader of a round record.
CHAIN = sibling.load("skills/code-review/scripts/chain_check.py")

NO_BLOCK = "`{closes}` holds no `closes:` block, so nothing was placed"
UNKNOWN = "finding {number}: the record holds no `### {number}.` finding"
NOT_OPEN = "finding {number}: {why}"
CLOSED = (
    "it is closed already (`verdict: {verdict}`), and a finding holds one close block"
)
TWICE = "finding {number}: lines {first} and {second} of `{closes}` both close it"
UNREAD = "the reader returns no such finding"
SAME_HEADING = "its number stands on {count} headings of the record"
CANNOT_READ = "agentic close: {path} could not be read ({why})"
CANNOT_WRITE = "agentic close: {path} could not be written ({why})"
LINE = "{path}:{line}: {why}"
SAYS = "agentic close: {why}"


def _read(path):
    """The text of PATH with its line ends kept, or `(None, why)`."""
    try:
        with open(path, encoding="utf-8", newline="") as handle:
            return handle.read(), ""
    except (OSError, UnicodeDecodeError) as exc:
        return None, str(exc)


def _block_lines(block):
    """The lines of the close block that BLOCK, a closes block, holds, in
    the close block's order, with no `closes:` line."""
    pairs = [
        (key, block.fields[key].value)
        for key in FIELDS.CLOSE_BLOCK.keys
        if key in block.fields
    ]
    return BLOCKS.gfm_lines(FIELDS.assemble(pairs, (FIELDS.CLOSE_BLOCK,)))


def _why_not_read(parsed, first, stop):
    """The reader's reason a finding whose section is the lines FIRST up to
    STOP is not returned: its first error that stands in the section, its
    heading's line among them, or the record's first, or UNREAD."""
    inside = [e for e in parsed.errors if first <= e[1] - 1 < stop]
    errors = inside or parsed.errors
    return errors[0][2] if errors else UNREAD


def place(record_text, rel, closes_text, closes_name):
    """`(new text or None, refusals, notices, placed)`: RECORD_TEXT, the
    record at REL, with the close block of each block of CLOSES_TEXT, the
    closes file CLOSES_NAME, placed in its finding's section, and the number
    of blocks placed; None for the text where a refusal stands. Each refusal
    and notice is one line, without the command's name."""
    refusals, notices = [], []
    read = FIELDS.read(closes_text, FIELDS.CLOSES_FILE)
    for line, why in read.refusals:
        refusals.append(LINE.format(path=closes_name, line=line, why=why))
    for line, why in read.notices:
        notices.append(LINE.format(path=closes_name, line=line, why=why))
    if not read.blocks and not read.refusals:
        refusals.append(NO_BLOCK.format(closes=closes_name))
    parsed = CHAIN.round_read(record_text, rel)
    lines = BLOCKS.gfm_lines(record_text, keepends=True)
    spans = {}
    for first, stop in parsed.spans:
        number = CHAIN.finding_number(lines[first].rstrip("\r\n").strip())
        spans.setdefault(number, []).append((first, stop))
    held = {finding.number: finding for finding in parsed.findings}
    named, inserts = {}, []
    for block in read.blocks:
        field = block.fields[FIELDS.CLOSES]
        number = int(field.value)
        if number in named:
            refusals.append(
                TWICE.format(
                    number=number,
                    first=named[number],
                    second=field.line,
                    closes=closes_name,
                )
            )
            continue
        named[number] = field.line
        if number not in spans:
            refusals.append(UNKNOWN.format(number=number))
            continue
        if len(spans[number]) > 1:
            said = SAME_HEADING.format(count=len(spans[number]))
            refusals.append(NOT_OPEN.format(number=number, why=said))
            continue
        first, stop = spans[number][0]
        finding = held.get(number)
        if finding is None:
            why = _why_not_read(parsed, first, stop)
            refusals.append(NOT_OPEN.format(number=number, why=why))
            continue
        if finding.verdict[0] != CHAIN.OPEN:
            verdict = " ".join(part for part in finding.verdict if part)
            said = CLOSED.format(verdict=verdict)
            refusals.append(NOT_OPEN.format(number=number, why=said))
            continue
        inserts.append((first, stop, _block_lines(block)))
    if refusals:
        return None, refusals, notices, 0
    # From the last section up, so an index above the one being placed is
    # still the one the section was read at.
    for first, stop, block_lines in sorted(inserts, reverse=True):
        # The heading is not blank, so the section holds a last line.
        last = max(i for i in range(first, stop) if lines[i].strip())
        ending = _ending(lines[last])
        lines[last] = lines[last].rstrip("\r\n") + ending
        text = [ending, *(line + ending for line in block_lines)]
        lines[last + 1 : last + 1] = text
    return "".join(lines), [], notices, len(inserts)


def _ending(line):
    """The line end LINE carries, `\\n` where it carries none."""
    stripped = line.rstrip("\r\n")
    return line[len(stripped) :] or "\n"


def _replace(path, text):
    """Replace the file at PATH with TEXT through a file beside it. Raises
    OSError, leaving PATH as it was."""
    mode = stat.S_IMODE(os.stat(path).st_mode)
    handle, staged = tempfile.mkstemp(
        dir=os.path.dirname(os.path.abspath(path)), prefix=".close-", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="") as out:
            out.write(text)
        os.chmod(staged, mode)
        os.replace(staged, path)
    except BaseException:
        if os.path.exists(staged):
            os.remove(staged)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic close",
        description="Place the close blocks of a closes file, one `closes: <n>` "
        "block for each finding, at the end of each finding's section of a "
        "round record. Refuses a second close, a close of a finding that is "
        "not open and a block the grammar refuses, and writes nothing then.",
    )
    parser.add_argument("record", help="the round record, trail/rounds/round-N.md")
    parser.add_argument(
        "closes", help="the closes file: one `closes: <n>` aicd block per finding"
    )
    args = parser.parse_args(argv)
    record, why = _read(args.record)
    if record is None:
        print(CANNOT_READ.format(path=args.record, why=why), file=sys.stderr)
        return 2
    closes, why = _read(args.closes)
    if closes is None:
        print(CANNOT_READ.format(path=args.closes, why=why), file=sys.stderr)
        return 2
    text, refusals, notices, placed = place(record, args.record, closes, args.closes)
    for line in notices:
        print(SAYS.format(why=line), file=sys.stderr)
    if text is None:
        for line in refusals:
            print(SAYS.format(why=line), file=sys.stderr)
        return 1
    try:
        _replace(args.record, text)
    except OSError as exc:
        print(CANNOT_WRITE.format(path=args.record, why=exc), file=sys.stderr)
        return 2
    noun = "close block" if placed == 1 else "close blocks"
    print(f"agentic close: placed {placed} {noun} in {args.record}")
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
