"""The readings a release's pull requests carry, gathered for the release note.

A run's reading, `agentic cost --post`'s comment, stands on the work item's
pull request (`skills/verify/orchestration.md` *Measure the run, and feed the
flow log*). The note of the release that merged the pull request gathers it,
so a reading reaches the person who reads the release and no issue is kept
open to hold it (#1546). `publish_release_note.py` asks `gather` of the
pull requests its range merged and `place` for the block the note ends with:

  - **A comment is a reading when its first line is `MARK`**, the line
    `skills/verify/scripts/session_cost.py#READING_MARK` writes first in
    every body it posts, with trailing whitespace removed, and in no other
    case. This reads the mark and no wording, so a reading whose work item no
    transcript names, and which carries no `# <file name>.jsonl` line, is
    gathered too.
  - **Only an author who is `OWNER`, `MEMBER` or `COLLABORATOR` is
    gathered.** Anyone can comment on a public pull request, and the
    workflow would put their text in the release note. A mark from any other
    author is left out, and the job log names it with its pull request.
  - **The comments of one pull request are read with `gh api --paginate`**,
    one call each, under the `pull-requests: read` scope
    `.github/workflows/publish-release.yml` grants. A pull request whose
    comments cannot be read is named in a line after the block, and the
    publish job's exit is what it would be without the readings: a note
    that is published and misses a block is fixable in one edit, and a failed
    job at the tag is a release that stops after `main` moved.
  - **A reading is written as text, inside a quote.** Each line after the
    first, a line as GitHub ends one at `\\n`, `\\r\\n` or a lone `\\r`, is
    quoted, so GitHub closes a fence the reading leaves open where the
    quote ends, and each `<` in it that no backslash escapes becomes
    `&lt;`, inside code as well, so a tag a reading quotes opens or closes
    no fold of the note. Nothing reads the reading's Markdown. The first
    line, the mark, is an HTML comment that draws nothing, and stays as it
    is.
  - **A note past GitHub's limit on a release body carries each reading as
    its link alone.** The limit is 125,000 characters, and the readings stop
    `MARK_ROOM` short of it, because the mark job replaces the note's header
    with a longer one after publication. The links stay in the fold, so a
    reader opens the comment, and no reading is cut short or dropped without
    a word. Where the links alone would still pass the
    limit, the release's create call fails with GitHub's own answer: a
    release of that many pull requests is not one this module holds.

The block is the note's last, after the changelog fold: a fold whose summary
counts the readings, and for each one a link to its comment followed by its
body, by pull request number and then by comment time; or one line where none
stands; and a line after it for the pull requests that could not be read.

Environment: none of its own; `gather` reads through `lib/gitcmd.py#gh`, which
uses the `GH_TOKEN` the workflow sets.
"""

import json
import os
import re
import sys
from typing import NamedTuple

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import sibling  # noqa: E402

gitcmd = sibling.load("lib/gitcmd.py")
gfm_lines = sibling.load("lib/blocks.py").gfm_lines
session_cost = sibling.load("skills/verify/scripts/session_cost.py")

# The line a reading opens with, written by the command that posts it.
MARK = session_cost.READING_MARK

# The associations whose comment is gathered: the repository's owner, a
# member of its organisation and a collaborator it named.
TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")

# GitHub's limit on the length of a release's body, in characters.
BODY_LIMIT = 125_000

# What the mark job adds to the note after publication, in characters:
# `release_mark.py` replaces the header with `publish_release_note.py#
# marked_header`, which holds one badge `<img>` per result row and the mark's
# image. The readings stop this far short of `BODY_LIMIT`, so that edit of a
# note at the edge still fits. The longest header the mark writes, with the
# image on, a 40-character commit, two branches, counts of three thousand
# and a repository name of 140 characters, is about 2,000 characters longer
# than the header it replaces (`tests/github/test_release_readings.py`
# measures it). The value is twice that, which leaves room for more branches.
MARK_ROOM = 4_000

SUMMARY = "📏 Readings — what each work item's run cost ({count})"
NO_READING = "📏 No pull request of this release carries a reading."
UNREAD = "📏 The comments of {named} could not be read, so a reading there is not in this note."
NO_PULLS = (
    "📏 The pull requests of this release could not be read, so no reading "
    "was gathered."
)

# A backslash and the character it escapes, or a `<`.
LT = re.compile(r"\\.|<", re.S)


class Reading(NamedTuple):
    """One comment that is a reading: the pull request it stands on, the link
    to the comment, its time, and its body."""

    number: int
    url: str
    created: str
    body: str


class Gathered(NamedTuple):
    """What `gather` found: the readings in note order, the numbers of the
    pull requests whose comments could not be read, and whether the pull
    requests themselves could not be (`pulls` was None)."""

    readings: list
    unread: list
    no_pulls: bool


def is_reading(comment):
    """Whether COMMENT, one element of the comments API's page, opens with
    `MARK` on its first line, trailing whitespace removed."""
    body = comment.get("body")
    if not isinstance(body, str):
        return False
    lines = gfm_lines(body)
    return bool(lines) and lines[0].rstrip() == MARK


def comments(repo, number):
    """`(comments, None)`: every comment on pull request NUMBER, every page,
    as the issues endpoint lists them, or `(None, why)` where they could not
    be read.

    `gh api --paginate` writes each page's JSON array after the last one
    rather than one merged array, so the arrays are decoded one after
    another."""
    try:
        out = gitcmd.gh("api", "--paginate", f"repos/{repo}/issues/{number}/comments")
    except gitcmd.Unrun as unrun:
        return None, unrun.line
    if out.returncode:
        return None, out.stderr.strip() or f"exit {out.returncode}"
    decoder, text, at, found = json.JSONDecoder(), out.stdout or "", 0, []
    while True:
        while at < len(text) and text[at].isspace():
            at += 1
        if at >= len(text):
            return found, None
        try:
            page, at = decoder.raw_decode(text, at)
        except ValueError as exc:
            return None, f"a page is not the JSON it asked for: {exc}"
        if not isinstance(page, list):
            return None, "a page is not a list of comments"
        found += [c for c in page if isinstance(c, dict)]


def gather(repo, pulls):
    """The readings of PULLS, the pull requests `merged_pulls` returned, or
    None where it could not read them.

    Each pull request is asked once, in number order. A comment that opens
    with the mark and whose author is not trusted is named in the job log
    and left out. The result is `Gathered`, its readings by pull request
    number and then by the comment's time."""
    if pulls is None:
        return Gathered([], [], True)
    readings, unread = [], []
    for number in sorted(p["number"] for p in pulls):
        found, why = comments(repo, number)
        if found is None:
            print(f"the comments of #{number} could not be read: {why}")
            unread.append(number)
            continue
        for comment in found:
            if not is_reading(comment):
                continue
            who = comment.get("author_association")
            url = comment.get("html_url")
            if who not in TRUSTED:
                print(
                    f"a comment of #{number} opens with {MARK} and is left "
                    f"out of the note: its author_association is {who!r}, "
                    f"not one of {', '.join(TRUSTED)}"
                    + (f" ({url})" if isinstance(url, str) else "")
                )
                continue
            readings.append(
                Reading(
                    number,
                    url
                    if isinstance(url, str)
                    else f"https://github.com/{repo}/pull/{number}",
                    str(comment.get("created_at") or ""),
                    comment["body"],
                )
            )
    readings.sort(key=lambda r: (r.number, r.created))
    return Gathered(readings, unread, False)


def as_text(body):
    """BODY written as text: each line after the first is quoted, and each
    `<` in it that no backslash escapes is `&lt;`; the first line, the mark,
    is left as it is, and a body of the mark alone is the mark.

    A line is one as GitHub reads it, ended by `\\n`, `\\r\\n` or a lone `\\r`
    (`gfm_lines`), and keeps its own ending. Nothing here reads a fence or a
    code span, since a reading of Markdown that differs from GitHub's lets a
    tag through or a fence run on. A `<` written `&lt;` opens no tag
    anywhere, and shows as `&lt;` inside code. The quote is a container:
    GitHub closes a fence or any other block the reading leaves open where
    the quote ends, at the blank line `fold` writes after the reading, so
    nothing the reading holds runs over the fold's close or the readings
    after it."""
    lines = gfm_lines(body, keepends=True)
    if not lines:
        return body
    quoted = []
    for line in lines[1:]:
        bare = line.rstrip("\r\n")
        text = LT.sub(lambda m: "&lt;" if m[0] == "<" else m[0], bare)
        quoted.append(("> " + text if text.strip() else ">") + line[len(bare) :])
    return lines[0] + "".join(quoted)


def link(reading):
    return f"[#{reading.number}]({reading.url})"


def fold(readings, whole):
    """The fold: `<details>`, its summary with the count, then each reading,
    a link to its comment and, where WHOLE, its body."""
    parts = [
        "<details>",
        f"<summary>{SUMMARY.format(count=len(readings))}</summary>",
        "",
    ]
    for reading in readings:
        if whole:
            parts += [link(reading), "", as_text(reading.body.strip()), ""]
        else:
            parts += [f"- {link(reading)}"]
    if not whole:
        parts += [""]
    parts += ["</details>"]
    return "\n".join(parts)


def block(found, room=None):
    """The note's readings block for FOUND.

    Where readings stand, the fold; where none stands, one line. A line
    follows for the pull requests whose comments could not be read, and for
    pull requests that could not be read at all. Where ROOM, the characters
    left in the release's body, is given and the whole block is longer, each
    reading is its link alone."""

    def compose(whole):
        parts = [fold(found.readings, whole) if found.readings else NO_READING]
        if found.no_pulls:
            parts.append(NO_PULLS)
        if found.unread:
            named = ", ".join(f"#{n}" for n in found.unread)
            parts.append(UNREAD.format(named=named))
        return "\n\n".join(parts)

    text = compose(True)
    if room is not None and len(text) > room and found.readings:
        text = compose(False)
    return text


def place(body, found):
    """BODY, the note without its readings, and the block after it: the
    readings block is the note's last block, and it leaves `MARK_ROOM` of
    the limit for the mark's header."""
    separator = "\n\n"
    room = BODY_LIMIT - MARK_ROOM - len(body) - len(separator)
    return body + separator + block(found, room)
