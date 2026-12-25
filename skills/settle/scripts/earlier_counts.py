#!/usr/bin/env python3
"""earlier_counts — the judgments earlier settles removed, counted by document.

`settle.py` loads this module through `lib/sibling.py` for the section of its
dry run that counts the rows of the removed plans (#2159). The rows themselves
are tens of kilobytes on a repository that has settled a few releases, so the
section prints one line for each document judged against, and
`--earlier-rows` prints the rows: those of the documents a person names, or
every row with no value.

**A document is read out of a cell by its spelling, never by its words.** It
is a backticked span of the `Judged against` cell with no white space whose
path ends in `.md` once a part from `#`, `::` or `:<line>` on is dropped. A
cell that says `contract rule 22` or `the same` names none, and its rows are
counted on the line `no document named`. No document is matched to another, so
a rule that moved to another file stands on two lines.

The module starts no `git` and reads no file: `settle.py` hands it what it
read from the history.
"""

import re

# What a line says in place of a path, and of a release.
NO_DOCUMENT = "no document named"
NO_RELEASE = "no release tag"
# One code span; white space in it is what `documents` leaves out.
SPAN_RE = re.compile(r"`([^`]*)`")
# Where the part of a span that points inside its file begins.
INSIDE_RE = re.compile(r"#|::|:\d")


def documents(cell):
    """The documents CELL names, each once, in the order first named."""
    found = []
    for span in SPAN_RE.findall(cell):
        if any(c.isspace() for c in span):
            continue
        path = INSIDE_RE.split(span, maxsplit=1)[0]
        if path.endswith(".md"):
            found.append(path)
    return list(dict.fromkeys(found))


def _version(tag):
    """A `vX.Y.Z` TAG as numbers, so that `v0.10.0` is newer than `v0.9.0`."""
    return tuple(int(n) for n in tag[1:].split("."))


def count_lines(counted):
    """One line for each document COUNTED names, `[(cell, tag, rows)]`: ROWS
    rows of one cell from plans the release TAG holds, TAG being None where no
    `vX.Y.Z` tag holds them.

    A line is `<path>  <total> rows: <release> <count>, ...`, the releases
    newest first and `no release tag` last. The documents run from the one
    with the most releases to the one with the fewest, `no release tag` being
    none, then by total from high to low, then by path. The rows whose cell
    names no document stand on one last line."""
    held = {}
    for cell, tag, rows in counted:
        for path in documents(cell) or [None]:
            releases = held.setdefault(path, {})
            releases[tag] = releases.get(tag, 0) + rows

    def rank(path):
        releases = held[path]
        return (
            path is None,
            -len([tag for tag in releases if tag is not None]),
            -sum(releases.values()),
            path or "",
        )

    lines = []
    for path in sorted(held, key=rank):
        releases = held[path]
        total = sum(releases.values())
        newest = sorted(
            (tag for tag in releases if tag is not None), key=_version, reverse=True
        )
        parts = [f"{tag} {releases[tag]}" for tag in newest]
        if None in releases:
            parts.append(f"{NO_RELEASE} {releases[None]}")
        noun = "row" if total == 1 else "rows"
        lines.append(f"{path or NO_DOCUMENT}  {total} {noun}: {', '.join(parts)}")
    return lines


def named(groups, wanted):
    """`(kept, missed)` for GROUPS, `[(cell, members)]`, and WANTED, the values
    `--earlier-rows` was given, None standing for the flag with no value.

    KEPT is every group where None is among WANTED, and otherwise each group
    whose cell names one of the values, once, in GROUPS' order. MISSED is
    each value, once, that no cell of GROUPS names."""
    values = list(dict.fromkeys(v for v in wanted if v is not None))
    spelt = {cell: documents(cell) for cell, _members in groups}
    missed = [v for v in values if not any(v in paths for paths in spelt.values())]
    if None in wanted:
        return list(groups), missed
    return [g for g in groups if set(values) & set(spelt[g[0]])], missed
