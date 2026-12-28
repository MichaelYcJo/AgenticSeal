"""Release hygiene beyond "the changelog mentions the version".

That one is bound in `test_chain_hooks_hardening.py`. These are the two other
ways a release goes wrong inside the tree: a version number written into a
file that outlives it, and a supported-Python floor that three files state
differently.
"""

import json
import os
import re
import subprocess
import sys

import pytest
from conftest import (
    ROOT,
    build_tracked_tree,
    git_listing,
    load_lib_module,
    on_disk,
    section,
)
from workflows import load, stopped

# No TARGET: its cases sweep every file the plugin loads for a version timer, and hold the release rules across the update skill, the workflows, the release documents and the records root.


def read_text(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def version(root=ROOT):
    with open(
        os.path.join(root, ".claude-plugin", "plugin.json"), encoding="utf-8"
    ) as f:
        return json.load(f)["version"]


def tracked(*prefixes, root=ROOT):
    """`(the files on disk under `prefixes`, the paths that are not)`.

    `root` is keyword-only so the prefixes keep the call shape they had, and
    it exists so a case can build a repository with a tracked-and-deleted file
    and watch the guard work; `conftest.on_disk` carries why the second half
    is returned rather than dropped.
    """
    out = git_listing(root, "ls-files", *prefixes)
    listed = [rel for rel in out if not rel.endswith((".gif", ".png", ".jpg"))]
    return on_disk(root, listed)


LOADED = (
    "skills",
    "agents",
    "docs",
    "templates",
    "README.md",
    "README.ko.md",
    "CONTRIBUTING.md",
)

# A version-shaped token, with the optional `v` prefix the substring test this
# replaced caught for free. `(?!\.\d)` keeps `2.0.1.5` from reading as a
# release of this plugin, and it is the ONLY trailing guard: a single
# `(?![\w.])` swallowed a version at the END OF A SENTENCE — `right for
# 0.8.3.` answered no offender, where the substring check this replaced caught
# it (review round 1).
#
# There was a `(?!\w)` beside it, added for `v1.2.30`, and it is gone. `\d+`
# is greedy, so `v1.2.30` matches whole with or without it — measured — and
# its only remaining effect was to hide a LETTER-suffixed prerelease:
# `0.9.0rc1`, `0.9.0b1`, `0.9.0_final` all answered no offender while
# `0.9.0-rc1` was refused, so the rule turned on punctuation rather than on
# meaning. **A prerelease of a version that has not shipped is a timer**, in
# both spellings, which is what the substring check said and what the owner
# decided when the same lookahead produced a finding in three consecutive
# passes (review round 2).
#
# The LEADING `(?<![\w.])` is two guards written as one class, and each does a
# different job. Neither had an argument written down until #204, and the case
# that pins `x0.9.0` as allowed explained what the guard does rather than why
# such a token is not a timer.
#
# `\w` — a preceding word character makes the token part of a DIFFERENT
# identifier rather than another spelling of this one. `py3.13.9` names
# CPython, and no release of agentic makes that number wrong. That is the
# asymmetry with the trailing side, where `rc1` is a prerelease of the SAME
# version and so is a timer: what precedes a version renames it, what follows
# it qualifies it.
#
# `.` — a preceding dot makes the match the TAIL of a longer dotted number.
# `1.9.9.9` is a build number rather than a release of anything, and without
# this half its tail `9.9.9` is refused as a version the line never named. The
# trailing `(?!\.\d)` catches such a number read from the front; this catches
# the same number read from the middle, and neither covers the other.
#
# **Neither argument reaches an uppercase `V`**, which is a version PREFIX and
# not a preceding word: `V0.9.0` is this plugin's own number in another
# spelling, and it was invisible wherever it was written (#204). So the prefix
# is `[vV]?` and both lookarounds are left exactly as they are — narrowing one
# for a single shape is what took another shape with it in round 1.
VERSION_TOKEN = re.compile(r"(?<![\w.])[vV]?(\d+\.\d+\.\d+)(?!\.\d)")

# The value the repository already tells an author to write where a real
# version would be wrong. `docs/releasing/release-checklist.md` *What a
# release pull request is held to* is where that decision was made and where
# the reason for it sits; the check's own message points a reader there rather
# than restating it.
#
# It is exempt in EVERY loaded file rather than at one coordinate, because the
# whole point of an illustrative value is that the next author may write it
# anywhere. `VERSIONS_OF_ANOTHER_PRODUCT` below is pinned to its file for the
# opposite reason: that one is a fact about one comment.
ILLUSTRATIVE_VERSION = "1.2.3"

RECORDS_OF_A_MOMENT = (
    # A trailing slash is a PREFIX, not a path. `docs/experiments/` holds
    # dated records of what was measured on a particular day, on a particular
    # build of a particular tool — the file name carries the date. Rewriting
    # the version an experiment ran against would falsify the record, and
    # every future file of the directory has the same argument. That is what makes a
    # prefix defensible here where `docs/releasing/issues-and-milestones.md` — a
    # standing document edited every release — is not (#179).
    "docs/experiments/",
)

# A version that belongs to somebody else's product is above this plugin's
# running version by accident of arithmetic, and it is not a timer: no release
# of agentic makes it wrong. Pinned to the file it is written in, so the
# exemption stays a fact about one comment rather than a hole the token can
# walk through anywhere.
VERSIONS_OF_ANOTHER_PRODUCT = {
    # The policy states which gits a git-side decision was measured to hold
    # on, and that is the class the `agentic.py` row for `2.50.1` and the
    # `gate_base.py` row below name: a property read off an unnamed git is
    # not a measurement.
    ("skills/implement/scripts/agentic.py", "4.4.17"): (
        "the zip specification's, APPNOTE's section number that `unsafe`'s "
        "docstring cites for a zip's `/`-separated names. It is no version, "
        "and no release of agentic makes the number wrong"
    ),
    ("skills/implement/scripts/agentic.py", "2.50.1"): (
        "git's, named in `remote_url`'s docstring as the build whose exit "
        "codes were measured. An exit code read off an unnamed git is not a "
        "measurement, and no release of agentic makes the number wrong (#111)"
    ),
    ("skills/verify/scripts/gate_base.py", "2.54.0"): (
        "git's, named in `names_a_branch`'s docstring as the build on which "
        "`--branch` was measured to EXPAND `@{-N}` and then check what it "
        "expanded to. A property read off an unnamed git is not a "
        "measurement, and this one is the grounds for a guard a reader can "
        "otherwise only take on trust (#461). The class is *a loaded file "
        "naming the tool build a measurement was taken on*, and the "
        "exemption is keyed on (file, token) so the number gets through "
        "nowhere else"
    ),
    ("skills/code-review/scripts/pr_wait.py", "2.92.0"): (
        "gh's, named in the module docstring as the tag of `cli/cli` whose "
        "`pkg/cmd/pr/checks/aggregate.go` puts `CANCELLED` in the `cancel` "
        "bucket, the grounds for reading a cancelled check as not passed. The "
        "class is the `gate_base.py` row's: a loaded file naming the tool "
        "build a reading was taken on, and no release of agentic makes "
        "the number wrong"
    ),
    ("skills/code-review/scripts/pr_merge.py", "2.92.0"): (
        "gh's, named in the module docstring as the tag of `cli/cli` whose "
        "`pkg/cmd/pr/merge/merge.go` deletes neither branch without "
        "`--delete-branch` and asks nothing where `--squash` is given, the "
        "grounds for the flags the merge call passes. The class is the "
        "`pr_wait.py` row's: a loaded file naming the tool build a reading was "
        "taken on, and no release of agentic makes the number wrong"
    ),
    # A pytest build and a pytest-xdist build had rows here, keyed on
    # `broad_gate.py`, for the comments over the JUnit report and the
    # collection-only proof. #825 retired both, and the recorder that replaced
    # them names its builds by two components, so no token is left for a row
    # to name; a row naming none would let the number back into the gate
    # unexamined.
    ("skills/verify/scripts/payload_meter.py", "2.1.318"): (
        "Claude Code's, named in `imports_of`'s docstring as the build whose "
        "import reader was read for #1185, the source of each shape the meter "
        "names as one it does not model. No release of agentic makes the "
        "number wrong"
    ),
    ("skills/verify/scripts/stamp.py", "2.1.287"): (
        "Claude Code's, named above `MESSAGE_LIMIT` as the build on which the "
        "harness's 10,000-unit limit on a hook's `systemMessage` was measured "
        "(#717). The class is the git rows' above, a loaded file naming the "
        "tool build a measurement was taken on: the limit is the harness's to "
        "move, and the comment says the same probe at two sizes is the whole "
        "re-measurement; no release of agentic makes the number wrong"
    ),
    ("docs/running/the-agent-set.md", "2.1.358"): (
        "Claude Code's, named in the grounds of contract rule 25 as the latest "
        "build whose agents' cache lifetime was measured (#2192). The class is "
        "the `stamp.py` row's: a loaded file naming the tool build a "
        "measurement was taken on, and no release of agentic makes the number "
        "wrong"
    ),
    ("docs/running/the-run.md", "2.1.340"): (
        "Claude Code's, named in *The handoff* as the build on which print "
        "mode was measured to stop a background agent ten minutes after the "
        "last turn (#1927), which the settle of 0.55.0 to 0.60.0 wrote there. "
        "The class is the `stamp.py` row's: a loaded file naming the tool "
        "build a measurement was taken on, and no release of agentic makes "
        "the number wrong"
    ),
}


def as_release(token):
    """`v0.9.0` and `0.9.0` alike -> `(0, 9, 0)`, which compares."""
    return tuple(int(n) for n in token.lstrip("v").split("."))


# A `/` entry covers only files whose OWN NAME carries the date its argument
# rests on. `docs/experiments/README.md` is the conventions for writing a
# record — a standing document edited whenever they change — and rewriting a
# version in it falsifies no measurement. Without this, the prefix is the one
# entry a document can join by choosing its own path (review round 1).
#
# Read from the basename rather than from anywhere in the path, because a
# dated DIRECTORY would otherwise exempt every undated file inside it —
# `docs/experiments/2026-09-03-run/README.md` is the same standing document
# one level down, joining by where it sits.
DATED_RECORD = re.compile(r"^\d{4}-\d{2}-\d{2}-")


def is_a_record_of_a_moment(rel):
    """Exact paths and, where an entry ends in `/`, every DATED file beneath
    it.

    Every entry is considered, never only the first that matches: an exact
    path written below the prefix that contains it has to keep working, and
    an early return made the list order-dependent (review round 2).
    """
    basename = rel.rsplit("/", 1)[-1]
    return any(
        rel == entry
        or (
            entry.endswith("/")
            and rel.startswith(entry)
            and DATED_RECORD.match(basename)
        )
        for entry in RECORDS_OF_A_MOMENT
    )


def shipped_tags(root=ROOT):
    """Every version `root` has a `v*` tag for, bare.

    A tag exists only once the release reached `main`, which is what makes it
    the one truthful source for *shipped* — the last pull request into
    `release/next` bumps the running version before the release ships, and
    the version being cut is the timer the rule exists to catch. A tag that
    is not version-shaped is not a release and is dropped.
    """
    return {
        tag[1:]
        for tag in git_listing(root, "tag", "--list", "v*")
        if re.fullmatch(r"v\d+\.\d+\.\d+", tag)
    }


def timers_in(rel, text, running, shipped=frozenset()):
    """Every version-shaped token in `text` at or above `running`, less the
    ones `shipped` names.

    Answers `(line number, token)` pairs. Below `running` is history and is
    kept: `docs/releasing/issues-and-milestones.md` says in so many words that *the
    branch `release/v0.3.0` shipped as 0.2.0*, and a rule that cannot state
    that fact is refusing history rather than catching a timer. That case is
    what decides against widening to every version this repository has ever
    shipped (#179's second candidate).

    A tagged version is history by the same argument, one number higher
    (#363): `plugin.json` is bumped in the last pull request into
    `release/next` before a release is cut, so from that release's merge
    until the next release's bump the running version is one that has
    already shipped, and the documents shipping with it could not name it.
    `shipped` is the set of tagged versions of the root being swept — never
    derived from anything the bump's own commit writes.
    """
    if is_a_record_of_a_moment(rel):
        return []
    ceiling = as_release(running)
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        for match in VERSION_TOKEN.finditer(line):
            bare = match.group(1)
            if bare == ILLUSTRATIVE_VERSION or bare in shipped:
                continue
            # Either spelling. The refusal prints `match.group(0)` — `v4.4.17`,
            # not `4.4.17` — and tells the author to declare what it printed,
            # so a lookup on the bare token alone is a route nobody can take
            # (review round 2).
            if (rel, bare) in VERSIONS_OF_ANOTHER_PRODUCT or (
                rel,
                match.group(0),
            ) in VERSIONS_OF_ANOTHER_PRODUCT:
                continue
            if as_release(bare) >= ceiling:
                found.append((number, match.group(0)))
    return found


def what_to_write_instead():
    """The routes out of a refusal, as the failure message states them.

    #179's *Done when* makes this text a deliverable: the reason a real
    version may not be written has to reach the next author writing one, and
    the check's own message is where they will be standing. It is a function
    so a case can read the very words a person sees, rather than a copy of
    them that can drift.
    """
    return (
        f"Write the illustrative {ILLUSTRATIVE_VERSION} instead, and say "
        "beside it why the number is not real — "
        "`docs/releasing/release-checklist.md` *What a release pull request is held to* "
        "names the exemption and says why it holds. If the number belongs to "
        "another product, declare it in "
        "`VERSIONS_OF_ANOTHER_PRODUCT` with the product it names. If the "
        "file's whole job is to name a moment, it belongs in "
        "`RECORDS_OF_A_MOMENT` with the argument `CONTRIBUTING.md` *What a "
        "change to a gate must carry* asks for. A version BELOW the running "
        "one, or one this repository has TAGGED, is history and is already "
        "allowed — nothing needs doing to it. "
        "And if the number is not a release at all — a date written with "
        "dots, say — there is no exemption for it and none is wanted: write "
        "it in a form that is not version-shaped. This repository writes a "
        "date as 2026-09-03, with dashes, which this check does not read."
    )


def refusal(running, offenders):
    """The whole text the check prints, so a case can read what it prints.

    Extracted for the same reason `what_to_write_instead` was: with the
    message inline in the `assert`, an edit that stops calling the builder
    leaves every case green — measured, review round 2.
    """
    return (
        f"a loaded file names a version at or above the running {running}. "
        "Such a line is right for exactly one release and a timer before it: "
        "it goes red in the commit that moves the version to it, the last "
        "pull request into `release/next` before that version's release is "
        "cut, whose own change did not write the line.\n  "
        + "\n  ".join(offenders)
        + "\n\n"
        + what_to_write_instead()
    )


def test_the_message_has_a_route_for_every_token_the_check_refuses():
    """The message is a deliverable, and a refusal with no route is a wall.

    `timers_in` reads any `\\d+.\\d+.\\d+`, which is wider than "a release of
    this plugin" — and deliberately so, because narrowing the regex to
    exclude a shape is how round 1's finding 1 happened. So the message
    carries the routes instead, and every kind of token it can refuse needs
    one it can actually take.

    Three of the four shapes had a route already. A DATE written with dots
    did not: it is not a release of anything, so no exemption fits it and
    none should be added — this repository writes dates with dashes, which
    the check does not read at all.

    **What this case pins of the printed text is the routes and their
    attachment**, and nothing else. The last assertion reads `refusal`, which
    is what the check actually prints, so an edit detaching the routes from it
    goes red — that mutation used to leave every case here green (review round
    2, finding 7). The routes are one of the six leaves `ast.parse` gives for
    the expression `refusal` returns; the other five are read whole by
    `test_the_refusal_prints_every_piece_it_builds` below, which is where that
    count is taken.

    This paragraph used to say, as a measured fact, that what was still
    unpinned was ONLY `assert not offenders, refusal(running, offenders)`.
    Three mutations disprove it: deleting the offender join, deleting the
    `{running}` interpolation and deleting the timer paragraph each left this
    module at 30 passed (#203). The sentence this one replaced made the same
    mistake a round earlier — it used its own residual as grounds for leaving
    the whole message inline — which is how the real gap stayed open twice.
    **A residual is the survivor of the mutations that were actually run,
    never a limit**: what is absent from a measured list is unmeasured.
    """
    routes = what_to_write_instead()
    assert ILLUSTRATIVE_VERSION in routes, "no route for this repository's own version"
    assert "VERSIONS_OF_ANOTHER_PRODUCT" in routes, (
        "no route for a version belonging to another product — the shape "
        f"`3.13.9` has, and the one {sorted(VERSIONS_OF_ANOTHER_PRODUCT)} is"
    )
    assert "RECORDS_OF_A_MOMENT" in routes, "no route for a record of a moment"
    # Contract rule 14: the two places the routes send a reader, by the
    # heading or the paragraph's bold lead a reader finds them under.
    assert (
        "`docs/releasing/release-checklist.md` *What a release pull request is held to*"
    ) in routes, routes
    assert "`CONTRIBUTING.md` *What a change to a gate must carry*" in routes, routes
    assert "BELOW" in routes, "the message does not say history is already allowed"
    assert "TAGGED" in routes, (
        "the message does not say a tagged version is history too (#363), so "
        "an author refused on the version that just shipped is sent to an "
        "exemption none of which is a truthful home for it"
    )
    # The date. Refused as `(2026, 9, 3)`, and no exemption fits it.
    assert "date" in routes, (
        "the message offers no route for a token that is not a release at "
        "all — `2026.09.03` reads as a version and none of the exemptions "
        "above is a truthful home for it"
    )
    assert routes in refusal("0.8.3", ["docs/x.md:1 names 0.9.0"]), (
        "the refusal no longer carries the routes — the text a person sees "
        "and the text this case reads have come apart"
    )


def test_the_refusal_prints_every_piece_it_builds():
    """Six elements, taken from `refusal`'s syntax tree, each read whole.

    A case that stops one short is the shape this repository produced nine
    times on one branch (#51, observation 6), and the three attempts that
    closed this gap on the original branch each missed a different separator
    (#203). A fourth attempt said it had enumerated by construction and had
    not: it counted "four pieces and three separators", which is a reading of
    the source rather than the source, and review round 1 measured 86
    characters of the timer paragraph that no assertion here touched.

    So the elements are the leaves `ast.parse` gives for the returned
    expression, under three normalisations stated here because the count
    depends on them: the `+` chain flattens, a `JoinedStr` expands to its
    parts, and a `Call` counts as ONE atom — its receiver and its arguments
    inside it. The chain flattens to four operands, and the first is one
    f-string — a single `JoinedStr` of three parts. Six leaves:

    1. `"a loaded file names a version at or above the running "`;
    2. the `{running}` interpolation;
    3. one constant running from the `.` after the version through
       `run.\\n  ` — the whole timer paragraph AND the separator that closes
       it, which is one element rather than two;
    4. `"\\n  ".join(offenders)`;
    5. `"\\n\\n"`;
    6. `what_to_write_instead()`, read here and by the case above.

    Element 3 is where reading failed twice over. It split that constant into
    a paragraph and a trailing separator, and it promoted the `"\\n  "` the
    join is called ON — the receiver, not an argument — to an element of its
    own. Under the rule above it is inside element 4 rather than beside it;
    a bare `ast.walk` of the expression does return it, which is why the rule
    is stated before the count and not after. That is how the count reached
    seven while the paragraph itself was read only at its two ends. Every
    element below is read WHOLE, so nothing between two spot-checks can go
    missing again.

    **Two mutations survive this set, and neither is a limit.** Handing the
    check's own `assert not offenders, refusal(running, offenders)` a literal
    leaves this module green, and so does emitting the routes before the
    refused lines.

    The first is pinnable, and nothing about pinning it needs this file's own
    source read — that sentence was written here and disproved in review round
    1 by writing the pin. `tracked` and `timers_in` are module globals, and
    swapping them the way
    `test_the_exemption_list_does_not_depend_on_the_order_it_is_written_in`
    already does one constant over raises the check, whose message compares
    equal to `refusal(running, offenders)`. It stays on this list until
    somebody plants that case. The second is pinnable only by rebuilding
    `refusal` inside the test, which is the assertion this case was designed
    not to be.

    A third class is unmeasured by design: nothing here pins that nothing was
    ADDED. A sentence inserted at the end of the timer paragraph, or a line
    inserted before the routes, leaves this module at 32 passed (round 2).
    Every element is read whole, so nothing can go missing. The pin is
    available and it is measured, not absent: the six pieces asserted below
    tile the text exactly, so `assert text ==` their concatenation costs one
    assertion and no literal this case does not already carry — 32 passed
    unmutated, and 1 failed on either insertion (round 3). It is declined
    because that concatenation IS `refusal` rebuilt in the test, which
    `plan.md` weighed and rejected. Declined on a measurement, not on a
    limit.

    What must not be written here again is that either one CANNOT be pinned.
    Three times now a limit nobody measured has gone into a record about this
    function and then stood as the grounds for looking no further.
    """
    running = RUNNING_IN_THE_FIXTURES
    first = "docs/a.md:1 names 0.9.0"
    second = "docs/b.md:2 names V0.9.0"
    text = refusal(running, [first, second])

    opening = f"a loaded file names a version at or above the running {running}."
    assert text.startswith(opening), (
        "the refusal no longer opens by naming what happened and the version "
        "it is measured against, so an author cannot tell which number made "
        f"these lines offenders. It opens {text[: len(opening)]!r}"
    )
    # Element 3, whole, in two contiguous halves — the first ends on the
    # comma the second opens after, so no character between them goes unread.
    # It used to be read at its two ends only: deleting a literal from its
    # middle left this module at 32 passed (round 1).
    assert (
        ". Such a line is right for exactly one release and a timer before "
        "it: it goes red in the commit that moves the version to it," in text
    ), (
        "the reason went: the text says a line is refused and not why, which "
        "is the half that stops the next author writing another one"
    )
    assert (
        " the last pull request into `release/next` before that version's "
        "release is cut, whose own change did not write the line." in text
    ), (
        "the timer's cost went — it fires in a pull request that did not "
        "write the line, and that is what makes this worth a check rather "
        "than a convention"
    )
    assert first in text and second in text, (
        "the refused lines are gone: a person is told that a loaded file "
        "names a version and not which file, which line, or which token"
    )
    # The `"\n  "` that CLOSES element 3, read where it attaches; the two
    # halves above are the rest of that same element.
    assert f"\n  {first}" in text, (
        "the first refused line is glued to the sentence above it — the "
        "separator that opens the indented block went, and with it the only "
        "thing that makes the block a block"
    )
    # Element 4 whole — the join's output, whose own separator cannot be
    # observed with one offender, which is why the fixture passes two.
    assert f"{first}\n  {second}" in text, (
        "the refused lines run together on one line: the join's separator "
        "went, and a tree with one offender in it would never show that"
    )
    # Elements 5 and 6, whole.
    assert f"\n\n{what_to_write_instead()}" in text, (
        "the routes no longer stand off the refused lines as their own "
        "paragraph — either the blank line between them went, or the routes "
        "did"
    )


def test_the_illustrative_version_is_not_one_this_repository_could_ship():
    """The exemption above asserts its own precondition, or it hides the
    defect it was added beside.

    `ILLUSTRATIVE_VERSION` is exempt in every loaded file. On the day this
    repository ships that number, the exemption would wave through exactly the
    line the check exists to catch — and it would do so silently, because a
    bare string in an allow-list has no way to notice that it stopped being
    illustrative. So the value has to be one this repository has neither
    shipped nor is shipping, and this is where that stops being an assumption.
    """
    running = version()
    assert running != ILLUSTRATIVE_VERSION, (
        f"the illustrative version {ILLUSTRATIVE_VERSION} is now the running "
        "version, so the exemption in `timers_in` hides the defect it was "
        "written beside. Choose a value this repository will not reach and "
        "rewrite the sentence of `docs/releasing/release-checklist.md` *What a "
        "release pull request is held to* that names it with it"
    )
    shipped = shipped_tags()
    assert shipped, "no `v*` tag is readable from this checkout — this case is blind"
    assert ILLUSTRATIVE_VERSION not in shipped, (
        f"the illustrative version {ILLUSTRATIVE_VERSION} has shipped "
        f"({sorted(shipped)}), so a loaded file naming it names a real "
        "release. Choose a value this repository has not reached"
    )


def timer_offenders(root=ROOT, running=None):
    """`rel:line names <token>` for every timer in the loaded files under
    `root`. `running` defaults to the version `root` itself declares.

    Round 1 ⬜ 7: it read `ROOT`'s `plugin.json` whatever `root` said, so a
    fixture repository was swept against this repository's running version —
    a helper taking a root and then not using it for half its inputs.
    """
    running = running or version(root)
    shipped = shipped_tags(root)
    offenders = []
    files, _ = tracked(*LOADED, root=root)
    for rel in files:
        with open(os.path.join(root, rel), encoding="utf-8", errors="replace") as f:
            text = f.read()
        for number, token in timers_in(rel, text, running, shipped):
            offenders.append(f"{rel}:{number} names {token}")
    return offenders


def test_no_loaded_file_names_a_version_at_or_above_the_running_one():
    """A version number written into prose is right for exactly one release.

    The check this replaced read one number — the version in `plugin.json` —
    so a document naming a version that has NOT shipped yet was green every
    day until the day it shipped, and red on the commit that moved the
    version to it, hours in, after the broad gate had already run. `0.9.0` sat in
    `docs/releasing/issues-and-milestones.md` for three releases that way (#179).

    So the comparison is read rather than the equality: **at or above the
    running version is a timer and is refused; below it is history and is
    kept.**

    Three exemptions, each argued where it is declared rather than here:

    - `RECORDS_OF_A_MOMENT` — files whose whole job is to name a moment.
      `agentory/threads/` is outside the scanned set entirely.
      `docs/experiments/` holds dated measurements whose
      numbers are the reading.
    - `ILLUSTRATIVE_VERSION` — the value the repository already tells authors
      to write, with its own case above asserting it is not a real one.
    - `VERSIONS_OF_ANOTHER_PRODUCT` — a number that belongs to somebody
      else's release train, pinned to the file that names it.
    """
    # One read of `plugin.json`, not two: `timer_offenders` needs the running
    # version and so does the refusal (round 1 ⬜ 7).
    running = version()
    offenders = timer_offenders(running=running)
    assert not offenders, refusal(running, offenders)


# The fixtures below run `timers_in` against text this repository does not
# have to contain, so the rule is pinned at its boundary rather than only at
# whatever the tree happens to hold today. `0.8.3` is a stand-in for "the
# running version" in each of them and is not read from `plugin.json`: a
# fixture that moves with the release proves nothing about the release after.
RUNNING_IN_THE_FIXTURES = "0.8.3"


def test_a_version_below_the_running_one_is_history_and_is_kept():
    """The case that decides against refusing every version ever shipped.

    `docs/releasing/issues-and-milestones.md` explains how to tell which release an
    issue shipped in by saying that *the branch `release/v0.3.0` shipped as
    0.2.0*. Both numbers are real, both are below the running version, and a
    rule that refuses them is refusing the repository's own history — which
    is #179's second candidate and why it was not taken.
    """
    history = "the branch `release/v0.3.0` shipped as 0.2.0"
    assert (
        timers_in(
            "docs/releasing/issues-and-milestones.md", history, RUNNING_IN_THE_FIXTURES
        )
        == []
    )


def test_a_tagged_version_is_history_and_is_kept():
    """#363. The last pull request into `release/next` before a release is
    cut bumps `plugin.json`, so from that release's merge until the next
    release's bump the running version is one that has ALREADY shipped —
    tagged, merged to `main`, published in its release note — and the
    documents that ship with it could not name it. `timers_in`'s own docstring argues
    the ceiling from *below `running` is history*; a shipped version is
    history by that argument, and this is the sibling of the case above that
    pins it one number higher. The case above is not edited: below the
    running version stays history whether or not it is tagged.

    `shipped` is passed explicitly. What it is derived from is the case
    below's question, and the trap is there too."""
    text = "shipped as 0.8.3\nlands in 0.9.0\n"
    assert timers_in("docs/x.md", text, RUNNING_IN_THE_FIXTURES, shipped={"0.8.3"}) == [
        (2, "0.9.0")
    ], "a tagged running version is refused as a timer"
    assert timers_in("docs/x.md", text, RUNNING_IN_THE_FIXTURES, shipped=set()) == [
        (1, "0.8.3"),
        (2, "0.9.0"),
    ], "with nothing shipped the running version stopped being refused"


def test_the_shipped_set_is_the_tags_of_the_root_being_swept(tmp_path):
    """The trap #363 names: the gathered changelog got its heading in the
    SAME commit that bumped `plugin.json`, so *shipped* derived from it would
    have waved through the very version being cut. A tag exists only after
    the release reaches `main`, so tags are the source and nothing else.

    The fixture tags its running version and names three: one below it, the
    running one, one above. Read against tags, only the one above is a
    timer; read against nothing, the running one is refused too, which is
    the reading this case exists to end."""
    root = build_tracked_tree(
        tmp_path / "r",
        {
            ".claude-plugin/plugin.json": json.dumps({"version": "0.2.0"}),
            "docs/live.md": "shipped in 0.1.0, then 0.2.0, and 0.3.0 is next\n",
        },
    )
    subprocess.run(["git", "-C", str(root), "tag", "v0.2.0"], check=True)
    subprocess.run(["git", "-C", str(root), "tag", "v-not-a-version"], check=True)
    assert shipped_tags(root) == {"0.2.0"}, (
        "the shipped set is not the bare versions of the root's `v*` tags"
    )
    assert timer_offenders(root) == ["docs/live.md:1 names 0.3.0"]


def test_this_checkout_has_tags_to_read_the_shipped_set_from():
    """A checkout without tags — shallow, or fetched without them — would
    read an empty shipped set and refuse the running version again, silently
    and exactly as before #363. That is a wrong deny that reads as the old
    rule working, so it is loud instead: this repository has shipped, and a
    checkout that cannot see a single `v*` tag is not one this sweep can
    judge. `test.yml` and `hygiene.yml` check out with `fetch-depth: 0`."""
    assert shipped_tags(ROOT), (
        "no `v*` tag is readable from this checkout, so the timer sweep "
        "cannot tell a shipped version from one being cut. CI checks out with "
        "`fetch-depth: 0`; a local clone needs `git fetch --tags`"
    )


def test_a_version_at_or_above_the_running_one_is_refused():
    """At the boundary, with the `v` prefix, and by line.

    `0.8.3` is refused because it is the running version — the behaviour the
    substring check this replaced already had. `0.9.0` is refused because it
    is above it, which is the whole of what #179 added, and `v0.9.0` is
    refused because the substring check caught the prefixed spelling for free
    and a regex must not quietly drop it.
    """
    text = "line one\nships as 0.9.0 next\ncut v0.9.0 today\nthe running 0.8.3\n"
    assert timers_in("docs/whatever.md", text, RUNNING_IN_THE_FIXTURES) == [
        (2, "0.9.0"),
        (3, "v0.9.0"),
        (4, "0.8.3"),
    ]


def test_a_two_digit_component_compares_as_a_number():
    """`0.10.0` is above `0.8.3`, and every string comparison says otherwise.

    This is the version #179's own body names as the one the next author
    writes, and it is the first release where the two orderings disagree. A
    check that compared the tokens as text would allow it — silently, and
    only until the day 0.10.0 shipped, which is the whole failure again.
    """
    assert timers_in("docs/x.md", "lands in 0.10.0", RUNNING_IN_THE_FIXTURES) == [
        (1, "0.10.0")
    ]
    assert timers_in("docs/x.md", "shipped in 0.10.0", "0.11.0") == []


def test_the_illustrative_version_is_allowed_in_any_loaded_file():
    """`1.2.3` is above the running version and is not a timer.

    It is exempt everywhere rather than at one coordinate, because the reason
    it exists is that the NEXT author writes it — in a file this exemption
    cannot know the name of.
    """
    text = f"titled `chore: flow measurement — after {ILLUSTRATIVE_VERSION}`"
    assert (
        timers_in(
            "docs/releasing/issues-and-milestones.md", text, RUNNING_IN_THE_FIXTURES
        )
        == []
    )
    assert timers_in("agents/proofer.md", text, RUNNING_IN_THE_FIXTURES) == []


def test_a_record_of_a_moment_keeps_every_version_it_names():
    """`docs/experiments/` as a prefix covers every dated record written
    under it, now and later; the exact-path shape is the order case's
    below."""
    text = "measured on 2.1.259, which is above anything this plugin ships"
    assert (
        timers_in(
            "docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.md",
            text,
            RUNNING_IN_THE_FIXTURES,
        )
        == []
    )
    # The prefix covers a file that does not exist yet, which is the point of
    # spelling it as a directory rather than listing today's two records.
    assert (
        timers_in(
            "docs/experiments/2099-01-01-not-written-yet.md",
            text,
            RUNNING_IN_THE_FIXTURES,
        )
        == []
    )
    # And it is a prefix of the path, not a substring of it: a document that
    # merely talks ABOUT the experiments directory is still scanned.
    assert timers_in(
        "docs/about-docs-experiments-2.1.259.md", text, RUNNING_IN_THE_FIXTURES
    ) == [(1, "2.1.259")]


def test_the_exemption_list_does_not_depend_on_the_order_it_is_written_in():
    """`RECORDS_OF_A_MOMENT` is the list a later author appends to, and
    appending at the end is the natural act.

    An early `return` on the first `/` entry whose prefix matched made every
    entry after it unreachable — so an exact path written below the prefix
    that contains it silently stopped working (review round 2). The failure
    direction is loud, a file the author meant to exempt goes red, but nothing
    said the order mattered.

    **An exact path is the only entry whose answer the order could change**,
    and this used to say a narrower prefix was the same mechanism (#205). It
    never was, in either implementation: every `/` entry takes the same
    `DATED_RECORD.match(basename)` check whether it is wide or narrow, so a
    narrower one is order-independent by construction. Only `rel == entry`
    skips that check. No assertion is added for it — pinning an arrangement
    that changes no answer is the failure this correction is about.
    """
    entries = RECORDS_OF_A_MOMENT
    try:
        globals()["RECORDS_OF_A_MOMENT"] = (
            "docs/experiments/",
            "docs/experiments/README.md",
        )
        assert is_a_record_of_a_moment("docs/experiments/README.md"), (
            "an exact entry written after the prefix that contains it is "
            "unreachable — the list has become order-dependent"
        )
    finally:
        globals()["RECORDS_OF_A_MOMENT"] = entries


def test_the_experiments_prefix_covers_only_a_dated_record():
    """The prefix's argument is the file name's date, so the entry is too.

    `docs/experiments/README.md` is the directory's conventions, edited
    whenever they change — the same standing-document shape #179 refused a
    prefix for in `docs/releasing/issues-and-milestones.md`. Left uncovered by this
    case, the prefix is the one exemption a document joins by choosing its
    own path.
    """
    text = "ships in 0.9.0"
    assert (
        timers_in(
            "docs/experiments/2026-09-03-skill-preload-and-the-copy-in-force.md",
            text,
            RUNNING_IN_THE_FIXTURES,
        )
        == []
    )
    assert timers_in("docs/experiments/README.md", text, RUNNING_IN_THE_FIXTURES) == [
        (1, "0.9.0")
    ]
    # The date has to be in the FILE's own name, never merely somewhere in
    # the path. A dated DIRECTORY holding undated files is the same door one
    # level down — the file joins the exemption by where it sits, which is
    # the half of finding 2 that survived the first fix for it.
    assert timers_in(
        "docs/experiments/2026-09-03-run/README.md", text, RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]
    # And the name has to BEGIN with the date, which the README prescribes as
    # `<date>-<what-was-asked>.md`. A date appended to a standing document's
    # name is the cheapest way back through the same door.
    #
    # Two things anchor that independently — the pattern's `^` and `.match()`
    # — so a mutation dropping either ALONE changes nothing and this
    # assertion cannot see it. Dropping both together is what it catches, and
    # that is the mutation worth running against this line.
    assert timers_in(
        "docs/experiments/README-2026-09-03-conventions.md",
        text,
        RUNNING_IN_THE_FIXTURES,
    ) == [(1, "0.9.0")]
    # The shape is the README's own, `<date>-<what-was-asked>.md`. A bare
    # date is not that name, and neither is a loose one (review round 2).
    # Without these two, dropping the trailing `-` or loosening the component
    # widths left every case in this module green — and the first of those
    # silently widens the exemption.
    assert timers_in(
        "docs/experiments/2026-09-03.md", text, RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]
    assert timers_in(
        "docs/experiments/26-9-3-run.md", text, RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]


def test_the_declared_token_is_the_one_the_refusal_printed():
    """The route has to work on the token the message hands the author.

    The offender line prints `v4.4.17`, and an author who declares that
    spelling used to get no change at all — the lookup read the bare token
    and nothing said so (review round 2).
    """
    rel, text = "docs/x.md", "bash's glob changed in v9.9.9"
    assert timers_in(rel, text, RUNNING_IN_THE_FIXTURES) == [(1, "v9.9.9")]
    VERSIONS_OF_ANOTHER_PRODUCT[(rel, "v9.9.9")] = "bash's, as the refusal spells it"
    try:
        assert timers_in(rel, text, RUNNING_IN_THE_FIXTURES) == []
    finally:
        del VERSIONS_OF_ANOTHER_PRODUCT[(rel, "v9.9.9")]
    # And the BARE spelling keeps working, which is what the live entry uses.
    # Neither arm is pinned by that entry: `agentic.py` writes `4.4.17` with no
    # `v`, so the printed and the bare token are the same string there and
    # dropping either arm leaves the tree green — measured.
    VERSIONS_OF_ANOTHER_PRODUCT[(rel, "9.9.9")] = "bash's, declared bare"
    try:
        assert timers_in(rel, text, RUNNING_IN_THE_FIXTURES) == []
    finally:
        del VERSIONS_OF_ANOTHER_PRODUCT[(rel, "9.9.9")]


def test_another_products_version_is_allowed_only_in_the_file_that_declares_it():
    """The exemption is a fact about one comment, so it is pinned to it.

    Unpinned, `4.4.17` would be waved through in any loaded file — including
    one where it really was this plugin's number, written by somebody who had
    no idea the token was spoken for.
    """
    text = "bash 4.4.17 changed how the glob answers"
    assert (
        timers_in("skills/implement/scripts/agentic.py", text, RUNNING_IN_THE_FIXTURES)
        == []
    )
    assert timers_in("docs/somewhere-else.md", text, RUNNING_IN_THE_FIXTURES) == [
        (1, "4.4.17")
    ]


def test_a_number_that_is_not_a_version_is_not_read_as_one():
    """The lookaround, which is what a substring test did not need.

    A four-part number is not a release of this plugin, and a number that
    continues past the third component is a different one. Reading either as
    a version would refuse a line nobody can rewrite into an illustrative
    value, because it never named a version to begin with.
    """
    # Deliberately NOT `1.2.3.4`. Its first three components are the
    # illustrative version, so the exemption answers `[]` for it whether the
    # lookaround is here or not, and the assertion would pin nothing — which
    # is what the mutation run that dropped the lookaround showed.
    assert (
        timers_in("docs/x.md", "build 2.0.1.5 of something", RUNNING_IN_THE_FIXTURES)
        == []
    )
    assert timers_in(
        "docs/x.md", "the token v1.2.30 is its own", RUNNING_IN_THE_FIXTURES
    ) == [(1, "v1.2.30")]
    # The LEADING lookbehind, which the line above cannot see either.
    # `2.0.1.5`'s tail `0.1.5` is below the running version, so that line
    # answers `[]` whether the lookbehind is there or not — measured. Only a
    # four-part number whose tail is ABOVE it shows the loss, and a version
    # glued to a preceding word is the other half of the same guard.
    assert (
        timers_in("docs/x.md", "build 1.9.9.9 of something", RUNNING_IN_THE_FIXTURES)
        == []
    )
    assert (
        timers_in("docs/x.md", "the token x0.9.0 is not ours", RUNNING_IN_THE_FIXTURES)
        == []
    )
    # A prerelease of a version that has not shipped is a timer in both its
    # spellings. `0.9.0-rc1` was always refused; `0.9.0rc1` used to be
    # invisible, because a `(?!\w)` added for `v1.2.30` — which `\d+`'s greed
    # already covers — hid it (review round 2).
    assert timers_in(
        "docs/x.md", "tagged 0.9.0rc1 last week", RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]
    assert timers_in(
        "docs/x.md", "tagged 0.9.0-rc1 last week", RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]
    assert (
        timers_in("docs/x.md", "the python floor is 3.12", RUNNING_IN_THE_FIXTURES)
        == []
    )


def test_an_uppercase_v_is_a_prefix_and_not_a_preceding_word():
    """`V0.9.0` is this plugin's own version, and the check could not see it.

    The argument for the leading lookbehind is written beside the constant: a
    preceding word makes the token a different identifier, so `py3.13.9` names
    CPython and no release of this plugin makes it wrong. An uppercase `V` is
    not a preceding word — it is the version prefix in another spelling — so
    that argument never reached it, and the token was invisible in every loaded
    file (#204).

    The fix is `[vV]?` and NOT a narrowed lookbehind: round 1's finding was a
    lookaround narrowed for one shape taking another with it. The two shapes
    the widening must not disturb are asserted here beside it, because they are
    what a narrowing would have taken.
    """
    assert timers_in(
        "docs/x.md", "the token V0.9.0 is ours", RUNNING_IN_THE_FIXTURES
    ) == [(1, "V0.9.0")], (
        "an uppercase prefix hides this plugin's own version, and the refusal "
        "has to print the spelling the author wrote or the declaration route "
        "cannot be taken on it"
    )
    # The `\w` half, which the widening must not open one character to the
    # left: a word before the number renames it.
    assert (
        timers_in("docs/x.md", "built on py3.13.9 today", RUNNING_IN_THE_FIXTURES) == []
    ), "a composite identifier is read as this plugin's version"
    assert (
        timers_in(
            "docs/x.md", "the token PyV0.9.0 is not ours", RUNNING_IN_THE_FIXTURES
        )
        == []
    ), (
        "a word before the `V` no longer refuses the token — the widening "
        "reached the lookbehind, which is what it must not do"
    )


def test_a_version_that_ends_a_sentence_is_still_a_version():
    """The shape the check this replaced caught and a lookaround can lose.

    `version() in f.read()` was punctuation-blind, so `right for 0.8.3.` was
    an offender. A single `(?![\\w.])` refuses any following dot, which reads
    a sentence-final version as no version at all — and that one never fires
    later either, because the period is still there on the day the number
    becomes the running one.
    """
    assert timers_in(
        "docs/x.md", "Everything here is right for 0.8.3.", RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.8.3")]
    assert timers_in(
        "docs/x.md", "- #179 goes into 0.9.0.", RUNNING_IN_THE_FIXTURES
    ) == [(1, "0.9.0")]
    assert timers_in("docs/x.md", "ships in 0.9.0...", RUNNING_IN_THE_FIXTURES) == [
        (1, "0.9.0")
    ]


def python_floor():
    """The supported floor, as ruff.toml states it: `py312` -> `3.12`."""
    with open(os.path.join(ROOT, "ruff.toml"), encoding="utf-8") as f:
        m = re.search(r'target-version = "py(\d)(\d+)"', f.read())
    assert m, "ruff.toml lost its target-version"
    return f"{m.group(1)}.{m.group(2)}"


def matrix_pythons():
    """Every `python` value an `include:` entry of a job's matrix in
    `test.yml` names."""
    jobs = load(os.path.join(".github", "workflows", "test.yml"))["jobs"]
    return [
        entry["python"]
        for job in jobs.values()
        for entry in job.get("strategy", {}).get("matrix", {}).get("include", [])
        if "python" in entry
    ]


def test_the_python_floor_is_the_same_number_everywhere():
    """Three places state it — the linter, the READMEs, the CI matrix — and a
    floor that disagrees with itself is worse than none: whoever reads the
    wrong one ships against an interpreter nobody tests."""
    floor = python_floor()
    for name in ("README.md", "README.ko.md"):
        with open(os.path.join(ROOT, name), encoding="utf-8") as f:
            # The floor `ruff.toml` declares, the value a person reads in the
            # README to choose an interpreter.
            assert floor in f.read(), f"{name} does not state the {floor} floor"
    versions = matrix_pythons()
    assert versions, "the test matrix names no python versions"
    lowest = min(versions, key=lambda v: tuple(int(n) for n in v.split(".")))
    assert lowest == floor, (
        f"ruff.toml says {floor} and the lowest tested version is {lowest} — "
        "the floor is only real if CI stands on it"
    )


def test_the_git_floor_is_the_same_number_everywhere():
    """#1642, design S8. `lib/gitcmd.py#OLDEST` is the oldest git the
    scripts are written for, and each README edition states it beside the
    git it asks a person to install. Seen red with the number changed in
    one edition."""
    oldest = load_lib_module("gitcmd.py", "gitcmd_for_the_git_floor").OLDEST
    floor = f"`git` {oldest[0]}.{oldest[1]}"
    for name in ("README.md", "README.ko.md"):
        with open(os.path.join(ROOT, name), encoding="utf-8") as f:
            assert floor in f.read(), f"{name} does not state the {floor} floor"


def test_update_reads_the_installed_copy_before_it_summarises():
    """#157. `claude plugin update` keys the install path by the version
    string and skips extraction when that directory already exists, so on a
    machine that had a directory by that name from an earlier numbering the
    installer reported success and the copy that would have loaded was eight
    releases old. The skill then summarised the marketplace CLONE's changelog
    — the right file in the wrong place — and the more thorough the summary,
    the more convincing the wrong answer.

    So a step between installing and summarising reads the INSTALLED copy:
    `installed_plugins.json` names the one `installPath`, and the `version`
    of its `.claude-plugin/plugin.json` has to be the version the installer
    just reported. A mismatch stops the procedure before the summary and
    prints the repair. The step's facts are pinned: the file, the field and
    the expression it reads, the directory its caution names and the
    command of its repair. Its sentences are the proofer's to read."""
    update = read_text("skills", "update", "SKILL.md")
    # The step's bold number `**2b.`, where the slice the asserts below read
    # opens; the session runs the update by its numbered steps.
    assert "**2b." in update, "no step reads the installed copy between 2 and 3"
    step = update[update.index("**2b.") : update.index("**3.")]
    flat = " ".join(step.split())
    # Each entry is a fact the session copies or runs from the step, and the
    # second field names what it is.
    for needed, why in (
        # The file the session reads for the installed copy's path.
        ("installed_plugins.json", "the file that names the installed copy"),
        # The field of that file the session reads.
        ("installPath", "the field that names it"),
        # The path the session reads the landed version from, in the copy.
        (
            "/.claude-plugin/plugin.json'",
            "the file whose `version` says which version landed, read in the copy",
        ),
        # The expression the session's command reads the version with.
        ("['version']", "the field read from it"),
        # The directory the caution tells the person to keep.
        (".in_use", "the directory the caution is about"),
        # The command of the repair the person runs.
        ("rsync", "the repair"),
    ):
        assert needed in flat, f"step 2b does not carry {needed!r}: {why}"


def test_update_shows_what_changed_from_the_github_releases():
    """S8 of #1053. The notes are published once, as the GitHub Release at
    each tag, and no copy is kept in the tree. So step 3 reads the releases
    from the public API with no token, `gh` included, because `gh` needs a
    login; it takes the repository from the marketplace clone's `origin` and
    prints the releases after the old version up to the new one, oldest
    first. The case reads the spellings of the commands the session runs;
    the step's sentences are the proofer's to read.

    Round 1 of #1053, finding 2: the list holds every release's whole note,
    about 880 KB, so it is downloaded to a file and only the releases in the
    span are printed."""
    update = read_text("skills", "update", "SKILL.md")
    step = update[update.index("**3.") : update.index("**4.")]
    flat = " ".join(step.split())
    # Each entry is a spelling of the command the session runs at step 3,
    # and the second field names what it is.
    for needed, why in (
        # The public API the session's command reads the releases from.
        ("https://api.github.com/repos/", "the public API the releases are read from"),
        # The endpoint the command requests.
        ("/releases", "the releases endpoint and page"),
        # The download to a file, which the command writes the list into.
        ('releases?per_page=100" -o "$f"', "the list goes to a file, not the session"),
        # The call in the command's script that prints the span oldest first.
        ("reversed(", "the span is printed oldest first"),
        # The comparison in the command's script that bounds the span.
        ("old < at <= new", "only the releases after the old version up to the new"),
        # The git command the session runs for the repository.
        ("remote get-url origin", "where the repository is taken from"),
        # The path of the clone whose `origin` the command reads.
        ("marketplaces/agenticseal", "the clone whose origin it is"),
    ):
        assert needed in flat, f"step 3 does not carry {needed!r}: {why}"
    # `skills/update/SKILL.md` *3. Name what changed.* reads the releases
    # "with no token: `gh` is not used", so the session's command carries no
    # credential header and calls no `gh`.
    for refused in ("Authorization", "gh "):
        assert refused not in flat, f"step 3 carries {refused!r}"


def test_update_names_the_reload():
    """The update's output tells the user how to load what landed: it names
    `/reload-plugins`. What it says a reload was measured to reach, and the
    restart it names for the rest, are the proofer's to read against
    `docs/releasing/release-checklist.md` *A notice telling somebody an
    update landed names the move it costs them*."""
    update = read_text("skills", "update", "SKILL.md")
    flat = " ".join(section(update, "## Output").split())
    # The command the person types to load what landed.
    assert "/reload-plugins" in flat, "the update's output does not name the reload"


def test_the_token_stays_the_smallest_that_can_close_an_issue():
    """Read the permissions block as a mapping, not as text.

    A substring search for `contents: write` passes `contents:  write` — two
    spaces, one value to YAML — and that is the exact widening the block's own
    comment says it guards. Measured green before this."""
    workflow = load(os.path.join(".github", "workflows", "close-issues-on-release.yml"))
    granted = workflow.get("permissions")
    assert granted, "the workflow states no permissions block, so it inherits all"
    assert granted == {"contents": "read", "issues": "write"}, (
        f"the token's scopes changed: {granted}. Its only write is a close, "
        "and an untrusted pull request body is what steers it"
    )
    assert list(workflow["on"]) == ["push"], (
        "the workflow gained a second trigger. A push to `main` is the only "
        "moment a closing keyword is readable, and any trigger an untrusted "
        "pull request can fire hands it the `issues: write` token"
    )
    assert workflow["on"]["push"] == {"branches": ["main"]}, (
        "the push trigger no longer names `main` alone"
    )


def test_no_korean_pr_body_claims_a_close_that_did_not_happen():
    """Round 1: two committed `pr.ko.md` files said their pull request closed
    an issue, and neither did.

    `닫습니다` is not a GitHub keyword, so it fired nothing and read as a
    settled fact to anyone opening the file — worse than the dead English
    keyword beside it, which at least looks like machinery. One of the two
    named #54, the issue this work item leaves open on purpose."""
    import glob

    for path in sorted(
        glob.glob(os.path.join(ROOT, "agentory", "threads", "*", "pr.ko.md"))
    ):
        text = open(path, encoding="utf-8").read()
        # `docs/layout/the-record-layout.md` *A fact of a work item has one
        # record, and every other record cites it by path and heading.*: the
        # `Closes` lines are `pr.md`'s, and `pr.<lang>.md` holds the quotes
        # rendered and no fact of its own, so a close it states is refused.
        for line in text.splitlines():
            if "닫습니다" in line and "#" in line and "닫히지" not in line:
                raise AssertionError(
                    f"{os.path.relpath(path, ROOT)} claims a close: "
                    f"{line.strip()[:90]} — a feature pull request into "
                    "`release/*` closes nothing, so this reads as a fact that "
                    "is not one"
                )


def test_the_document_shows_the_forms_a_feature_pull_request_writes():
    """Three pull requests wrote a closing keyword into a base that is not the
    default branch, and GitHub closed nothing.

    #89 wrote `Closes #88`, #97 wrote `Closes #54`, #100 wrote `Closes #92`.
    All three merged into the release branch; #88 and #92 were closed by hand
    once somebody noticed and #54 is still open. A workflow reads the
    keywords instead. The document's example block is what a person copies,
    and it names the form for a pull request that closes nothing. Where an
    issue closes, why, and where the rule sits in the release sequence are
    the proofer's to read.
    """
    doc = " ".join(read_text("docs", "releasing", "branch-and-release.md").split())
    # The example block a person copies into a feature pull request body:
    # one keyword and one number, the form
    # `.github/workflows/close-issues-on-release.yml` reads. Round 1
    # rewrote it into the form the paragraph beneath warns against, and
    # every prose assertion stayed green, so the block itself is pinned.
    assert "```\nCloses #88\n```" in read_text(
        "docs", "releasing", "branch-and-release.md"
    ), (
        "the example block went, or grew back into a list -- one keyword and "
        "one number is what a feature pull request writes, and it is the only "
        "form the workflow reads"
    )
    # The form `Part of #N`, which a person writes for a pull request that
    # advances an issue without closing it; the code span is the fact.
    assert "`Part of #N` remains the form" in doc, (
        "the feature-pull-request form is gone -- the rule now says what does "
        "not work and nothing about what to write instead"
    )


def test_the_pull_request_checks_the_chain_it_was_routed_to():
    """The step cannot be dropped without a failure here.

    Moving enforcement off the commit and onto the pull request is only
    honest while the pull request actually checks. A workflow with the
    declaration and no step is the standing waiver
    `docs/running/the-routing-declaration.md` refuses to build — quieter than the one it replaced, because a declaration
    that nothing reads leaves no trace at all.
    """
    workflow = open(
        os.path.join(ROOT, ".github", "workflows", "hygiene.yml"), encoding="utf-8"
    ).read()
    # The script the workflow's step runs and its flag, which the runner
    # acts on at every pull request.
    assert "chain_check.py" in workflow, "the chain check is not wired into CI"
    assert "--baseline" in workflow
    assert os.path.isfile(
        os.path.join(ROOT, "skills", "code-review", "scripts", "chain_check.py")
    ), "the workflow calls a script that is not there"


RULES_STEP = "the check lines rules.py did not read"
RULES_COMMAND = "python3 lib/stop_commands.py python3 .github/scripts/rules_notices.py"


def rules_step_script():
    """The script of the one step called `RULES_STEP`, its command replaced
    with this checkout's interpreter, wrapper and module, over `{root}`."""
    workflow = load(os.path.join(".github", "workflows", "hygiene.yml"))
    steps = [
        step
        for job in workflow["jobs"].values()
        for step in job["steps"]
        if step.get("name") == RULES_STEP
    ]
    assert len(steps) == 1, f"{len(steps)} steps are called {RULES_STEP!r}"
    script = steps[0]["run"]
    # The command the step runs, which the case replaces with this checkout's
    # interpreter and module; one occurrence is what the replacement reaches.
    assert script.count(RULES_COMMAND) == 1, script
    module = os.path.join(ROOT, ".github", "scripts", "rules_notices.py")
    wrapper = os.path.join(ROOT, "lib", "stop_commands.py")
    return script.replace(
        RULES_COMMAND,
        f'"{sys.executable}" "{wrapper}" "{sys.executable}" "{module}" "{{root}}"',
    )


def run_rules_step(root):
    return subprocess.run(
        ["bash", "-eo", "pipefail", "-c", rules_step_script().format(root=root)],
        capture_output=True,
        encoding="utf-8",
        cwd=root,
    )


@pytest.mark.skipif(os.name == "nt", reason="the step runs under bash on Linux")
def test_the_check_lines_rules_did_not_read_reach_the_pull_request(tmp_path):
    """Round 6 of #1167, finding 3: `agentic rules --check` gates inside the
    suite, whose capture keeps its output, so the hygiene step is where a
    line it names as not read reaches the pull request: the step's own shell,
    run over a tree holding one, prints it as a notice annotation at its
    file and line, pinned whole (contract rule 14), and exits 0 whatever the
    check's exit. The notice stands after the resume line, so the runner
    reads it, and nothing of the step stands before it (#1770). Seen red
    against the workflow with no such step."""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.md").write_text(
        "# A\n\n## The heading\n\n**A rule.** Its why.\nCheck: tests/gone.py\n"
        "check: tests/gone.py\n",
        encoding="utf-8",
    )
    done = run_rules_step(tmp_path)
    assert done.returncode == 0, done.stderr
    _, inside, after = stopped(done.stdout)
    assert inside == "" and after == (
        "::notice file=docs/a.md,line=6::not read: The heading: `Check: "
        "tests/gone.py` opens like a check line and is not one, so it was not "
        "read: write `check: <targets>`\n"
    ), done.stdout


@pytest.mark.skipif(os.name == "nt", reason="the step runs under bash on Linux")
def test_the_check_lines_step_names_a_path_holding_a_comma_or_a_colon(tmp_path):
    """S5 of #1740. Over documents at `docs/a,b.md` and `docs/c:d.md`, each
    holding an unread line, the step prints one notice for each with the
    `file=` value escaped, and exits 0. Seen red against the step's `sed`,
    which named the first `docs/a` and printed nothing for the second."""
    (tmp_path / "docs").mkdir()
    for name in ("a,b.md", "c:d.md"):
        (tmp_path / "docs" / name).write_text(
            "# A\n\n## H\n\nA rule.\nCheck: tests/gone.py\n", encoding="utf-8"
        )
    done = run_rules_step(tmp_path)
    assert done.returncode == 0, done.stderr
    _, _, after = stopped(done.stdout)
    assert [line.split("::", 2)[1] for line in after.splitlines()] == [
        "notice file=docs/a%2Cb.md,line=6",
        "notice file=docs/c%3Ad.md,line=6",
    ], done.stdout


@pytest.mark.skipif(os.name == "nt", reason="the step runs under bash on Linux")
def test_the_check_lines_step_passes_where_the_tree_cannot_be_read(tmp_path):
    """S6 of #1740. A report, not a gate: where `rules.py` cannot read the
    tree the step prints no notice, its log carries the reason before the
    resume line, and it exits 0 (#1770: the wrapper joins the module's stderr
    to its stdout)."""
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "README.md").write_bytes(b"\xff\xfe\x00")
    done = run_rules_step(tmp_path)
    assert done.returncode == 0, done.stderr
    _, inside, after = stopped(done.stdout)
    assert after == "", done.stdout
    assert "could not be read as text" in inside, done.stdout


def test_the_chain_check_loads_the_one_reader():
    """Two readers of the same markdown drifted apart in four places across
    three review rounds here, and closing one pair opened another. A 🔴 inside
    a comment or a fenced block has to be invisible to both, so the check
    loads the one reader and calls it."""
    check = open(
        os.path.join(ROOT, "skills", "code-review", "scripts", "chain_check.py"),
        encoding="utf-8",
    ).read()
    # The path the check loads the shared reader from, and the call into it,
    # which Python resolves: the reader is the one source of how a line is
    # read (`skills/core/SKILL.md` *The rule a mechanism is kept against*).
    assert "lib/lines.py" in check
    assert "SHARED_READER.readable(" in check, (
        "the check reads lines the shared reader never normalized"
    )


# The places the evidence ledger lived under the root until #944
# took it out of the tree. Git keeps the files at `v0.21.1`. The guard stays
# while a branch cut before #944 can still add `ledger/<id>.md` under the
# root: a merge brings a new file back without a conflict, and this is what
# names it.
LEDGER_PATHS = ("ledger.md", "ledger", "releases")


def ledger_leftovers(records_root):
    """Each ledger path under the `agentory/` root RECORDS_ROOT that exists, as
    `agentory/<name>`, in `LEDGER_PATHS` order."""
    return [
        f"agentory/{name}"
        for name in LEDGER_PATHS
        if os.path.exists(os.path.join(records_root, name))
    ]


def test_a_planted_ledger_file_is_named(tmp_path):
    """S7 of #944, the reader against each place a ledger file could come
    back to, so the tree case below cannot pass by reading nothing."""
    assert ledger_leftovers(str(tmp_path)) == []
    for rel, named in (
        (("ledger", "x.md"), "agentory/ledger"),
        (("ledger.md",), "agentory/ledger.md"),
        (("releases", "x.md"), "agentory/releases"),
    ):
        records_root = tmp_path / named.replace("/", "_")
        path = records_root.joinpath(*rel)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("| a | b |\n", encoding="utf-8")
        assert ledger_leftovers(str(records_root)) == [named], rel


def test_this_repository_has_one_root_laid_out_by_lifetime():
    """S1 of the root move that 0.4.0 carried. It holds the whole tree — the rows
    that outlive a work item at its top, every work item whole under
    `specs/` — and neither of the two old roots exists. A `.specseal/` here
    would opt nothing in and be read by nothing, which is the silence every
    gate would give this repository.

    S7 of #944: the evidence ledger does not come back. A rule is held by the
    test its `check:` line names, and nothing reads a ledger file."""
    records_root = os.path.join(ROOT, "agentory")
    for rel in ("README.md", "follow-up.md"):
        assert os.path.isfile(os.path.join(records_root, rel)), rel
    leftovers = ledger_leftovers(records_root)
    assert not leftovers, (
        f"the ledger is back at {', '.join(leftovers)}. It left the tree in "
        "#944 and nothing reads it; a rule names the test that holds it instead"
    )
    # `agentory/threads/` is absent after a complete fold, because git keeps no
    # empty directory, and that is the laid-out state. `assert items` stood here — some work item carries a routing.md
    # — and it was a floor of one (#517); what it was about holds at any
    # size and is stronger: every entry under `agentory/threads/` is a work item,
    # whole, which starts with the declaration written before its first edit.
    specs = os.path.join(records_root, "threads")
    if os.path.isdir(specs):
        loose = [
            n
            for n in sorted(os.listdir(specs))
            if not os.path.isfile(os.path.join(specs, n, "routing.md"))
        ]
        assert not loose, (
            f"agentory/threads/ holds something that is not a work item: {loose}"
        )
    for old in (".specseal", "specs"):
        assert not os.path.exists(os.path.join(ROOT, old)), (
            f"{old}/ is back. Nothing reads it since 0.4.0; move it into agentory/"
        )


def test_the_timer_sweep_survives_a_tracked_file_the_tree_deleted(tmp_path):
    """#432's class in the module `docs/releasing/release-checklist.md` names
    on its `check:` lines.

    A change that deletes a tracked file under `LOADED` and runs the suite
    before staging the removal leaves the index listing a path the disk does
    not have, and the sweep has to read past it. The running version and the
    timer are both fixture values, for the reason `RUNNING_IN_THE_FIXTURES`
    already gives: a fixture that moves with the release proves nothing about
    the release after. Neither is `ILLUSTRATIVE_VERSION`, which `timers_in`
    exempts by name.
    """
    root = build_tracked_tree(
        tmp_path / "r",
        {
            "docs/live.md": "shipping in 0.9.0\n",
            "docs/folded.md": "the fragment the fold removes\n",
        },
        deleted=["docs/folded.md"],
    )
    files, missing = tracked(*LOADED, root=root)
    assert missing == ["docs/folded.md"], missing
    assert files == ["docs/live.md"], files
    assert timer_offenders(root, running=RUNNING_IN_THE_FIXTURES) == [
        "docs/live.md:1 names 0.9.0"
    ]


def test_the_running_version_comes_from_the_root_being_swept(tmp_path):
    """Round 1 ⬜ 7. A helper that takes a root and then reads `plugin.json`
    from somewhere else sweeps a fixture against this repository's release.

    The fixture declares its own version below both numbers in its documents,
    so one is a timer and the other is history. Read against THIS repository's
    version instead, both would be history and the sweep would report nothing
    — which is how the wrong root hides rather than fails.
    """
    root = build_tracked_tree(
        tmp_path / "r",
        {
            ".claude-plugin/plugin.json": json.dumps(
                {"version": RUNNING_IN_THE_FIXTURES}
            ),
            "docs/live.md": "shipping in 0.9.0\n",
            "docs/history.md": "shipped in 0.8.2\n",
        },
    )
    assert version(root) == RUNNING_IN_THE_FIXTURES
    assert timer_offenders(root) == ["docs/live.md:1 names 0.9.0"]
