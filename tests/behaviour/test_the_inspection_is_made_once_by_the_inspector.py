"""The inspection is made once, by the inspector, and what the documents say of it.

Issue #30. The stamp's own cases, `skills/verify/scripts/stamp.py` one
class per function, are `tests/skills/test_stamp.py`, and the gate's, the
root `skills/verify/scripts/broad_gate.py` and each `gate_*.py` part beside
it, are the test file of each module under `tests/skills/`, since #942 and
#1751.

Part 2 holds the cases about the gate command that read a document's prose
or this repository's config. Part 3 holds the cases that read the agent
definitions.
"""

import os
import re

import pytest
from conftest import ROOT, load_module, section

# No TARGET: its cases hold the broad gate row and the inspection across broad_gate.py, gate_key.py, gate_compare.py, gate_file.py, gate_report.py, the policy, templates/setup/config.md, skills/verify/orchestration.md and the agent definitions.


GATE = os.path.join(ROOT, "skills", "verify", "scripts", "broad_gate.py")
RECORDER_SOURCE = os.path.join(
    ROOT, "skills", "verify", "scripts", "pytest_record", "agentic_pytest_record.py"
)


def gate_module():
    return load_module(GATE, "agentic_broad_gate_for_tests")


# =============================================================================
# Part 2 — the gate's prose
# =============================================================================

KEY = "Broad gate"


def read_document(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as handle:
        return handle.read()


def test_this_repositorys_own_config_is_answered_exactly_as_before():
    """A11. The file this work item is about is in this repository, and every
    sentence above is a sentence about somebody else's file.

    `agentory/config.json` here carries a `Mode` key and a `Broad gate` key and
    nothing the reader will not take, so all three answers are the ones it
    had before: the mode, the command as the key wrote it, and no refusal.
    The refusal is asked of this machine's shell and of `cmd.exe`, so the
    case fails on a leg whose shell is `/bin/sh` too where the key names a
    command in a directory of the root, as `bin/test` is.
    """
    module = gate_module()
    config = module.sibling.load(module.gate_key.CONFIG_READER)
    home = os.path.join(ROOT, "agentory")

    assert config.declared_mode(home) == ("mode", "shared"), config.declared_mode(home)
    pairs, refusal = config.config_pairs(home)
    assert refusal is None, refusal
    command = module.gate_key.broad_command(home)
    assert command and (KEY, command) in pairs, (
        f"the command the gate reads is not the key as written:\n{command}"
    )
    assert module.gate_key.not_as_written(home, command, ROOT) is None, command
    on_cmd = module.gate_key.not_as_written(
        home, command, ROOT, windows=True, comspec="cmd.exe"
    )
    assert on_cmd is None, on_cmd


def test_the_policy_names_the_value_the_gate_row_reads():
    """S6 for the panel (contract rule 14). The policy says what the panel's
    `gate` row prints now. When it prints it, where `skills/verify/orchestration.md`
    puts the ref on the `base` row, and the comments `broad_gate.py` carries
    on the third arm (round 1's 🟡 4 and ⬜ 5) are the proofer's to read."""
    broad = " ".join(
        read_document(os.path.join("docs", "running", "the-broad-gate.md")).split()
    )
    # The row name `gate` and the value `tree <version>` the panel prints on
    # it, which a person reads on the gate's output.
    assert (
        "the panel's `gate` row reads `tree <version>` wherever the copy that ran "
        "is not byte for byte the copy invoked"
    ) in broad


def test_the_stamp_docstring_names_the_file_its_mark_is_drawn_from():
    """#832 and #857: the disc's mark is a sprite in a file of its own, and
    changing the mark is changing that file alone. The stamp module's
    docstring names the file; how it describes the letter, the twin's
    characters and the panel's rows is the proofer's to read."""
    stamp = " ".join(
        read_document(os.path.join("skills", "verify", "scripts", "stamp.py")).split()
    )
    # The path `stamp-mark.txt`, which a person opens to change the disc's
    # mark.
    assert "`stamp-mark.txt`" in stamp


def test_the_unmeasured_word_says_so_and_every_reader_is_told_it():
    """A9 (#747, contract rule 14), S15 (#789), and S19 (#825). The reasons
    the gate prints are text a person reads and acts on, so they are pinned
    whole, and each starts with the word that marks it unmeasured; the names
    the record replaced are asserted gone from the module. Every document
    that tells a reader what the gate's words mean or what to do at them
    names `new?`, so an orchestrator and a crafter are both told it is not
    `new`, and the `new?` bullet names the files a reader sent to the base
    opens. What each document says of the word is the proofer's to read."""
    gate = gate_module()
    assert gate.gate_compare.NOT_MEASURED == "new? not measured"
    earns = (
        "A command earns the measured word by letting every pytest it runs load "
        "the gate's recorder: it adds to the PYTHONPATH and PYTEST_ADDOPTS the "
        "gate hands it rather than replacing them, and runs pytest in that "
        "environment rather than one it builds, through any wrapper"
    )
    # #825 round 3's 🟡 3 and round 4's 🟡 3: every cause of a missing
    # record the records cannot tell apart, never one of them as the only one.
    causes = (
        "the command started no pytest, because a part before its runner failed "
        "or it has none; none it started loaded the recorder; or the one that "
        "did could not write its record and warned 'agentic_pytest_record: no "
        "record written' in "
    )
    assert (
        "new? not measured: no pytest the command ran here left a record of the "
        f"gate's recorder ({causes}suite.txt), so this file is named only by a "
        f"FAILED line of suite.txt and the base was not run. {earns}"
    ) == gate.gate_compare.NO_RECORD_AT_HEAD
    assert (
        "new? not measured: the command ran once at the base, and no pytest it ran "
        f"there left a record of the gate's recorder ({causes}suite-at-base.txt; "
        f"records/ is beside it). {earns}"
    ) == gate.gate_compare.NO_RECORD
    # The reframe's S27: what the record at `HEAD` left out is counted, and
    # the failure form says how many.
    assert gate.gate_report.UNPLACED.format(count=1) == (
        "1 of the tests and collections the command's pytest reported had no file "
        "of their own and are in no list: a test a conftest or a plugin parents "
        "to the session or to a directory, a failed collection of the whole "
        "session, or a report a plugin built without its path (counted as "
        "unplaced on the end line of each record under records/)"
    )
    # #825 round 4's 🟡 2, the part its fix left: `new` from a base record
    # that left anything out is not measured.
    assert gate.gate_compare.UNPLACED_AT_BASE.format(count=2) == (
        "new? not measured: the command ran once at the base, and its sessions that "
        "ended non-zero left 2 of the tests and collections their pytest "
        "reported in no list, such as "
        "a test whose xdist worker died before any report of it arrived, so one "
        "of them may be this file's failure and whether the base fails it was "
        "not measured (kept as suite-at-base.txt, with records/ beside it)"
    )
    # #849 (#825 round 6's 🟡 1): `new` from a base one of whose sessions
    # stopped part-way is not measured either -- and #849 round 1's 🟡 1: a
    # session pytest stopped itself is one.
    # #852: the stops the `end` line now names are among the causes.
    assert gate.gate_compare.UNENDED_AT_BASE.format(count=1) == (
        "new? not measured: the command ran once at the base, and 1 of its pytest "
        "sessions stopped part-way, because the process died or the recorder "
        "stopped writing before the session's end line, or pytest stopped the "
        "session (an interrupt, pytest.exit(), -x or --maxfail, a plugin's "
        "stop) or ended it on an error of its own, so this file's tests there "
        "may not have finished and whether the base fails it was not measured "
        "(kept as suite-at-base.txt, with records/ beside it)"
    )
    # #849 round 1's 🟡 2: the same at `HEAD`, under the list.
    assert gate.gate_report.UNENDED_HERE.format(count=1) == (
        "1 of the command's pytest sessions here stopped part-way, because the "
        "process died or the recorder stopped writing before the session's end "
        "line, or pytest stopped the session (an interrupt, pytest.exit(), -x "
        "or --maxfail, a plugin's stop) or ended it on an error of its own, so "
        "a test it stopped in may be in no list and the tests it never reached "
        "are in none (each session's record is under records/)"
    )
    # #869: a line of a keyed record that did not parse, at the base and
    # under the list at `HEAD`.
    assert gate.gate_compare.UNREAD_AT_BASE.format(count=1) == (
        "new? not measured: the command ran once at the base, and 1 of the lines "
        "in the records its pytest wrote there did not parse as the recorder's "
        "and each was passed over, so one may have held this file's failure "
        "and whether the base fails it was not measured (kept as "
        "suite-at-base.txt, with records/ beside it)"
    )
    assert gate.gate_report.UNREAD_HERE.format(count=1) == (
        "1 of the lines in the records the command's pytest wrote here did not "
        "parse as the recorder's and each was passed over, so a failing test "
        "may be in no list and the suite's counts are not given (each "
        "session's record is under records/)"
    )
    # The warning the recorder prints where it writes no record, which the
    # reasons above quote and a reader finds on `suite.txt`.
    with open(RECORDER_SOURCE, encoding="utf-8") as handle:
        assert "agentic_pytest_record: no record written" in handle.read()
    assert gate.gate_compare.NOT_REACHED.format(code=2) == (
        "new? not measured: the command ran once at the base and exited 2, and no "
        "pytest it ran there collected this file, so the run may have ended "
        "before reaching it and whether the base fails it was not measured "
        "(kept as suite-at-base.txt, with records/ beside it). A file the "
        "branch added reads this way wherever the base's own command already "
        "fails"
    )
    for retired in (
        "NO_RUNNER",
        "NOT_ENDED",
        "COLLECTED_BEYOND",
        "MULTI_RUNNER",
        "COMPANY",
        "row_prefixes",
        "report_counts",
        "proof_refused",
        "JUNIT_REPORT",
        "COLLECT_ONLY",
    ):
        assert not hasattr(gate, retired), f"broad_gate.py still carries {retired}"
    # The word `new?`, which `broad_gate.py` prints beside a failing file and
    # each of these documents names to its reader: the orchestrator, the
    # crafter, and the person choosing the `Broad gate` key.
    # `skills/code-review/broad-run.md` names it as its bullet's bold lead.
    # Since #1578 the orchestrator's broad-run step cites that bullet's
    # section for the words and names none of them; since #2155 that step
    # and those bullets stand in `skills/code-review/broad-run.md`.
    readers = {
        ("agents", "crafter.md"): "`new?`",
        ("skills", "code-review", "broad-run.md"): "**`new?`**",
        ("templates", "setup", "config.md"): "`new?`",
    }
    for parts, word in readers.items():
        with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
            assert word in handle.read(), f"{'/'.join(parts)} does not name `new?`"
    # #825: the reader sent to the base by hand is told to open the one kept
    # run and its records.
    with open(
        os.path.join(ROOT, "skills", "code-review", "broad-run.md"), encoding="utf-8"
    ) as handle:
        bullet = " ".join(handle.read().split())
    for path in (
        # The file the gate keeps the base's run in, which the reader opens.
        "`suite-at-base.txt`",
        # The directory of that run's records, which the reader opens beside it.
        "`records/`",
    ):
        assert path in bullet, f"the **New?** bullet does not name: {path}"


def test_the_measurement_its_cost_and_its_limits_are_told_where_the_row_is_written():
    """S15 of #789 and S19 of #825 (contract rule 14). *What the gate reads
    when a test fails* is the one home of how the gate measures a command at
    the base, what that costs, and which commands it cannot measure, so the
    spellings a reader acts on are pinned there: the words the gate prints,
    the files and the line it reads and writes, and the variables and the
    flag it hands a command. Rule 3 of *The criterion for choosing a value*
    holds the rule and cites that section, and holds none of those
    spellings (#1751, row A8). Its sentences are the proofer's to read.
    S6 of #1301: the two rows of *Everything else stays legal* that let a
    command compose after pytest cite that section."""
    with open(
        os.path.join(ROOT, "templates", "setup", "config.md"), encoding="utf-8"
    ) as handle:
        text = handle.read()
    account = section(text, "### What the gate reads when a test fails")
    row = next(line for line in text.splitlines() if line.startswith("| 3 | "))
    # The row of rule 3 cites the section, and the account stands there alone.
    assert "*What the gate reads when a test fails*" in row
    for spelling in (
        # The plugin flag the gate appends to `PYTEST_ADDOPTS`, and the two
        # variables it hands the command, which a person writing the key
        # keeps.
        "`-p agentic_pytest_record`",
        "`PYTEST_ADDOPTS`",
        "`PYTHONPATH`",
        # The words `broad_gate.py` prints beside a failing file, which a
        # reader of the gate's output acts on.
        "`failing on base too`",
        "`new?`",
        "`new`",
        # The word for a file one of the two runs here failed (#1716).
        "`failing in one run of two`",
        # The files the gate writes its runs into, which a reader opens.
        "`suite-at-base.txt`",
        "`suite.txt`",
        "`suite-again.txt`",
        # The pytest line the gate reads a file from where no record was
        # left.
        "`FAILED`",
        # The recorder's last line of a session, which the gate reads.
        "`end`",
        # The record the gate appends no run block to where the suite fails,
        # and the lines of a failed run's files of one run of two to.
        "`trail/gate.md`",
    ):
        assert spelling in account, f"the section does not carry: {spelling}"
        assert spelling not in row, f"rule 3's row still carries: {spelling}"
    # #1301: the two rows of *Everything else stays legal* that a red pytest
    # under a composition reaches cite the section.
    # Each of the two rows names the section, and not one of them for both.
    for opening in ("| `;`, `\\|\\|`, quotes", "| a pipe |"):
        composed = next(line for line in text.splitlines() if line.startswith(opening))
        assert "(*What the gate reads when a test fails* below)" in composed, opening
    for spelling in (
        # The pipe a person may compose the command with, as the row spells
        # it in the table.
        "`bin/test -q \\| tee out.txt`",
    ):
        assert spelling in text, f"the allowed list does not carry: {spelling}"


def test_a_failure_that_sends_nothing_back_counts_no_return():
    """S12 of #1716. The orchestrator's half of the broad gate gives the
    word for a file one of the two runs at `HEAD` failed its own bullet,
    with the constant the gate prints it from, and *Three returns and stop*
    names the words that send nothing back beside the one that is a return.
    What the paragraph says of them is the proofer's to read."""
    bullets = " ".join(
        read_document(os.path.join("skills", "code-review", "broad-run.md")).split()
    )
    text = " ".join(
        read_document(os.path.join("skills", "verify", "orchestration.md")).split()
    )
    # The bullet's bold lead and its coordinate, which the orchestrator reads
    # beside the other words.
    assert (
        "**`failing in one run of two`** "
        "(`skills/verify/scripts/gate_compare.py#ONE_OF_TWO`)"
    ) in bullets
    start = text.index("**Three returns and stop.**")
    paragraph = text[start : text.index("## Measure the run", start)]
    # The words the paragraph counts and does not count, as the gate prints
    # them.
    for word in ("`new`", "`failing in one run of two`", "`failing on base too`"):
        assert word in paragraph, f"*Three returns and stop* does not name {word}"
    # round-1#1 of #1716: the line of the failure form that names the second
    # run's exit and output, which the orchestrator opens before it reads a
    # failed run by its words, since a part of the command after the tests
    # fails there under no file's word.
    assert "`skills/verify/scripts/gate_report.py#AGAIN_LINE`" in paragraph, (
        "*Three returns and stop* does not send the orchestrator to the second "
        "run's output, so a part of the command no file's word covers fails "
        "under a run that sends nothing back"
    )


def test_an_inspectors_withheld_over_a_file_of_one_run_of_two_is_a_return():
    """*Scope* item 6 of #1716. A file a gate run read `failing in one run
    of two`, passing or failing, reaches the inspector, and where the diff
    reaches what the file tests the inspector withholds over it. *Three
    returns and stop* counts that verdict as a return, as it counts a
    `new` file, and names the file the verdict comes from.
    Which words it uses to say so are the proofer's to read."""
    text = " ".join(
        read_document(os.path.join("skills", "verify", "orchestration.md")).split()
    )
    start = text.index("**Three returns and stop.**")
    paragraph = text[start : text.index("## Measure the run", start)]
    # The path of the file whose read writes the verdict, and the verdict
    # word the orchestrator reads in its `inspection.md`.
    assert "`skills/verify/one-run-of-two.md`" in paragraph, (
        "*Three returns and stop* does not name the inspector's read, so "
        "the orchestrator meets no return for the inspector's verdict over a "
        "file of one run of two"
    )
    assert "`withheld`" in paragraph, (
        "*Three returns and stop* does not count the inspector's `withheld` "
        "over a file of one run of two"
    )


def test_a_failed_runs_files_of_one_run_of_two_are_recorded_and_committed():
    """*Scope* items 3 and 7, and D10, of #1716. A run that fails writes a
    line for each file it read `failing in one run of two` into
    `trail/gate.md`, and the orchestrator commits that change before it
    spawns anything or runs the gate again, so the inspector reads the
    file whichever run comes next. The bullet of the word names the
    function that writes a failed run's line; *Three returns and stop*
    sends the orchestrator to the section that holds the commit; and that
    section names the failure form's line that says the file is not
    committed. How each says it is the proofer's to read."""
    bullets = " ".join(
        read_document(os.path.join("skills", "code-review", "broad-run.md")).split()
    )
    text = " ".join(
        read_document(os.path.join("skills", "verify", "orchestration.md")).split()
    )
    start = bullets.index("**`failing in one run of two`**")
    bullet = bullets[start : bullets.index("- **`new?`**", start)]
    # The function that writes a failed run's line, beside the one that
    # writes a passing run's.
    assert "`skills/verify/scripts/gate_file.py#failed_line`" in bullet, (
        "the bullet of `failing in one run of two` does not say that a failed "
        "run records the file in `trail/gate.md`"
    )
    start = text.index("**Three returns and stop.**")
    paragraph = text[start : text.index("## Measure the run", start)]
    # The section that holds the orchestrator's commit of `trail/gate.md`.
    assert (
        "`skills/code-review/broad-run.md` *Orchestrator: the broad run beside "
        "the inspector's spawn*"
    ) in paragraph, (
        "*Three returns and stop* runs the gate again without sending the "
        "orchestrator to commit what the failed run wrote to `trail/gate.md`"
    )
    start = bullets.index("**On the broad run's exit 1 spawn nothing more.**")
    exit_1 = bullets[
        start : bullets.index(
            "## Orchestrator: what the broad run covers and how it is read", start
        )
    ]
    # The failure form's last line where the failed run wrote the file.
    assert "`skills/verify/scripts/broad_gate.py#LINES_UNCOMMITTED`" in exit_1, (
        "the orchestrator's step at the broad run's exit 1 does not commit "
        "what the failed run wrote to `trail/gate.md`"
    )


# =============================================================================
# Part 3 — the owner, and the fourth definition
# =============================================================================

# `agents/crafter.md` and `agents/proofer.md` each carried the rule with no owner
# in it: *the full suite is the orchestrator's*. #30 named the inspector in both.
# Both were written anew since (#957, #967) and name no runner: the run's
# owner moves from the inspector to the orchestrator in #969, and contract rule 2 is
# where a reader finds it. What each definition still owes is the coverage
# probe, in its own words, which are the proofer's to read. What is pinned is
# the line #985's absence rule names a probe on in the proofer's definition:
# the finding's `evidence: executed` line.
INSPECTOR = os.path.join(ROOT, "agents", "inspector.md")
PROBE = {
    # The line of a round record's finding a probe is named on, the key and
    # value `chain_check.py` reads through `lib/fields.py`.
    "proofer.md": "`evidence: executed`",
}


def agent(name):
    with open(os.path.join(ROOT, "agents", name), encoding="utf-8") as handle:
        return " ".join(handle.read().split())


def inspector_text():
    with open(INSPECTOR, encoding="utf-8") as handle:
        return handle.read()


# --- S6 the owner ------------------------------------------------------------


@pytest.mark.parametrize("definition", sorted(PROBE))
def test_the_definition_separates_a_coverage_probe_from_a_proof(definition):
    """The near miss a rule against the full suite creates. *Does anything in
    the suite catch this* is answered by running the suite, and an agent that
    reads only *the full suite is not yours* either does not ask it or reports
    the answer as a proof. It is a probe: run it, and label it one."""
    assert PROBE[definition] in agent(definition), (
        f"agents/{definition} does not separate a coverage probe from a proof, "
        "so the one run that is not a proof has no name"
    )


def test_the_crafters_gate_rule_names_the_failure_words_and_rule_2():
    """T4 of #967 (S5): the crafter's broad gate paragraph cites contract
    rule 2, which holds who runs the broad gate, and keeps what is the
    crafter's own: what it does at `failing on base too` and at `new?` beside
    a broad gate failure handed to it. Since #1578 what each word means is
    `skills/code-review/broad-run.md`'s. Whom a hand-over
    names as the suite's answerer is rule 2's, and the definition no longer
    bars naming a runner (#1772)."""
    with open(os.path.join(ROOT, "agents", "crafter.md"), encoding="utf-8") as handle:
        crafter = handle.read()
    start = crafter.index("**The broad gate is not yours, and its label is.**")
    rule = " ".join(crafter[start:].split("\n\n", 1)[0].split())
    # The words `failing on base too` and `new?`, which `broad_gate.py`
    # prints beside a failing file and the crafter acts on.
    assert "`failing on base too`" in rule and "`new?`" in rule, (
        "the crafter's gate rule stopped saying what the crafter does at the "
        "word beside a failing file, which is the half that is the crafter's own"
    )
    # S13 of #1716: the word for a file one of the gate's two runs at `HEAD`
    # failed, which the crafter does not chase.
    assert "`failing in one run of two`" in rule, (
        "the crafter's gate rule does not say what the crafter does at "
        "`failing in one run of two`"
    )
    # The contract rule number 2, which the crafter resolves for who runs
    # the broad gate.
    assert "rule 2" in rule, "the rule stopped pointing at where the runner is named"


# --- S7 the fourth definition ------------------------------------------------
#
# The contract paragraph this file opens with is held to byte identity by
# `tests/text/test_every_agent_reads_the_contract.py`, over a glob this file joins
# on the day it lands. Re-pinning it here would be the duplication that module
# and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` exist to refuse, so
# what part 3 pins is what no existing module reads.


def test_the_fourth_definition_exists():
    assert os.path.exists(INSPECTOR), "agents/inspector.md is not in the tree"


def test_the_inspector_preloads_the_core_and_the_contract_and_nothing_else():
    """Q5: its whole procedure is one command, and #292 measured every
    preloaded body as a cost paid again on every spawn. `verify` is 35 KB for
    four conditions the definition states in four lines. The core every
    agent preloads since #1177 is the one addition."""
    head = inspector_text().split("\n---\n", 1)[0]
    # The `skills:` list of the frontmatter, which the harness reads to
    # preload each skill named into every inspector spawn.
    assert re.findall(r"^  - (\S+)", head, re.M) == ["core", "agent-contract"], (
        "the inspector's `skills:` list is not `core` then `agent-contract`, so a "
        "body rides every spawn for a procedure that is one command"
    )


def test_the_inspector_names_the_one_write_its_definition_is_allowed():
    """Contract rule 6 says what an agent writes is named in its own definition
    and nothing else, so this file is the whole of the inspector's permission. A
    write nobody named is a review that certifies itself.

    Before #120 the same case read `as its own exception`, because rule 6 carved
    exceptions and pointed at the definition holding each one. The mechanism
    did not move -- it stopped being the exception and became the rule -- so
    every assertion below is unchanged and only the name and the grounds are.

    Since the inspector became the final party (#923) its one write in the tree
    is `inspection.md`, and `trail/gate.md` is the gate's, through its
    command. Since #1376 the stamp's values file its `agentic stamp --inspection`
    queues is named beside it. How the definition ends the list is the
    proofer's to read."""
    text = " ".join(inspector_text().split())
    # The contract rule number 6, which the inspector resolves for what it may
    # write.
    assert "rule 6" in text, (
        "the inspector cannot reach the rule that names its one write"
    )
    # The command `agentic gate --record`, which writes `trail/gate.md` and which
    # the inspector reads to tell that file from its own write.
    assert "through `agentic gate --record`" in text, (
        "the gate's file does not name the command that makes it, so the "
        "inspector cannot tell its own write from the gate's"
    )
    # The path `inspection.md`, the inspector's one write in the tree, which the
    # inspector reads for what it may write.
    assert "`inspection.md`" in text, (
        "the permission does not say WHICH files, and a permission without a "
        "boundary is a general one"
    )


def test_the_inspector_reads_each_file_of_one_run_of_two_against_the_diff():
    """*Scope* item 5 and S11 of #1716. Below the run block of a run that
    passed on its second run at `HEAD`, the gate writes into `trail/gate.md`
    one line for each file the first run failed, and at the end of the file
    a run that failed writes one for each file it read `failing in one run
    of two`. The inspector's order of work sends it to the file that reads
    each line, wherever it stands, against the diff and withholds where the
    diff reaches the file or what its tests exercise (#1772 moved the read
    to `skills/verify/one-run-of-two.md`, which step 3 names). Whether it
    reads the diff rightly is the eval's and the run on the real path's; how
    the file words it is the proofer's to read."""
    steps = section(inspector_text(), "## Order of work")
    # Step 3 names the file, and the file holds the read.
    assert "`skills/verify/one-run-of-two.md`" in " ".join(steps.split())
    order = read_document(os.path.join("skills", "verify", "one-run-of-two.md"))
    order = " ".join(order.split())
    # The word the gate writes on each line, which the inspector looks for.
    assert "`failing in one run of two`" in order, (
        "the inspector's order of work does not read the files the gate read "
        "`failing in one run of two`"
    )
    # The function that writes the line, which gives the inspector its shape:
    # the path in backticks, or as JSON writes a string.
    assert "`skills/verify/scripts/gate_file.py#once_line`" in order, (
        "the inspector's order of work does not say where the line it reads "
        "is written, so a path written as a JSON string reads as no line"
    )
    # *Scope* items 5 and 7 and S14: the function that writes a failed run's
    # line, which stands at the end of the file and below no run block.
    assert "`skills/verify/scripts/gate_file.py#failed_line`" in order, (
        "the inspector's order of work does not read the lines a failed run "
        "wrote, so a file a failed run read `failing in one run of two` "
        "reaches no read of the diff"
    )


def test_the_inspector_cites_contract_rule_2():
    """The inspector shipped under a contract rule 2 that forbade its one act,
    for a window inside one release branch, and #120 closed it; #969 then
    moved the broad run to the orchestrator. The definition cites the rule
    that keeps the run out of its hands. Whether the window's paragraph or
    an assignment of the run to the inspector is back, and how the definition
    says whose the run is, are the proofer's to read.

    #2158 moved the sentence that cites the rule, with the reading of a local
    gate's record, to the file step 5 opens, and the case reads it there."""
    path = os.path.join(ROOT, "skills", "code-review", "gate-record.md")
    with open(path, encoding="utf-8") as handle:
        text = " ".join(handle.read().split())
    # The contract rule number 2, which the inspector resolves for who runs the
    # broad gate.
    assert "rule 2" in text, (
        "the reading of the gate's record stopped citing rule 2 altogether, so the "
        "inspector meets the rule that keeps the run out of its hands nowhere in its "
        "own files"
    )


def test_the_inspector_carries_the_labels_its_claims_are_written_under():
    """Q5 again, from the other side: dropping `verify` from the spawn is only
    correct if the conditions arrive some other way. They arrive through
    `agent-contract`, which the inspector preloads (the case above), whose
    rule 4 states the labels a result is written under, and the definition
    sends its report to that rule. Since #1748 the definition no longer
    states `unverified` a second time. How it words the conditions is the
    proofer's to read."""
    text = " ".join(inspector_text().split())
    # The contract rule number 4, which the inspector resolves for the labels
    # its report's claims are written under.
    assert "rule 4" in text, (
        "the inspector's definition does not send its claims to contract rule 4"
    )
    contract = os.path.join(ROOT, "skills", "agent-contract", "SKILL.md")
    with open(contract, encoding="utf-8") as handle:
        rule = section(
            handle.read(), "## 4 Label what was executed apart from what was read"
        )
    rule = " ".join(rule.split())
    for condition in (
        # The two labels a claim of the inspector's hand-back is written under,
        # which the orchestrator reads.
        "`executed`",
        "`unverified`",
    ):
        assert condition in rule, (
            f"contract rule 4 does not carry `{condition}`, and `verify` is "
            "not in the inspector's `skills:` list to carry it instead"
        )
