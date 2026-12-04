"""What a review round reads beside its diff: the comparison's record, the
original's resolution order and the list of the original's output surface in
`legacy-parity`, with the framer's step that sends it to that list, an
earlier round's `executed` line, and since #1703 the frame's promises, the
records a later step acts on, the kind a finding takes, and where the
orchestrator sends a finding of each kind. Since #1721 and #1724 it holds
what a fix pass owes a finding's class, which a verifying round reads before
it confirms the close, the `recurs:` line a round writes on a finding in a
unit an earlier finding named, and the orchestrator's reading of that line
as a signal. Since #1727 it holds where a round reads the placement of a
subject the frame placed, how it weighs the lines the pull request check
prints for the `File length` key, and the round template's `One subject:`
line.

The comparison axes themselves are the proofer's to walk and to read: a
table of them pinned by its row labels turned red at a rewording and said
nothing about whether a round walked an axis.
"""

import re

from conftest import load_lib_module, read, section
from test_the_record_is_written_in_words import PARITY_REVIEW, PARITY_WORDS

# No TARGET: its cases hold what a review round reads across the parity skill, the review skill and its orchestrator's half, the fix pass's file, the round record's form, a first frame's method, and the framer's and the proofer's definitions.

# The reader of `routing.md`, whose `REVIEW_ANSWERS` a comparison's record is
# keyed by.
routing = load_lib_module("routing.py", "agentic_routing_for_review_axes")

PARITY = "skills/legacy-parity/SKILL.md"


def prose(rel, heading):
    """The `## ` section HEADING of REL folded onto one line, without its
    heading, its fenced blocks and its `check:` lines."""
    kept, fenced = [], False
    for line in section(read(rel), heading).split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced and not line.startswith("check: "):
            kept.append(line)
    return " ".join(" ".join(kept).split())


def step(rel, n):
    """Step N of REL's `## Order of work`, folded onto one line."""
    lines = section(read(rel), "## Order of work").split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith(f"{n}. "))
    end = next(
        (i for i in range(start + 1, len(lines)) if re.match(r"\d+\. ", lines[i])),
        len(lines),
    )
    return " ".join(" ".join(lines[start:end]).split())


def test_the_list_of_the_originals_surface_has_one_home_and_one_writer():
    """#15, the scenario *The frame lists the surface*: in a migration the
    design's *Grounding* lists the original's output surface, and the
    framer writes it.

    The comparison started at the coordinates the design cited, so an item
    nobody cited was compared by nobody: a port shipped two of its
    original's thirteen response items missing, and a person found them by
    hand after the migration was called done."""
    body = prose(PARITY, "## The original's coordinates")
    # The path and the heading of the list's home, which the framer writes
    # and the tracer and the proofer open.
    assert "`frame/design.md` *Grounding*" in body, (
        f"{PARITY} *The original's coordinates* names no home for the list"
    )
    # The party that writes the list, and the act. The section names the
    # framer a second time, where the original does not resolve for it, so
    # the party alone would hold with the writer gone.
    assert "framer writes the list" in body, (
        f"{PARITY} *The original's coordinates* names no writer for the list"
    )


def test_the_framer_is_sent_to_the_section_that_asks_for_the_list():
    """#15, the scenario *The frame lists the surface*, the framer's half:
    the order of a first frame names the parity config at its step 2, in
    `skills/implement/framing.md` since #1772, and the section that says
    what the *Grounding* lists is the one it is sent to there. The config
    alone says that the original ranks between the ticket and the code, and
    nothing of what the frame lists."""
    said = step("skills/implement/framing.md", 2)
    # The citation the framer resolves to the section above.
    assert f"`{PARITY}` *The original's coordinates*" in said, (
        "`skills/implement/framing.md` step 2 does not send the framer to the list"
    )


def test_the_guide_names_the_originals_surface_as_a_place_for_a_unit_of_code():
    """#1702, design *Scope* item 21, round 1's finding 5. The guide's
    coordinate holds no line number and named a unit of code in two places,
    while a migration's *Grounding* lists each item of the original's output
    surface by its coordinate at the baseline, which the tracer opens. The
    coordinate paragraph names that place and cites the section that gives
    its form. Why the baseline is outside the guide's reason is the
    proofer's to read."""
    text = read("agents/framer.md")
    lead = "A coordinate in a frame names the file"
    paragraph = " ".join(text[text.index(lead) :].split("\n\n", 1)[0].split())
    for fact in (
        # The config whose presence opens the third place.
        "`agentory/parity.json`",
        # The section the framer resolves for the coordinate's form there.
        f"`{PARITY}` *The original's coordinates*",
    ):
        assert fact in paragraph, f"the coordinate paragraph no longer names {fact!r}"
    # The count the guide's table and paragraph stated before the third
    # place, which left the original's surface no coordinate.
    assert "the two places" not in " ".join(text.split()), (
        "`agents/framer.md` still names a unit of code in two places only"
    )


def test_an_item_the_port_lacks_differs_and_the_walk_stands_in_the_round():
    """#15, the scenarios *The dropped field is a finding* and *The walk is
    readable next round*: an item the original sends and the port does not
    takes one of the four verdict words, `differs` by default, and each item
    walked stands in the round record, so the next round opens the walk
    instead of enumerating the surface again."""
    rel, heading = PARITY_REVIEW
    body = prose(rel, heading)
    named = [w for w in re.findall(r"`(\w+)`", body) if w in PARITY_WORDS]
    # The verdict word an absent item takes, named outside the block of
    # labels, which the proofer gives the item in the round record.
    assert "differs" in named, f"{rel} {heading} gives an absent item no verdict"
    # The record and its section where each walked item stands, which the
    # next round opens.
    for home in ("round record", "`## Confirmations`"):
        assert home in body, f"{rel} {heading} does not name {home!r} for the walk"


def test_an_item_the_list_and_the_port_both_lack_is_located_in_both():
    """#15, round 1's second finding: an item the original sends that the
    design's list and the port both lack is the issue's own case, since
    nobody listed it and so nobody built it. Its one finding is located in
    `frame/design.md`, and in the port's entry point as well where nothing
    grounds leaving the item out, so a fix that adds the item to the list
    alone does not close a `differs` finding."""
    rel, heading = PARITY_REVIEW
    body = prose(rel, heading)
    for part in (
        # The round record's field that says where a finding shows, which the
        # proofer writes and the chain check reads.
        "`location:`",
        # The path the finding is located in, which the fix pass opens.
        "`frame/design.md`",
    ):
        assert part in body, (
            f"{rel} {heading} does not locate an item both lack with {part!r}"
        )


def test_the_record_of_a_comparison_names_its_writer():
    """T5 of #970 (C5 of #2): the record of a comparison is written by the
    party that compared, and the tracer and the crafter write none.

    The section said *you*, so a crafter or a tracer opening the skill read
    itself as the writer of a record its definition does not name. #1027
    removed the parity mark and gave the comparison under `straight to the
    PR` to the inspector (`questions.md` Q1's default), so the writers are the
    proofer in each round record and the inspector in `inspection.md`. #1198
    put each line in a block: the round block, and the verdict block each
    run of the inspector appends."""
    text = read("skills", "legacy-parity", "SKILL.md")
    # The heading `agents/proofer.md` and `skills/implement/orchestration.md`
    # cite in italics.
    body = " ".join(section(text, "## Recording the comparison").split())
    for fact in (
        # The `Review` answers `lib/routing.py#REVIEW_ANSWERS` accepts, each a
        # row's first cell, which a reader matches against `routing.md`.
        *(f"| {answer} |" for answer in routing.REVIEW_ANSWERS),
        # The file the inspector appends the line to.
        "`inspection.md`",
    ):
        assert fact in body, f"the record of a comparison lost {fact!r}"


def test_the_resolution_order_ends_with_the_caller_asking():
    """S4 of #970, the skill's half (round 1, finding 1): the order ends with
    the caller asking and recording, and a reader that cannot ask returns
    `original not found`. T3 holds the tracer's half; this is the text every
    reader of the skill opens, and the base's wording made the reader ask.
    The order and who asks are the proofer's to read."""
    text = read("skills", "legacy-parity", "SKILL.md")
    body = " ".join(section(text, "## The migration config").split())
    for fact in (
        # The path of the file the declaration lives in, which a reader opens.
        "`~/.claude/agentic/parity-paths.json`",
        # The words a reader that cannot ask returns, which its caller reads
        # as no original resolved.
        "`original not found`",
    ):
        assert fact in body, f"the resolution order lost {fact!r}"


REVIEW = "skills/code-review/SKILL.md"
PROOFER = "agents/proofer.md"
# The file the proofer opens at step 7 where the run prints a line for the
# `File length` key or the diff changes that key, which holds the two rules
# on the key.
FILE_LENGTH = "skills/code-review/file-length.md"
# The lead of the proofer's rule on the records a round reads, which the
# review skill, the orchestrator's halves and the inspector cite.
RECORDS_LEAD = (
    "A round reads the records a later step acts on, for what their reader "
    "will do with them."
)

# The leads of the proofer's rules on a subject's placement and on the lines
# the pull request check prints for the `File length` key (#1727), which
# step 7 cites.
PLACEMENT_LEAD = "A round reads where the diff put each subject the frame placed."
GREW_LEAD = "A file the change grew past the guide is read for its subjects."
LIMIT_LEAD = (
    "A refusal of the `File length` key is a `must` finding, and an exception "
    "nobody decided is a finding."
)
ROUND_TEMPLATE = "templates/records/sdd-round.md"

# The reader of a round record's blocks, whose `FINDING_KINDS` are the six
# values a finding's `kind:` line takes.
fields = load_lib_module("fields.py", "agentic_fields_for_review_axes")


def led(rel, lead):
    """The paragraph of REL that opens with **LEAD**, with the paragraphs
    after it up to the next one that opens with a bold lead or a heading,
    folded onto one line."""
    paragraphs = [" ".join(p.split()) for p in read(rel).split("\n\n")]
    start = next(i for i, p in enumerate(paragraphs) if p.startswith(f"**{lead}"))
    kept = [paragraphs[start]]
    for paragraph in paragraphs[start + 1 :]:
        if paragraph.startswith(("**", "#")):
            break
        kept.append(paragraph)
    return " ".join(kept)


def test_the_proofer_names_each_record_a_later_step_acts_on_and_its_keeper():
    """#1703, S6 and H2: the proofer's rule names the records a later step
    acts on, beyond the issue's four, and cites the two sections that own
    who writes each record and who folds it. A record the list drops is
    one no round reads, so its wrong sentence reaches the release note, the
    policy root or the pull request unread. Whether the list reads as the
    rule needs is the proofer's to read."""
    rule = led(PROOFER, RECORDS_LEAD)
    for record in (
        # The records' paths and the sections a later step acts on, each as
        # the rule spells it.
        "`routing.md`",
        "*Scope*",
        "*User scenarios & acceptance*",
        "*Data & interfaces*",
        "`## Rule changes`",
        "`## Removes`",
        "`chosen`",
        "`left to the build`",
        "*Phases*",
        "*Overlap with the release*",
        "*Operational impact*",
        "*Judgments of the run*",
        "`frame/questions.md`",
        "keep file",
        "`gaps.md` `## Not verified`",
        "`changelog.md`",
        "a field a check reads",
        # The two owners the rule cites, which the reader opens for who
        # writes and who folds.
        "`skills/implement/SKILL.md` *3. The SDD file set*",
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*",
        # The kind the round gives a finding located in such a record.
        "`acted-on record`",
    ):
        assert record in rule, f"{PROOFER} *{RECORDS_LEAD}* lost {record!r}"


def test_the_review_skill_names_the_six_kinds_as_the_reader_spells_them():
    """#1703, S6 and H1: the review skill's *The record* names each value
    of a finding's `kind:` line in the spelling `lib/fields.py` holds, so a
    proofer that writes the value as the skill spells it is not refused by
    the reader. Which kind a finding takes is the proofer's to read."""
    bullet = section(read(REVIEW), "## The record").split("\n- `kind:`", 1)[1]
    bullet = " ".join(bullet.split("\n- ", 1)[0].split())
    for value in fields.FINDING_KINDS:
        assert f"`{value}`" in bullet, (
            f"{REVIEW} *The record* does not name the kind {value!r} as "
            "`lib/fields.py#FINDING_KINDS` spells it"
        )


def test_the_review_skill_reads_a_promise_four_ways():
    """#1703, S6 and *Scope* item 2: a promise is read for the code that
    keeps it, the test that holds it, whether that test can fail, and the
    run on the real path its phase's *Verified by* cell names, and an open
    `## Not verified` row of a run the orchestrator or a person takes is no
    finding. What each reading asks is the proofer's to read."""
    rule = led(REVIEW, "A promise is read four ways.")
    for reading in (
        # The four readings, each as the sentence that lists them says it;
        # the paragraph says more of the third and the fourth after it.
        "that the code keeps it",
        "that a test holds it",
        "that the test can fail",
        "that the run on the real path",
        # The cell that names the run, and the row of a run the build does
        # not take.
        "*Verified by*",
        "`gaps.md` `## Not verified`",
    ):
        assert reading in rule, (
            f"{REVIEW} *A promise is read four ways* lost {reading!r}"
        )


def test_the_review_skill_says_once_what_a_round_does_not_review():
    """#1703, S6 and *Scope* item 7: a round reviews neither code outside
    the handovers and the fixed decisions against a frame sentence word for
    word, nor the wording of a record no later step acts on, and a field a
    check reads stays in its read. The paragraph cites the proofer's rule
    for which records a later step acts on. Its words are the proofer's to
    read."""
    rule = led(REVIEW, "What a round does not review.")
    for fact in (
        "no later step acts on",
        "a field a check reads",
        f"`{PROOFER}` *{RECORDS_LEAD[:-1]}*",
    ):
        assert fact in rule, f"{REVIEW} *What a round does not review* lost {fact!r}"


def test_a_frame_gap_goes_to_the_framer_and_never_to_a_fix_pass():
    """#1703, S6 and *Scope* item 10, the issue's second *Done when* item's
    last clause: the orchestrator sends a `frame gap` finding to the
    framer's fold, never to a fix pass, and an `acted-on record` finding to
    the party the proofer's rule names. How each is closed is the
    proofer's to read."""
    rule = led(
        "skills/code-review/orchestration.md",
        "A round's findings go where their `kind:` line sends them",
    )
    for fact in (
        "`frame gap`",
        "the framer",
        "never to a fix pass",
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*",
        "`acted-on record`",
        f"`{PROOFER}` *{RECORDS_LEAD[:-1]}*",
    ):
        assert fact in rule, f"the orchestrator's routing by kind lost {fact!r}"


def test_the_orchestrator_reads_each_finding_for_a_frame_departing_from_the_issue():
    """#1723, A9 of its work item's design. A round reads no issue, so a
    round's record cannot say that a defect it found was a frame departing
    from the issue. The orchestrator holds the issue and reads each finding
    before it sends the finding on, so it reads each for that cause and
    writes the row the reading's section gives such a defect. Seen red
    against the paragraph before the sentence. How the paragraph words it
    is the proofer's to read."""
    rule = led(
        "skills/code-review/orchestration.md",
        "A round's findings go where their `kind:` line sends them",
    )
    for fact in (
        # The cause the orchestrator reads each finding for.
        "departs from the issue",
        # The section the orchestrator resolves for the row it writes.
        "`skills/implement/orchestration.md` *The frame is read against the "
        "issue at the spawn*",
    ):
        assert fact in rule, f"the orchestrator's routing by kind lost {fact!r}"


def test_a_later_round_re_runs_an_executed_line():
    """S9 (#985): an `evidence: executed` line is a command a later round can
    run again, and it carries where a verdict does not. A deleted probe comes
    back from its `## Probes` row. The record's document states it beside
    the line, and `skills/code-review/SKILL.md` *Earlier rounds*, which the
    proofer follows, says it where a round reads the earlier records; what
    each says is the proofer's to read."""
    record = " ".join(read("docs", "forms", "the-round-record.md").split())
    # The round record's heading a later round writes a deleted probe again
    # from.
    assert "`## Probes`" in record, "the-round-record.md lost `## Probes`"
    rounds = " ".join(
        section(read("skills", "code-review", "SKILL.md"), "## Earlier rounds").split()
    )
    # The line a later round re-runs, the field and the value `lib/fields.py`
    # reads.
    assert "`evidence: executed`" in rounds, (
        "`skills/code-review/SKILL.md` *Earlier rounds* lost `evidence: executed`"
    )


FIX_PASS = "skills/implement/fix-pass.md"
ORCH = "skills/code-review/orchestration.md"
# The section of the fix pass's file that holds what a fix owes a finding's
# class, which the review skill and the orchestrator's half cite.
CLASS_HEADING = "## A fix covers the class, not the coordinate"
# The four bold leads of that section, in the order #1721's H3 gives them.
CLASS_LEADS = (
    "A fix that replaces a mechanism first lists what the replaced code handles.",
    "A case that holds the fix of a race opens the race's window.",
    "A mutant that survives in a fix pass is closed before the hand-back.",
    f"A finding with a `{fields.RECURS}` line is owed the whole class of its unit.",
)
# The review skill's three rules of #1721's H4: two under `## Earlier
# rounds`, and one after the rule on a paste-ready fix's statements.
RECURS_LEAD = (
    f"A finding in a unit an earlier finding named carries a `{fields.RECURS}` line."
)
CONFIRMED_LEAD = "A close is confirmed only where the fix covered its class."
REPLACES_LEAD = (
    "A paste-ready fix that replaces a mechanism names what the replaced code handles."
)


def opened(text):
    """The bold lead that opens each paragraph of TEXT, in order, each
    paragraph folded onto one line."""
    paragraphs = [" ".join(p.split()) for p in text.split("\n\n")]
    return [p[2 : p.index("**", 2)] for p in paragraphs if p.startswith("**")]


def test_the_fix_pass_owes_the_class_in_one_section_of_four_rules():
    """#1721 and #1724, S7 and H3: the fix pass's file holds one section on
    what a fix owes beyond the coordinate a finding named, between the stop
    for a unit the frame does not name and the narrow set, and its four
    paragraphs open with H3's leads in H3's order, the fourth naming the
    line as `lib/fields.py#RECURS` spells it. A fix pass opens this file
    before it judges the first finding, so a rule elsewhere is not read at
    the act. Seen red against the file before the section was written, and
    by `agentic mutate` with each lead, the heading after the section, and
    each citation and name below removed in turn, each failing at its own
    assertion. Whether each paragraph says what the pass owes is the
    proofer's to read."""
    text = read(FIX_PASS)
    headings = [line for line in text.split("\n") if line.startswith("## ")]
    assert CLASS_HEADING in headings, f"{FIX_PASS} lost {CLASS_HEADING!r}"
    at = headings.index(CLASS_HEADING)
    # The two sections H3 places it between, which the fix pass reads
    # before and after it.
    assert headings[at - 1 : at + 2] == [
        "## A fix that needs a unit the frame does not name waits for the fold",
        CLASS_HEADING,
        "## The narrow set, then the read of the range",
    ], headings
    body = section(text, CLASS_HEADING)
    assert opened(body) == list(CLASS_LEADS), opened(body)
    first = led(FIX_PASS, CLASS_LEADS[0])
    for fact in (
        # The round's rule whose list the fix pass reads as a claim.
        f"`{REVIEW}` *{REPLACES_LEAD[:-1]}*",
        # The contract rules the list's method and a kept item's red come from.
        "contract rule 12",
        "contract rule 15",
    ):
        assert fact in first, f"{FIX_PASS} *{CLASS_LEADS[0]}* lost {fact!r}"
    mutant = led(FIX_PASS, CLASS_LEADS[2])
    for fact in (
        # The verdict `agentic mutate` prints for a mutant no case turned red.
        "`SURVIVED`",
        # Round 1's finding 2 and D17: where neither close holds, the
        # finding stays open with no close block, the mutant is named in
        # the memo's row of work not done, and the orchestrator's next act
        # is cited from the section that gives an open finding a home.
        "writes no close block for that finding",
        "`gaps.md` `## Not done`",
        "`docs/running/the-run.md` *The run*",
    ):
        assert fact in mutant, f"{FIX_PASS} *{CLASS_LEADS[2]}* lost {fact!r}"
    # The section of the same file that stops a fix needing a unit the frame
    # does not name, which binds each fix of a path the class owes.
    assert f"*{headings[at - 1][3:]}*" in led(FIX_PASS, CLASS_LEADS[3]), (
        f"{FIX_PASS} *{CLASS_LEADS[3]}* no longer cites the stop for a new unit"
    )


def test_the_review_skill_holds_the_three_class_rules_where_h4_places_them():
    """#1721 and #1724, S7 and H4: the review skill holds the rule that
    marks a finding in a unit an earlier finding named and the rule that
    confirms a close only where the fix covered its class under `## Earlier
    rounds`, and the rule on a paste-ready fix that replaces a mechanism
    after the rule on a paste-ready fix's statements and before the rule on
    a finding closed too early. The proofer opens the skill at step 1 and
    reaches *Earlier rounds* in a verifying round, so a rule elsewhere is
    not read at the act. Seen red against the file before the rules were
    written, and by `agentic mutate` with each of the five leads it names
    and each fact below removed in turn, each failing at its own assertion. What
    each rule asks is the proofer's to read."""
    text = read(REVIEW)
    rounds = opened(section(text, "## Earlier rounds"))
    for lead in (RECURS_LEAD, CONFIRMED_LEAD):
        assert lead in rounds, f"{REVIEW} *Earlier rounds* lost {lead!r}"
    leads = opened(text)
    assert leads.index(REPLACES_LEAD) == (
        leads.index(
            "A paste-ready fix reaches every statement of the fact it repairs, "
            "or names where it stops."
        )
        + 1
    ), leads
    assert leads.index("A finding is not closed too early.") == (
        leads.index(REPLACES_LEAD) + 1
    ), leads
    marks = led(REVIEW, RECURS_LEAD)
    for fact in (
        # The line as the proofer writes it, its value in the shape the
        # reader holds a reference to.
        f"`{fields.RECURS} round-<N>#<n>`",
        # The unit H1 defines, the earlier finding the line names, and the
        # tie between findings of one round.
        "stands in a function or a method where",
        "newest",
        "lowest-numbered",
    ):
        assert fact in marks, f"{REVIEW} *{RECURS_LEAD}* lost {fact!r}"
    # The section whose lists a verifying round reads in a close's `answer:`.
    assert f"`{FIX_PASS}` *{CLASS_HEADING[3:]}*" in led(REVIEW, CONFIRMED_LEAD), (
        f"{REVIEW} *{CONFIRMED_LEAD}* no longer cites the fix pass's section"
    )


def test_the_record_names_the_recurs_line_as_the_reader_spells_it():
    """#1724, S7 and H1: the bullet of the review skill's *The record* that
    names the lines of a finding block names the `recurs:` line in the
    spelling `lib/fields.py#RECURS` holds, so a proofer that writes the
    line as the skill spells it is not refused by the reader. Seen red
    against the bullet before the line was added, and by `agentic mutate`
    with the key removed from it. When the line is owed is the proofer's to
    read."""
    record = section(read(REVIEW), "## The record")
    bullet = record.split("\n- Each finding's section holds one finding block", 1)[1]
    bullet = " ".join(bullet.split("\n- ", 1)[0].split())
    assert f"`{fields.RECURS}`" in bullet, (
        f"{REVIEW} *The record* names no `{fields.RECURS}` line in a finding block"
    )


def test_the_orchestrator_reads_a_recurs_line_as_a_signal_and_routes_nothing():
    """#1724, S7 and *Scope* item 8: the orchestrator's row of signals that
    a run is not converging names a finding that carries a `recurs:` line,
    and the paragraph on a mechanism whose edges each fix pass chased says
    the line marks that signal for one unit, cites the fix pass's section
    the fix pass owes the class by and the round's rule that marks the
    finding, and says the orchestrator routes nothing on the line. Seen red
    against the file before the line was added, and by `agentic mutate`
    with the row's key and each fact below removed in turn, each failing at
    its own assertion. How the orchestrator weighs the signal is the
    proofer's to read."""
    run = section(read(ORCH), "## Orchestrator: the run ends with a verifying round")
    row = next(
        line
        for line in run.split("\n")
        if line.startswith("| The signals that the run is not converging |")
    )
    assert f"`{fields.RECURS}`" in row, f"{ORCH} names no `recurs:` line as a signal"
    chased = led(
        ORCH,
        "Where the signal is one mechanism whose edges each fix pass chased",
    )
    for fact in (
        # The sentence that gives the line its place among the signals; the
        # citation below names the line too, so the key alone would pin
        # nothing of this sentence.
        f"A `{fields.RECURS}` line marks this signal for one unit",
        f"`{FIX_PASS}` *{CLASS_HEADING[3:]}*",
        f"`{REVIEW}` *{RECURS_LEAD[:-1]}*",
        "routes nothing on the line",
    ):
        assert fact in chased, (
            f"{ORCH} *Where the signal is one mechanism* lost {fact!r}"
        )


def test_the_orchestrator_stops_the_fixes_at_a_chains_third_finding():
    """#1829, *Scope* items 3 and 4: the orchestrator's row of signals names
    a chain of findings joined by `reopens:` or `recurs:` lines that reaches
    its third finding, and the paragraph on that chain cites the words of
    `lib/finding_chain.py#REACHED`, says an open `must` gets its fix pass,
    closes every other open finding `deferred #<N>` to an issue and never
    to a fix, and gives a chain's second finding its fix pass. Seen red
    against the file before the row and the paragraph were written, and by
    `agentic mutate` with each fact below removed in turn. Whether a chain
    counts, from the last design change on, is the orchestrator's to read."""
    chain = load_lib_module("finding_chain.py", "finding_chain_for_review_axes")
    run = section(read(ORCH), "## Orchestrator: the run ends with a verifying round")
    row = next(
        line
        for line in run.split("\n")
        if line.startswith("| The signals that the run is not converging |")
    )
    assert "a chain of findings joined by `reopens:` or `recurs:` lines" in row, (
        f"{ORCH} names no chain of findings as a signal"
    )
    stop = led(ORCH, "A chain of findings that reaches its third finding")
    for fact in (
        f'the words `lib/finding_chain.py#REACHED` holds, "{chain.REACHED}"',
        "an open `must` gets its fix pass",
        "closes every other open finding",
        "`deferred #<N>`",
        "never rung 4 and never a fix",
        "A chain's second finding, a first reopen among them, gets its fix pass",
        "Only a design change ends the stop",
    ):
        assert fact in stop, f"{ORCH} *A chain of findings* lost {fact!r}"


def test_the_proofer_reads_where_the_diff_put_each_subject_the_frame_placed():
    """#1727, A17 and *Scope* item 8: for each *Scope* item that places a
    subject in a module of its own and each `chosen` row that places a unit
    in another subject's class or file, the round reads where the diff put
    the subject's logic. Logic added to another subject's file where the
    frame placed it apart is a finding, and a call into the subject's module
    is wiring and no finding. Seen red against the definition before the
    rule was written, and by `agentic mutate` with each fact below broken
    in turn. The finding's `kind:` is the one the review skill's *The
    record* gives every finding by its ground, and since #1748 the rule no
    longer says so a second time, so the case holds the bullet there.
    Whether a diff's unit is logic or wiring is the proofer's to judge."""
    rule = led(PROOFER, PLACEMENT_LEAD)
    for fact in (
        # The two places of the frame a placement stands in, which the
        # round opens.
        "*Scope* item",
        "`chosen` row",
        "a module of its own",
        # What the round reads in the diff, and its two outcomes.
        "where the diff put that subject's logic",
        "is a finding",
        "is wiring and no finding",
    ):
        assert fact in rule, f"{PROOFER} *{PLACEMENT_LEAD}* lost {fact!r}"
    record = " ".join(section(read(REVIEW), "## The record").split())
    for fact in (
        # The bullet that gives every finding its `kind:`, and the value a
        # finding takes where its ground is a `chosen` row that placed a
        # unit in another subject's file.
        "`kind:` names which of the round's reads found the defect",
        "`decision changed`, where it is a `chosen` row",
    ):
        assert fact in record, f"{REVIEW} *The record* lost {fact!r}"


def test_the_proofer_judges_each_file_grown_past_the_guide():
    """#1727, A18, H5 and *Scope* item 9: for each notice of the pull
    request check naming a file the change grew past the guide, the round
    reads the file at the target and judges whether it holds one subject
    or more. One subject is a line under `## Confirmations` that opens with
    `One subject:`, which the settle counts with `git grep -F`; more is a
    `should` finding to split the file that quotes the notice and names
    the subjects and the cut. A verifying round weighs a notice only for a
    file its fix range changed. Seen red against the definition before the
    rule was written, and by `agentic mutate` with each fact below broken
    in turn. Which subjects a file holds is the proofer's to judge."""
    rule = led(FILE_LENGTH, GREW_LEAD)
    for fact in (
        # What the round reads, and when.
        "at the target",
        "one subject or more",
        # H5's line: its section, its opening words and the template that
        # shows it, which the settle's count and the inspector read.
        "`## Confirmations`",
        "outside every block",
        "`One subject:`",
        f"`{ROUND_TEMPLATE}`",
        # The finding more than one subject is, and what it holds.
        "`should` finding to split the file",
        "quotes the notice",
        "where the cut falls",
        # The bound of a verifying round.
        "A verifying round weighs such a notice only for a file its fix range changed",
    ):
        assert fact in rule, f"{FILE_LENGTH} *{GREW_LEAD}* lost {fact!r}"


def test_the_proofer_finds_each_refusal_of_the_key_and_each_exception_nobody_decided():
    """#1727, A19, D11 and *Scope* item 9: a refusal the pull request check
    prints for the `File length` key, a file past the limit among them, is
    a `must` finding and not a refusal the round leaves standing, and an
    entry a diff adds to the key's `exceptions` is a finding unless the
    frame names it, since its reason is a person's to give. Seen red
    against the definition before the rule was written, and by `agentic
    mutate` with each fact below broken in turn. What the frame names is
    the proofer's to read."""
    rule = led(FILE_LENGTH, LIMIT_LEAD)
    for fact in (
        # The refusal of a file past the limit, located at the file.
        "past the key's `limit`",
        "located at that file",
        # The bound of step 7 that the refusal falls outside.
        "never a refusal the round leaves standing",
        # The entry a diff adds, and the three places of the frame that
        # decide one.
        "`exceptions`",
        "a *Scope* item, a `chosen` row or an answered row of `frame/questions.md`",
        "a person's to give",
    ):
        assert fact in rule, f"{FILE_LENGTH} *{LIMIT_LEAD}* lost {fact!r}"


def test_step_seven_sends_each_line_on_the_key_to_the_rules_that_weigh_it():
    """#1727, *Scope* item 9: the proofer's step 7 runs the pull request
    check over its record, and the lines the check prints for the `File
    length` key are not lines of the record. The step sends the proofer to
    the file that holds the rules that weigh them, where the run prints one,
    and names the one refusal of the record it leaves standing, so a refusal
    of the key is not read as a second such refusal. The step's second
    condition, a diff that changes the key, is held by
    `tests/text/test_a_moved_rule_leaves_its_definition.py`. Seen red against
    the step before the path was written, and by `agentic mutate` with each
    fact below broken in turn."""
    said = step(PROOFER, 7)
    for fact in (
        # The file that holds the two rules, and the first condition on
        # which the step opens it.
        f"`{FILE_LENGTH}`",
        "Where the run prints one",
        # The one refusal of the record the round leaves standing.
        "the one refusal of your record you leave standing",
    ):
        assert fact in said, f"{PROOFER} step 7 lost {fact!r}"


def test_the_round_template_shows_the_one_subject_line():
    """#1727, H5 and *Scope* item 9: the round record's template shows the
    proofer's line for a grown file that still holds one subject, as prose
    under `## Confirmations` outside every block, opening with the words
    the settle counts. Seen red against the template before the line was
    added. What the line says of the file is the proofer's to write."""
    confirmations = section(read(ROUND_TEMPLATE), "## Confirmations")
    fenced, lines = False, []
    for line in confirmations.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced:
            lines.append(line)
    # A prose line of the section, outside every block, opening with H5's
    # words and the path in backticks.
    assert any(line.startswith("One subject: `") for line in lines), (
        f"{ROUND_TEMPLATE} *Confirmations* shows no `One subject:` line "
        "outside its blocks"
    )
