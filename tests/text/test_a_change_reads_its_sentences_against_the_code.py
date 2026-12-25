"""A change reads the sentences it wrote, and the facts it removed.

#2090: in one release every `withheld` verdict stood on a sentence the code
contradicted or a sentence still stating a fact the change had removed, most
of them sentences the diff did not touch. The builder of a plan's last phase
and each fix pass reads both kinds, the orchestrator reads the changelog
fragment before the inspector's spawn, and a repair adds no clause its reason
did not name. `skills/implement/sentences-against-the-code.md` holds the two
reads, and every other text cites it. Each case holds what one acceptance row
of the work item's design asks of a text. Whether a party makes the read is
the party's act, which no case holds.
"""

import os

from conftest import flattened, read, section

# No TARGET: its cases hold the texts that state the two reads of #2090.

NEW_FILE = os.path.join("skills", "implement", "sentences-against-the-code.md")
CITED = "`skills/implement/sentences-against-the-code.md`"
WROTE = "## The sentences the change wrote"
REMOVED = "## Each fact the change removed or changed"
CRAFTER = os.path.join("agents", "crafter.md")
IMPLEMENT = os.path.join("skills", "implement", "SKILL.md")
FIX_PASS = os.path.join("skills", "implement", "fix-pass.md")
ORCHESTRATION = os.path.join("skills", "implement", "orchestration.md")
PREFLIGHT = os.path.join("skills", "code-review", "preflight.md")
AFTER = os.path.join("skills", "code-review", "after-the-inspection.md")
START = os.path.join("skills", "implement", "start-of-a-run.md")
REVIEW = os.path.join("skills", "code-review", "orchestration.md")
LAYOUT = os.path.join("docs", "layout", "the-record-layout.md")
WRITES = "## A change writes fragments, never a shared file"
LATER = "## A commit after the build brings its changelog fragment along"
ROUTED = "## Orchestrator: how the work is routed"
DEFERRED = "Where the orchestrator defers the last rows of *Phases*"


def said(path, heading=None):
    text = read(path)
    return flattened(section(text, heading) if heading else text)


def holds(text, facts, where):
    for fact in facts:
        assert fact in text, f"{where} lost {fact!r}"


def test_the_file_names_who_opens_it_and_at_which_step():
    text = read(NEW_FILE)
    preface = flattened(text[: text.index(WROTE)])
    holds(
        preface,
        (
            "`agents/crafter.md` *Order of work*, step 6",
            "`skills/implement/fix-pass.md` *The narrow set, then the read of the "
            "range*",
            "`skills/implement/orchestration.md` *Orchestrator: the order inside a "
            "ticket*",
            "`skills/code-review/after-the-inspection.md`",
        ),
        "the file's opening",
    )


def test_the_last_phase_reads_both_before_its_runs_and_a_resume_does_too():
    """Rows *Last phase*, *Earlier phase* and *Interrupted or older*."""
    steps = flattened(read(CRAFTER))
    step_6 = steps[steps.index("6. Commit, then run") : steps.index("7. Run the set")]
    holds(
        step_6,
        (
            "the plan's last",
            "rows whose Status cell reads `deferred #N`",
            "write `changelog.md` for step 8's commit",
            f"open {CITED}",
            "make its two reads, over the work item's commits and over "
            "`changelog.md` as the working tree holds it, before step 7",
            "A spawn that resumes that phase before its close makes them too",
            "a phase that a later row follows makes neither",
        ),
        "step 6 of the crafter's order",
    )
    step_9 = steps[steps.index("9. In a fix pass") : steps.index("10. Hand back")]
    holds(
        step_9,
        (
            "what step 6 says of the plan's last phase",
            "a fix pass makes the two reads over its range",
        ),
        "step 9 of the crafter's order",
    )
    holds(
        said(IMPLEMENT),
        (
            f"The plan's last phase makes the two reads of {CITED}",
            "a phase that a later row follows makes neither",
            "A row the run defers to an issue is no later row",
        ),
        "`skills/implement/SKILL.md`",
    )
    holds(
        said(NEW_FILE),
        (
            "A phase that a later row follows makes neither read",
            "a row the run defers to an issue is no later row",
            "the orchestrator makes the two reads over the work item's commits as "
            "the builder, before the round that reads them",
            "the first read takes it as the working tree holds it",
            "owes none for that phase",
            "`git log --first-parent --no-merges -p <start>..HEAD`",
        ),
        "the file",
    )


def test_the_first_read_holds_each_sentence_the_change_wrote():
    holds(
        said(NEW_FILE, WROTE),
        (
            "in a document, a definition, a docstring, a comment, a message or a "
            "test's name",
            "each sentence of the work item's `changelog.md`",
            "against what the sentence describes at HEAD",
            "a universal",
            "a count, is read against every path or member it covers",
        ),
        "*The sentences the change wrote*",
    )


def test_the_second_read_searches_each_fact_and_places_each_stale_sentence():
    """Rows *No fact changed* and *Where a stale sentence stands*."""
    holds(
        said(NEW_FILE, REMOVED),
        (
            "the search of contract rule 19 on each name and word the fact carries",
            "The name of what the fact is about is among them",
            "contract rule 24",
            "a sample (contract rule 12)",
            "in a file the builder writes",
            "a frame line or `routing.md`",
            "a gap of the frame",
            "states a named moment",
            "removed or changed no fact runs no search",
        ),
        "*Each fact the change removed or changed*",
    )


def test_the_account_of_the_search_has_one_form_and_a_home():
    """Row *Account*, handover H1."""
    holds(
        said(NEW_FILE, REMOVED),
        (
            "`trail/phases/phase-N.md` under `## What this phase found`",
            "the search commands as typed in one fenced block",
            "one line for each place the search printed that the build leaves standing",
            "writes it into the `trail/phases/phase-N.md` of the last phase that closed",
        ),
        "*Each fact the change removed or changed*",
    )
    holds(
        said(IMPLEMENT, "### 3. The SDD file set"),
        (
            "in the plan's last phase, the account of its search",
            f"{CITED} *Each fact the change removed or changed* states",
        ),
        "*3. The SDD file set*",
    )


def test_a_fix_pass_makes_both_reads_inside_its_read_of_the_range():
    """Row *Fix pass*."""
    narrow = said(FIX_PASS, "## The narrow set, then the read of the range")
    holds(
        narrow,
        (
            f"{CITED} *The sentences the change wrote* states",
            f"{CITED} *Each fact the change removed or changed* states",
        ),
        "the fix pass's read",
    )
    assert "reworded or removed" not in narrow


def test_the_orchestrator_reads_the_fragment_before_the_body_is_composed():
    """Row *Fragment*."""
    order = said(ORCHESTRATION, "## Orchestrator: the order inside a ticket")
    read_at = order.index("It then reads `changelog.md` whole")
    assert read_at < order.index("It then runs `agentic pr-body <item> --records`")
    holds(
        order[read_at:],
        (
            f"{CITED} *The sentences the change wrote* states",
            "rewrites in place each sentence HEAD contradicts",
        ),
        "step 2 of the order",
    )


def test_a_repair_adds_no_clause_its_reason_did_not_name():
    """Row *Repair*."""
    holds(
        said(AFTER),
        (
            "The repair changes the words the reason names and adds no clause the "
            "reason did not name, for a repair to the records alone and for one "
            "outside them",
            f"{CITED} *The sentences the change wrote* states",
        ),
        "`skills/code-review/after-the-inspection.md`",
    )
    # The fix pass opens no file of the orchestrator's, so the sentence that
    # cites the rule carries it (`skills/implement/SKILL.md`, its preface).
    holds(
        said(FIX_PASS),
        (
            "the repair changes the words the reason names, and it adds no clause "
            "the reason did not name",
        ),
        "`skills/implement/fix-pass.md`",
    )


def deferred():
    """The text of the two reads' file from the deferred case to the next one."""
    text = said(NEW_FILE)
    start = text.index(DEFERRED)
    return text[start : text.index("A work item whose last phase closed", start)]


def test_a_deferred_last_phase_has_the_orchestrator_write_the_fragment():
    """Rows *Deferred after a closed phase* and *Interrupted or older* (#2097)."""
    holds(
        deferred(),
        (
            "before the round that reads them, or, where no round runs, before "
            "the preflight",
            "The orchestrator, as the builder that closes the build, also writes "
            "the work item's `changelog.md` in that case, at the same moment and "
            "before the two reads",
            "the first read takes it as the working tree holds it",
            "the orchestrator writes the `### Process changes` table where "
            "`docs/layout/the-record-layout.md` *A change writes fragments, never "
            "a shared file* asks for one",
            "Where `frame/plan.md` *Operational impact* names a version move, the "
            "orchestrator makes it in the commit that adds the fragment, or, where "
            "the branch already holds the fragment without the move, in the commit "
            "that rewrites it",
        ),
        "the deferred case",
    )


def test_the_deferred_fragment_states_what_closed_and_replaces_a_standing_one():
    """Rows *What the fragment states* and *A fragment already stands* (#2097)."""
    holds(
        deferred(),
        (
            "what the phases that closed ship, and nothing of the deferred rows",
            "a `changelog.md` that already stands is rewritten in place to that",
        ),
        "the deferred case",
    )


def test_the_policy_names_the_deferred_writer_by_citing_the_two_reads():
    """Rows *Every statement agrees* and *The last phase and the session* (#2097)."""
    writes = said(LAYOUT, WRITES)
    holds(
        writes,
        (
            "the last phase's crafter where a crafter builds the work item",
            "the orchestrator where the session does",
            "The one exception is a work item whose orchestrator defers the last rows",
            "after the phase before them closed: there the writer is the one "
            f"{CITED} *implement, the sentences read against the code* names for "
            "that case",
        ),
        "*A change writes fragments, never a shared file*",
    )
    later = said(LAYOUT, LATER)
    assert "The build writes the fragment" in later
    assert "last phase" not in later


def test_the_version_move_cites_the_one_list_of_fragment_writers():
    """Row *Every statement agrees* (#2097)."""
    routed = said(START, ROUTED)
    start = routed.index("The party that writes that work item's changelog entry")
    sentence = routed[start : routed.index("The orchestrator chooses which", start)]
    holds(
        sentence,
        (
            "moves it, in the commit that adds the entry",
            "`docs/layout/the-record-layout.md` *A change writes fragments, never "
            "a shared file* names that party",
            "and the branch already holds the entry without the move, the commit "
            f"that carries it is the one {CITED} *implement, the sentences read "
            "against the code* names",
        ),
        "the sentence on the version's move",
    )
    assert "crafter" not in sentence
    gate = said(PREFLIGHT)
    assert (
        "`docs/layout/the-record-layout.md` *A change writes fragments, never a "
        "shared file* names the party that writes that fragment" in gate
    )
    assert "writes that fragment: the crafter" not in gate


def test_the_deferred_fragment_is_the_builds_and_not_a_commit_after_it():
    """The count of commits after the build stays true (#2097)."""
    assert (
        "**Two commits after the build are the orchestrator's, not the "
        "crafter's**: a fix written after the last round, and the commit that "
        "integrates a sibling's squash." in said(REVIEW)
    )
    holds(
        deferred(),
        ("That commit is one of the build's, and no commit after the build.",),
        "the deferred case",
    )
