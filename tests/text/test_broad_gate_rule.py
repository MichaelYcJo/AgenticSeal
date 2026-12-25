"""The one-broad-run rule spans several documents; drift between them is the bug.

The skill states it, the agent contract binds every agent to it, the crafter
follows it, the proofer audits it, and two records carry it to the next
session. The preset block stated it too, for a session that loaded none of
them, until #1177 retired the block; a session now reads the core, which
the plugin's `SessionStart` hook prints. A rule
spread this wide fails by one of them quietly dropping its part, which is
invisible in any single diff.

Phases 3 and 4 of #107 moved the prohibition and the refusal out of the two
agent definitions and into `skills/agent-contract/SKILL.md`. The cases moved
with them rather than being deleted: what each definition still holds is its
own APPLICATION -- the proofer has a named field for the question, the
crafter cites the two rules its hand-back answers -- and a case asserting
the same sentence in two files is the duplication the
contract was written to end. Until phase 4 nothing in the tree noticed a
moved rule being pasted back, and
`tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses it now.
"""

import re

from conftest import flat, read, section
from conftest import opening as opening_of

# No TARGET: its cases hold the one broad run across the agent definitions, the skills and the documents that state it.


def test_the_broad_gate_section_cites_the_owner_of_its_timing():
    """The section that runs the gate cites the section that owns when the
    run comes. #943 renamed that section, and a citation left at the old
    name points at a heading no file has; #1579 moved it to its own file.
    When the gate fires is the proofer's to read."""
    scope = read(*BROAD_FILE)
    flat = " ".join(
        section(scope, COVERS_SECTION).split()
    )  # re-wrapping a paragraph is not a regression
    # The citation the orchestrator resolves to learn when the run comes:
    # the backticked path and the heading in italics, as since #940.
    assert f"`{'/'.join(SPAWN_FILE)}` *{SPAWN_SECTION}* owns when" in flat, (
        "the broad gate section no longer names the owner of when the run comes"
    )


def test_the_new_word_cites_the_owner_of_when_the_gate_runs_again():
    """#1702, design *Scope* item 41, on round 4. The bullet on the word
    `new` sent the work back to the implement and review loop and had the
    broad gate run again afterwards, naming no run on the real path and no
    section that orders the steps between the repair's round and the gate.
    The bullet keeps the loop and cites that section for when the gate runs
    again. Whether the bullet states an order of its own is the proofer's
    to read."""
    body = section(read(*BROAD_FILE), COVERS_SECTION)
    found = [
        bullet
        for bullet in (" ".join(b.split()) for b in body.split("\n- "))
        if bullet.startswith("**`new`**")
    ]
    assert len(found) == 1, f"the broad gate section holds {len(found)} `new` bullets"
    bullet = found[0]
    # Where the bullet sends the work this word names.
    assert "implement and review loop" in bullet, (
        "the bullet on `new` no longer sends the work back to the loop"
    )
    # The section that owns when the gate runs again after that repair, in
    # place of an order of the bullet's own.
    assert f"`{'/'.join(AFTER_FILE)}` *{AFTER_SECTION}*" in bullet, (
        "the bullet on `new` no longer cites the owner of when the gate runs again"
    )
    # The order the bullet gave of its own, which went from the loop to the
    # gate with no run between them.
    assert "the broad gate runs again afterwards" not in bullet, (
        "the bullet on `new` still orders the gate after the loop itself"
    )


def test_the_crafter_puts_both_answers_in_the_hand_back():
    """What stayed with the implementer when contract rule 2 and contract
    rule 3 moved: the crafter's definition cites both rules its hand-back
    answers. Where the two answers land is the proofer's to read."""
    crafter = flat("agents", "crafter.md")
    # The two contract rule numbers the crafter resolves for what its
    # hand-back answers.
    assert "rule 2" in crafter and "rule 3" in crafter, (
        "the implementer can no longer reach the rules its hand-back answers"
    )


RUN = "agentic gate --base <base> --record <item>"


def test_the_orchestration_names_the_broad_run_command():
    """S2 of #969. The orchestration that spawns the inspector names the
    preflight, the run and the run's log. Each is what the orchestrator
    types or opens, so each is held by its spelling; who may run the gate
    and in what order the steps come are the proofer's to read. Contract
    rule 2 named the run's command too until #1312, which took that copy out
    of every agent's preload, since only the orchestrator types it."""
    order = joined(
        section(read(*SPAWN_FILE), "## " + SPAWN_SECTION).split("\n")
        + section(read(*BROAD_FILE), "## " + BROAD_SECTION).split("\n")
    )
    steps = [
        # The command the orchestrator types before the broad run.
        PREFLIGHT,
        # The command the orchestrator types for the broad run.
        RUN,
        # The path the orchestrator writes the run's output to.
        "<scratchpad>/<work-item-id>/gate.log",
    ]
    missing = [step for step in steps if step not in order]
    assert not missing, f"the orchestration does not name: {missing}"


def test_the_reviewer_has_a_field_for_the_question_the_default_produces():
    """The reviewer needs somewhere for a declined instruction to land, and
    `agents/proofer.md` names the round record's section it goes in. Why a
    report needs a field where a conversation does not is the proofer's to
    read."""
    proofer = " ".join(read("agents", "proofer.md").split())
    # The round record's section `## Not judged`, from
    # `templates/records/sdd-round.md`, which the proofer writes the
    # declined instruction into.
    assert "goes in as a row of `## Not judged` with the caller" in proofer, (
        "the reviewer asks a question with no field to ask it in, and an "
        "inspection clears an axis nobody decided"
    )


def test_the_broad_gate_state_survives_a_handoff():
    """A session joining at round 3 cannot see which commands were run."""
    # The path of the record a session opens to learn whether the broad run
    # already happened.
    assert "`trail/gate.md`" in read("docs", "checks", "the-pull-request-check.md"), (
        "the record lost the file that tells the next session whether the one "
        "broad run already happened"
    )


# --- 1790815611: the record arms run before the inspector is spawned (#638) -------

PREFLIGHT = "agentic gate --preflight"
# The orchestrator's steps from the preflight to the inspector's spawn, cut from
# `skills/code-review/orchestration.md` in #1579.
SPAWN_FILE = ("skills", "code-review", "preflight.md")
SPAWN_SECTION = "Orchestrator: from the preflight to the inspector's spawn"
BROAD_FILE = ("skills", "code-review", "broad-run.md")
BROAD_SECTION = "Orchestrator: the broad run beside the inspector's spawn"
COVERS_SECTION = "## Orchestrator: what the broad run covers and how it is read"
AFTER_FILE = ("skills", "code-review", "after-the-inspection.md")
AFTER_SECTION = "Orchestrator: once the inspector hands back"


def joined(lines):
    return " ".join(" ".join(lines).split())


def test_the_order_inside_a_ticket_names_the_preflight():
    """The order section sequences the inspector's spawn, so the step before it
    is written in where the spawn is. Where it stands in the order is the
    proofer's to read."""
    text = joined(
        section(
            read("skills", "implement", "orchestration.md"),
            "## Orchestrator: the order inside a ticket",
        ).split("\n")
    )
    # The command the orchestrator runs before it spawns the inspector.
    assert PREFLIGHT in text, "the order does not name the preflight"


EXAMPLE_ROW = (
    '"Broad gate": "uvx ruff check . && uvx ruff format --check . && bin/test -q"'
)


def test_the_example_row_goes_lint_first_and_the_prose_cites_the_arms_list():
    """S9, the owner's answer of 2026-10-01: the key a repository copies puts
    the seconds-long linters ahead of the suite, as this repository's own key
    does. The prose above it points at the one list of the gate's arms, and
    names the preflight that runs those arms alone."""
    body = section(read("templates", "setup", "config.md"), "## Broad gate").split("\n")
    # The config key and value a repository copies into its `config.json`.
    assert EXAMPLE_ROW in body, "the example key is not the lint-first one"
    lead = joined(body).split("```")[0]
    # The script whose docstring lists the arms, which a reader opens, and
    # the command that runs the arms alone.
    assert "broad_gate.py" in lead and PREFLIGHT in lead, lead


def test_the_broad_gate_section_names_the_preflight():
    """S10. `verify` names the preflight in the section that assigns the
    run."""
    text = joined(
        section(
            read(*BROAD_FILE), COVERS_SECTION
        ).split("\n")
    )
    # The command the orchestrator runs before the inspector is spawned.
    assert PREFLIGHT in text, "the broad gate section does not name the preflight"


# The owner of the moment the texts below cite, and the phrase the texts that
# only describe when the broad run comes use (#1710).
OWNER = "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*"
MOMENT = "once the build and any review rounds have ended"


def test_the_broad_gate_section_times_the_run_for_a_work_item_with_no_round():
    """#1710, design *Scope* items 4 and 5. The section defined the moment its
    title phrase names as the last round record alone, so a work item routed
    `straight to the PR` found no record to read. The section keeps its point,
    that the moment is read from a record, and cites the owner for which record
    that is in each case; the label of the scope table's last row, which the
    section quotes, is the same phrase. Whether the owner's sentence names both
    cases is the case of `tests/text/test_the_rules_have_one_owner.py`'s."""
    body = joined(
        section(
            read("skills", "verify", "orchestration.md"), "## The broad gate"
        ).split("\n")
    )
    # The phrase that heads the section, and the owner a reader opens for the
    # record each case gives.
    assert f"**It fires {MOMENT}" in body, "the section no longer opens on the phrase"
    assert OWNER in body, "the section no longer cites the owner of the moment"
    scope = joined(
        section(
            read("skills", "verify", "SKILL.md"),
            "## Scope: cheap and often, broad and once",
        ).split("\n")
    )
    assert "**Once the build and any review rounds have ended** |" in scope, (
        "the scope table's last row no longer carries the phrase the section quotes"
    )


def test_a_fix_pass_runs_its_own_files_and_leaves_the_rest_to_the_broad_run():
    """#1938, design *Scope* item 2 and row A4. The *Review rounds 1..n* row
    gave a fix pass the *Phase boundary* set drawn over the paths the fix
    changed, so each pass ran the test files that read a changed path and
    the tree-wide files, and the broad run ran the same files next: on
    owlery#1130 the pass's runs took 7.2 minutes, and its broad gate ran
    the same files 35 seconds after the pass's closes (design G2). The row
    names the cases and test files the fixes changed, and gives the rest to
    the broad run where the `Broad gate` key's command runs their suite,
    keeping a file of any other suite in the pass's set (round 1 finding 1,
    design G15); the paragraph on the tree-wide files no longer runs them
    at every fix pass."""
    scope = section(
        read("skills", "verify", "SKILL.md"),
        "## Scope: cheap and often, broad and once",
    )
    row = next(
        line for line in scope.splitlines() if line.startswith("| Review rounds 1..n |")
    )
    for fact in (
        # The fix pass's own set, and the commands it runs them under.
        "the cases the fixes added or changed",
        "each test file the fixes changed",
        "one command for each suite that owns a file of the set",
        # What the row leaves, and the run that reads it.
        "each test file that reads a path the fixes changed",
        "the tree-wide test files",
        "the broad run",
    ):
        assert fact in row, f"the *Review rounds 1..n* row lost {fact!r}"
    # The set the row drew from the phase boundary's, tree-wide files and all.
    assert "*Phase boundary* set" not in row, "the row still draws the phase's set"
    # Round 1 finding 1 of #1938, design G15: the broad run runs the one
    # command of the `Broad gate` key, which need not run every suite, so a
    # file of a suite it leaves out stays in the fix pass's set.
    for fact in (
        "where the `Broad gate` key's command runs their suite",
        "stay in this set where it does not",
    ):
        assert fact in row, f"the *Review rounds 1..n* row lost {fact!r}"
    narrowing = next(
        part
        for part in (joined(p.split("\n")) for p in scope.split("\n\n"))
        if part.startswith(NARROWING)
    )
    for fact in (
        "wherever the `Broad gate` key's command runs their suite",
        "A file of a suite that command does not run",
        "the fix pass runs it under its own suite",
    ):
        assert fact in narrowing, f"the paragraph under the table lost {fact!r}"
    tree_wide = next(
        part
        for part in (joined(p.split("\n")) for p in scope.split("\n\n"))
        if part.startswith("**The tree-wide test files are")
    )
    assert "every fix pass" not in tree_wide, (
        "the tree-wide files still run at every fix pass"
    )


# The lead of the paragraph under the scope table that gives the plan's last
# phase and a fix pass their own files (#1938, then #1926's *Scope* item 3).
NARROWING = "**The plan's last phase and a fix pass run the files they changed"


def test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once():
    """#1926, design *Scope* item 3 and rows A9 and A10, as the correction
    row of 2026-12-11 on the suites the `Broad gate` command runs gives the
    set. The wide set at each phase boundary cost 5% to 20% of a run, and 20
    of one crafter's calls polled a suite in the background (design *The
    reading of Asked 1*). The *Phase boundary* row keeps the wide set for a
    phase a later phase builds on, gives the plan's last phase its own
    files, and leaves the rest to the broad run only where the `Broad gate`
    key's command runs their suite. The section states the one call for a
    suite and, for a run in the background, a wait bounded inside its command
    (#1926, round 1 finding 2), whose example the case holds whole."""
    scope = section(
        read("skills", "verify", "SKILL.md"),
        "## Scope: cheap and often, broad and once",
    )
    row = next(
        line for line in scope.splitlines() if line.startswith("| Phase boundary |")
    )
    earlier, last = row.split("for the plan's last phase", 1)
    for fact in (
        # The wide set, for a phase whose tree the next builder starts on.
        "for a phase a later phase of the plan builds on",
        "each test file that reads a path the phase changed",
        "the repository's tree-wide test files",
    ):
        assert fact in earlier, f"the *Phase boundary* row lost {fact!r}"
    for fact in (
        # The last phase's own set, and what it leaves to the broad run.
        "its only phase among them",
        "the cases its plan row names and each test file the phase changed",
        "each test file that reads a path the phase changed",
        "the tree-wide test files are the broad run's",
        "where the `Broad gate` key's command runs their suite",
        "stay in this set where it does not",
        # The commands both sets run under.
        "one command for each suite that owns a file of the set",
        "*Verified by* cell",
    ):
        assert fact in last, f"the last phase's set lost {fact!r}"
    paragraphs = [joined(p.split("\n")) for p in scope.split("\n\n")]
    narrowing = next(part for part in paragraphs if part.startswith(NARROWING))
    for fact in (
        "the last phase or the fix pass runs it under its own suite",
        "A phase a later phase builds on keeps the wide set",
    ):
        assert fact in narrowing, f"the paragraph under the table lost {fact!r}"
    tree_wide = next(
        part for part in paragraphs if part.startswith("**The tree-wide test files are")
    )
    assert "every phase boundary" not in tree_wide, (
        "the tree-wide files still run at every phase boundary"
    )
    wait = next(
        part
        for part in paragraphs
        if part.startswith("**A suite's command runs to its exit code in one call")
    )
    for fact in (
        "with its output in a file under its scratch directory",
        "goes in the background",
        "a suite, a timing script and a probe are examples",
        "records the run's PID in a file under the scratch directory as its first act",
        "writes the run's exit code to a file under it as its last act",
        "the exit-code file stands, the run's PID is gone, or a bound the command holds",
        "below the 600,000 ms that one call may run",
        # The example a party copies ends at each of the three.
        'until [ -f <exit file> ] || ! kill -0 "$(cat <pid file>)" 2>/dev/null '
        '|| [ "$i" -ge 540 ]; do sleep 5; i=$((i+5)); done',
        "The call's timeout stands above that bound",
        "the party takes the next such call",
        "the run was killed before its last act",
        "No call waits on a run while another call waits on it",
        "no wait waits on a line of the run's output",
        "No call reads the run's output before the run has ended",
    ):
        assert fact in wait, f"the wait for a run lost {fact!r}"
    for gone in (
        "No call polls a run",
        "No second call waits on the same run",
        "sets that call's timeout",
        "ends the call at that bound",
    ):
        assert gone not in wait, f"the wait paragraph still states {gone!r}"


def test_a_class_the_plan_row_names_gives_the_last_phase_the_files_the_row_keeps():
    """#1979, design *Scope* item 1 and rows 1 to 4. Two crafters read one
    last phase's set two ways where the plan row named the files that read
    the changed paths as a class: one ran the class, the other left it to
    the broad run. The section gives the one reading: the files the plan row names
    by name and the files the phase changed are the set, a member of the
    class is in it only where the *Phase boundary* row keeps it there, and a
    phase a later phase builds on keeps the class."""
    scope = section(
        read("skills", "verify", "SKILL.md"),
        "## Scope: cheap and often, broad and once",
    )
    paragraphs = [joined(p.split("\n")) for p in scope.split("\n\n")]
    named = next(
        part
        for part in paragraphs
        if part.startswith("**A plan row that names a class of test files")
    )
    for fact in (
        "the cases of the set are the cases and files the plan row names by name",
        "the files the phase changed",
        "A member of the class is in the set only where the *Phase boundary* row keeps it there",
        "goes to the broad run where the `Broad gate` key's command runs its suite",
        "stays in the set where it does not",
        "A file the plan row names by name stays in the set whether or not it reads a changed path",
        "A phase a later phase builds on keeps the class",
    ):
        assert fact in named, f"the class paragraph lost {fact!r}"


def test_the_crafter_opens_the_sections_of_the_verify_skill_it_names():
    """#1926, design *Scope* item 5 and row A12. A crafter printed the 21.6 kB
    file whole where its steps act on two sections. Each section of
    `skills/verify/SKILL.md` the crafter's definition names is a heading of
    that file, and the definition says a build opens no other part of it."""
    crafter = read("agents", "crafter.md")
    verify = read("skills", "verify", "SKILL.md")
    headings = {
        line.lstrip("#").strip() for line in verify.splitlines() if line.startswith("#")
    }
    named = re.findall(r"`skills/verify/SKILL\.md`\s+\*([^*]+)\*", crafter)
    named = {" ".join(name.split()) for name in named}
    for name in (
        "The narrow command still has to be able to fail",
        "Scope: cheap and often, broad and once",
        "An absence claim is only as good as the search behind it",
    ):
        assert name in named, f"the crafter's definition no longer names *{name}*"
    for name in named:
        assert name in headings, f"*{name}* is no heading of `skills/verify/SKILL.md`"
    step = joined(crafter.split("\n"))
    for fact in (
        "and no other part of it",
        "Where a heading is not found, read the file whole.",
    ):
        assert fact in step, f"the crafter's definition lost {fact!r}"


def test_the_review_skill_cites_the_owner_for_when_the_orchestrator_opens_the_gate_file():
    """#1710, design *Scope* item 3. The paragraph under the title gave the
    moment the orchestrator opens `skills/code-review/preflight.md`
    as the last round record with no finding open, and named a session
    orchestrating a review run, so the orchestrator of a work item with no
    round read no moment there. Its subject is the orchestrator of any work
    item, and the moment is the owner's, cited."""
    opening = " ".join(
        opening_of(
            read("skills", "code-review", "SKILL.md"),
            "# code-review, the issue and the code first, then the frame",
        ).split()
    )
    assert (
        "The orchestrator of any work item opens "
        "`skills/code-review/preflight.md`" in opening
    ), "the opening addresses no orchestrator of a work item with no round"
    sentence = opening.split("`skills/code-review/preflight.md`", 1)[1]
    assert OWNER in sentence, "the opening no longer cites the owner of the moment"


def test_the_drain_cites_the_owner_for_when_a_row_moves_out():
    """#1710, design *Scope* item 2. The drain moved every other row out once
    the last round record had no finding open, so a work item with no round
    had no moment for its rows. The section cites step 2 of the owner's
    section, and each paragraph and row that named a round names the case
    where no round runs. The section stands in
    `skills/implement/before-the-preflight.md` since #2032, and cites the
    step by its file."""
    body = section(
        read("skills", "implement", "before-the-preflight.md"),
        "## Orchestrator: drain the rows before the broad run, and keep the records",
    )
    paragraphs = [" ".join(part.split()) for part in body.split("\n\n")]

    def paragraph(opening):
        return next(part for part in paragraphs if part.startswith(opening))

    assert (
        "step 2 of `skills/implement/orchestration.md` *Orchestrator: the order "
        "inside a ticket* gives"
    ) in (paragraph("**Every other row moves out")), (
        "the drain no longer cites the owner of the moment"
    )
    assert "Where no round runs" in paragraph(
        "**A row whose destination stands outside"
    ), "a row outside the directory has no moment where no round runs"
    assert "Where no round runs" in paragraph(
        "**A row that first arises once no round is to follow"
    ), "a row that arises late names no case with no round"
    doable = next(
        line
        for line in body.splitlines()
        if line.startswith("| Doable within this pull request |")
    )
    assert "where rounds run" in doable, (
        "the doable row owes a verifying round where no round runs"
    )


def test_the_builder_runs_the_fast_checks_key_at_each_hand_back():
    """#1981, *Scope* items 4 and 6 and rows A1 to A5 and A8 of its design. A
    format and a layout failure of the builder's own change reached the broad
    run, since no builder's text named a run over the tree before the
    hand-back. The paragraph of `skills/verify/SKILL.md` states where the run
    comes, which failure the builder repairs and which it names, and what a
    command that did not start is; the crafter's step 7 and the fix pass
    name the run where it comes, and the broad gate's document says the run
    is no part of the gate. Whether the sentences read as H3 states it is the
    proofer's to read."""
    verify = flat("skills", "verify", "SKILL.md")
    for fact in (
        "once over the tree at each hand-back",
        "after the phase's other runs and before the commit that closes the phase",
        "after the narrow set and before the hand-back",
        # The repair the builder makes, and the failure it only names.
        "On a failure in a path the work item's branch changed since it was cut",
        "with the repository's formatter for a format failure and by hand for a test class the layout check refuses",
        "moving its cases where the repository's contribution guide puts them",
        "runs the test files the repair changed under their suite, and runs the command again until it exits 0",
        # A chained value stops at its first failing check; the rest run on their own.
        "runs none after the first that fails, so the builder then runs, each on its own, every check the value chains after the failing one",
        "names each of those runs with its command and exit code in its hand-back",
        "names the path and the failing check in its hand-back",
        # A command that did not start is no result of the code.
        "such as 127, is not the code's result",
        "names the run `unverified` with the orchestrator as its answerer",
        "keeps the suite `unverified` (contract rule 2)",
    ):
        assert fact in verify, f"*Scope* of the verify skill no longer states {fact!r}"
    crafter = flat("agents", "crafter.md")
    assert (
        "before the commit that closes the phase, run the `Fast checks` key's command once over the tree"
        in crafter
    ), "step 7 of the crafter's definition no longer names the run"
    fix = flat("skills", "implement", "fix-pass.md")
    assert (
        "After the narrow set and before it hands back, the fix pass runs the `Fast checks` key's command"
        in fix
    ), "the fix pass no longer names the run"
    gate = flat("docs", "running", "the-broad-gate.md")
    for fact in (
        "The command the `Fast checks` key names is no part of the broad gate",
        "The broad run still runs its own whole command",
    ):
        assert fact in gate, f"the broad gate's document no longer states {fact!r}"
    contract = flat("skills", "agent-contract", "SKILL.md")
    assert (
        "is no part of that act, even where it holds the repository-wide lint"
        in contract
    ), (
        "contract rule 2 no longer leaves the `Fast checks` command out of the broad gate"
    )
