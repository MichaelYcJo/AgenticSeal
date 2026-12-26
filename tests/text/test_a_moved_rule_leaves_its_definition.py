"""A rule moved out of a definition does not stay behind in it.

Q2 of #107 answered *full*: `skills/agent-contract/SKILL.md` is the single
home for every universal rule, and each `agents/*.md` keeps only its own
application. That no definition carries a contract rule's own sentences is
`tests/text/test_no_passage_is_pasted_into_a_second_file.py`'s, which reads
every pair of the contract and a definition by runs of
`skills/settle/scripts/passages.py#WINDOW` words; the comment over `WINDOW`
holds the measurement that chose it.

What this module holds is what that check does not read. An act moved out of
`agents/crafter.md` to another file does not come back into it. Each kept
application still names what it cites. And the rules the proofer and the
crafter kept from their rewrites (#957, #967) still name what their readers
resolve.

A definition MAY cite a rule by its number and say what the rule means for
its own role, in its own words -- that is the application form, and phases 3
and 4 of #107 kept several deliberately: the proofer's audit of the
`unverified` label, its `## Not judged` row, the #36 cost of a prompt landing
during a round; the crafter's hand-back as the place both answers land. Every
one of those is about one agent, and none of them is the rule. A definition
restating a universal rule in fresh words is a reviewer's finding.
"""

import os
import re

import pytest
from conftest import ROOT, read, section
from conftest import flattened as flat
from conftest import opening as opening_of

# No TARGET: its cases hold the acts and the applications each definition under agents/ keeps, and the rules the proofer and the crafter kept from their rewrites.


# --- an act that moved to another file does not stay behind ------------------

# The routing batch moved out of `agents/crafter.md` (#419) and stands in
# `skills/implement/routing-question.md`, and the crafter's *Never* forbids
# the act: "Ask a person anything".
CRAFTER = os.path.join(ROOT, "agents", "crafter.md")

MOVED_OUT_OF_CRAFTER = {
    # The question form `skills/implement/routing-question.md` asks the
    # routing batch in, which a crafter would act on were it written in its
    # definition.
    "the routing batch": ("`multiSelect`",),
    # #1628 and #1629 moved the builder's rules to `skills/implement/SKILL.md`
    # *1.* and *2.*, where an orchestrator that builds reads them too, and
    # the definition cites each by its lead. Each is named by a code span
    # only its paragraph held. The frame rule's paragraph held none of its
    # own, so its lead with the bold marks stands for it, which a citation
    # in italics does not hold.
    "the frame rule": ("**The frame is judged before it is built to.**",),
    "the rule on a new test's group": ("`agentic layout --pairs`",),
    "the rule on committing before a mutation": ("`git checkout -- <file>`",),
    "the mutation rule": ("`--timeout`", "`-p no:xdist`"),
    "the runner rule": ("`bin/`",),
    "the rule on reading the range whole": ("`git grep`",),
    # The *Never* line the builder's rule **The build holds to the request**
    # took, by its words, since it held no code span.
    "the request's bound": ("no TODO stub in a core path",),
}


def test_the_crafter_claims_no_act_another_definition_owns():
    """S13 and S14's first half. One case per act, so a failure names which.

    Pasting the act back is an edit that only ADDS, which a presence-only
    suite cannot catch. Whether a sentence of the crafter's definition hands
    it another act its *Never* forbids is the proofer's to read. A builder's
    rule pasted back is a second copy of the rule in
    `skills/implement/SKILL.md`, and the two drift (#1628, #1629).
    """
    crafter = flat(read(CRAFTER))
    for act, phrases in MOVED_OUT_OF_CRAFTER.items():
        for phrase in phrases:
            assert flat(phrase) not in crafter, (
                f"`agents/crafter.md` carries {act} again: {phrase!r}. The act "
                "stands in another file, and a definition that keeps its words "
                "is a second statement of it, or an instruction to perform an "
                "act its *Never* forbids"
            )


def test_a_citation_is_not_a_copy():
    """The other direction, which matters more than it looks.

    A check that flagged the application forms would be worse than no check:
    the definitions would be rewritten to satisfy it, and what they would
    lose is the half that is actually theirs. So what each kept application
    cites is named; that its prose holds no contract rule's own words is the
    paste test's, and its words are the proofer's to read."""
    kept = {
        ("agents", "proofer.md"): (
            # The contract rule number the proofer's application cites.
            "rule 9",
            # The round record's heading the proofer writes a row of.
            "`## Not judged`",
        ),
    }
    for parts, phrases in kept.items():
        haystack = flat(read(os.path.join(ROOT, *parts)))
        for phrase in phrases:
            assert phrase in haystack, (
                f"{'/'.join(parts)} lost its own application: {phrase!r}"
            )


# --- the proofer's own rules from the 0.22.0 run (#957) -----------------------


def test_the_proofer_checks_its_record_in_the_branch_worktree():
    """The hand-back check reads the tree the record is in (#957 round 1,
    finding 8).

    `chain_check.py`'s `--root` defaults to the session's directory, which is
    the main checkout where the branch has a worktree of its own, so a check
    with no `--root` passes or refuses on files that do not hold the record.
    Every eval case runs in one tree, so none can see it; this case reads the
    command."""
    with open(os.path.join(ROOT, "agents", "proofer.md"), encoding="utf-8") as f:
        text = " ".join(f.read().split())
    # The command the proofer runs at its hand-back, with the `--root` that
    # points it at the branch worktree.
    assert (
        "chain_check.py --baseline <base> --root <the branch worktree> --worktree"
        in text
    ), "the proofer's hand-back check names no `--root`, so it reads the session's tree"


def test_the_proofer_keeps_its_rule_on_the_records_a_round_reads():
    """#1472, Scope item 7, and #1703, H2. The proofer's rule on the records
    a round reads is the one `skills/code-review/orchestration.md`,
    `agents/inspector.md` step 4 and `skills/implement/agentic-route.md`
    *Under agentic* cite by its lead. #1703 narrowed it from every record
    that states the present to the records a later step acts on, and
    rewrote the lead with it. What the rule says is the proofer's to
    read."""
    text = flat(read(os.path.join(ROOT, "agents", "proofer.md")))
    # The rule's bold lead, which `skills/code-review/orchestration.md` cites
    # in its verifying round's *Target* row and a reader of that row
    # resolves here.
    lead = (
        "**A round reads the records a later step acts on, for what their "
        "reader will do with them.**"
    )
    assert lead in text, "`agents/proofer.md` lost its rule on the records"


# --- the crafter's own rules from its rewrite (#967) ---------------------------


IMPLEMENT = os.path.join(ROOT, "skills", "implement", "SKILL.md")


def lead_paragraph(text, lead):
    """The paragraph of TEXT that opens with **LEAD**, as written, or ""
    where none does."""
    for paragraph in text.split("\n\n"):
        # A lead may wrap across lines, as #1318's does.
        if " ".join(paragraph.split()).startswith(f"**{lead}**"):
            return paragraph
    return ""


def crafter_rule(lead):
    """The `## Rules` paragraph of `agents/crafter.md` that opens with **LEAD**,
    as written, or "" where none does."""
    return lead_paragraph(section(read(CRAFTER), "## Rules"), lead)


def builder_rule(lead):
    """The `## Procedure` paragraph of `skills/implement/SKILL.md` that opens
    with **LEAD**, as written, or "" where none does."""
    return lead_paragraph(section(read(IMPLEMENT), "## Procedure"), lead)


def order_of_work():
    """`agents/crafter.md` *Order of work*, flattened."""
    text = read(CRAFTER)
    return flat(section(text, "## Order of work"))


# One of the rules decision 1 of #967 names, by its lead and what its
# paragraph names that a reader acts on. The rule's words are the proofer's
# to read.
CRAFTERS_RULES = {
    # #1148 moved the rule to `skills/implement/SKILL.md` *2.*, where a
    # session that builds reads it too; the definition keeps its application.
    "A stop at three failed fixes is handed back.": (
        # The section the crafter resolves for the rule.
        "`skills/implement/SKILL.md` *2. Implement test-first, and let each rule "
        "name its test*",
    ),
}

# The builder's rules #1628 and #1629 moved to `skills/implement/SKILL.md`
# *2.*, so that an orchestrator that builds reads them too, each with the
# facts its paragraph holds: the other rule decision 1 of #967 names, and
# the rule on a new case's group.
BUILDERS_RULES = {
    # The lead `skills/verify/scripts/mutation_check.py` and step 6 of
    # `agents/crafter.md` cite in italics.
    "Commit before a mutation run, and restore from `agentic mutate`'s copy.": (
        # The command whose revert the rule warns of, and the command whose
        # copy restores the file.
        "`git checkout -- <file>`",
        "`agentic mutate`",
    ),
    # #1629 listed it among the rules that bound no orchestrator that
    # builds, and it had no case in the definition (round 1 finding 2).
    "A new test starts from its group.": (
        # The command a builder runs for a new case's group where the test
        # files declare `TARGET`.
        "`agentic layout --pairs`",
    ),
}


def test_the_crafters_rules_name_what_their_readers_resolve():
    """T3 of #967: S4's rules each keep their paragraph and what it names
    that a reader acts on, the crafter's own in its definition and the
    builder's in `skills/implement/SKILL.md`.

    These have no eval case that plants their breach, so a later trim could
    drop either with every grader green — #107's failure, a rule that left
    the repository while the suite passed."""
    for rules, find, where in (
        (CRAFTERS_RULES, crafter_rule, "`agents/crafter.md`"),
        (BUILDERS_RULES, builder_rule, "`skills/implement/SKILL.md`"),
    ):
        for lead, facts in rules.items():
            paragraph = find(lead)
            assert paragraph, f"{where} lost the rule {lead!r}"
            said = flat(paragraph)
            for fact in facts:
                assert fact in said, f"{lead!r} lost {fact!r}"


READ_WHOLE = (
    "Then the builder reads its range, and the records it writes, whole against HEAD."
)
ACCOUNT = (
    "The account of that read quotes its commands and describes no read in other words."
)
CONTRADICTED = (
    "A statement HEAD contradicts is fixed where the builder writes it, and "
    "named where it does not."
)


def fix_pass_rule(lead):
    """The paragraph of `skills/implement/fix-pass.md` *The narrow set, then
    the read of the range* that opens with **LEAD**, as written, or "" where
    none does."""
    return lead_paragraph(section(read(FIX_PASS_FILE), NARROW_SET), lead)


def test_the_builder_reads_its_range_and_the_records_whole_before_it_closes():
    """#1318, Scope item 2. 35 of the 37 `regression:` findings of 0.27.0 to
    0.30.1 stood in the fixing party's own diff or in its work item's
    records (`frame/design.md` G9), a set closed enough to read whole. So
    after its last commit the builder of a fix pass reads its range hunk by
    hunk and the records that state the present, fixes what it writes, has
    the frame's statements folded, and calls only the tree-wide search a
    sample.

    #1472 moved the closed set's reason and the proofer's share out of
    contract rule 12, which every agent preloads, into this rule: reading it
    whole is rule 12's second method, and neither a sample's unreached part
    nor what is not finished is left to the proofer. #1624 gave it
    `agentic range`, the command that prints what it asks to be read.

    #1787 printed whole in a fix pass only the two records the builder
    writes, since no account and no judgment row held a catch from the
    whole print of the other four. A statement of those four that no hunk
    reaches is read by the party that reads the pass next, which the rule
    names.

    #1926 took the read from a phase, whose reads cost 6% to 12% of a run
    and caught one comment and three sentences, and left it to the fix
    pass, whose catch record #1318's count is. The rule stands in the fix
    pass's own section, and the command prints one form and takes no
    `--fix-pass`."""
    paragraph = fix_pass_rule(READ_WHOLE)
    assert paragraph, (
        "*The narrow set, then the read of the range* lost its rule on reading "
        "the range whole"
    )
    said = flat(paragraph)
    for fact in (
        # The command the builder runs to print the read, as it types it.
        "`agentic range <item> --from <commit> --out <file>`",
        # The line of the round record whose commit the range starts after.
        "`target:`",
        # The command the builder runs for the other statements of a rule.
        "`git grep`",
        # The file and the heading the builder writes what it did not finish
        # under.
        "`gaps.md` `## Not done`",
        # The contract rule whose second method the closed set is read by.
        "contract rule 12",
        # The two records the file prints whole.
        "the file holds `gaps.md` and `changelog.md` whole",
        # The parties that read whole, after the pass, a frame or
        # `routing.md` statement no hunk of its range reaches.
        "`agents/proofer.md` *Order of work*",
        "`agents/inspector.md` *Rules*",
        # The builder's rule the pass resolves for what it does with a
        # statement HEAD contradicts.
        f"`skills/implement/SKILL.md` *{CONTRADICTED[:-1]}*",
    ):
        assert fact in said, f"the rule lost {fact!r}"
    # The flag the command no longer takes (#1926, H2).
    assert "--fix-pass" not in said


def test_the_builders_read_of_a_hunk_stops_at_the_bound_the_file_names():
    """#1705, design A11. `agentic range` cuts each hunk's paragraph and unit
    at a bound, so the rule says where the builder finds the bound and a
    cut, and that the lines a cut kept out are outside the closed set: a
    rule that sent the builder to every cut hunk's unit would restore the
    read the bound removes. Whether the sentences mean it is the round's
    reading."""
    said = flat(fix_pass_rule(READ_WHOLE))
    for fact in (
        # The line of the range file that names the bound.
        "the bound the file's second line names",
        # Where the file marks a hunk the bound cut.
        "says so on its header line",
        # The lines a cut kept out are outside the set read whole.
        "The lines the bound kept out of a hunk are not in that set",
        # When the builder reads those lines, and where.
        "opens the path at HEAD for them only where it cannot tell without them",
    ):
        assert fact in said, f"the rule lost {fact!r}"


def test_the_account_of_the_read_quotes_its_commands_where_each_builder_writes_it():
    """#1624. The account of the read was asked for as a description, which
    a writer fills with the rule's words, and three accounts of #1623's run
    described more than their commands printed. The account quotes the
    commands, and the rule names where the crafter and the orchestrator each
    write it; whether an account says more than its commands is the next
    round's reading.

    #1787: builders that did not read a file to its last line said so in
    places no record kept, so the account names the line the read reached,
    and for a read that stopped short what was read in place of the rest.
    #1926 moved the account with the read into the fix pass's section."""
    said = flat(fix_pass_rule(ACCOUNT))
    for fact in (
        # The command whose line the account quotes as typed.
        "`agentic range`",
        # The line of the file the read reached, beside the command's lines.
        "the line of the file the read reached",
        # What a read that stopped short states in place of the lines it
        # did not read.
        "what it read in their place",
        # The command of the sample the account quotes.
        "`git grep`",
        # Where the crafter writes it.
        "The crafter writes the account in its hand-back.",
        # Where the orchestrator writes it, and where a pass with no close
        # block puts it.
        "`answer:`",
        "the account goes into `gaps.md` `## Not done`",
    ):
        assert fact in said, f"the account's rule lost {fact!r}"


def test_a_phase_closes_without_the_read_of_its_range():
    """#1926, design A7. A phase's builder runs no `agentic range` and
    reads no range file. Since #2090 the plan's last phase makes the two
    reads of `skills/implement/sentences-against-the-code.md` over the work
    item's commits. What a builder does with a statement HEAD
    contradicts stays stated for it in `skills/implement/SKILL.md`, since
    the orchestrator rewrites in place each frame statement a
    hand-back names, and the paragraph opening **A name is not folded**
    cites the builder's record of a difference there. Shown red against the
    texts before #1926, which held the read for a phase."""
    for path, where in (
        (IMPLEMENT, "`skills/implement/SKILL.md`"),
        (CRAFTER, "`agents/crafter.md`"),
    ):
        assert "agentic range" not in read(path), f"{where} still names `agentic range`"
    paragraph = builder_rule(CONTRADICTED)
    assert paragraph, (
        "`skills/implement/SKILL.md` lost its rule on a statement HEAD contradicts"
    )
    said = flat(paragraph)
    for fact in (
        # A phase makes no read of its range, and the last phase makes the
        # two reads of the file that holds them (#2090).
        "A phase reads no range file",
        "The plan's last phase makes the two reads of "
        "`skills/implement/sentences-against-the-code.md`",
        "a phase that a later row follows makes neither",
        # The section that holds the read for a fix pass.
        "`skills/implement/fix-pass.md` *The narrow set, then the read of the range*",
        # The files the builder fixes a contradicted statement in.
        "`gaps.md`, `changelog.md`, the phase record and the phase's Status cell",
        # What the crafter's hand-back names for the orchestrator's
        # rewrite in place.
        "the crafter names in its hand-back with its coordinate and the fact HEAD gives",
        # The paragraph that gives a difference no rewrite, and where the
        # builder records the difference then.
        "the paragraph opening **A name is not folded** of "
        "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision "
        "made after the frame is committed*",
        "`trail/phases/phase-N.md`'s `## What this phase found`",
        "no statement to fold",
    ):
        assert fact in said, f"the rule lost {fact!r}"
    citation = f"`skills/implement/SKILL.md` *{CONTRADICTED[:-1]}*"
    # Step 10 sends the hand-back's statements to the rule.
    assert citation in order_of_work(), "step 10 no longer cites the rule"
    # The paragraph opening **A name is not folded** cites it for the
    # builder's record of a difference, in the file #2032 cut from the order
    # of `skills/implement/orchestration.md`.
    decisions = flat(
        read(os.path.join(ROOT, "skills", "implement", "decisions-after-the-frame.md"))
    )
    assert citation in decisions, (
        "`skills/implement/decisions-after-the-frame.md` no longer cites the rule "
        "for the record of a difference"
    )
    # The fix pass's section holds the command and the account's rule.
    assert fix_pass_rule(READ_WHOLE) and fix_pass_rule(ACCOUNT)


BUILDER = (
    "The builder is the party that builds a phase or makes a fix pass: the "
    "crafter or the orchestrator."
)


def test_the_builder_is_the_orchestrator_where_the_session_builds():
    """#1628 and #1629. A rule bound to the crafter alone bound no
    orchestrator that built a phase where `routing.md` answers
    `Implementation` with `the session`, nor its fix after the last round,
    so its mutation runs and its whole read were asked of nobody. The
    paragraph names the builder, the routing answer under which the
    orchestrator builds, and the contract that binds it as the builder."""
    said = flat(builder_rule(BUILDER))
    for fact in (
        # The routing row and its answer under which the orchestrator builds
        # every phase.
        "`Implementation`",
        "`the session`",
        # The contract whose rules bind the builder, which the orchestrator
        # opens.
        "`skills/agent-contract/SKILL.md`",
    ):
        assert fact in said, f"the builder paragraph no longer says {fact!r}"


FIX_PASS_FILE = os.path.join(ROOT, "skills", "implement", "fix-pass.md")
ROUND_RECORD_FORM = os.path.join(ROOT, "docs", "forms", "the-round-record.md")


def test_the_fix_pass_follows_its_own_file_and_the_form_states_the_close_block():
    """The fix pass's procedure stands in `skills/implement/fix-pass.md`,
    which the crafter opens at step 9 (#1471). The file cites the form's two
    paragraphs on the close block, the contract rule a procedure step is read
    under, the field its answer goes in and the builder's rule on reading the
    range whole; the form states the close block's `verdict:` values and its
    `location:` line. The block's grammar is `lib/fields.py`'s and is held
    there."""
    said = flat(read(FIX_PASS_FILE))
    for fact in (
        # The two sections of the form a fix pass resolves for the close
        # block's values and its `location:` line (#1471).
        "`docs/forms/the-round-record.md` *A finding's `verdict:` decides it, "
        "and the orchestrator acts on its severity*",
        "`docs/forms/the-round-record.md` *The fix pass appends one close block "
        "per finding and edits nothing else in the file*",
        # The contract rule a fix pass resolves for the two `agentory/` roots a
        # procedure step is read in.
        "contract rule 11",
        # The field the fix pass writes its own wording of a fix into.
        "`answer:`",
        # The builder's rule a fix pass resolves for what it does with a
        # statement its read shows HEAD contradicts (#1926).
        f"`skills/implement/SKILL.md` *{CONTRADICTED[:-1]}*",
    ):
        assert fact in said, f"`skills/implement/fix-pass.md` lost {fact!r}"
    form = flat(read(ROUND_RECORD_FORM))
    for fact in (
        # The close block's `verdict:` values, which `lib/fields.py` matches.
        "`fixed <commit>`",
        "`rejected`",
        "`deferred <home>`",
        "`deferred <where it was repaired>`",
        # The field a close block carries where its fix went elsewhere.
        "`location:`",
    ):
        assert fact in form, f"`docs/forms/the-round-record.md` lost {fact!r}"
    # The path the crafter opens at step 9 in a fix pass.
    assert "`skills/implement/fix-pass.md`" in order_of_work(), (
        "step 9 no longer sends a fix pass to `skills/implement/fix-pass.md`"
    )


NARROW_SET = "## The narrow set, then the read of the range"


def test_whoever_makes_the_fix_pass_makes_the_reading_of_the_range():
    """#1623, Scope item 1. A fix pass is the crafter's or the
    orchestrator's. Bound to the crafter alone, the reading of the range and
    the records whole was asked of nobody in the orchestrator's pass, and
    one fact stated in several records was fixed one sentence at a time
    (owlery#236). Since #1628 and #1629 the rule names the builder. Since
    #1926 the read is the fix pass's alone and stands in this section, with
    the commit its range starts after, the command its file is written
    with, the fold before the close blocks and where the orchestrator
    writes the account, and the section cites
    `skills/implement/SKILL.md` for what every builder does with a
    statement HEAD contradicts."""
    text = read(FIX_PASS_FILE)
    narrow = flat(section(text, NARROW_SET))
    for fact in (
        # The builder's rule the pass resolves for a statement HEAD
        # contradicts, and the pass's own rules on the reading and on its
        # account (#1926).
        f"`skills/implement/SKILL.md` *{CONTRADICTED[:-1]}*",
        f"**{READ_WHOLE}**",
        f"**{ACCOUNT}**",
        # The line of the round record whose commit the range starts after.
        "`target:`",
        # The command a fix pass writes its range file with.
        "`agentic range <item> --from <commit> --out <file>`",
        # The section the orchestrator corrects a frame or `routing.md`
        # statement by, as it corrects one a crafter's hand-back names, which
        # #2032 cut from the order of `skills/implement/orchestration.md`.
        "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a "
        "decision made after the frame is committed*",
        # The field the orchestrator writes the read's account into, in
        # place of the crafter's hand-back.
        "`answer:`",
        # The file and the heading what the pass did not finish goes under.
        "`gaps.md` `## Not done`",
    ):
        assert fact in narrow, (
            f"*The narrow set, then the read of the range* no longer says {fact!r}"
        )


def test_a_fix_pass_takes_the_runs_its_fixes_reach_and_writes_the_row_of_each_it_does_not():
    """#1702, design *Scope* item 26. Crafter step 9 runs a fix pass in
    place of step 7, where a phase takes its runs on the real path and
    writes the `gaps.md` row of each it does not take, and the sentence on
    the commands a fix pass runs named the suites' commands alone. So a fix
    that changed a promise's path reached the orchestrator with no row to
    close and none the inspector reads. The sentence names the run, the
    row, who the row names, and that a row closed before the fix does not
    stand for the run. Whether a path a fix changed is one a promise's run
    covers is the fix pass's judgment, and the proofer's to read."""
    text = read(FIX_PASS_FILE)
    narrow = flat(section(text, NARROW_SET))
    for fact in (
        # The cell of `frame/plan.md` a fix pass reads its commands and runs
        # from.
        "*Verified by*",
        # The run a fix pass takes beside the suites' commands.
        "the run on the real path of each promise whose run covers a path "
        "the fixes changed",
        # The label a promise goes back with, a word of contract rule 4.
        "`unverified`",
        # The file and heading the fix pass writes the promise's row under.
        "`gaps.md` `## Not verified`",
        # The section the orchestrator, the row's answerer, takes the run in,
        # which stands in `skills/implement/before-the-preflight.md` since
        # #2032. The case reads this citation by the words around it.
        "the orchestrator, followed by the citation of "
        "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
        "the real path*",
        # The file whose row names a person for a run.
        "`frame/questions.md`",
        # A row closed before the fix is no record of the run after it.
        "a row closed before the fix does not",
    ):
        assert fact in narrow, (
            f"*The narrow set, then the read of the range* no longer says {fact!r}"
        )


def test_a_fix_pass_reads_a_promises_run_from_every_phases_cell():
    """#1702, design *Scope* item 28, round 2's finding 3. The sentence read
    the runs on the real path from the cells of the phases whose paths the
    fixes changed, and a promise stands in the cell of the phase that
    delivers it. A run on the real path starts the product, so a fix to a
    later phase's path reached a promise of an earlier phase that nobody
    ran again. The suites' commands come from the cells of the phases the
    fixes changed, and the runs from the cell of every phase. Which
    promise's run covers a changed path is the fix pass's judgment, and the
    proofer's to read."""
    text = read(FIX_PASS_FILE)
    narrow = flat(section(text, NARROW_SET))
    # The cells the suites' commands are read from.
    suites = "From the cells of the phases whose paths the fixes changed, it takes the command of each suite"
    assert suites in narrow, narrow
    # The cells the runs on the real path are read from, in the sentence
    # that takes the run.
    every = narrow.index("From the cell of every phase")
    run = narrow.index(
        "it takes the run on the real path of each promise whose run covers a path the fixes changed",
        every,
    )
    assert ". " not in narrow[every:run], (
        "the run on the real path is no longer read from the cell of every phase"
    )
    # The sentence that read both from the changed phases' cells alone.
    assert (
        "cells of the phases whose paths the fixes changed give the builder"
        not in narrow
    ), "the sentence still reads the runs from the changed phases' cells alone"


def test_the_crafters_hand_back_names_the_follow_up_file():
    """Round 1 of #967: step 10 hands back what the crafter may not record
    itself, and names the file a leftover goes to, which the orchestrator
    files from."""
    text = read(CRAFTER)
    order = flat(section(text, "## Order of work"))
    # The path `agentory/follow-up.md`, the code span, where the orchestrator
    # files a leftover the hand-back names.
    assert "a leftover for `agentory/follow-up.md`" in order, (
        "step 10 no longer names the file a leftover goes to"
    )


def crafter_step(n):
    """Step N of `agents/crafter.md` *Order of work*, flattened."""
    text = read(CRAFTER)
    order = section(text, "## Order of work")
    steps = re.split(r"\n(?=\d+\. )", order)
    return flat(next(step for step in steps if step.startswith(f"{n}. ")))


def test_the_crafter_labels_a_promise_executed_only_from_its_run_on_the_real_path():
    """#1702, design *Scope* item 15. In owlery #474 a crafter read that the
    run "would have" taken the real port, and the first real run was the
    inspector's. The step that runs the phase's set takes each run on the
    real path the plan's cell names, and the hand-back labels a promise
    `executed` only from that run. Which run excuses which party is the
    proofer's to read against `agents/framer.md`."""
    run, hand_back = crafter_step(7), crafter_step(10)
    # The run the crafter takes, and the cell of `frame/plan.md` it reads
    # that run from.
    for fact in ("run on the real path", "*Verified by*"):
        assert fact in run, f"step 7 no longer names {fact!r}"
    # The run a promise's claim stands on, and the two labels the crafter
    # writes for it, each a word of contract rule 4.
    for fact in ("real path", "`executed`", "`unverified`"):
        assert fact in hand_back, f"step 10 no longer names {fact!r}"


def test_the_crafter_hands_back_each_choice_it_took_and_each_gap_it_filled():
    """#1712, design *Scope* item 12, S6 and S7. A crafter's choice of a
    silence the frame left and its fill of a silence the frame missed read
    alike, so no fill reached the framer. Step 10 names both in the
    hand-back and cites the builder's rule for what each is. Whether the
    step's words agree with that rule is the proofer's to read."""
    hand_back = crafter_step(10)
    missing = [
        fact
        for fact in (
            # The verdict opening of the row a choice is taken from (design
            # *Data & interfaces* H3), and the table that holds it.
            "a `left to the build` row of `frame/plan.md` *Alternatives considered*",
            # The gap the orchestrator sends to the framer.
            "each gap of the frame you filled",
            # The builder's rule, which says what a gap is (H4).
            "`skills/implement/SKILL.md` *The frame is judged before it is built to*",
        )
        if fact not in hand_back
    ]
    assert not missing, f"step 10 no longer names {missing}"


# The citation a crafter writes into the row of a run it hands the
# orchestrator, as words of the row's `answerer:` line: the section that says which runs
# are the orchestrator's and how it closes each row, cut from the order of
# `skills/implement/orchestration.md` in #2032.
RUNS_CITATION = (
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the "
    "real path*"
)


def test_the_crafter_hands_a_run_it_does_not_take_to_the_orchestrator():
    """#1702, design *Scope* item 22, round 1's finding 2. A run the cell
    gave the crafter that it could not take went back `unverified` with no
    party to take it, and no record of a run the orchestrator took stood
    anywhere a later party read. Step 7 writes the promise's row and names
    the section where the orchestrator takes the run. What the row says is
    the proofer's to read."""
    run = crafter_step(7)
    for fact in (
        # The file and heading the crafter writes the promise's row under.
        "`gaps.md` `## Not verified`",
        # The section the row's answerer takes the run in.
        RUNS_CITATION,
    ):
        assert fact in run, f"step 7 no longer names {fact!r}"


def assert_the_row_carries_the_citation(sentence, where, column, cites, reader):
    """The sentence in WHERE that writes a promise's row of `gaps.md` names
    the row's line (COLUMN), gives the citation of the order's section as
    words of that line after the orchestrator's name (CITES), says for which READER
    it stands there, and attaches the section to no act of the writer's
    own. Each text writes the row in its own words, which the passage check
    of `tests/text/test_no_passage_is_pasted_into_a_second_file.py` asks of
    a definition and a skill, so the words are the caller's."""
    # The line of `templates/records/sdd-gaps.md`'s block the citation stands in.
    assert column in sentence, f"{where} no longer names the row's line"
    cell = sentence.index(column)
    # The line names the orchestrator and holds the citation as its words.
    assert cites in sentence[cell:], (
        f"{where} no longer writes the citation into the row's line"
    )
    names = sentence.index(cites, cell)
    # Who the citation is for: the party that closes the row and the party
    # that reads it.
    assert reader in sentence[names:], (
        f"{where} no longer says whom the row's citation is for"
    )
    # The clause that attached the section to the writer's own act, which a
    # crafter read as a section to open.
    for clause in (f"as {RUNS_CITATION} states", f"where {RUNS_CITATION} places it"):
        assert clause not in sentence, (
            f"{where} still attaches the section to its own act"
        )


def test_step_7_writes_the_order_citation_into_the_row_it_hands_the_orchestrator():
    """#1702, design *Scope* item 43. Step 7 had the crafter write the row
    "as" the order's section "states", and a crafter spawned from it opened
    `skills/implement/orchestration.md` to learn how. The step gives the
    citation as words of the row's `answerer:` line, for the orchestrator that closes
    the row, whom #2066 left as its one reader."""
    assert_the_row_carries_the_citation(
        crafter_step(7),
        "step 7",
        column="whose `answerer:` line names who takes the run",
        cites=f"that line names the orchestrator and cites {RUNS_CITATION}",
        reader="the section where the orchestrator takes the run and closes the row",
    )


def test_the_fix_pass_writes_the_order_citation_into_the_row_it_hands_the_orchestrator():
    """#1702, design *Scope* item 43. The fix pass's sentence had the row
    name the orchestrator "where" the order's section "places it", the form
    step 7 had. It gives the row step 7's form, and reads the same for the
    crafter's pass and the orchestrator's. The case reads the section's
    first paragraph alone: the next one cites the same section for the
    orchestrator's own fold, an act the citation does state."""
    text = read(FIX_PASS_FILE)
    paragraph = flat(section(text, NARROW_SET).strip().split("\n\n")[0])
    assert_the_row_carries_the_citation(
        paragraph,
        "the fix pass's sentence",
        column="whose `answerer:` line names the party that takes the run",
        cites=f"the orchestrator, followed by the citation of {RUNS_CITATION}",
        reader="which tells the orchestrator that closes the row",
    )


def test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file():
    """#1702, design *Scope* item 43. The sentence under the title of
    `skills/implement/SKILL.md` barred the crafter from
    `skills/implement/orchestration.md`, and gave it everything below,
    where sentences cite that file. A crafter read a citation as a section
    to open. The sentence keeps the bar, names the second orchestrator's
    file beside it, and says once what such a citation is to a crafter."""
    text = read(IMPLEMENT)
    under_the_title = opening_of(text, "# implement, spec-driven implementation")
    lead = "**The orchestrator reads `skills/implement/orchestration.md`"
    under_the_title = flat(under_the_title[under_the_title.index(lead) :])
    # The two orchestrator's files the crafter does not open.
    assert (
        "the crafter opens neither `skills/implement/orchestration.md` nor "
        "`skills/code-review/orchestration.md`" in under_the_title
    ), "the sentence under the title no longer bars both orchestrator's files"
    # The files cut from the two that a sentence the crafter reads cites
    # (#2032), barred by name in the clause after the two, since a crafter
    # would read a path no bar names as a file to open.
    bar = under_the_title[
        under_the_title.index("`skills/code-review/orchestration.md`, nor") : (
            under_the_title.index("which hold parts cut from those two")
        )
    ]
    for path in (
        "`skills/implement/agentic-route.md`",
        "`skills/implement/decisions-after-the-frame.md`",
        "`skills/implement/before-the-preflight.md`",
        "`skills/code-review/merge-of-the-base.md`",
        "`skills/code-review/the-rounds.md`",
        "`skills/code-review/dispatch-and-opening.md`",
        "`skills/code-review/preflight.md`",
        "`skills/code-review/broad-run.md`",
        "`skills/code-review/after-the-inspection.md`",
        "`skills/code-review/open-pull-request.md`",
        "`skills/code-review/pr-first-part.md`",
    ):
        assert path in bar, f"the sentence under the title no longer bars {path}"
    # The texts whose citations the reading covers.
    for path in ("`skills/implement/fix-pass.md`", "`agents/crafter.md`"):
        assert path in under_the_title, (
            f"the sentence under the title no longer names {path}"
        )
    # What a citation of either file is to a crafter, and where its act
    # comes from instead.
    assert (
        "the citation says where an act of the orchestrator's is stated"
        in under_the_title
    ), "the sentence under the title no longer says what a citation is to a crafter"
    assert (
        "the crafter takes what it does from the sentence that cites it"
        in under_the_title
    ), "the sentence under the title no longer says where a crafter's act comes from"


# --- the crafter opens the part of the implement skill its step needs --------

# A citation of a part of `skills/implement/SKILL.md`: the backticked path,
# then the heading or the bold lead in italics.
IMPLEMENT_CITED = re.compile(r"`skills/implement/SKILL\.md`\s+\*([^*]+)\*")

# The parts each step of `agents/crafter.md` *Order of work* opens, by the
# heading or the lead it cites (#2057, design H1). Step 1 opens the text
# under the title, *Procedure* to the end of *2.*, and the paragraph on the
# frame HEAD holds; step 2 opens the paragraph on a question given to `the work`
# where the frame holds one; steps 7 and 8 open the closing memo's form and
# the phase's records where they write them.
PARTS_AT_STEP = {
    1: (
        "implement, spec-driven implementation",
        "Procedure",
        "2. Implement test-first, and let each rule name its test",
        "The frame is what HEAD holds",
    ),
    2: ("A row's `Who can answer` cell takes one of three values",),
    7: ("4. The closing memo holds only what the diff cannot show",),
    8: (
        "`trail/phases/phase-N.md` holds one section",
        "`plan.md`'s Phases table is the task list",
        "A phase's records reach the branch in one commit",
        "A record names a commit, a pull request or a workflow's run only "
        "after a command read it",
    ),
}

# The row of *Document layout* a step that writes into the policy root opens.
DOCS_ROW = (
    "of `skills/implement/SKILL.md` *Document layout* whose first cell reads `docs/`"
)


def parts_cited(n):
    """The parts of `skills/implement/SKILL.md` step N cites, each name's
    whitespace collapsed."""
    return {" ".join(name.split()) for name in IMPLEMENT_CITED.findall(crafter_step(n))}


def test_each_step_of_the_crafter_names_the_part_of_the_implement_skill_it_opens():
    """#2057, design *Scope* item 1, S1 to S3. A crafter opened the 53.5 kB
    file whole at step 1, where its later steps act on parts of it and other
    parts serve the orchestrator. Each step names the parts it opens, step 1
    names no part of a later step and no longer sends the crafter to the file
    whole, and a name the copy does not hold sends it to the file whole.
    That each name cited in italics is a heading or a lead of the file is
    `tests/behaviour/test_a_cited_section_stands_in_its_file.py`'s to hold,
    and that each part named by its opening words or a row's first cell
    stands in the file is the next case's; whether the words send the
    crafter to the part and no further is the proofer's to read."""
    first = crafter_step(1)
    # The sentence that sent the crafter to the file whole, removed by the
    # design's first `## Removes` row.
    assert "Open `skills/implement/SKILL.md` and follow it" not in first, (
        "step 1 still sends the crafter to the file whole"
    )
    # A part a later step opens is not opened at the start.
    early = parts_cited(1) & {
        part for n, parts in PARTS_AT_STEP.items() if n != 1 for part in parts
    }
    assert not early, f"step 1 names parts a later step opens: {sorted(early)}"
    assert DOCS_ROW not in first, "step 1 names the `docs/` row step 5 opens"
    for n, parts in PARTS_AT_STEP.items():
        for part in parts:
            assert part in parts_cited(n), f"step {n} no longer names *{part}*"
    # Step 1 bounds the read, as step 5 bounds the verify skill's.
    assert "and no other part of it at this step" in first, (
        "step 1 no longer says it opens no other part"
    )
    # The paragraph that tells the crafter a reference root is read and
    # never written, which has no lead to cite (#1313).
    assert 'opening "A `specs/` the project kept before the plugin"' in first, (
        "step 1 no longer names the paragraph on a reference root"
    )
    # A name a later change renamed sends the crafter to the file whole (S3).
    assert "is not found in the copy you open, read that file whole" in first, (
        "step 1 lost the read of the file whole where a name is not found"
    )
    # The kinds of name the definition gives beside a heading and a lead: a
    # paragraph by its opening words and a table row by its first cell
    # (round-1#1).
    assert "a paragraph's opening or a table row" in first, (
        "the read of the file whole no longer reaches a paragraph's opening or a row"
    )
    # The row of *Document layout* on the rules a build writes, at the
    # step that writes them.
    assert DOCS_ROW in crafter_step(5), "step 5 no longer names the `docs/` row"
    # Step 7 cited the closing memo for a row's opening before #2057; the
    # sentence that opens it before the first row is the one this pins.
    assert (
        "Before the first row you write in `gaps.md`, open "
        "`skills/implement/SKILL.md` *4. The closing memo holds only what the "
        "diff cannot show*" in crafter_step(7)
    ), "step 7 no longer opens the closing memo before its first row"


def first_cells(text):
    """The first cell of each table row of TEXT, stripped."""
    return {
        line.split("|")[1].strip()
        for line in text.split("\n")
        if line.startswith("|") and not line.startswith("|---")
    }


def test_each_part_the_crafter_names_by_its_words_stands_in_the_implement_skill():
    """#2057, S1 as H1 stands in the correction row of `frame/plan.md` that
    corrects H1 and the `## Removes` row whose first cell opens "The sentence
    of step 1 that opens", and round-1#1. Step 1 names a paragraph of
    *Document layout* by its opening words, step 5 the row of its table whose
    first cell reads `docs/`, and *Job* the row `user-flow.md` of the table of
    *3. The SDD file set*.
    `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads
    a heading or a lead in italics only, so this case holds that the skill
    still opens a paragraph with those words and still holds each row."""
    text = read(IMPLEMENT)
    layout = section(text, "## Document layout")
    opening = "A `specs/` the project kept before the plugin"
    assert opening in crafter_step(1), "step 1 no longer names the paragraph"
    assert any(
        " ".join(paragraph.split()).startswith(opening)
        for paragraph in layout.split("\n\n")
    ), "no paragraph of *Document layout* opens with the words step 1 names"
    assert DOCS_ROW in crafter_step(5), "step 5 no longer names the `docs/` row"
    assert "`docs/`" in first_cells(layout), (
        "the table of *Document layout* holds no row whose first cell reads `docs/`"
    )
    job = flat(section(read(CRAFTER), "## Job"))
    assert (
        "the row `user-flow.md` of the table of `skills/implement/SKILL.md` "
        "*3. The SDD file set*" in job
    ), "*Job* no longer names the row `user-flow.md` for the drawing"
    assert "`user-flow.md`" in first_cells(section(text, "### 3. The SDD file set")), (
        "the table of *3. The SDD file set* holds no row `user-flow.md`"
    )


def test_the_implement_skill_and_the_orchestrators_half_say_the_crafter_opens_the_parts_its_definition_names():
    """#2057, design *Scope* item 2 and S4. The sentence under the title of
    `skills/implement/SKILL.md` said the crafter follows the file whole, and
    the opening of `skills/implement/orchestration.md` that the crafter opens
    it at its first step. Each says the crafter opens the parts its
    definition names. Whether the two read alike is the proofer's to read."""
    under_the_title = flat(
        opening_of(read(IMPLEMENT), "# implement, spec-driven implementation")
    )
    half = flat(opening_of(read(ORCHESTRATION), "# implement, the orchestrator's half"))
    # The two statements of the whole read, which the design's `## Removes`
    # rows take out.
    assert "and follows it whole" not in under_the_title, (
        "the sentence under the title still says the crafter follows the file whole"
    )
    assert "The crafter opens that one at its first step" not in half, (
        "the orchestrator's half still says the crafter opens the file at its first step"
    )
    # Where each now sends the crafter: the parts its definition names.
    assert (
        "The crafter opens the parts of this file that `agents/crafter.md` "
        "*Order of work* names, each at the step that names it" in under_the_title
    ), "the sentence under the title no longer names the parts of the definition"
    assert (
        "The crafter opens the parts of that one its definition names, at the "
        "steps that name them, and never this one" in half
    ), "the orchestrator's half no longer names the parts of the definition"


# --- the first part of #1772: text one step acts on stands in the file that
# step opens -------------------------------------------------------------------

INSPECTOR = os.path.join(ROOT, "agents", "inspector.md")
ONE_RUN_OF_TWO = os.path.join("skills", "verify", "one-run-of-two.md")
CODE_REVIEW_ORCHESTRATION = os.path.join("skills", "code-review", "orchestration.md")
CORE = os.path.join("skills", "core", "SKILL.md")
# The first words of the sentences of step 3 of `agents/inspector.md` that
# `skills/verify/one-run-of-two.md` holds.
RUN_OF_TWO_SENTENCE = (
    "A line that ends in those words stands directly below a run block"
)


def inspector_step(n):
    """Step N of `agents/inspector.md` *Order of work*, flattened."""
    text = read(INSPECTOR)
    order = section(text, "## Order of work")
    steps = re.split(r"\n(?=\d+\. )", order)
    return flat(next(step for step in steps if step.startswith(f"{n}. ")))


def test_the_inspectors_step_3_sends_it_to_the_file_of_one_run_of_two():
    """Scope items 5 and 10 of #1772. The inspector's read of a file the gate
    read `failing in one run of two` stands in the file its step 3 opens,
    and the step names that file's path and the condition that opens it. A
    step that held the sentences again would be a second statement of them.
    Whether the file's text is the text the step lost is the round's
    reading."""
    step = inspector_step(3)
    # The path the step opens, which the inspector reads to reach the rule.
    assert "`skills/verify/one-run-of-two.md`" in step, (
        "step 3 of `agents/inspector.md` does not name the file that holds the "
        "read of a file the gate read `failing in one run of two`"
    )
    # The condition that opens the file.
    assert "only where `trail/gate.md` holds such a line" in step, (
        "step 3 does not say when the inspector opens the file"
    )
    assert RUN_OF_TWO_SENTENCE not in step, (
        "step 3 of `agents/inspector.md` holds the read of a file of one run of "
        "two again, which `skills/verify/one-run-of-two.md` holds"
    )
    moved = flat(read(ONE_RUN_OF_TWO))
    assert RUN_OF_TWO_SENTENCE in moved, (
        "the file that step 3 opens does not hold the read of a file of one run of two"
    )
    # The file opens by naming the party that opens it and the step.
    opening = flat(read(ONE_RUN_OF_TWO).split("\n\n", 2)[1])
    assert (
        "The inspector opens this file at step 3 of `agents/inspector.md`" in opening
    ), (
        "`skills/verify/one-run-of-two.md` does not open by naming its reader and "
        "the step"
    )


def test_the_core_does_not_state_where_the_check_refuses():
    """Scope items 6 and 10 of #1772. The paragraph after the core's table of
    invariants, on where the check refuses and which parties hold the four
    rows before the pull request, is the orchestrator's, and it stands under
    the heading its section opens with, where the orchestrator that opens a
    pull request reads it. The core keeps the table."""
    opening = "The check refuses at a ready pull request"
    assert opening not in flat(read(CORE)), (
        "`skills/core/SKILL.md` states where the check refuses again, which "
        "every spawn preloads for a paragraph only the orchestrator acts on"
    )
    # The heading the paragraph stands under.
    body = flattened_section(
        DISPATCH,
        "## Orchestrator: the pull request opens once the work item is cleared",
    )
    assert opening in body, (
        "the paragraph on where the check refuses stands under no heading of "
        "`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull "
        "request opens once the work item is cleared*"
    )
    # The table's rows are cited by the core's section, which the moved
    # paragraph reads them from.
    assert "`skills/core/SKILL.md` *Judgment is not licence to skip a party*" in body, (
        "the moved paragraph does not cite the core's table"
    )
    # The lead and the table stay in the core, where each row is cited by name.
    core = flat(read(CORE))
    assert "**Judgment is not licence to skip a party.**" in core
    assert "| No pull request without a cleared inspection |" in core


def _invariant_table(text):
    """The rows of TEXT's table of invariants as lists of cells, the header
    first and the separator left out."""
    lines = text.split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("| Invariant |"))
    rows = []
    for line in lines[start:]:
        if not line.startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip().strip("|").split(" | ")])
    return [rows[0], *rows[2:]]


def test_the_core_keeps_each_invariant_and_says_where_its_mechanism_is_named():
    """#2158, H1 and A2. The core's table holds each invariant and what it
    protects, and no holder, and the sentence before it says that a mechanism
    holds each and where it is named. Seen red with the sentence's citation
    taken out."""
    core = read(CORE)
    assert _invariant_table(core)[0] == ["Invariant", "What it protects"]
    assert (
        "held by a mechanism, which `docs/running/what-a-script-gates.md` "
        "*What holds each invariant* names;"
    ) in flat(core)


def test_the_section_holds_a_row_for_each_invariant_of_the_core():
    """#2158, H1 and A3. `docs/running/what-a-script-gates.md` *What holds
    each invariant* has one row for each invariant of the core, in the core's
    order, each naming what holds it. Seen red with one row taken out of the
    section."""
    gates = read(os.path.join("docs", "running", "what-a-script-gates.md"))
    held = _invariant_table(section(gates, "## What holds each invariant"))
    assert held[0] == ["Invariant", "Held by"]
    names = [row[0] for row in _invariant_table(read(CORE))[1:]]
    assert [row[0] for row in held[1:]] == names
    assert all(len(row) == 2 and row[1] for row in held[1:]), held
    # Round 1 of #2158: the core's cell on what the first row protects stayed
    # there, so the moved cell says which record it means.
    assert "every round record carries one `target:` line" in held[1][1], held[1]


def test_the_core_row_of_the_inspection_lets_the_first_part_follow():
    """S21 of #1888. The row *No pull request without a cleared inspection*
    names, in its `Held by` cell, the files that may follow a verdict as
    `chain_check.py#CLOSING_RECORDS` and `#CLOSING_PATTERN` give them, and its
    cell on what it protects says the body's first part is a
    report written after the verdict that no party clears, with every closing
    record committed after the verdict excepted as the row *No fix that no
    round reads* excepts it, so a `trail/gate.md` committed after the verdict
    has one answer in both rows (finding 3 of round 1). Seen red with the row
    as it stood, which named the two files `trail/gate.md` and `inspection.md`
    alone, and again with the cell excepting the first part alone."""
    row = next(
        flat(line)
        for line in read(CORE).split("\n")
        if line.startswith("| No pull request without a cleared inspection |")
    )
    gates = read(os.path.join("docs", "running", "what-a-script-gates.md"))
    holder = next(
        flat(line)
        for line in section(gates, "## What holds each invariant").split("\n")
        if line.startswith("| No pull request without a cleared inspection |")
    )
    assert (
        "a commit that only `trail/gate.md`, `inspection.md`, `pr.md` and each "
        "`pr.<lang>.md` follow"
    ) in holder, holder
    assert (
        "the closing records committed after the verdict excepted: the broad "
        "run's record of a merge after it, and the body's first part, a report "
        "the orchestrator writes after the verdict and no party clears"
    ) in row, row


def test_the_core_row_of_the_fixes_excepts_a_closing_record_after_the_verdict():
    """S21 of #1888, `frame/plan.md` A18. The row *No fix that no round
    reads* excepts a closing record committed after the verdict from the
    changes a round or the inspector reads, names the row *No pull request
    without a cleared inspection* as the row that gives those files, and says
    no party reads it, so no sentence of the table has a commit of `pr.md`
    after the verdict read by the inspector. Seen red with the row as it
    stood, which said every change after the last round is read."""
    row = next(
        flat(line)
        for line in read(CORE).split("\n")
        if line.startswith("| No fix that no round reads |")
    )
    assert (
        "a closing record committed after the verdict is excepted, which the "
        "row *No pull request without a cleared inspection* names and no party "
        "reads"
    ) in row, row
    assert "every change after the last round is read by a round" in row, row


def flattened_section(path, heading):
    return flat(section(read(path), heading))


def test_the_core_says_what_a_supporting_file_opens_with():
    """Scope items 7 and 10 of #1772. The core's sentence on supporting files
    states what the tree does: a supporting file opens by naming the party
    that opens it and the step, and the text that party works from names the
    file. The earlier sentence, that a `SKILL.md` names each supporting
    file with the step that opens it, was false of the supporting files of
    `skills/implement/`."""
    core = flat(read(CORE))
    assert (
        "A skill's `SKILL.md` holds what every invocation needs. A supporting "
        "file opens by naming the party that opens it and the step, and the "
        "text that party works from at that step, its definition or the file "
        "that sends it there, names the supporting file."
    ) in core, "the core's sentence on supporting files is not the one the tree keeps"
    assert "names each supporting file with the step that opens it" not in core


# --- the first part of #1772, the proofer's rules for two kinds of round ------

PROOFER = os.path.join(ROOT, "agents", "proofer.md")
MERGE_ROUND = os.path.join("skills", "code-review", "merge-round.md")
FILE_LENGTH = os.path.join("skills", "code-review", "file-length.md")

# The leads of the three rules of `agents/proofer.md` *Rules* that stand in
# the file a round opens where its range holds a merge of the base, or where
# the run prints a line for the `File length` key or the diff changes that
# key, each with the file that holds it.
MOVED_OUT_OF_PROOFER = {
    "the rule on a round after a merge of the base": (
        "**A round after a merge of the base reviews the branch's own commits and "
        "the merge's resolution, and holds the work item against the merged tree.**",
        MERGE_ROUND,
    ),
    "the rule on a file grown past the guide": (
        "**A file the change grew past the guide is read for its subjects.**",
        FILE_LENGTH,
    ),
    "the rule on a refusal of the `File length` key": (
        "**A refusal of the `File length` key is a `must` finding, and an "
        "exception nobody decided is a finding.**",
        FILE_LENGTH,
    ),
}


def test_the_proofer_keeps_no_rule_a_file_it_opens_holds():
    """Scope items 3, 4 and 10 of #1772. The three rules the proofer opens a
    file for stand under their leads in that file and not in the
    definition, which would state each twice. One case per rule, so a
    failure names which."""
    proofer = flat(read(PROOFER))
    for act, (lead, home) in MOVED_OUT_OF_PROOFER.items():
        assert flat(lead) not in proofer, (
            f"`agents/proofer.md` holds {act} again, which `{home}` holds"
        )
        assert flat(lead) in flat(read(home)), f"`{home}` does not hold {act}"


def test_the_proofer_names_each_file_it_opens_and_when():
    """Scope items 3, 4 and 10 of #1772. The rule on a verifying round names
    the merge round's file and the condition that opens it, and step 6 names
    the file of the `File length` rules and the two conditions that open it:
    the run prints a line for the key, or the diff the round reviews changes
    the key, which is where an entry added to its `exceptions` prints no
    line. The file's opening states both. A definition that names neither
    leaves a reader that meets the condition acting without the rule."""
    proofer = read(PROOFER)
    verifying = flat(
        next(
            p
            for p in proofer.split("\n\n")
            if p.startswith("**A verifying round answers the closed findings.**")
        )
    )
    assert "`skills/code-review/merge-round.md`" in verifying, (
        "the rule on a verifying round does not name the file of the merge round"
    )
    assert "holds a merge of the base" in verifying, (
        "the rule on a verifying round does not say when the proofer opens it"
    )
    order = section(proofer, "## Order of work")
    step_6 = flat(order[order.index("6. Write the record") :])
    assert "`skills/code-review/file-length.md`" in step_6, (
        "step 6 does not name the file of the `File length` rules"
    )
    assert "Where the run prints one" in step_6, (
        "step 6 does not say when the proofer opens that file"
    )
    # The second condition: an entry the diff adds to the key's `exceptions`
    # makes the run print no line, and the rule that judges such an entry
    # stands in that file.
    assert "or where the diff the round reviews changes that key" in step_6, (
        "step 6 does not open the file where the diff changes the key, so an "
        "entry the run prints no line for goes unjudged"
    )
    opening = flat(read(FILE_LENGTH).split("\n\n", 2)[1])
    assert "prints a line for the `File length` key" in opening, (
        "the file's opening does not name the first condition that opens it"
    )
    assert "or where the diff the round reviews changes that key" in opening, (
        "the file's opening does not name the second condition that opens it"
    )


def test_each_file_the_proofer_opens_names_its_reader_and_the_step():
    """H5 of #1772. A supporting file opens, under its title, by naming the
    party that opens it and where, as the core says of every supporting
    file."""
    for path, step in (
        (MERGE_ROUND, "rule on a verifying round"),
        (FILE_LENGTH, "step 6"),
    ):
        opening = flat(read(path).split("\n\n", 2)[1])
        assert opening.startswith("The proofer opens this file"), (
            f"`{path}` does not open by naming its reader"
        )
        assert "`agents/proofer.md`" in opening and step in opening, (
            f"`{path}` does not name the place of the definition that opens it"
        )


# --- #1862, a case that drives a window or a process it does not own --------

INSPECTOR = os.path.join(ROOT, "agents", "inspector.md")
# The path as the definitions cite it, with `/` on every platform; the path
# read from disk is joined from it.
WHEN_A_CASE_ACTS_CITED = "skills/code-review/when-a-case-acts.md"
WHEN_A_CASE_ACTS = os.path.join(*WHEN_A_CASE_ACTS_CITED.split("/"))
THE_CLASS = "a case that drives a window or a process it does not own"


def test_each_reader_of_a_window_case_names_the_file_and_the_condition():
    """S1 and S5 of #1862. Step 4 of each definition names the file and the
    condition that opens it; the inspector's step also says what a case found
    acting before its state gives. #2147, *Scope* item 4, rows A3 and A6: the
    reason names the case and its line, and the sentence that sends a pass to a
    verifying round names the second judged clause alone."""
    order = section(read(PROOFER), "## Order of work")
    step_4 = flat(
        order[order.index("4. Review the target") : order.index("5. Then read")]
    )
    assert f"`{WHEN_A_CASE_ACTS_CITED}`" in step_4, (
        "step 4 of `agents/proofer.md` does not name the file of the reading"
    )
    assert f"adds or changes {THE_CLASS}" in step_4, (
        "step 4 of `agents/proofer.md` does not say when the proofer opens it"
    )
    order = section(read(INSPECTOR), "## Order of work")
    step_4 = flat(
        order[
            order.index("4. **The change against the issue.**") : order.index(
                "5. **Read the gate's record.**"
            )
        ]
    )
    assert f"`{WHEN_A_CASE_ACTS_CITED}`" in step_4, (
        "step 4 of `agents/inspector.md` does not name the file of the reading"
    )
    assert f"adds or changes {THE_CLASS}" in step_4, (
        "step 4 of `agents/inspector.md` does not say when the inspector opens it"
    )
    assert "first judged clause" in step_4
    assert (
        "A case found acting before its state is a `withheld` reason that names "
        "the case and the line of its act or read, and no verifying round where "
        "the second judged clause holds."
    ) in step_4, "the inspector's step does not say what a case acting early gives"
    for sentence in (
        "where the second judged clause fails, the reason says a verifying round "
        "reads the pass.",
        "Where the first judged clause fails and the second holds, the reason "
        "names the case, or the changed behaviour that no case holds, and names "
        "no reader of the repair.",
    ):
        assert sentence in step_4, f"step 4 no longer says {sentence!r}"


def test_the_file_of_a_window_case_names_its_readers_and_when():
    """S2 of #1862, and H3 of #2043. Under its title the file names the
    proofer at step 4 of its definition, the inspector at step 3 and step 4 of
    theirs, and the condition. #2147, *Scope* item 3 and row A2: it names the
    builder, its condition and its places too, and the builder's reading is no
    finding."""
    opening = flat(read(WHEN_A_CASE_ACTS).split("\n\n", 2)[1])
    assert opening.startswith("The proofer opens this file"), (
        "the file does not open by naming its reader"
    )
    assert "step 4 of `agents/proofer.md` *Order of work*" in opening
    assert (
        "the inspector at step 3 and step 4 of `agents/inspector.md` *Order of work*"
        in opening
    )
    assert (
        "a case, new or changed, that drives a window or a process it does not own"
        in opening
    ), "the file's opening does not name the condition that opens it"
    for fact in (
        "The builder, the crafter or the session that builds, opens it before it "
        "writes or changes such a case",
        "`skills/implement/SKILL.md` *2. Implement test-first, and let each rule "
        "name its test*",
        "step 5 of `agents/crafter.md` *Order of work*",
        "`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*",
    ):
        assert fact in opening, f"the file's opening no longer says {fact!r}"
    # #2043, A13: the file says what such a case gives at each of the
    # inspector's two places. #2147, row A3: step 4 names no reader for it.
    text = flat(read(WHEN_A_CASE_ACTS))
    assert (
        "At step 3 the claim the case was run for does not hold for it, and at "
        "step 4 the reason gives the case with its line and asks no verifying "
        "round unless the second judged clause fails."
    ) in text
    assert (
        "For the builder the reading is no finding: the builder writes the wait "
        "into the case."
    ) in text


def test_the_builder_is_told_of_a_window_case_before_it_writes_one():
    """#2147, *Scope* items 1 and 2, row A1 and *Done when* 1. The rule stands
    in `skills/implement/SKILL.md` *2.*, and the crafter's step 5 and the fix
    pass each send the builder to it, naming the condition and the file. Seen
    red against the three texts before #2147."""
    paragraph = flat(
        builder_rule(
            "A case that drives a window or a process waits for each state it stands on."
        )
    )
    for fact in (
        "Before the builder writes a case that drives a window or a process that "
        "is not the case's own, or changes such a case, it opens "
        f"`{WHEN_A_CASE_ACTS_CITED}`.",
        "through the harness's own wait for a condition",
        "the builder adds one to the case or to a helper only the tests read",
        "A pass of the case at full speed on the builder's machine does not show "
        "that the case waits.",
        "check: tests/text/test_a_moved_rule_leaves_its_definition.py",
    ):
        assert fact in paragraph, f"the builder's rule no longer says {fact!r}"
    fix_pass = flat(
        section(read(FIX_PASS_FILE), "## A fix covers the class, not the coordinate")
    )
    for text, condition, where in (
        (
            crafter_step(5),
            f"write or change {THE_CLASS}",
            "step 5 of `agents/crafter.md`",
        ),
        (
            fix_pass,
            "about to write a case, or to change one, which drives a window or a "
            "process that is not the case's own",
            "`skills/implement/fix-pass.md`",
        ),
    ):
        for fact in (
            condition,
            f"`{WHEN_A_CASE_ACTS_CITED}`",
            "*2. Implement test-first, and let each rule name its test*",
        ):
            assert fact in text, f"{where} no longer says {fact!r}"
    assert "in the repair of a `withheld` verdict too" in fix_pass


def test_the_file_of_a_window_case_names_the_three_readings_and_the_cause():
    """S3 and S4 of #1862. One phrase per reading, the cause the three share,
    and the sentence that a pass at full speed clears nothing."""
    text = flat(read(WHEN_A_CASE_ACTS))
    for reading, phrase in {
        "an act sent before its state": "An act sent before the state it assumes is reached",
        "a deadline or a span": (
            "A state awaited on a deadline shorter than the harness's own bound, "
            "or on a span of time"
        ),
        "a state outside the program": (
            "A state outside the program read before the program that changes it "
            "has answered the act that changed it"
        ),
    }.items():
        assert phrase in text, f"the file does not name the reading: {reading}"
    assert "enabled it and let it stand still" in text, (
        "the first reading does not name a control that is drawn and enabled "
        "but still moving, which the issue names"
    )
    assert "the read lands while the program is still mid-act" in text, (
        "the third reading does not say why it fails on a slower machine"
    )
    assert "the case goes on without seeing that state reached" in text, (
        "the file does not name the class by its cause"
    )
    assert (
        "A pass of the case at full speed on your own machine is therefore no "
        "ground to clear it"
    ) in text, "the file does not say a pass at full speed clears nothing"


def test_the_three_readings_of_a_window_case_have_one_home():
    """S6 of #1862. Neither definition states a reading; the file does."""
    for path in (PROOFER, INSPECTOR):
        text = flat(read(path))
        for phrase in (
            "before the state it assumes is reached",
            "shorter than the harness's own bound",
            "has answered the act that changed it",
        ):
            assert phrase not in text, (
                f"`{path}` states a reading of the file `{WHEN_A_CASE_ACTS_CITED}`: {phrase!r}"
            )


# --- the first part of #1772, a first frame's method -------------------------

FRAMER = os.path.join(ROOT, "agents", "framer.md")
FRAMING = os.path.join("skills", "implement", "framing.md")
FOLD = os.path.join("skills", "implement", "fold-and-reframe.md")

# The leads of the five rules of `agents/framer.md` *Rules* that a first
# frame acts on and that stand in `skills/implement/framing.md` *Rules*.
MOVED_OUT_OF_FRAMER = (
    "**A search you write into a cell is run before the cell states its result.**",
    "**A phase is verified by its suites, and each promise by a run on the real path.**",
    "**Each fact of the checklist is stated, or left to the build in so many words.**",
    "**Bound each message, not the reading.**",
    "**An orchestrator's reading of the frame is answered in one exchange.**",
)
# The first words of the steps of a first frame that stand in
# `skills/implement/framing.md` *Order of work*, one for each step moved.
MOVED_FRAMER_STEPS = (
    "Open `skills/implement/SKILL.md` and read three sections",
    "Read these for every work item",
    "Read the rest only for a question the plan turns on",
    "Read the tree for the files the work builds on",
    "Judge each question the plan turns on",
    "Write `frame/design.md`, then `frame/grounding.md`, then `plan.md`, then",
    "What the frame decided, one line each",
)


def framer_step(n):
    """Step N of `agents/framer.md` *Order of work*, flattened."""
    steps = re.split(r"\n(?=\d+\. )", section(read(FRAMER), "## Order of work"))
    return flat(next(step for step in steps if step.startswith(f"{n}. ")))


def test_the_framer_keeps_no_rule_or_step_of_a_first_frame():
    """Scope items 2 and 10 of #1772, H1. The order of a first frame and the
    five rules for writing one stand in `skills/implement/framing.md`, which
    a fold does not open unless a decision has it write what one of them
    governs, and not in the definition every spawn preloads. One assertion
    per lead and per step, so a failure names which."""
    framer = flat(read(FRAMER))
    for lead in MOVED_OUT_OF_FRAMER:
        assert lead not in framer, (
            f"`agents/framer.md` holds {lead} again, which `{FRAMING}` holds"
        )
        assert lead in flat(section(read(FRAMING), "## Rules")), (
            f"`{FRAMING}` *Rules* does not hold {lead}"
        )
    order = flat(section(read(FRAMING), "## Order of work"))
    for step in MOVED_FRAMER_STEPS:
        assert step not in framer, (
            f"`agents/framer.md` holds the step opening {step!r} again"
        )
        assert step in order, f"`{FRAMING}` *Order of work* lost {step!r}"
    # The paragraph of *Rules* that sent a fold to its file, which step 3
    # now holds (R3 of the design's `## Removes`).
    assert "**Before you answer a decision to fold" not in framer


def test_the_framers_step_3_sends_each_kind_of_spawn_to_its_file():
    """Scope items 2 and 10 of #1772. Step 3 of `agents/framer.md` names the
    file a frame's drawing follows, the file a fold or a routed
    `regression:` opens in its place, and the one condition under which a
    fold opens the first. A definition that named neither would leave a
    framer acting without the order it lost."""
    step = framer_step(3)
    for fact in (
        # The file a framer spawned to draw a frame opens, and what of it it
        # follows.
        "open `skills/implement/framing.md` and follow its *Order of work*",
        # The file a fold and a routed `regression:` open in its place.
        "`skills/implement/fold-and-reframe.md`",
        "a routed `regression:`",
        # The one case in which a fold opens the first file.
        "only where a decision has you write what one of its rules governs",
    ):
        assert fact in step, f"step 3 of `agents/framer.md` does not say {fact!r}"


def test_framing_opens_by_naming_its_reader_and_the_step():
    """H5 of #1772. `skills/implement/framing.md` opens, under its title, by
    naming the party that opens it and the step of its definition that
    sends it there, as the core says of every supporting file."""
    opening = flat(read(FRAMING).split("\n\n", 2)[1])
    assert opening.startswith("The framer opens this file"), (
        f"`{FRAMING}` does not open by naming its reader"
    )
    assert "step 3 of `agents/framer.md` *Order of work*" in opening, (
        f"`{FRAMING}` does not name the step of the definition that opens it"
    )


def test_the_mark_rule_leaves_what_a_design_owes_to_the_repositorys_policy():
    """Scope items 8 and 10 of #1772. The framer's rule on a mark asked a
    `## Removes` row of every design that adds a mechanism, while the core
    says its test governs this plugin's own mechanisms and leaves a user's
    repository to its own policy. The rule keeps its lead and says what a
    design owes is the repository's policy to say; the fold's file cites
    the rule on a removal for a unit's `## Removes` row."""
    raw = read(FRAMER)
    lead = "**A mark is not the answer to a blocked step.**"
    rule = next(flat(p) for p in raw.split("\n\n") if flat(p).startswith(lead))
    assert (
        "is the repository's policy to say "
        "(`skills/core/SKILL.md` *The rule a mechanism is kept against*)"
    ) in rule, "the rule on a mark does not leave what a design owes to the policy"
    assert "names in `## Removes` what it takes out in return" not in rule, (
        "the rule on a mark still asks a `## Removes` row of every design"
    )
    fold = flat(read(FOLD))
    assert "`agents/framer.md` *A removal is named once, at the frame*" in fold
    assert "`agents/framer.md` *A mark is not the answer to a blocked step*" not in fold


# --- #2032, the parts cut out of the orchestrator's file ----------------------

ORCHESTRATION = os.path.join("skills", "implement", "orchestration.md")
ROUTING_QUESTION = os.path.join("skills", "implement", "routing-question.md")
TICKET = "## Orchestrator: the order inside a ticket"
DECISIONS = os.path.join("skills", "implement", "decisions-after-the-frame.md")
START = os.path.join("skills", "implement", "start-of-a-run.md")
REPORTS = os.path.join("skills", "implement", "reports-and-lessons.md")
BATCH = (
    "## Orchestrator: what needs a person is asked in one batch, before the first edit"
)
BEFORE_PREFLIGHT = os.path.join("skills", "implement", "before-the-preflight.md")
KEPT = os.path.join("skills", "implement", "kept-corrections.md")
CLEARED = "## Orchestrator: the pull request opens once the work item is cleared"
REVIEW_ORCHESTRATION = os.path.join("skills", "code-review", "orchestration.md")
PREFLIGHT = os.path.join("skills", "code-review", "preflight.md")
BROAD_RUN = os.path.join("skills", "code-review", "broad-run.md")
AFTER_INSPECTION = os.path.join("skills", "code-review", "after-the-inspection.md")
OPEN_PR = os.path.join("skills", "code-review", "open-pull-request.md")
MERGE_OF_BASE = os.path.join("skills", "code-review", "merge-of-the-base.md")
VERIFY_ORCHESTRATION = os.path.join("skills", "verify", "orchestration.md")
SPAWN_HEADING = "## Orchestrator: from the preflight to the inspector's spawn"
NAMES_A_CHECK = "**Where `agentory/config.json` names a check in `Test runner`,"
THE_ROUNDS = os.path.join("skills", "code-review", "the-rounds.md")
DISPATCH = os.path.join("skills", "code-review", "dispatch-and-opening.md")
# The lead the rule on what every row of *Judgments of the run* states takes
# where it stays in the order, out of the paragraph that moved (H3).
ROW_LEAD = (
    "**A row the orchestrator writes names a judgment and gives no inventory of "
    "a change.**"
)

# Each file a part of an orchestration file moved to (H1 of #2032's design):
# the file the part left, the heading and the leads the part holds, the
# conditions the file's opening names, and each text that names the file at
# the step that opens it, as the file, the heading whose text holds it, the
# words that begin the paragraph or the numbered step, and the condition the
# text gives. Where the file holds a second moved heading, `also` maps it to
# sentences that moved under it from the middle of a step, each of which
# stands in the new section and nowhere in the file it left.
CUT_FROM_AN_ORCHESTRATION_FILE = {
    START: {
        "left": ORCHESTRATION,
        "heading": BATCH,
        "leads": (
            "**Two parties read the row of a kept correction.**",
            "**Collect what needs a person before the first edit, and ask it in "
            "one batch.**",
            "**A request that names several issues,",
            "**In a repository whose policy keeps a release milestone,",
            "**A rule that restricts what agents may do in a run comes only from",
            "**Once the batch is answered, the session runs to the pull request,",
        ),
        "also": {
            "## Orchestrator: how the work is routed": (
                "**The orchestrator writes the answer down before the first edit**",
                "**The orchestrator decides which branch the pull request lands on,",
                "**A change is small where three clauses hold,",
            ),
            "## Orchestrator: when a work item is required": (
                "**Behaviour, not file count, and the difference runs both ways.**",
                "**A crafter's item is framed whatever its rung**",
            ),
        },
        "opened": (
            "before the orchestrator collects the questions of the batch",
            "at a section of it, where a text cites one",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "1. Before the orchestrator",
                "Before the orchestrator collects the questions of the batch",
            ),
            (
                ORCHESTRATION,
                "# implement, the orchestrator's half",
                "This file is the orchestrator's",
                "before the orchestrator collects the questions of the batch",
            ),
        ),
    },
    REPORTS: {
        "left": ORCHESTRATION,
        "heading": "## Orchestrator: what the person is told during a run",
        "leads": (
            "**Every reply of a run ends with one status line",
            "**A status line holds four things, in this order:**",
            "**The words for the steps**",
            "**The words a report leaves out**",
            "**A step that failed is said once for the step,",
            "**A quoted line follows one plain sentence.**",
            "**The example**",
        ),
        "also": {
            "## Orchestrator: where a decision or a lesson is written": (
                "**The orchestrator writes each decision, each lesson and each "
                "correction of a run into the repository,",
                "**A lesson seen once is given a home or judged not worth one.**",
            ),
        },
        "opened": (
            "once the batch is answered, before the first reply of the run",
            "where a decision or a lesson is to be written",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "1. Before the orchestrator",
                "once the batch is answered, before the first reply of the run",
            ),
            (
                START,
                BATCH,
                "**Once the batch is answered",
                "Before the first reply of the run",
            ),
        ),
    },
    THE_ROUNDS: {
        "left": REVIEW_ORCHESTRATION,
        "heading": "## Orchestrator: the rounds end with a verifying round",
        "leads": (
            "**Whether a round follows a fix pass is read off the chain check,",
            "**Where `frame/design.md` `## User flow` says the work changes a flow",
            "**A `should` is deferred unless its fix is small,",
            "**A chain of findings that reaches its third finding stops the fixes,",
            "**Where the signal is one mechanism whose edges each fix pass chased,",
            "**The orchestrator routes a regression before it obtains a fix pass",
        ),
        "also": {
            "## Orchestrator: verify the proofer's report before acting on it": (
                "Test-pass claims: run them, and count the skips",
                "**An orchestrator whose context has compacted works from the "
                "round record,",
            ),
        },
        "opened": ("before round 1 is spawned",),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "Before round 1 is spawned, the orchestrator opens "
                "`skills/code-review/the-rounds.md`",
            ),
            (
                REVIEW_ORCHESTRATION,
                "# code-review, the orchestrator's half",
                "This file is the orchestrator's",
                "`skills/code-review/the-rounds.md`, opened before round 1 is spawned",
            ),
        ),
    },
    DISPATCH: {
        "left": REVIEW_ORCHESTRATION,
        "heading": CLEARED,
        "leads": (
            "**The pull request opens ready, once the work item is cleared,",
            "**A merge of the base into the branch is weighed in a file of its own.**",
            "**A commit after the newest broad run that changes only files",
            "**A dispatch of the repository's CI on the work item's branch",
            "**Where `Test runner` names a check, files decide whether to dispatch,",
            "**A dispatched run covers the commit it ran at,",
            "**No spawn of the inspector waits on the run.**",
            "**The pull request opens once the work item is cleared and",
            "**A dispatched run passes where it completed",
            "**Every other failure of the run is read as a failed check",
            "**A failure read while the inspector works stops no inspector.**",
            "**A verdict of `withheld` or `undecided` opens no pull request,",
            "**A row of `gaps.md` that the run answers closes",
            "**Where no run can be read, neither the spawn nor the opening",
            "**Where `Test runner` reads `local` or is absent, dispatch only",
        ),
        "opened": ("when the build's last phase closes",),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "When the build's last phase closes, it opens "
                "`skills/code-review/dispatch-and-opening.md`",
            ),
            (
                REVIEW_ORCHESTRATION,
                "# code-review, the orchestrator's half",
                "This file is the orchestrator's",
                "`skills/code-review/dispatch-and-opening.md`, opened when the "
                "build's last phase closes",
            ),
        ),
    },
    PREFLIGHT: {
        "left": (AFTER_INSPECTION, OPEN_PR),
        "heading": SPAWN_HEADING,
        "leads": (
            "**Where `agentory/config.json` holds `Test runner` at `local` or no "
            "such key,",
            NAMES_A_CHECK + " no broad run is a step",
            "**`agentic pr-body <item> --records` runs before",
            "**Pass the base as a plain branch name,",
            "**The preflight is the orchestrator's,",
            "**Every spawn of the inspector follows the preflight",
            "**A refusal about the `Broad gate` key goes to a person,",
        ),
        "opened": ("once no round is to follow, before the runs on the real path",),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "Once no round is to follow, it opens "
                "`skills/code-review/preflight.md`",
            ),
            (
                REVIEW_ORCHESTRATION,
                "# code-review, the orchestrator's half",
                "This file is the orchestrator's",
                "`skills/code-review/preflight.md` up to the inspector's spawn",
            ),
            (
                os.path.join("skills", "code-review", "SKILL.md"),
                "# code-review, the issue and the code first, then the frame",
                "The proofer opens this file",
                "gives for its runs on the real path",
            ),
        ),
    },
    BROAD_RUN: {
        "left": (VERIFY_ORCHESTRATION, MERGE_OF_BASE, PREFLIGHT),
        "heading": "## Orchestrator: the broad run beside the inspector's spawn",
        "leads": ("**On the broad run's exit 1 spawn nothing more.**",),
        "also": {
            "## Orchestrator: what the broad run covers and how it is read": (
                "**It belongs to the orchestrator.**",
                "**An expensive suite argues for this placement, not against it.**",
                "**Which base, and it is the one the merge is judged by.**",
                "**That comparison is reactive.**",
                "Without the comparison, every failure that was already there",
                "**Nothing outside the work item's records is edited between",
            ),
            "## Orchestrator: a merge after the newest broad run": (
                "**A merge after the newest broad run owes the broad run again,",
            ),
        },
        "opened": (
            "where `Test runner` reads `local` or is absent",
            "before `agentic gate --record` is started",
            "when a gate run ends",
            "when a merge of the base follows a broad run",
        ),
        "named by": (
            (
                PREFLIGHT,
                SPAWN_HEADING,
                "**Where `agentory/config.json` holds",
                "orchestrator opens `skills/code-review/broad-run.md` before it "
                "starts the gate",
            ),
            (
                VERIFY_ORCHESTRATION,
                "## The broad gate",
                NAMES_A_CHECK,
                "where the key reads `local` or is absent",
            ),
            (
                MERGE_OF_BASE,
                "## Orchestrator: a merge of the base into the branch",
                NAMES_A_CHECK,
                "read where the key reads `local` or is absent",
            ),
        ),
    },
    AFTER_INSPECTION: {
        "left": (PREFLIGHT, OPEN_PR),
        "heading": "## Orchestrator: once the inspector hands back",
        "leads": (
            "**Commit `inspection.md`; a verdict other than `cleared`",
            "**A note of `inspection.md` opens no repair before the pull request.**",
            "**The stamp is drawn at the end of the turn",
        ),
        "opened": ("once the inspector has handed back",),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "Once the inspector has handed back, the orchestrator opens "
                "`skills/code-review/after-the-inspection.md`",
            ),
            (
                REVIEW_ORCHESTRATION,
                "# code-review, the orchestrator's half",
                "This file is the orchestrator's",
                "`skills/code-review/after-the-inspection.md` for the verdict",
            ),
        ),
    },
    OPEN_PR: {
        "left": (PREFLIGHT, AFTER_INSPECTION),
        "heading": "## Orchestrator: the open pull request",
        "leads": (
            "**The orchestrator runs `agentic pr-wait <N> --once`",
            "**Where the work item's `routing.md` reads `Merge`",
            "**Where every work item the release brought reads `Merge`",
            "**The stated limit:",
            "**A repository that still opens a draft is not refused.**",
            "**The orchestrator writes the pull request body once",
        ),
        "opened": (
            "once `inspection.md` reading `cleared` is committed, before `pr.md` "
            "is written",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "is committed, the orchestrator opens "
                "`skills/code-review/open-pull-request.md`",
            ),
            (
                REVIEW_ORCHESTRATION,
                "# code-review, the orchestrator's half",
                "This file is the orchestrator's",
                "`skills/code-review/open-pull-request.md` for the pull request itself",
            ),
        ),
    },
    os.path.join("skills", "implement", "frame-reading.md"): {
        "left": ORCHESTRATION,
        "heading": "## The frame is read against the issue at the spawn",
        "leads": (
            "**Wherever a framer drew the frame, the orchestrator reads",
            "**Each reading leaves one row of `frame/plan.md` *Judgments of the run*",
            "**A defect found after the spawn whose cause is a frame that departs "
            "from the issue",
        ),
        "opened": (
            "where a framer drew the frame, once the framer hands the frame back",
            "a frame that departs from the issue as its cause",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "once the framer hands the frame back",
            ),
        ),
    },
    DECISIONS: {
        "left": ORCHESTRATION,
        "heading": "## Orchestrator: a decision made after the frame is committed",
        "leads": (
            "**A decision made after the frame is committed is written into the "
            "frame in place.**",
            "**A framer answers a decision only where it leaves a design choice open.**",
            "**A name is not folded.**",
            "**A commit that changes a statement reaches every statement of the fact.**",
            "**A fold is a fresh framer's, whether or not the session that framed",
            "**The orchestrator hands a decision to a framer in the spawn prompt,",
            "**A decision the framer rejects stands as its judgment,",
        ),
        "opened": (
            "once a decision is made after the frame's commit",
            "before it commits a change of its own to a statement the work item's "
            "records hold",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "**A decision made after the frame's commit is weighed",
                "once a decision is made after the frame's commit",
            ),
        ),
    },
    BEFORE_PREFLIGHT: {
        "left": ORCHESTRATION,
        "heading": "## Orchestrator: drain the rows before the broad run, and keep "
        "the records",
        "leads": (
            "**A row whose destination stands outside "
            "`agentory/threads/<work-item-id>/` is committed before the round",
            "**Every other row moves out at the moment step 2 of",
            "**A row that first arises once no round is to follow is weighed.**",
        ),
        "also": {
            "## Orchestrator: the runs on the real path": (
                "each run a phase or a fix pass handed back `unverified`, the "
                "broad gate of contract rule 2 excepted",
                "A promise whose cell gives its run to a later act has no run here",
                "A fix that a failing run causes is read by a round",
                "The record of each run the orchestrator takes is the promise's row",
                "A promise's run on the real path that needs a platform the "
                "orchestrator's machine lacks too is a person's",
            ),
        },
        "opened": (
            "once its last round leaves no finding open",
            "once the build's last phase has closed",
            "It opens it before a round too",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "Once the last round leaves no finding open",
            ),
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "Before a round, the orchestrator opens",
            ),
        ),
    },
    KEPT: {
        "left": ORCHESTRATION,
        "heading": "## Orchestrator: a correction the person gives is kept",
        "leads": (
            "**A correction the person gives during a run of an act that a later "
            "run takes again,",
            "**The correction is kept with one row and no question.**",
            "**The person's answer to that reply is taken up when it comes.**",
            "**Where no row can be written,",
        ),
        "opened": (
            "once the person gives, during a run, a correction of an act the "
            "orchestrator or an agent takes",
        ),
        "named by": (
            (
                REPORTS,
                "## Orchestrator: where a decision or a lesson is written",
                "| What the orchestrator has",
                "a file the orchestrator opens as soon as the person gives a "
                "correction during a run",
            ),
        ),
    },
    os.path.join("skills", "implement", "agentic-route.md"): {
        "left": ORCHESTRATION,
        "heading": "## Under agentic",
        "leads": (
            "**What `agentic` buys is time.**",
            "**`direct` takes a change that touches no source",
            "**Work whose done is a person's eye is not routed through review rounds.**",
            "**Each row is chosen for what the item needs**",
            "**An issue's parts may be routed as separate work items",
            "**Three combinations do not stand, and every other one does.**",
            "**No route drops the inspection, the broad run or the records the "
            "checks read.**",
            "**Where the choice is written.**",
            "**A route is raised when the work outgrows it, and never lowered.**",
            "**After the batch, no question for the person holds an `agentic` run.**",
        ),
        "opened": (
            "question 1 of `skills/implement/routing-question.md` is `agentic`",
            "before it writes `routing.md`",
        ),
        "named by": (
            (
                START,
                "## Orchestrator: how the work is routed",
                "The orchestrator opens `skills/implement/routing-question.md`",
                "answer to question 1 is `agentic`, the orchestrator opens",
            ),
            (
                ROUTING_QUESTION,
                "## What each answer writes",
                "**Under `agentic` the orchestrator writes",
                "answer is `agentic`, the orchestrator opens",
            ),
        ),
    },
    os.path.join("skills", "code-review", "merge-of-the-base.md"): {
        "left": REVIEW_ORCHESTRATION,
        "heading": "## Orchestrator: a merge of the base into the branch",
        "leads": (
            "**A conflict with the base is integrated by merging the base into the "
            "branch, never by a rebase.**",
            "**What a merge owes a round is read from the merge commit,",
            "**The stand-in counts only while the base's tip is in HEAD,",
            "**A merge after the inspector's verdict owes `agentic pr-body --base "
            "<base>`",
        ),
        "opened": (
            "before it merges the base into the work item's branch",
            # A release's order owes the merge once the earlier item lands,
            # so that order opens the file (round 1's finding 1 of #2032).
            "as soon as a work item that the plan's *Overlap with the release* sets "
            "before this one has landed",
            "before it hands over or merges a pull request whose branch holds such "
            "a merge",
        ),
        "named by": (
            (
                DISPATCH,
                CLEARED,
                "**A merge of the base into the branch is weighed",
                "about to merge the base into the work item's branch",
            ),
            (
                DISPATCH,
                CLEARED,
                "**A merge of the base into the branch is weighed",
                "*Overlap with the release* orders it after has landed",
            ),
        ),
    },
    os.path.join("skills", "code-review", "pr-first-part.md"): {
        "left": REVIEW_ORCHESTRATION,
        "heading": "## Orchestrator: the pull request body's first part",
        "leads": (
            "**The pull request body's first part is the work item's `pr.md`,",
            "**`agentic pr-body` composes the quotes of two kinds of row,",
            "**Where `config.json`'s `Commit and pull request language` and `Record "
            "language` keys name different languages,",
            "**Where a fix pass or a fold changes a sentence that `pr.md` quotes",
        ),
        # The paragraph after the second lead, which opens with no lead of its
        # own.
        "also": {
            "## Orchestrator: the pull request body's first part": (
                "What the work removes and what a deployer must not miss are no "
                "quote of `pr.md`",
            ),
        },
        "opened": (
            "once `inspection.md` reading `cleared` is committed and before it "
            "writes `pr.md`",
            "before it rewrites a quote of `pr.md`",
        ),
        "named by": (
            (
                ORCHESTRATION,
                TICKET,
                "2. The framer writes",
                "`inspection.md` reading `cleared` is committed",
            ),
            (
                OPEN_PR,
                "## Orchestrator: the open pull request",
                "**The orchestrator writes the pull request body once",
                "once `inspection.md` reading `cleared` is committed",
            ),
        ),
    },
}


def _cited(path):
    """PATH as a text cites it, backticked, with `/` on every platform."""
    return "`" + path.replace(os.sep, "/") + "`"


def _block(path, heading, start):
    """The paragraph or the numbered step of the text under HEADING of PATH,
    above its first subheading, that begins with START, flattened."""
    text = opening_of(read(path), heading)
    # A numbered step's number is where the split falls, so a block opens
    # with the step's first words.
    blocks = re.split(r"\n(?:[ \t]*\n|\d+\. )", "\n" + text)
    # The first step follows a blank line, so its block keeps its number.
    words = re.sub(r"^\d+\. ", "", start)
    found = [b for b in blocks if re.sub(r"^\d+\. ", "", flat(b)).startswith(words)]
    assert len(found) == 1, f"`{path}` {heading} holds {len(found)} blocks {start!r}"
    return flat(found[0])


def _opening_paragraphs(text):
    """Each paragraph of TEXT, flattened."""
    return [flat(p) for p in text.split("\n\n")]


def test_each_part_cut_from_an_orchestration_file_stands_once_in_its_file():
    """S1 of #2032. The heading and each lead of a part that moved stand in
    its new file, each lead opening one paragraph there, and neither stands
    in the file the part left, where a second copy would state the part
    twice. A citation of a lead in the file the part left is no copy, so a
    lead is read as a paragraph's opening and not as words."""
    for path, part in CUT_FROM_AN_ORCHESTRATION_FILE.items():
        body = section(read(path), part["heading"])
        title = part["heading"].lstrip("#").strip()
        lefts = part["left"]
        for where in (lefts,) if isinstance(lefts, str) else lefts:
            left = read(where)
            assert not any(
                line.startswith("#") and line.lstrip("#").strip() == title
                for line in left.splitlines()
            ), f"`{where}` holds the heading *{title}* again, which `{path}` holds"
            paragraphs = _opening_paragraphs(body)
            for lead in part["leads"]:
                opens = [p for p in paragraphs if p.startswith(lead)]
                assert len(opens) == 1, f"`{path}` *{title}* does not hold {lead}"
                assert not any(p.startswith(lead) for p in _opening_paragraphs(left)), (
                    f"`{where}` holds {lead} again, which `{path}` holds"
                )
            for heading, sentences in part.get("also", {}).items():
                title = heading.lstrip("#").strip()
                assert not any(
                    line.startswith("#") and line.lstrip("#").strip() == title
                    for line in left.splitlines()
                ), f"`{where}` holds the heading *{title}* again, which `{path}` holds"
                moved = flat(section(read(path), heading))
                for sentence in sentences:
                    assert sentence in moved, (
                        f"`{path}` *{title}* does not hold {sentence!r}"
                    )
                    assert sentence not in flat(left), (
                        f"`{where}` holds {sentence!r} again, which `{path}` holds"
                    )


def test_each_file_cut_from_an_orchestration_file_names_its_reader_and_when():
    """S2 of #2032. Under its title each new file opens by naming the
    orchestrator as the party that opens it, and each condition that opens
    it, as the core says of every supporting file."""
    for path, part in CUT_FROM_AN_ORCHESTRATION_FILE.items():
        opening = flat(read(path).split("\n\n", 2)[1])
        assert opening.startswith("The orchestrator opens this file"), (
            f"`{path}` does not open by naming its reader"
        )
        for condition in part["opened"]:
            assert condition in opening, (
                f"`{path}` does not name the condition {condition!r} in its opening"
            )


def test_the_text_of_the_step_names_each_file_cut_from_an_orchestration_file():
    """S3 of #2032. The text the orchestrator works from at the step that
    opens a new file names the file's path and the condition, so the
    orchestrator that meets the condition opens the file, and a step that
    named neither would leave it acting without the part it lost."""
    for path, part in CUT_FROM_AN_ORCHESTRATION_FILE.items():
        for home, heading, start, condition in part["named by"]:
            text = _block(home, heading, start)
            assert _cited(path) in text, (
                f"`{home}` {heading}, at {start!r}, does not name `{path}`"
            )
            assert condition in text, (
                f"`{home}` {heading}, at {start!r}, does not say {condition!r}"
            )


def test_the_rule_on_what_a_row_states_stays_in_the_order_under_its_own_lead():
    """H3 of #2032. The sentences on what a row of *Judgments of the run*
    states of a commit and of a change bind every row the orchestrator
    writes, the prefix row of every work item among them, so they stay in
    the order under a lead of their own, and the file of a decision made
    after the frame, which an orchestrator with no such decision never
    opens, holds them no more. `docs/running/the-run.md` *The run* cites
    the lead by its opening words, since the lead whole is a run of 15
    words that `tests/text/test_no_passage_is_pasted_into_a_second_file.py`
    would count as a copy."""
    paragraph = _block(ORCHESTRATION, TICKET, ROW_LEAD)
    for fact in (
        "names any commit only as a coordinate",
        "`skills/implement/SKILL.md` *A record names a commit, a pull request or "
        "a workflow's run only after a command read it*",
        "gives no inventory of a change",
        "`git show <commit>` is that account once the commit exists.",
        "or why the title takes its prefix",
    ):
        assert fact in paragraph, f"the paragraph {ROW_LEAD} lost {fact!r}"
    moved = flat(read(DECISIONS))
    assert "names any commit only as a coordinate" not in moved, (
        f"`{DECISIONS}` states the rule on a row again"
    )
    run = flat(read(os.path.join("docs", "running", "the-run.md")))
    assert (
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a "
        "ticket*'s, in the paragraph opening **A row the orchestrator writes "
        "names a judgment**"
    ) in run, "`docs/running/the-run.md` does not cite the lead"
    assert ROW_LEAD.startswith("**A row the orchestrator writes names a judgment")


def test_a_repository_whose_test_runner_names_a_check_is_sent_to_the_broad_run_nowhere():
    """A7 of #2155. An orchestrator whose `Test runner` names a check reaches
    the open pull request with no step that sends it to the broad run's file,
    so each text that sends one there says when: the preflight's two
    paragraphs, the broad gate's section and the opening of the verify
    orchestrator's file, and the merge of the base. And the paragraphs that
    bind such a repository too stay in the files it opens."""
    for path, sentence in (
        (
            PREFLIGHT,
            "Where `Test runner` reads `local` or is absent, the orchestrator opens "
            "`skills/code-review/broad-run.md` before it starts the gate",
        ),
        (
            PREFLIGHT,
            "of `skills/code-review/broad-run.md` reads where a gate runs",
        ),
        (
            VERIFY_ORCHESTRATION,
            "which the orchestrator opens where `Test runner` reads `local` or is "
            "absent",
        ),
        (
            VERIFY_ORCHESTRATION,
            "`skills/code-review/broad-run.md` describes the recorded run, which "
            "stands where the key reads `local` or is absent",
        ),
        (
            MERGE_OF_BASE,
            "of `skills/code-review/broad-run.md`, and the sentences below on the "
            "stand-in and the broad run's record, read where the key reads `local` "
            "or is absent",
        ),
    ):
        assert sentence in flat(read(path)), (
            f"`{path}` does not say when the broad run's file is read: {sentence!r}"
        )
    broad = flat(read(BROAD_RUN))
    for lead, path in (
        (
            "**It fires once the build and any review rounds have ended,",
            VERIFY_ORCHESTRATION,
        ),
        (
            "**A record shows that the build and any review rounds have ended.**",
            VERIFY_ORCHESTRATION,
        ),
        (NAMES_A_CHECK + " no broad run is taken.**", VERIFY_ORCHESTRATION),
        ("**Three returns and stop.**", VERIFY_ORCHESTRATION),
        (NAMES_A_CHECK + " a merge owes no broad run", MERGE_OF_BASE),
        ("**The stand-in counts only while the base's tip is in HEAD,", MERGE_OF_BASE),
    ):
        assert lead in flat(read(path)), f"`{path}` lost {lead}"
        assert lead not in broad, f"`{BROAD_RUN}` holds {lead}, which `{path}` holds"


# --- #2155, the reasons that left the routing question, and the posted table ---

DECLARATION = os.path.join("docs", "running", "the-routing-declaration.md")
SHAPE = "## Why the routing question has its shape"

# The words of each reason H6 of #2155 moved, which stand in the new section
# and nowhere in the file the orchestrator opens at the batch.
REASONS_FOR_THE_SHAPE = (
    "It is one decision about where the work goes",
    "Three of its four answers settle every row the boxes write",
    "Because it means something under three of question 1's answers",
    "Three presets beside the four boxes would pass the cap",
    "is the other half of this, and its step 1",
    "**A label names no destination,",
    "**The exit is last.**",
    "A mark read off the ladder",
    "The first box is a property of the run",
    "**What is checked is the answer,",
    "**The ceiling.** `AskUserQuestion`",
)


def test_the_reasons_for_the_routing_questions_shape_stand_with_the_declaration():
    """H6 of #2155. The orchestrator opens `routing-question.md` to put the
    batch, so the file holds the acts and names the section that holds their
    reasons, for whoever changes the question."""
    reasons = flat(section(read(DECLARATION), SHAPE))
    question = flat(read(ROUTING_QUESTION))
    for words in REASONS_FOR_THE_SHAPE:
        assert words in reasons, f"`{DECLARATION}` lost the reason {words!r}"
        assert words.lower() not in question.lower(), (
            f"`{ROUTING_QUESTION}` holds the reason {words!r} again"
        )
    named = "`docs/running/the-routing-declaration.md` *Why the routing question"
    assert named in flat(read(ROUTING_QUESTION).split("\n## ")[0]), (
        f"the opening of `{ROUTING_QUESTION}` does not name the section"
    )


def test_a_posted_token_table_holds_the_orchestrators_row():
    """A8 of #2155, H7. A table the orchestrator writes by hand, such as one on
    the work item's issue, holds a row for each `orchestrator <n>` block the
    reading prints, and no post is asked for where none is written."""
    measure = flat(
        section(read(VERIFY_ORCHESTRATION), "## Measure the run, and feed the flow log")
    )
    for said in (
        "outside the comment of `agentic cost`",
        "holds one row for each `orchestrator <n>` block that "
        "`agentic cost --work-item <dir>` prints",
        "model calls, cache write, cache read, output and largest context, and "
        "the context at the first spawn",
        "the table says that the row covers them too",
        "asks for no table where none is posted",
    ):
        assert said in measure, f"*Measure the run* lost {said!r}"


def test_a_session_asked_only_for_a_review_is_sent_to_both_files_before_round_1():
    """Round 1's finding 1 of #2155. A review request reaches
    `skills/code-review/SKILL.md` and not the order inside a ticket, so the
    sentence on such a session names the file that says how a round is
    spawned and the file that says how the rounds end."""
    opening = flat(
        read(os.path.join("skills", "code-review", "SKILL.md")).split("\n## ")[0]
    )
    start = "A session orchestrating a review run opens"
    assert start in opening, "the sentence on a review session is gone"
    sentence = opening[opening.index(start) :].split(" The orchestrator of any")[0]
    for said in (
        "`skills/code-review/orchestration.md`",
        "`skills/code-review/the-rounds.md`",
        "before round 1",
    ):
        assert said in sentence, f"a review session is not sent to {said}"


def test_the_run_is_measured_at_a_step_of_the_order_that_names_the_file():
    """Round 1's finding 2 of #2155. `skills/verify/orchestration.md` holds
    the measurement of a run and the rule on a posted token table, so step 2
    names it before the scratch directory is removed, and the opening of the
    orchestrator's file lists it."""
    step = _block(ORCHESTRATION, TICKET, "2. The framer writes")
    said = (
        "the orchestrator opens `skills/verify/orchestration.md` *Measure the "
        "run, and feed the flow log*"
    )
    assert said in step, "step 2 does not open the measurement"
    assert step.index(said) < step.index("removes the work item's scratch"), (
        "the run is measured after the scratch directory is removed"
    )
    opening = _block(
        ORCHESTRATION, "# implement, the orchestrator's half", "This file is the"
    )
    assert "`skills/verify/orchestration.md`, opened once the pull" in opening


# --- #2158, the forms for another commit's code ------------------------------

AGENT_CONTRACT = os.path.join("skills", "agent-contract", "SKILL.md")
FORMS_FILE = os.path.join("skills", "agent-contract", "another-commits-code.md")
FAILING_ON_BASE = os.path.join("skills", "verify", "failing-on-base.md")
RULE_22 = (
    "## 22 Run another commit's code where no other worktree reads what the run writes"
)

# The paragraphs of rule 22 that moved, by their openings.
MOVED_OUT_OF_RULE_22 = (
    "**In the worktree you work in, while no other party works in it.**",
    "**In a clone of your own.**",
    "- Where the worktree holds the dependencies the run needs",
)

# What an agent that opens no further file still holds, since each binds what
# such a run may do to another worktree.
RULE_22_KEEPS = (
    "no stash entry, no ref and no worktree entry",
    "Never `git stash`",
    "Never `git worktree add`",
    "Never a branch or a tag made for the run",
    "Never a link to a dependency directory of the worktree in place of a copy",
    "Open `skills/agent-contract/another-commits-code.md` before the first run "
    "of another commit's code, and before the first run of the repository's "
    "code in a clone, whoever made the clone.",
    # Round 1 of #2158: `agentic red` runs an earlier commit's code and uses
    # none of the forms, so it opens nothing.
    "A run of `agentic red` in your own worktree uses none of that file's forms "
    "and does not call for opening it.",
)

# (party, file, heading, the block of the step, what the step is) for each
# text that names the file of the forms.
NAMES_THE_FORMS = (
    (
        "each agent",
        AGENT_CONTRACT,
        RULE_22,
        "Where you run the code",
        "before the first run of another commit's code",
    ),
    (
        "crafter",
        os.path.join("agents", "crafter.md"),
        "## Rules",
        "**The broad gate is not yours, and its label is.**",
        "run a `new?` file at the base yourself",
    ),
    (
        "proofer",
        os.path.join("agents", "proofer.md"),
        "## Order of work",
        "2. Work in the clone",
        "before you first run the repository's code in that clone",
    ),
    (
        "proofer",
        os.path.join("agents", "proofer.md"),
        "## Rules",
        "**Runs are narrow, through the repository's runner.**",
        "copies no dependency directory into the clone",
    ),
    (
        "framer",
        os.path.join("agents", "framer.md"),
        "## Rules",
        "**A question a command answers is answered by running it.**",
        "A probe that runs the repository's code",
    ),
    (
        "inspector",
        os.path.join("agents", "inspector.md"),
        "## Order of work",
        "3. **A claim against the fact.**",
        "Before the first run in a clone of yours",
    ),
    (
        "inspector",
        FAILING_ON_BASE,
        "## An `on-base:` line names files the gate's own run at the base failed",
        "`on-base:` line names files",
        "run the file at the base's code",
    ),
    (
        "inspector",
        FAILING_ON_BASE,
        "## An `on-base-by-hand:` line names files an agent ran at the base",
        "2. Run that command",
        "Run that command at the base's code",
    ),
    (
        "orchestrator",
        BROAD_RUN,
        "## Orchestrator: what the broad run covers and how it is read",
        "**That comparison is reactive.**",
        "A file run at the base by hand",
    ),
    (
        "orchestrator",
        BROAD_RUN,
        "## Orchestrator: what the broad run covers and how it is read",
        "- **`new?`**",
        "runs each failing file at the base's code",
    ),
)


def test_rule_22_keeps_each_prohibition_and_names_the_file_of_the_forms():
    """A4 of #2158. An agent that opens no further file holds what such a run
    never writes and never uses, and reads which file to open first."""
    body = flat(section(read(AGENT_CONTRACT), RULE_22))
    for said in RULE_22_KEEPS:
        assert said in body, f"rule 22 lost {said!r}"


def test_the_forms_stand_in_their_file_and_not_in_the_contract():
    contract = flat(read(AGENT_CONTRACT))
    forms_file = flat(read(FORMS_FILE))
    for lead in MOVED_OUT_OF_RULE_22:
        assert flat(lead) in forms_file, f"`{FORMS_FILE}` does not hold {lead}"
        assert flat(lead) not in contract, f"the contract holds {lead} again"
    opening = flat(read(FORMS_FILE).split("\n\n", 2)[1])
    for said in (
        "An agent, or the orchestrator, opens this file",
        "before its first run of another commit's code",
        "before its first run of the repository's code in a clone",
        "Contract rule 22",
    ):
        assert said in opening, f"`{FORMS_FILE}` does not open by saying {said!r}"


@pytest.mark.parametrize(
    "party, path, heading, start, step",
    NAMES_THE_FORMS,
    ids=[f"{each[0]}-{i}" for i, each in enumerate(NAMES_THE_FORMS)],
)
def test_the_text_of_each_step_names_the_file_of_the_forms(
    party, path, heading, start, step
):
    """A5 of #2158. The text a party works from at the step that runs another
    commit's code names the file, so it opens the forms before the run."""
    text = read(path)
    under = section(text, heading)
    blocks = re.split(r"\n(?:[ \t]*\n|(?=\d+\. )|(?=- )|(?=## ))", "\n" + under)
    found = [flat(b) for b in blocks if step in flat(b)]
    assert len(found) == 1, f"`{path}` {heading} holds {len(found)} blocks {step!r}"
    assert _cited(FORMS_FILE) in found[0], (
        f"`{path}` does not send the {party} to `{FORMS_FILE}` where it says {step!r}"
    )


# --- #2158, the two texts that left the inspector's definition ---------------

LATER_INSPECTION = os.path.join("skills", "code-review", "later-inspection.md")
GATE_RECORD = os.path.join("skills", "code-review", "gate-record.md")

# (file, the step that opens it, the condition the step gives, the condition the
# file's opening gives, what the file holds that the definition does not)
CUT_FROM_THE_INSPECTOR = (
    (
        LATER_INSPECTION,
        2,
        "Where `inspection.md` holds a verdict block when you start, in a run you "
        "are resumed for too, open `skills/code-review/later-inspection.md` before "
        "you read anything else",
        "where `inspection.md` holds a verdict block when the run starts, for a "
        "run it is resumed for too, and not otherwise",
        (
            "**The inspection covers HEAD, and a re-run audits what came after.**",
            "An inspector resumed for a re-run reads what this rule gives",
            "git -C <root> log --ignore-submodules=none --no-merges --name-only "
            "<target>..HEAD ^<base>",
        ),
    ),
    (
        GATE_RECORD,
        5,
        "Where the key reads `local` or is absent, open "
        "`skills/code-review/gate-record.md` and read the gate's record as it "
        "states, whether or not your prompt names a PID",
        "where `Test runner` at the audited commit reads `local` or is absent, "
        "and not otherwise",
        (
            "Where your prompt names the gate's PID, wait for the run to end",
            "git -C <root> log --ignore-submodules=none --no-merges --name-only "
            "<named>..<audited> ^<base>",
            "**The same, where your prompt named no PID**",
        ),
    ),
)


@pytest.mark.parametrize(
    "path, number, named, opened, moved",
    CUT_FROM_THE_INSPECTOR,
    ids=["later-inspection", "gate-record"],
)
def test_the_inspectors_step_names_the_file_it_opens_at_its_condition(
    path, number, named, opened, moved
):
    """A6 to A8 of #2158. An inspector on a first inspection of a repository
    whose `Test runner` names a check reads the condition at steps 2 and 5 and
    is sent to neither file."""
    step = inspector_step(number)
    assert named in step, f"step {number} does not open `{path}` at {named!r}"


@pytest.mark.parametrize(
    "path, number, named, opened, moved",
    CUT_FROM_THE_INSPECTOR,
    ids=["later-inspection", "gate-record"],
)
def test_the_moved_text_stands_in_its_file_and_not_in_the_definition(
    path, number, named, opened, moved
):
    text = flat(read(path))
    definition = flat(read(INSPECTOR))
    for said in moved:
        assert said in text, f"`{path}` does not hold {said!r}"
        assert said not in definition, f"the definition holds {said!r} again"
    opening = flat(read(path).split("\n\n", 2)[1])
    for said in (
        f"The inspector opens this file at step {number} of `agents/inspector.md`",
        opened,
        # The steps and the placeholders are the definition's, which the file
        # says since a definition is one agent's.
        "`<root>`, `<base>` and `<item>`",
        "`agents/inspector.md`",
    ):
        assert said in opening, f"`{path}` does not open by saying {said!r}"
