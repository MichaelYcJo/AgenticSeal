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
GATE = os.path.join("skills", "code-review", "gate-to-pull-request.md")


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
            "`skills/code-review/gate-to-pull-request.md`",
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
        said(NEW_FILE),
        ("Where no phase wrote `changelog.md`, it writes the fragment first",),
        "the orchestrator's reads after it defers the last rows",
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
        said(GATE),
        (
            "The repair changes the words the reason names and adds no clause the "
            "reason did not name, for a repair to the records alone and for one "
            "outside them",
            f"{CITED} *The sentences the change wrote* states",
        ),
        "`skills/code-review/gate-to-pull-request.md`",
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
