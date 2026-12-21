#!/usr/bin/env python3
"""agentic section: a named section of a Markdown file, or its headings.

  agentic section <file> '<heading>'   each section whose heading line opens
                                       with <heading>
  agentic section <file>               each heading, as `<line number>:<line>`,
                                       numbered by line feeds as `Read` is

Contract rule 24 has an agent open a file at the section its step names, and
a shell form cannot tell a heading from a `## ` line quoted in a fenced block.
A heading is read here by `lib/lines.py`: a line `headings` reads as one and
`live_lines` reads as live, so outside a fenced block and an HTML comment.

<heading> is a heading line's opening text, one to six `#`, a space and its
words. A section runs from its heading's line to the line before the next
heading of the same or fewer `#`, or to the file's end. Each line is written
as the file holds it, line ends included; a byte order mark is not part of
the first line.

Exit: 0 something was asked for and read. 1 no heading opens with the text.
2 nothing is read: <heading> is not `#`s, a space and words, or the file
cannot be read as UTF-8. Each of 1 and 2 is one line on stderr, but an
argument list `argparse` refuses, which prints its usage.
"""

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "lib")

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
reader = sibling.load("lib/lines.py")


def headings(lines):
    """`[(index, line)]` for each heading of LINES, a file's lines without
    their ends, outside a fenced block and an HTML comment."""
    live = [begins for _line, begins in reader.live_lines(lines)]
    return [(i, line) for i, line in reader.headings(lines) if live[i]]


def asked(heading):
    """Whether HEADING is the opening text of a heading line: one line of one
    to six `#`, a space and words, unindented."""
    level = reader.heading_level(heading)
    return (
        level is not None
        and heading == heading.lstrip()
        and heading[level : level + 1] == " "
        and bool(heading[level:].strip())
        and reader.gfm_lines(heading) == [heading]
    )


def spans(lines, heading):
    """`[(first, past)]`, the indices of each section of LINES whose heading
    line opens with HEADING."""
    found = headings(lines)
    out = []
    for at, (first, line) in enumerate(found):
        if not line.lstrip(" ").startswith(heading):
            continue
        level = reader.heading_level(line)
        past = next(
            (i for i, other in found[at + 1 :] if reader.heading_level(other) <= level),
            len(lines),
        )
        out.append((first, past))
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="agentic section",
        description="Print a Markdown file's section from its heading to the "
        "next heading of the same or a higher level, or with no heading each "
        "heading as <line number>:<line>. No line of a fenced block or an HTML "
        "comment is read as a heading.",
    )
    parser.add_argument("file", help="the Markdown file")
    parser.add_argument(
        "heading",
        nargs="?",
        help="the opening text of a heading line, such as '## What is wrong'",
    )
    args = parser.parse_args(argv)
    if args.heading is not None and not asked(args.heading):
        print(
            f"agentic section: {args.heading!r} is not one to six `#`, a space "
            "and a heading's words",
            file=sys.stderr,
        )
        return 2
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as handle:
            text = handle.read()
    except (OSError, UnicodeDecodeError) as exc:
        print(
            f"agentic section: {args.file} could not be read as UTF-8 ({exc})",
            file=sys.stderr,
        )
        return 2
    held = reader.gfm_lines(text, keepends=True)
    lines = reader.gfm_lines(text)
    if args.heading is None:
        # A line's number is the one `Read` and `git grep -n` give it, which
        # end a line at a line feed alone, so a lone CR moves no number.
        number, at = 1, 0
        for i, line in headings(lines):
            number += sum(piece.count("\n") for piece in held[at:i])
            at = i
            print(f"{number}:{line}")
        return 0
    found = spans(lines, args.heading)
    if not found:
        print(
            f"agentic section: no heading of {args.file} opens with `{args.heading}`",
            file=sys.stderr,
        )
        return 1
    # Bytes, so that no console translates a line end the file holds.
    sys.stdout.flush()
    for first, past in found:
        sys.stdout.buffer.write("".join(held[first:past]).encode("utf-8"))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    console.to_utf8()
    sys.exit(main())
