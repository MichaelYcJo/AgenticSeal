"""The stale-copies look: the places in a work item's records that still hold
the words an edit of one of them replaced.

A work item's records restate one fact in several files, and a fix that
changes the fact in one of them leaves the others for the next round to
find (#1612). Contract rule 19 asks the writer to look for what stood on
the old fact; this look runs that search on the records, and leaves the
judgment of each place to the writer. `hooks/edit-leaves-copies.py` runs it
after an `Edit` call, and states what it reads of the call and how it fails.
`skills/implement/scripts/record_replace.py`, `agentic replace`, runs it
after the replacement it makes itself.

It answers three questions. `located` says which record a path names: the
path is absolute and stands at `<root>/threads/<id>/<file>`, where
`<root>/README.md` opens with a marker of `lib/optin.py#MARKERS`, and
`<file>` ends in `.md`, stands outside `trail/` and is not `inspection.md`,
with no link anywhere from the root down to the file. `read_as` answers the
same, with why where a path names none. `places` says where the replaced
words still stand, and `context` writes the text that names those places.

The records searched are the `.md` files of `<root>/threads/<id>/` outside
`trail/` and other than `inspection.md`, the edited file among them, as they
stand on disk after the edit: `trail/` and `inspection.md` are records of
what a party read and did, and quote what they read.

The words the edit replaced are each span of the old text that differs from
the new, compared word by word, with `AROUND` words on each side; an
insertion's span is the `AROUND` words on each side of the point. The words
on each side come from the edited file as it stands after the edit, around
the first place the new text stands in it, which held the old text before
the edit, so a change at an end of the old text keeps the words beside it. A
word the edit's edge cuts is joined to the string it touches. Where the new
text is empty or does not stand in the file, they come from the old text
alone, so a deletion at an end of the old text can keep no span. Where the
new text also stands earlier in the file, or a `replace_all` edit put it at
several places, they come from its first place, and a span made of another
place's words matches nothing or a place that holds those words. A span is
kept where it holds `MIN_WORDS` words and `MIN_CHARS` characters or more,
the floor #1612 measured its replay of past edits at. A place is a record
whose text, each run of whitespace made one space, holds a kept span, and
its line is the one where the span opens. The text names each place by its
path under the work item's directory and its line, with the words that stand
there, cut after `SHOWN` characters, and says what the writer does with it.
It stays under `LIMIT` characters, the length past which the harness moves a
hook's context to a file behind a preview: the places that do not fit are
counted and not listed.

It reads words, so a copy in other words is not found, and a place that
holds the same words for another fact is named; the text says such a place
stays. A wrong silence costs a copy the next round finds, and a wrong print
costs the writer one look.

A path with a link anywhere from the root down to the file, the root itself,
its `threads/`, the work item's directory and the file among them, names no
record, and a `.md` name in the work item that is a link is no record and is
not read: a link can name a file or a directory outside the repository, or a
device whose read never ends. Two reads stand outside that guard, each the
marker read of `lib/optin.py#marked`, bounded at the marker's length and the
two characters a line end can take, and printed nowhere: the root's
`README.md` where it is itself a link, as every hook and gated command reads
it, and the `README.md` beside a directory named `threads` that stands below
a link on the path, which `read_as` reads on its way up before it meets the
link. The module writes nothing, starts no process and reaches no network.
"""

import difflib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import optin

# The words taken on each side of a changed span, from the edited file
# around `new_string`, or from `old_string` where the file does not place it.
AROUND = 3

# The floor a span is kept at: this many words, and this many characters
# with its words joined by one space.
MIN_WORDS = 6
MIN_CHARS = 30

# The length the context stays under, and the characters of one span shown
# beside its place before the rest is cut.
LIMIT = 10_000
SHOWN = 240

# The directory of a work item that holds what passed between the parties,
# and the inspector's record: neither is read or searched.
TRAIL = "trail"
INSPECTION = "inspection.md"

# The rule the text cites for what the writer does with a place.
RULE = "`skills/agent-contract/SKILL.md` rule 19"

# Why `read_as` reads no record in a path.
NOT_ABSOLUTE = "the path is not absolute"
NO_WORK_ITEM = (
    "it stands in no `threads/<id>/` of a records root whose `README.md` opens "
    "with the marker"
)
ROOT_IS_LINK = "the records root is a link"
NOT_MARKDOWN = "its name does not end in `.md`"
IN_TRAIL = "it stands under the work item's `" + TRAIL + "/`"
IS_INSPECTION = "it is the inspector's `" + INSPECTION + "`"
LINKED = "a link stands on the path from the records root down to it"


def located(path):
    """`(item, rel)` for the absolute PATH of a record the look reads: the
    work item's directory and the record's `/`-joined path under it; None
    where PATH is another file, or has a link anywhere from the root down to
    it. The file itself need not stand."""
    return read_as(path)[0]


def read_as(path):
    """`((item, rel), "")` where `located` answers PATH, and `(None, why)`
    where it does not, `why` being one of the sentences above."""
    if not os.path.isabs(path):
        return None, NOT_ABSOLUTE
    path = os.path.normpath(path)
    rel = []
    here = path
    while True:
        parent = os.path.dirname(here)
        if parent == here:
            return None, NO_WORK_ITEM
        rel.insert(0, os.path.basename(here))
        if os.path.basename(parent) == optin.WORK_ITEMS:
            root = os.path.dirname(parent)
            # A root that is a link is not opened: `optin.marked` reads its
            # `README.md`, which the link can place outside the repository.
            if os.path.islink(root):
                return None, ROOT_IS_LINK
            if optin.marked(root):
                inner = "/".join(rel[1:])
                if not inner:
                    return None, NO_WORK_ITEM
                if not inner.endswith(".md"):
                    return None, NOT_MARKDOWN
                if not _read(inner):
                    return None, IS_INSPECTION if inner == INSPECTION else IN_TRAIL
                item = os.path.join(parent, rel[0])
                return (None, LINKED) if _linked(item, inner) else ((item, inner), "")
        here = parent


def _linked(item, rel):
    """True where a link stands at the `threads/` over ITEM, at ITEM, or at
    any component of the `/`-joined REL under it, the file among them.
    `read_as` has refused a root that is a link, ahead of `optin.marked`,
    which opens the root's `README.md`. This guard answers before the first
    record is opened: `open` follows such a link at the file and at every
    directory over it, and `os.walk` follows the item's directory it starts
    at."""
    parts = rel.split("/")
    on_path = [os.path.dirname(item)]
    on_path += [os.path.join(item, *parts[:n]) for n in range(len(parts) + 1)]
    return any(os.path.islink(p) for p in on_path)


def _read(rel):
    """True where the `/`-joined REL under a work item's directory is a
    record the look reads and searches: outside `TRAIL` and not
    `INSPECTION`."""
    return rel.split("/", 1)[0] != TRAIL and rel != INSPECTION


def records(item):
    """The `/`-joined paths of the `.md` files under ITEM the look
    searches. A link is no record: it can name a file outside the
    repository, or a device whose read never ends."""
    found = []
    for at, _, files in os.walk(item):
        under = os.path.relpath(at, item)
        prefix = "" if under == os.curdir else "/".join(under.split(os.sep)) + "/"
        for name in files:
            if os.path.islink(os.path.join(at, name)):
                continue
            if name.endswith(".md") and _read(prefix + name):
                found.append(prefix + name)
    return found


def _widened(text, old, new):
    """OLD and NEW, each with the `AROUND` words that stand before and
    after NEW's first place in TEXT, the edited file as it stands after the
    edit. A word the edit's edge cuts is joined to the string it touches.
    OLD and NEW as given where NEW is empty or does not stand in TEXT."""
    at = text.find(new) if new else -1
    if at < 0:
        return old, new
    before, after = text[:at], text[at + len(new) :]

    def wrapped(middle):
        head, tail = before.split(), after.split()
        # A string that holds a space where it is joined splits there again
        # in `_spans`, so only a cut word comes out joined.
        if head and not before[-1].isspace():
            middle, head = head[-1] + middle, head[:-1]
        if tail and not after[0].isspace():
            middle, tail = middle + tail[0], tail[1:]
        return " ".join([*head[-AROUND:], middle, *tail[:AROUND]])

    return wrapped(old), wrapped(new)


def _spans(old, new):
    """Each span of OLD's words that the edit to NEW replaced, with
    `AROUND` words on each side, as one space-joined string, where it holds
    `MIN_WORDS` words and `MIN_CHARS` characters or more, in the order they
    stand in OLD."""
    words = old.split()
    matcher = difflib.SequenceMatcher(None, words, new.split(), autojunk=False)
    kept = []
    for tag, start, end, _, _ in matcher.get_opcodes():
        if tag == "equal":
            continue
        span = words[max(0, start - AROUND) : end + AROUND]
        joined = " ".join(span)
        if len(span) >= MIN_WORDS and len(joined) >= MIN_CHARS:
            kept.append(joined)
    return kept


def _holding(item, rels, spans):
    """`(rel, line, span)` for each place in the records RELS under ITEM
    whose text, whitespace collapsed, holds one of SPANS, the line being the
    one where the span opens, each once and in path, line and span order. A
    record that cannot be read as UTF-8 raises."""
    places = []
    for rel in rels:
        with open(os.path.join(item, *rel.split("/")), encoding="utf-8") as f:
            text = f.read()
        # The line each word of the text stands on, in the order the
        # collapsed text holds them.
        lines = []
        for number, line in enumerate(text.split("\n"), 1):
            lines.extend([number] * len(line.split()))
        collapsed = " ".join(text.split())
        for span in spans:
            at = collapsed.find(span)
            while at != -1:
                places.append((rel, lines[collapsed.count(" ", 0, at)], span))
                at = collapsed.find(span, at + 1)
    return sorted(set(places))


def places(item, rel, old, new):
    """`(rel, line, span)` for each place in the records of the work item at
    ITEM that still holds words the edit of the record REL, from OLD to NEW,
    replaced, in path, line and span order. REL is read as it stands after
    the edit, and ITEM and REL are what `located` answered. A record that is
    not there or cannot be read as UTF-8 raises, one that holds no place
    among them."""
    with open(os.path.join(item, *rel.split("/")), encoding="utf-8") as f:
        old, new = _widened(f.read(), old, new)
    return _holding(item, records(item), _spans(old, new))


def context(head, places):
    """The text that opens with the line HEAD and names PLACES to the writer
    of the edit, under `LIMIT` characters."""
    tail = (
        "A place that states the fact this edit changed is rewritten in place, "
        "or cites the record that holds the fact (" + RULE + "). A place that "
        "states another fact in the same words stays as it is."
    )
    listed = []
    # The room the places have: the limit, less the head, the tail, the
    # line that counts what was left and the blank lines between them.
    room = LIMIT - len(head) - len(tail) - 100
    for at, (where, line, span) in enumerate(places):
        shown = span if len(span) <= SHOWN else span[:SHOWN] + " ..."
        entry = "- `" + where + "` line " + str(line) + ': "' + shown + '"'
        if len(entry) + 1 > room:
            listed.append("- and " + str(len(places) - at) + " more places, not listed")
            break
        room -= len(entry) + 1
        listed.append(entry)
    return head + "\n\n" + "\n".join(listed) + "\n\n" + tail
