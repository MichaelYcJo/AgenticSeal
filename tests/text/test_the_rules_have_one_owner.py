"""Each review-chain rule has one carrier that states it, and every other
carrier links to that one in a sentence that names it.

A rule stated in eight places is eight places to disagree: #161's count rule
reached eight carriers, and rounds 7, 8 and 9 corrected them three at a time.
The table below holds each rule's owner, the facts the owner states that a
reader acts on, and the citation each linking carrier names the owner by.
Whether the owner's sentences state the rule, and whether a carrier restates
it around its link, are the proofer's to read.

0.22.0 (#923) replaced the three record documents with one, which #1312 cut
by reader; the rules that left with their mechanism left this table, and the
ones that stayed name their owner in `docs/running/the-run.md`.
"""

import os
import re

import pytest
from conftest import (
    ROOT,
    flat,
    flattened,
    load_lib_module,
    load_module,
    read,
    section,
)
from conftest import opening as opening_of

# No TARGET: its cases hold each review-chain rule's owner across the skills, the definitions and the documents that carry it.


def script(*parts):
    """The script at PARTS under the repository, loaded as a module."""
    return load_module(os.path.join(ROOT, *parts), f"agentic_{parts[-1][:-3]}_owner")


# The code that defines the words and codes the owners spell: the close
# verdicts, the line keywords of a verifying round, the broad gate's words
# beside a failing file, and the wait's exit codes and states.
chain = script("skills", "code-review", "scripts", "chain_check.py")
fields = load_lib_module("fields.py", "agentic_fields_owner")
LINES = load_lib_module("lines.py", "agentic_lines_owner")
gate = script("skills", "verify", "scripts", "broad_gate.py")
wait = script("skills", "code-review", "scripts", "pr_wait.py")
# The reading of a merge's resolution, whose command the owner section gives
# the orchestrator.
resolution = load_lib_module("merge_resolution.py", "agentic_merge_resolution_owner")
LINE_KEYWORDS = tuple(
    f"`{keyword}`" for keyword in (fields.CONFIRMS, fields.REGRESSION, fields.REOPENS)
)

RECORD = ("docs", "running", "the-run.md")
SKILL = ("skills", "code-review", "SKILL.md")
# The orchestrator's half of the review skill (#265).
ORCH = ("skills", "code-review", "orchestration.md")
# The rounds and the regression's route, and the dispatch with the opening,
# cut from `ORCH` in #2155.
ROUNDS = ("skills", "code-review", "the-rounds.md")
DISPATCH = ("skills", "code-review", "dispatch-and-opening.md")
# The steps from the preflight until the pull request is open, cut from `ORCH`
# in #1579 and into the pieces below in #2155.
PREFLIGHT_STEPS = ("skills", "code-review", "preflight.md")
BROAD_RUN = ("skills", "code-review", "broad-run.md")
AFTER_INSPECTION = ("skills", "code-review", "after-the-inspection.md")
OPEN_PR = ("skills", "code-review", "open-pull-request.md")
PROOFER = ("agents", "proofer.md")
IMPLEMENT = ("skills", "implement", "SKILL.md")
# The fix pass's procedure, cut from `IMPLEMENT` *5.* and `agents/crafter.md`
# in #1471.
FIX_PASS_PROCEDURE = ("skills", "implement", "fix-pass.md")
# The orchestrator's half of the implement skill (#292). The order a ticket
# runs in landed here in #351.
ORCH_IMPL = ("skills", "implement", "orchestration.md")
# The batch, the routing and the ladder, cut from `ORCH_IMPL` in #2155.
START_IMPL = ("skills", "implement", "start-of-a-run.md")
# The rules on a decision made after the frame is committed, cut from the
# order of `ORCH_IMPL` in #2032 (H1 row 2 of its design).
DECISIONS = ("skills", "implement", "decisions-after-the-frame.md")
DECISIONS_HEADING = "## Orchestrator: a decision made after the frame is committed"
# The rules of the orchestrator's runs on the real path and the drain of the
# rows, cut from `ORCH_IMPL` in #2032 (H1 row 3 of its design), and the
# citation step 2 of the order gives the runs by.
BEFORE_PREFLIGHT = ("skills", "implement", "before-the-preflight.md")
RUNS_HEADING = "## Orchestrator: the runs on the real path"
RUNS = (
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the "
    "real path*"
)
# A merge of the base into the branch and the pull request body's first
# part, cut from `ORCH` in #2032 (H1 rows 6 and 7 of its design), and the
# citation of the second.
MERGE_OF_THE_BASE = ("skills", "code-review", "merge-of-the-base.md")
MERGE_HEADING = "## Orchestrator: a merge of the base into the branch"
PR_FIRST_PART = ("skills", "code-review", "pr-first-part.md")
FIRST_PART = (
    "`skills/code-review/pr-first-part.md` *Orchestrator: the pull request "
    "body's first part*"
)
# The bootstrap, which proposes the `Broad gate` key, in its own file since
# #1046.
BOOTSTRAP = ("skills", "implement", "bootstrap.md")
VERIFY = ("skills", "verify", "SKILL.md")
INSPECTOR = ("agents", "inspector.md")
FRAMER = ("agents", "framer.md")
# The order and the rules of a first frame, cut from `agents/framer.md` in
# #1772 so a fold does not preload them; step 3 of the definition names it.
FRAMING = ("skills", "implement", "framing.md")
# The framer's fold and reframe, cut from `agents/framer.md` in #1473 so a
# first frame does not preload it; the definition names it in one sentence.
FOLD = ("skills", "implement", "fold-and-reframe.md")
TRACKER = ("docs", "releasing", "issues-and-milestones.md")
CORE = ("skills", "core", "SKILL.md")
PR_CHECK = ("docs", "checks", "the-pull-request-check.md")
RECORD_LAYOUT = ("docs", "layout", "the-record-layout.md")
CONFIG_TEMPLATE = ("templates", "setup", "config.md")
# The record templates whose placeholders the orchestrator and the framer
# fill with the release's state (#1633).
ROUTING_TEMPLATE = ("templates", "records", "sdd-routing.md")
PLAN_TEMPLATE = ("templates", "records", "sdd-plan.md")
CONFIG_SKILL = ("skills", "config", "SKILL.md")
# The orchestrator's half of the verify skill, which holds the broad gate's
# reading.
VERIFY_ORCH = ("skills", "verify", "orchestration.md")
BROAD_GATE = ("docs", "running", "the-broad-gate.md")
AGENT_SET = ("docs", "running", "the-agent-set.md")

# Each link is the owner's path and section, the citation a reader of the
# linking carrier resolves; the sentence around it is the proofer's to read.
ONE_INSPECTION_IS_FINAL = (
    "`skills/verify/SKILL.md` *The hand-back's labels carry the claims, and "
    "the one inspection is the inspector's*"
)
AFTER_THE_INSPECTION = (
    "`skills/code-review/dispatch-and-opening.md` *Orchestrator: the pull "
    "request opens once the work item is cleared*"
)
CONTRIBUTING = ("CONTRIBUTING.md",)
# The sentence both carriers say it in: the section holds rules 1 and 2 and
# the row of rule 3, whose account stands in *What the gate reads when a test
# fails* below it (#1751).
CRITERION_OWNER = (
    "`templates/setup/config.md` *The criterion for choosing a value* owns the "
    "criterion"
)
FRAGMENT_OWNER = (
    "`docs/layout/the-record-layout.md` *A commit after the build brings its "
    "changelog fragment along*"
)
RUN_OWNS_THE_RULE = "`docs/running/the-run.md` *The run*"
EARLIER_ROUNDS = "`skills/code-review/SKILL.md` *Earlier rounds*"
THE_CORES_ROW = (
    "the row *No fix that no round reads* of `skills/core/SKILL.md` "
    "*Judgment is not licence to skip a party*"
)
CONVENTION = ("skills", "commit-pr-convention", "SKILL.md")
OUTSIDE_THE_REVIEW = ("skills", "writing-style", "outside-the-review.md")
CONTRACT = ("skills", "agent-contract", "SKILL.md")
THE_CORES_PLACES = "the opening paragraph of `skills/core/SKILL.md`"
WHAT_THE_GATE_RUNS = "`docs/running/the-broad-gate.md` *What the gate runs*"
UNIT_STOP = (
    "`skills/implement/fix-pass.md` *A fix that needs a unit the frame does "
    "not name waits for the fold*"
)
FRAME_GUIDE = (
    "`agents/framer.md` *A frame states the plan and leaves the code to the build*"
)
# The paragraph that says which frame statements a fold after a build or a
# fix answers (#1704, D14 of its work item's plan).
NAME_FOLD = (
    "the paragraph opening **A name is not folded** of "
    "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision "
    "made after the frame is committed*"
)
# The paragraph that has the orchestrator search a work item's records
# before it commits a change of its own to them (#1731, A1 to A5 of its
# work item's design).
FOLD_SEARCH = (
    "`skills/implement/decisions-after-the-frame.md` *A commit that changes a "
    "statement reaches every statement of the fact*"
)
# The paragraph that says how every reader of the frame reads it (#2065,
# design H1), which the three readers cite by its lead.
FRAME_LEAD = "**The frame is what HEAD holds.**"
FRAME_RULE = (
    "the paragraph opening **The frame is what HEAD holds.** of "
    "`skills/implement/SKILL.md` *Document layout*"
)
CRAFTER = ("agents", "crafter.md")
DESIGN_TEMPLATE = ("templates", "records", "sdd-design.md")
# The builder's half of the guide, which the framer's half cites (#1712,
# design *Data & interfaces* H4).
BUILDERS_READING = (
    "`skills/implement/SKILL.md` *The frame is judged before it is built to*"
)
REAL_PATH = (
    "`skills/implement/framing.md` *A phase is verified by its suites, and each "
    "promise by a run on the real path*"
)
# The bold sentence that opens that paragraph.
REAL_PATH_LEAD = (
    "**A phase is verified by its suites, and each promise by a run on the real path.**"
)
# The framer's rule that defines a subject and places each new one (#1727,
# D10 of its plan), and the citation the proofer names it by.
SUBJECT_LEAD = "**A new subject lives in a module of its own.**"
SUBJECT_RULE = "`agents/framer.md` *A new subject lives in a module of its own*"


# rule -> (owner, the facts the owner states, {link carrier: the citation it
# names the owner by}). A fact is a spelling, a path or a number a reader of
# the owner acts on; the rule's words are the proofer's to read.
RULES = {
    # #943: a pull request opened before round 1 ran the suite on three
    # platforms at every push of every round, and its Ready press once more.
    "6 the pull request opens once the work item is cleared": (
        DISPATCH,
        (),
        {ORCH_IMPL: AFTER_THE_INSPECTION, CONTRIBUTING: AFTER_THE_INSPECTION},
    ),
    # Since #967 an agent's hand-back carries its claims under the three
    # labels and no agent but the inspector makes an inspection.
    "10 the hand-back's labels carry the claims, and one inspection is the inspector's": (
        VERIFY,
        (
            # The file the inspector writes its inspection into, which the chain
            # check's inspection arm reads.
            "`inspection.md`",
        ),
        {INSPECTOR: ONE_INSPECTION_IS_FINAL},
    ),
    # From #401: the `Broad gate` key is the one value only a person can
    # write, and the criterion for it is folded into one owner.
    "12 the criterion for choosing a Broad gate value": (
        CONFIG_TEMPLATE,
        (),
        {CONFIG_SKILL: CRITERION_OWNER, BOOTSTRAP: CRITERION_OWNER},
    ),
    # From #493: filing a finding ran at 100% and acting on one at 47%, so a
    # new issue is a rung rather than the default.
    "14 a finding is filed where somebody will act": (
        RECORD,
        (),
        # The crafter's copy of the ladder left with #967. Filing is the
        # orchestrator's act, and a crafter hands a leftover back with its
        # answerer (its step 10).
        {TRACKER: RUN_OWNS_THE_RULE},
    ),
    # From #797: three of six 0.18.2 fragments shipped false because the
    # commits after the build changed behaviour.
    "15 a commit after the build brings its changelog fragment along": (
        RECORD_LAYOUT,
        (
            # The fragment's file name, which a commit after the build
            # updates and the release reads.
            "`changelog.md`",
        ),
        {FIX_PASS_PROCEDURE: FRAGMENT_OWNER, ORCH: FRAGMENT_OWNER},
    ),
    # From #823, and since 0.22.0 one mark rather than a count of two
    # (`questions.md` Q1 of work item 1791933022), routed by the comparison
    # of the fix with the frame (the owner, 2026-10-16, on round 8).
    # #1578: the line a reframe adds was spelt in three files, so *The run*
    # spells it and the others name the line and that section.
    "16 a regression is routed by comparing the fix with the frame": (
        RECORD,
        (
            # The line the framer writes under its mark, which
            # `chain_check.py#REFRAME_RE` reads.
            "`Reframed <date> by <who>, after round <N>.`",
        ),
        {FOLD: RUN_OWNS_THE_RULE, IMPLEMENT: RUN_OWNS_THE_RULE},
    ),
    # #1476: four files each said what the three lines mean, and #161's
    # rounds corrected such copies a few at a time. The review skill, which
    # the proofer opens at step 1, defines them, and the other three name
    # that section.
    "21 a closed finding is answered on one of three lines": (
        SKILL,
        (
            # The two close verdicts a fix pass writes, which the chain check
            # spells as `FIXED` and `REJECTED` and reads.
            f"`{chain.FIXED} <commit>`",
            f"`{chain.REJECTED}`",
            # The three line keywords `lib/fields.py` spells, which the
            # proofer writes and the chain check reads.
            *LINE_KEYWORDS,
        ),
        {PROOFER: EARLIER_ROUNDS, RECORD: EARLIER_ROUNDS, ROUNDS: EARLIER_ROUNDS},
    ),
    # #1476: five files each gave the condition on which a fix owes no
    # verifying round, and the core's row gave one half of it. The row
    # states both halves, as the check holds them, and each other file names
    # the row.
    "22 a change after the last round is read by a round, or by the inspector": (
        CORE,
        (),
        {
            RECORD: THE_CORES_ROW,
            ORCH: THE_CORES_ROW,
            PR_CHECK: THE_CORES_ROW,
            BEFORE_PREFLIGHT: THE_CORES_ROW,
        },
    ),
    # #1478: four findings and one withheld verdict of 0.37.0 named a
    # changelog sentence a second time at its quote in `pr.md`. `agentic
    # pr-body` writes the fragment above the fold, so `pr.md` quotes none of
    # it, and the files that said what `pr.md` holds name the owner.
    "23 pr.md quotes no sentence of changelog.md": (
        PR_FIRST_PART,
        (
            # The two records the rule is about, by the names the orchestrator
            # writes them under.
            "`pr.md`",
            "`changelog.md`",
            # The command that writes the fragment into the body, and the
            # constant that holds the line it writes it under.
            "`agentic pr-body`",
            "`skills/code-review/scripts/pr_body.py#HEADING`",
        ),
        {
            CONVENTION: FIRST_PART,
            IMPLEMENT: FIRST_PART,
            CONFIG_TEMPLATE: FIRST_PART,
            OUTSIDE_THE_REVIEW: FIRST_PART,
        },
    ),
    # #1578: eleven files each spelt where the root is found, and none of
    # their copies held the place #1059 had added. The core reaches every
    # agent and every session where a root stands, so its opening paragraph
    # names the places and each of the eleven names that paragraph. The six
    # links below each replace a case that pinned that file's copy of the
    # places.
    "24 where the records root is found": (
        CORE,
        (
            # The two places, in the order the gates read them, which an
            # agent opens or runs.
            "`<repo>/agentory/`",
            "`$(git rev-parse --git-common-dir)/agentory/`",
            # The function that reads them, which a reader resolves for the
            # order.
            "`lib/optin.py#home_at`",
        ),
        {
            CONTRACT: THE_CORES_PLACES,
            IMPLEMENT: THE_CORES_PLACES,
            ORCH_IMPL: THE_CORES_PLACES,
            BOOTSTRAP: THE_CORES_PLACES,
            CONVENTION: THE_CORES_PLACES,
            CONFIG_SKILL: THE_CORES_PLACES,
        },
    ),
    # #1578: five files each listed the records `Record language` governs,
    # and none of the lists held the phase record the implement skill named.
    # The template documents every key, so its section lists them and the
    # others name it.
    "25 what Record language governs": (
        CONFIG_TEMPLATE,
        (
            # The record a crafter writes at each phase's close, which the
            # other lists left out.
            "`trail/phases/phase-N.md`",
        ),
        {},
    ),
    # #1578: eight files, the template among them, each said how a language
    # key is absent or what an absent one does, and the commit skill's four
    # ways were the only complete list. The template's paragraph states
    # both, and each fact here is spelt as that paragraph alone spells it,
    # since the file names `no such key` and `agentic pr-body` in other
    # sentences too.
    "26 what an absent language key is and does": (
        CONFIG_TEMPLATE,
        (
            # The four ways a key is absent, which a reader of `config.json`
            # checks the file against.
            "no file, no such key, an empty value",
            "does not parse as one JSON object",
            # The fourth way counted as absent for the two language keys,
            # where the next paragraph's lead refuses it for every key.
            "for these two keys it counts as absent",
            # What absence does at the pull request body, and at a commit or
            # a record.
            "`agentic pr-body` refuses with nothing written",
            "commit or a record is written in English",
        ),
        {},
    ),
    # #1578: three files each said what the words beside a failing file
    # mean, and the one the other two cited labelled its bullets with none
    # of the words the gate prints. Its bullets now open with them.
    "27 what the word beside a failing file tells the orchestrator": (
        BROAD_RUN,
        (
            # The three words `gate_compare.py#ON_BASE`, `#NEW` and
            # `#NOT_MEASURED` print, which the orchestrator reads in the
            # gate's output. `NOT_MEASURED` opens with its word and goes on
            # to say why.
            f"`{gate.gate_compare.ON_BASE}`",
            f"`{gate.gate_compare.NEW}`",
            f"`{gate.gate_compare.NOT_MEASURED.split()[0]}`",
        ),
        {},
    ),
    # #1578: four files each gave the order the gate resolves its base in,
    # and one left out the ref as given. The policy spells the refs, the
    # inspector keeps the steps it types itself, and
    # each link replaces `DESCRIBES_THE_BASE` of
    # `tests/behaviour/test_the_gate_asks_the_range_ci_will_ask.py`, which
    # held both orchestration files to their copies.
    "28 the order the base is resolved in": (
        BROAD_GATE,
        (
            # The two refs `gate_base.py#resolve_base` tries before the ref
            # as given, which a person doubting an inspection checks the printed
            # base against.
            "`<base>@{upstream}`",
            "`origin/<base>`",
        ),
        {BROAD_RUN: WHAT_THE_GATE_RUNS, PREFLIGHT_STEPS: WHAT_THE_GATE_RUNS},
    ),
    # #1578: a document of `docs/forms/` and the agent set each stated what
    # a frame removes, under the same `check:` line. The document went, and
    # the agent set's paragraph took its one clause.
    "29 what a frame removes": (
        AGENT_SET,
        (
            # The section of `frame/design.md` the framer writes and the
            # proofer reads against the diff.
            "`## Removes`",
            # The block a work item removing nothing writes in its place.
            "`skills/settle/rule-changes.md` *The no-change block*",
        ),
        {},
    ),
    # #1613: a fix pass, a fold and the orchestrator's record edits wrote a
    # count or a universal that the next fix made false, and the rule stood
    # in `agents/framer.md` for the frame's counts alone. It went into
    # contract rule 19 beside what a change does to the text it amends, and
    # the file of each link below cites it at the step where its party
    # writes after round 1.
    "30 a change writes no count or universal a later change makes false": (
        CONTRACT,
        (
            # The rule's number, which each link below names it by.
            "## 19 ",
        ),
        {
            FIX_PASS_PROCEDURE: "contract rule 19",
            FOLD: "contract rule 19",
            ORCH_IMPL: "contract rule 19",
            ROUNDS: "contract rule 19",
        },
    ),
    # #1612: a finding named one place stating a fact and its fix left the
    # others, which the next round found as copies. The finding carries the
    # command that lists the places on its `evidence:` line, and the fix
    # pass runs it again before it writes the close block.
    "31 a finding on a wrong sentence carries the command that lists the fact's places": (
        SKILL,
        (),
        {
            FIX_PASS_PROCEDURE: (
                "`skills/code-review/SKILL.md` *A paste-ready fix reaches every "
                "statement of the fact it repairs, or names where it stops*"
            ),
        },
    ),
    # #1614: a fix pass designed and built a unit no frame named, and a fix
    # that adds one was followed by a later finding on what it closed about
    # twice as often as one that adds none. The fix pass stops at such a
    # unit and the framer's fold designs it first, and the three files that
    # route or design that fold cite the stop.
    "32 a fix that needs a unit the frame does not name waits for the fold": (
        FIX_PASS_PROCEDURE,
        (),
        {DECISIONS: UNIT_STOP, ORCH: UNIT_STOP, FOLD: UNIT_STOP},
    ),
    # #1633: records stated the base, the version and what other work items
    # had done as present values, which a cut, a rename, another pull
    # request's merge or a tag made false with no commit on the work item's
    # branch. Contract rule 19 holds the rule, and the two templates whose
    # placeholders the orchestrator and the framer fill with the release's
    # state cite it there.
    "34 a change names a state outside its branch by role, or of a named moment": (
        CONTRACT,
        (
            # The rule's number, which each link below names it by.
            "## 19 ",
        ),
        {
            ROUTING_TEMPLATE: "contract rule 19",
            PLAN_TEMPLATE: "contract rule 19",
        },
    ),
    # #1702: frames held function signatures, internal constants and line
    # numbers the build proved wrong, and stated one fact in several places,
    # so each wrong sentence cost a finding, a fix pass and a fold. The
    # framer's definition holds what a frame states and what it leaves to
    # the build, and the design template and the unit fold, which a framer
    # fills, cite it there. The orchestrator's citation is held in its
    # section by `tests/behaviour/test_waiver_decided_at_start.py`.
    "35 a frame states the plan and leaves the code to the build": (
        FRAMER,
        (
            # The bold sentence that opens the rule, which each link below
            # names it by.
            "**A frame states the plan and leaves the code to the build.**",
        ),
        {DESIGN_TEMPLATE: FRAME_GUIDE, FOLD: FRAME_GUIDE},
    ),
    # #1702: in owlery #474 stand-in cases held a promise's mechanism, and
    # the first run of two real launchers on the real port was the
    # inspector's. The rules of a first frame, in the framer's definition
    # until #1772 moved them to `skills/implement/framing.md`, have each
    # phase's *Verified by* cell name a run on the real path for each
    # promise it delivers, and the plan template, which a session framing
    # alone fills, cites it.
    "36 a promise is run on the real path in the phase that delivers it": (
        FRAMING,
        (
            # The bold sentence that opens the rule, which the link below
            # names it by.
            "**A phase is verified by its suites, and each promise by a run on "
            "the real path.**",
            # The section whose rows are the promises where the issue lists
            # no *Done when*.
            "*User scenarios & acceptance*",
        ),
        {PLAN_TEMPLATE: REAL_PATH},
    ),
    # #1712: a frame left the code to the build and said nothing of which
    # silences the build may fill, so a builder's choice and a frame's gap
    # read alike. The builder's lead says how a builder reads a silence and
    # what a gap is. The guide, the framer's fold of a gap and the
    # orchestrator's list of the decisions it sends the framer cite it.
    "37 a builder reads the frame's silence by one rule": (
        IMPLEMENT,
        (
            # The bold sentence that opens the rule, which each link below
            # names it by.
            "**The frame is judged before it is built to.**",
            # The name the rule gives a silence another reader meets, which
            # the fold and the orchestrator's list use.
            "is a gap of the frame",
        ),
        {
            FRAMER: BUILDERS_READING,
            FOLD: BUILDERS_READING,
            DECISIONS: BUILDERS_READING,
        },
    ),
    # #1727: one class collected each work item's methods, because no frame
    # said where a new subject lives. The framer's definition says what a
    # subject is and where a new one lives, and the proofer's rule on the
    # placement cites it there rather than defining a subject a second time.
    "38 a subject is defined once, where the framer places it": (
        FRAMER,
        (
            # The bold sentence that opens the rule, which the link below
            # names it by.
            SUBJECT_LEAD,
        ),
        {PROOFER: SUBJECT_RULE},
    ),
    # #1704: the orchestrator folded every frame statement a crafter's
    # hand-back named that HEAD contradicted, a unit's changed name among
    # them, and the run of #1726 folded four wordings its crafter named and
    # contradicted none. A fold after a build or a fix answers what a later
    # reader stands on, and a difference in a name, an argument or a
    # coordinate of the code stays in the phase record or the close block.
    # The builder's read, the framer's fold, the orchestrator's fix pass and
    # the review chain's fold after a fix pass cite the paragraph (A5 of the
    # work item's design). Shown red at the tree before the paragraph was
    # written, where the owner stated none of these and no carrier cited it.
    "39 a fold after a build answers what a later reader stands on, and no name of the code": (
        DECISIONS,
        (
            # The bold sentence that opens the rule, which each link below
            # names it by.
            "**A name is not folded.**",
            # The sentence after it, which says what a rewrite still
            # answers (#2065 made the fold a rewrite in place).
            "A rewrite after a build or a fix answers what a later reader "
            "stands on, and no name of the code.",
            # The differences no fold answers.
            "only in the name of a unit of code, an argument of one, a coordinate "
            "or a count of what the build produced",
            # The coordinates a later step reads by their value, which a fold
            # still answers.
            "the coordinate of a `## Removes` row",
            "a command of a *Verified by* cell",
            # The words the crafter's hand-back names such a difference by.
            "no statement to fold",
        ),
        {
            FOLD: NAME_FOLD,
            IMPLEMENT: NAME_FOLD,
            FIX_PASS_PROCEDURE: NAME_FOLD,
            ORCH: NAME_FOLD,
        },
    ),
    # #1731: the orchestrator's fold commits corrected one statement of a
    # fact and left another in the same work item's records, and so did a
    # repair after the inspector's `withheld` verdict, each found by a later
    # round or inspection. The read after the commit was the one step the
    # paragraph named. The orchestrator now searches the work item's
    # directory before such a commit, and the commit's body holds the
    # search. The file that gives it the repair after a `withheld` verdict
    # cites the paragraph. Whether the paragraph sends each printed place
    # where the paragraphs above it do is the proofer's to read.
    "40 the orchestrator searches the records before it commits a change of its own to them": (
        DECISIONS,
        (
            # The bold sentence that opens the paragraph, which the link
            # below names it by.
            # #1939 renamed the lead (design H6).
            "**A commit that changes a statement reaches every statement of "
            "the fact.**",
            # The search comes before the commit (A1).
            "Before the orchestrator commits a change of its own to a "
            "statement the work item's records hold, it searches",
            # The command the orchestrator types (H2).
            "`grep -rn -i -e <word> agentory/threads/<work-item-id>/`",
            # The search binds every such commit, and the commits named are
            # examples, not a closed list (A1, D2; round 1's finding 1).
            "The search binds each such commit, whatever names the statement.",
            "A rewrite of a frame statement for a decision, "
            "and a repair that a framer's hand-back, a round's finding or the "
            "inspector's verdict names, are examples of such a commit, not a "
            "closed list.",
            "A commit that only adds a row or a record changes no statement "
            "and takes no search.",
            # Each place the search prints is corrected or sent on (A2, D7).
            "corrects in that commit each place the search prints that states the fact",
            "a place in a record it keeps, and a place the text that gives it "
            "the commit lets it change",
            # Each other place goes to the party that keeps its record, and
            # the paragraph lists no record and states no route of its own:
            # it cites the bullet that names who keeps each record (A2, D7;
            # round 2's finding 1).
            "Each other such place goes to the party that keeps its record,",
            "`skills/code-review/orchestration.md` *A round's findings go "
            "where their `kind:` line sends them, before the fix pass*",
            'the bullet opening "An `acted-on record` finding"',
            # The commit's body is the account (A3, H1).
            "The commit's body is the account of the search.",
            "It holds the command as the orchestrator ran it, with its words, "
            "even where the search printed no place the commit leaves.",
            "outside `trail/` and `inspection.md` that the commit leaves "
            "unchanged, each with its reason",
            "the place states another fact, or goes to the party that keeps "
            "its record, which the body names.",
            # A trail place the commit leaves is not named, and one a repair
            # corrects is in the diff (H1; round 1's finding 3).
            "a statement of a phase record that a repair corrects among them",
            "no place under `trail/` or in `inspection.md` that the commit leaves",
            # The read after the commit stays (A4).
            "the second method of contract rule 12",
        ),
        {AFTER_INSPECTION: FOLD_SEARCH},
    ),
}


@pytest.mark.parametrize("rule", sorted(r for r in RULES if RULES[r][1]))
def test_the_owner_states_the_rule(rule):
    owner, facts, _ = RULES[rule]
    text = flat(*owner)
    missing = [fact for fact in facts if fact not in text]
    assert not missing, (
        f"{'/'.join(owner)} no longer names {missing} for rule {rule!r}, and "
        "it is the one carrier that does"
    )


@pytest.mark.parametrize("rule", sorted(r for r in RULES if RULES[r][2]))
def test_every_link_names_the_owner(rule):
    owner, _, links = RULES[rule]
    for carrier, names_the_owner in links.items():
        assert carrier != owner, f"{rule!r}: the owner is listed as its own link"
        # The owner's path and section, which a reader of the carrier
        # resolves.
        assert names_the_owner in flat(*carrier), (
            f"{'/'.join(carrier)} carries rule {rule!r} without naming "
            f"{'/'.join(owner)} as its owner, which is a second statement of "
            "the rule rather than a link to the one that owns it"
        )


FIX_PASS = "## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer"


def test_the_fix_pass_resumes_the_implementer_and_names_its_records():
    """S5 of #945, and #2117. The section is the one home of the fix pass's
    resume; this holds what lets an orchestrator act on the section: the
    resume with no read before it, the section a fold of the records follows,
    and the record the commit of the closes holds."""
    fix_pass = flattened(section(read(*ORCH), FIX_PASS))
    for fact in (
        # The resume, and the one place its fresh spawns are named.
        "**A fix pass resumes the implementer, and is a fresh `crafter` spawn "
        "only in the cases the next paragraph names.**",
        # The section the orchestrator resolves for how it corrects a file
        # that holds a statement the fix pass named (round 2 of #1318), cut
        # from the order of `skills/implement/orchestration.md` in #2032.
        "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a "
        "decision made after the frame is committed*",
        # The path of the record the orchestrator's commit of the closes
        # holds (#1041).
        "`trail/rounds/round-N.md`",
        # The routing row and its answer under which the orchestrator is the
        # implementer (#1623).
        "`Implementation`",
        "`the session`",
        # The section the orchestrator's own pass follows for its close
        # blocks, cited only by the paragraph that has the orchestrator make
        # each fix pass itself under that answer (round 2 of #1623).
        "`skills/implement/fix-pass.md` *The close blocks, last*",
    ):
        assert fact in fix_pass, f"the fix-pass section no longer says {fact!r}"


def test_the_orchestrator_builds_each_phase_where_the_session_builds():
    """#1628. The section said each phase is built by a fresh crafter spawn
    and said nothing of a phase where `routing.md` answers `Implementation`
    with `the session`, so the orchestrator that built one held no rule of
    the crafter's. One sentence names the routing row, its answer and the
    builder's procedure the orchestrator then builds by; which acts that
    procedure asks is the proofer's to read."""
    fix_pass = flattened(section(read(*ORCH), FIX_PASS))
    named = [
        s
        for s in sentences(fix_pass)
        # The routing row and its answer, and the section the orchestrator
        # builds a phase by, which its reader opens.
        if "`Implementation`" in s
        and "`the session`" in s
        and "`skills/implement/SKILL.md` *Procedure*" in s
    ]
    assert named, (
        "no sentence of the section sends the orchestrator to build a phase "
        "itself where the session builds"
    )


def test_the_order_binds_the_contract_to_the_orchestrator():
    """#1629 and #1620's withheld verdicts. Two sentences gave two readings
    of which contract rules reach the orchestrator, and the orchestrator's
    records stated facts of commits that no command it ran had printed.
    Step 1 of the order names the contract, and the rules that bind the
    orchestrator's records in every route; the rest of the step is the
    proofer's to read."""
    order = the_order()
    step = order[order.index("1. ") : order.index(" 2. ")]
    for fact in (
        # The file the orchestrator opens beside the core.
        "`skills/agent-contract/SKILL.md`",
        # The two rules by which a fact the orchestrator writes is one a
        # command printed or a file showed.
        "contract rule 4",
        "contract rule 5",
    ):
        assert fact in step, f"step 1 of the order no longer says {fact!r}"


REGRESSION = "### A regression is routed by comparing the fix with the frame"


def test_the_framers_route_closes_each_finding_with_a_close_block_in_one_commit():
    """S2 of #1041, under #1198. On the framer's route no fix pass runs, so
    the orchestrator closes every open finding itself; row *The record*
    names the close block's `answer:` beside `deferred the frame`. That one
    commit holds every block is the proofer's to read."""
    regression = flattened(section(read(*ROUNDS), REGRESSION))
    row = regression[
        regression.index("| The record |") : regression.index("| The framer |")
    ]
    for said in (
        # The close verdict the orchestrator writes, which the chain check
        # reads as a close.
        "`deferred the frame`",
        # The close block's field that names the regression.
        "`answer:`",
    ):
        assert said in row, (
            f"row *The record* of the framer's route no longer says {said!r}"
        )


def test_the_orchestrator_writes_the_body_file_after_the_verdict():
    """S8 of #943 and S12 of #1044, the orchestrator's half, and S20 of
    #1888. The steps from the preflight until the pull request is open name the
    commands that write the pull request body's file and send it, and the
    constant that marks where the copy of the records starts. Each is
    something the orchestrator types or opens, so each is held by its
    spelling; the order and the wording around them are the proofer's to
    read, but for the order of the run, which the second half holds:
    `agentic pr-body <item> --records`, then the broad run and the inspector
    with no body file, started together (#1925), then, once `inspection.md`
    reading `cleared` is committed, the body's write."""
    text = flat(*PREFLIGHT_STEPS) + " " + flat(*OPEN_PR)
    pinned = [
        # The command the orchestrator types to open the pull request from
        # the body file.
        "`gh pr create --body-file <that file>`",
        # The command the orchestrator types to give an open pull request a
        # repaired body.
        "`gh api -X PATCH repos/<owner>/<repo>/pulls/<N> -F body=@<file>`",
        # The command the orchestrator types to write the body's copy of the
        # records, with the scratchpad path the inspector's spawn names.
        "`agentic pr-body <item> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>`",
        # The citation the orchestrator resolves to find the line its own
        # part goes above.
        "`skills/code-review/scripts/pr_body.py#HEADING`",
    ]
    missing = [phrase for phrase in pinned if phrase not in text]
    assert missing == [], missing
    records = text.index("**Run `agentic pr-body <item> --records` on the working tree")
    spawn = text.index("spawn `inspector` at the same commit**", records)
    written = text.index(
        "**The orchestrator writes the pull request body once `inspection.md` "
        "reading `cleared` is committed"
    )
    assert records < spawn < written, (
        "the steps no longer run the records, then the inspector, then the body"
    )
    for gone in (
        "the file holding the pull request body",
        "the inspector's `agentic pr-body --check`",
        "before every later spawn of the inspector",
        "write the pull request body, then spawn",
    ):
        assert gone not in text, f"the steps still hold {gone!r}"


def test_no_orchestrator_text_puts_the_gate_or_the_broad_run_after_pr_md():
    """Finding 1 of round 1 of #1888. The run writes `pr.md` once
    `inspection.md` reading `cleared` is committed, after the gate and the
    broad run, so the two sentences that keep the gate's printed lines and
    the run's figures out of `pr.md` give the rule that `pr.md` quotes
    records alone, and no sentence says those runs come after `pr.md`. The
    second sentence stands in the file of the body's first part, cut from
    `ORCH` in #2032, and neither file says the runs come after."""
    gate = flat(*PREFLIGHT_STEPS)
    orch = flat(*PR_FIRST_PART) + flat(*ORCH)
    assert (
        "no record holds it, so `pr.md`, which quotes records alone, cannot quote it"
        in gate
    )
    assert "stand in no record that `pr.md` quotes, so none stands in `pr.md`" in orch
    for gone in (
        "the gate prints it after `pr.md` is written",
        "come after `pr.md` is committed",
    ):
        assert gone not in gate and gone not in orch, f"a text still says {gone!r}"


def test_the_steps_list_what_the_body_holds_below_the_heading_in_its_order():
    """Finding 2 of round 1 of #1888. The paragraph that says what
    `agentic pr-body` writes lists the inspection mark and the quotes'
    section between the heading's line and the changelog fragment, as H2
    places them, so a reader who checks the written body against the list
    finds no line the list leaves out."""
    text = flat(*OPEN_PR)
    heading = text.index(
        "then the line `skills/code-review/scripts/pr_body.py#HEADING`"
    )
    mark = text.index(
        "then the inspection mark where the repository turns it on", heading
    )
    quotes = text.index("then the quotes' section", mark)
    fragment = text.index("then the changelog fragment", quotes)
    assert heading < mark < quotes < fragment


def test_the_owner_names_the_dispatch_command():
    """S4 of #943 and #1058. The owner section names the run that pays for
    the other platforms before the pull request opens, as the command the
    orchestrator types. The section names the workflow by its role, since
    the skill is read in every repository that runs the chain; the trigger
    it reads first, and the limit left, are the proofer's to read."""
    text = flat(*DISPATCH)
    # The command the orchestrator types to dispatch the repository's
    # workflow that runs its tests on the other platforms, on its branch.
    assert "runs `gh workflow run <that workflow> --ref <branch>`" in text


def test_the_orchestrator_reads_mergeable_and_integrates_a_conflict_by_a_merge():
    """S7 of #945. A pull request GitHub cannot merge gets no merge ref and
    no `pull_request` CI, and nothing else says so, so the owner section
    reads `mergeable` before it waits on CI. #1200 adds `state` to the same
    read, before a push as well as after it, because a commit pushed to the
    branch of a merged pull request reaches no pull request, and the wait
    reads every workflow's checks rather than one workflow's run. A conflict
    is integrated by a merge, never a rebase, and the chain check's records
    arm reads each merge commit by its resolution (#1884) and the broad
    gate arm reads none, so a resolution outside the records gets a
    verifying round. #1222 adds a poll before the wait,
    because the wait run before a
    check has reported exits 1 without waiting, and counts the checks of
    `pull_request` runs alone. #1494 replaces the read, the poll and the wait
    with `agentic pr-wait`, which reads `gh`'s JSON and answers with an exit
    code: `gh pr checks --watch` exits 0 where the only bad check was
    cancelled, and ends before a job that waits on another has its check.
    The command's reads, its limit and their reasons stand in its docstring
    and in `tests/skills/test_pr_wait.py`, so the section gives the two
    commands the orchestrator types and what it does at each exit code. The
    case holds those commands, each exit code with the states that name
    exits 4 to 6, and the flag the orchestrator reads the branch's commits
    with; each row's act is the proofer's to read. Since #1579 the merge
    stands in the owner section and the wait in the file of the open
    pull request, so the case reads both. #1583 and
    #1631 gave the orchestrator the read of what a merge's resolution
    changed from the merge commit, by a command any later reader re-runs
    on it, and #1884 moves that read to the records arm, so the case holds
    the command as what the arm reads; what each reading owes is the
    proofer's to read. The first review round of #1583 and #1631 adds the
    read that shows the job standing in for the broad run passed rather
    than skipped, and the exit 0 row's citation of the section that gives
    that stand-in's conditions, and the case holds the command and the
    citation. #1709 has the inspection arm read the same command for each
    merge after the inspection's commit, through `lib/merge_resolution.py`,
    so the case reads the command from that module and holds the arm's
    citation in the section, and the records arm's with it. #2032 cut the
    paragraphs on a merge of the base into a file of their own, so the owner
    section is that file's, and the exit 0 row cites it. #2155 moved the
    stand-in's conditions to the broad run's file, so the case reads that
    section too."""
    owner = flattened(section(read(*MERGE_OF_THE_BASE), MERGE_HEADING))
    steps = flattened(section(read(*OPEN_PR), "## Orchestrator: the open pull request"))
    stand_in = flattened(
        section(read(*BROAD_RUN), "## Orchestrator: a merge after the newest broad run")
    )
    both = owner + steps + stand_in
    # The `state` each of `pr_wait.py#STATES` names, by the exit code it
    # stops on, and the one that stops on none, which the conflict code
    # pairs with `mergeable`.
    stops = {value[0]: state for state, value in wait.STATES.items() if value}
    (open_state,) = (state for state, value in wait.STATES.items() if not value)
    # The `mergeable` value the conflict code is named after, one of
    # `pr_wait.py#MERGEABLE`.
    (conflicting,) = (
        value
        for value in wait.MERGEABLE
        if getattr(wait, value, None) == wait.CONFLICTING
    )
    for said in (
        # The read the orchestrator types before each push, and the wait it
        # types when the pull request opens and after each push.
        "`agentic pr-wait <N> --once`",
        "`agentic pr-wait <N>`",
        # Each exit code the command answers with, as a row of the table that
        # gives the orchestrator's act at it.
        *(
            f"| {code} |"
            for code in (wait.PASSED, wait.FAILED, wait.UNANSWERED, wait.NO_CHECK)
        ),
        # The three states that stop the push or the wait, each with its code.
        *(f"| {code} | `state` is `{stops[code]}` |" for code in sorted(stops)),
        f"| {wait.CONFLICTING} | `state` is `{open_state}` and `mergeable` is "
        f"`{conflicting}` |",
        # The flag the orchestrator reads the branch's commits with, so a
        # merge commit is left out.
        "`--no-merges`",
        # The command the orchestrator reads a merge's resolution with: each
        # path where the merge commit differs from git's own merge of its
        # parents, as the inspection arm's reading runs it.
        "`git " + " ".join(resolution.COMMAND) + " <merge>`",
        # The arm that reads the same command for each merge after the
        # inspection's commit.
        "`skills/code-review/scripts/chain_check.py#inspection`",
        # The arm that reads it for each merge after the last round record's
        # `target:`, for a round.
        "`skills/code-review/scripts/chain_check.py#records`",
        # The read that shows each job standing in for the broad run passed
        # and was not skipped, since the wait's exit 0 counts a skipped check.
        "`gh pr checks <N>`",
    ):
        assert said in both, f"the owner section no longer says {said!r}"
    # The exit 0 row's act after a merge whose broad run the pull request's
    # checks stood in for sends the orchestrator to the owner section, where
    # the stand-in's conditions stand. The case holds that citation in the
    # row; the row's words are the proofer's to read.
    passed = steps[
        steps.index(f"| {wait.PASSED} |") : steps.index(f"| {wait.FAILED} |")
    ]
    assert (
        "`skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the "
        "base into the branch*" in passed
    ), "the exit 0 row no longer cites the section that gives the stand-in's conditions"


def the_order():
    """`skills/implement/orchestration.md` *Orchestrator: the order inside a
    ticket*, flattened, up to the end of the file, the order being asserted
    to be the last heading of it: the cases assert phrases absent from the
    order, so a heading inserted under the order would narrow the text with
    each of them still green. Since #2032 *The frame is read against the issue at the
    spawn* stands in `skills/implement/frame-reading.md`, and the section
    holds no subsection."""
    text = read(*ORCH_IMPL)
    order = "## Orchestrator: the order inside a ticket"
    heads = [line for _, line in LINES.headings(LINES.readable(text))]
    assert heads[-1] == order, heads
    return flattened(opening_of(text, order))


def the_decisions():
    """`skills/implement/decisions-after-the-frame.md` *Orchestrator: a
    decision made after the frame is committed*, flattened: the paragraphs
    on a decision made after the frame, which stood in the order until
    #2032 moved them."""
    return flattened(section(read(*DECISIONS), DECISIONS_HEADING))


def test_a_decision_after_the_frame_is_written_into_the_frame_in_place():
    """S9 of #945. A crafter reads the frame and not the issue's comments, so
    a decision made after the frame is committed stands where the frame is
    read before the next crafter spawns or is resumed, and before framing in
    the issue body.

    #1477 rewrote the one paragraph of ordered acts as six paragraphs of
    judgment, numbered as rows of that work item's `frame/design.md` D1.

    #2065, design H1 and S1: the decision is written by rewriting in place,
    with `Edit` or with `agentic replace`, each statement of its fact in every
    section of every frame file, no row of *Judgments of the run* states it again, and the commit's
    body holds the decision as made, the record it came from and the
    document judged against. Shown red against the section before #2065.

    The case holds what the paragraphs name that the orchestrator opens,
    writes or types; whether each clause still stands is the proofer's to
    read. Every fact the section misses is named in one failure.

    #2032 moved the paragraphs on a decision made after the frame's commit
    to `skills/implement/decisions-after-the-frame.md`; the paragraph on a
    decision before the frame's commit stays in the order."""
    order = the_order()
    assert "`gh issue view <N> --json body,comments`" in order, (
        "the order no longer names the command the framer's spawn reads the issue by"
    )
    decisions = the_decisions()
    facts = (
        # The lead other files cite the paragraph by.
        "**A decision made after the frame is committed is written into the "
        "frame in place.**",
        # The rewrite, in every section of every frame file (H1).
        "rewrites in place, with `Edit` or with `agentic replace`, each "
        "statement of the decision's fact in every section of every frame file",
        # `agentic replace` names the places still holding the replaced words,
        # and the orchestrator reads them (#2119) and searches the work item's
        # directory whichever way it edits (#2208).
        "`agentic replace` names in its own output the places in the work item's "
        "records that still hold the replaced words",
        "the orchestrator reads each named place and rewrites each one that "
        "states the decision's fact",
        "searches the work item's directory for the other statements of a fact "
        "it changes, whichever way it edits",
        "Git keeps the text each rewrite replaced.",
        # The parts of the frame a decision rewrites in place, a row of
        # *Phases* among them, so a decision on an earlier phase reaches the
        # later phase's row.
        "`## Rule changes`, `## Removes` and its pact anchor table",
        "a row of *Phases*, whose Status cell this rewrite leaves to "
        "`agentic status-cell`",
        "*Operational impact*",
        "the prefix row of *Judgments of the run*, whose `Judgment` cell opens "
        "with `Which prefix the pull request's title takes:` and which "
        "`agentic pr-body` quotes",
        "`frame/questions.md`",
        "a keep file",
        # The grounds stand in the commit's body, not in a second row (H1).
        "The commit's body holds the decision as made, the record it came from",
        "A row of *Judgments of the run* stands only for a judgment no frame "
        "statement holds.",
        "Two frame statements that disagree after a rewrite are a defect of the frame",
        # The commit before the spawn, and the prompt's coordinates.
        "before the spawn or the resume that reads them",
        "names, as coordinates, the commits since the frame's commit",
        # The file that states what a framer sent a decision writes.
        "`skills/implement/fold-and-reframe.md`",
        # The sections the paragraphs cite in italics: the reading at the
        # spawn's in `skills/implement/frame-reading.md` since #2032, and
        # the others in the same file.
        "*The frame is read against the issue at the spawn*",
        "*Alternatives considered*",
        "*Orchestrator: how the work is routed*",
        "*A problem that recurs within a run gets a prevention home at once*",
        # The section the version move is written into.
        "`frame/plan.md` *Operational impact*",
        # The records whose statements the orchestrator repairs or sends to a
        # fix pass.
        "`pr.md`",
        "`routing.md`",
        "`gaps.md`",
        "`changelog.md`",
        # The contract rule the read after a commit cites.
        "contract rule 12",
    )
    missing = [fact for fact in facts if fact not in decisions]
    assert not missing, f"the rules on a decision no longer name {missing}"
    # No row is placed for a decision, and no command places one.
    for gone in ("agentic correct", "Which frame statement this corrects"):
        assert gone not in decisions, f"the rules on a decision still name {gone!r}"
    judgments = flattened(section(read(*PLAN_TEMPLATE), "## Judgments of the run"))
    assert "Which frame statement this corrects" not in judgments, (
        "the plan template still gives a decision a row opening"
    )
    assert "Which prefix the pull request's title takes" in judgments


def test_no_agent_definition_reads_a_correction_row_and_a_plan_of_an_earlier_release_is_rewritten():
    """#2065, design S3 and S5. No definition of an agent names a correction
    row or the opening that made a row one, and the rule says what the
    orchestrator of this release does with a plan of an earlier release that
    still holds such rows: it rewrites in place each statement a row corrects
    before its next spawn and leaves the rows. Shown red against the
    definitions and the rule before #2065."""
    agents = os.path.join(ROOT, "agents")
    for name in sorted(os.listdir(agents)):
        if not name.endswith(".md"):
            continue
        text = flat("agents", name)
        for gone in ("correction row", "Which frame statement this corrects"):
            assert gone not in text, f"agents/{name} still names {gone!r}"
    decisions = the_decisions()
    for fact in (
        "**A plan written under an earlier release keeps its correction rows.**",
        "rewrites in place each statement such a row corrects before its next "
        "spawn, and leaves the rows",
    ):
        assert fact in decisions, f"the rules on a decision no longer say {fact!r}"


def test_a_leftovers_home_and_an_answer_after_the_batch_take_no_row_of_the_plan():
    """#2065, design H2, S6 and S7. A finding moved out of the run has its
    home on its close block's `verdict:` line and its party on its `answer:`
    line, and no other record restates either; a question that arises after
    the batch is one row of `frame/questions.md` and no row of *Judgments of
    the run*; and the plan template's *Judgments of the run* names no
    finding's home and no answer after the batch, and names the home of a
    leftover that holds no close block. Shown red against the three texts
    before #2065."""
    run = flat("docs", "running", "the-run.md")
    assert (
        "The finding's close block names the home on its `verdict:` line and "
        "the party on its `answer:` line, and no other record of the work "
        "item restates either" in run
    )
    assert "names the home and the party" not in run
    route = flat("skills", "implement", "agentic-route.md")
    for fact in (
        "The orchestrator writes each such answer as the one row of "
        "`frame/questions.md`",
        "and no row of `frame/plan.md` *Judgments of the run* states it again",
    ):
        assert fact in route, f"*Under agentic* no longer says {fact!r}"
    judgments = flattened(section(read(*PLAN_TEMPLATE), "## Judgments of the run"))
    for gone in ("a leftover's home", "the orchestrator's answer to a question"):
        assert gone not in judgments, f"the plan template still names {gone!r}"
    assert "the home of a leftover that holds no close block" in judgments


def test_the_crafter_reads_the_frame_as_head_holds_it():
    """#2065, design H1 and S3. The crafter's step 1 opens the paragraph that
    says how the frame is read, step 2 names no row of the plan to read
    before the frame, and step 3 judges the frame as HEAD holds it. Shown
    red against the definition before #2065."""
    text = flat(*CRAFTER)
    lines = section(read(*CRAFTER), "## Order of work").split("\n")

    def step(n):
        start = next(i for i, line in enumerate(lines) if line.startswith(f"{n}. "))
        end = next(
            i for i in range(start + 1, len(lines)) if re.match(r"\d+\. ", lines[i])
        )
        return flattened("\n".join(lines[start:end]))

    assert "`skills/implement/SKILL.md` *The frame is what HEAD holds*" in step(1), (
        step(1)
    )
    assert "correction row" not in text, "the crafter still reads a correction row"
    assert "as HEAD holds it" in step(3), step(3)


def test_the_orchestrator_takes_its_runs_on_the_real_path_after_the_rounds_and_before_the_broad_run():
    """#1702, design *Scope* items 16 and 22, round 1's findings 1 and 2. The
    run stood in a sentence beside the order of the acts, which left open
    whether it came before the rounds a fix pass then made stale, and no
    party took a run a crafter handed back `unverified`. The run stands in
    the order, after the rounds and before the broad run, and its record is
    the promise's row of the closing memo. Whether the sentences say who
    writes and who closes the row is the proofer's to read.

    #2032 moved which runs are the orchestrator's and the row that records
    each to `skills/implement/before-the-preflight.md` *Orchestrator: the runs
    on the real path*; the order keeps their place and cites that section."""
    order = the_order()
    # The citation of the section that says which runs a *Verified by* cell
    # gives the orchestrator, placed after the rounds and before the first
    # command of the broad run.
    rounds = order.index("The proofer's rounds follow")
    assert RUNS in order, (
        "the order no longer sends the orchestrator to the runs on the real "
        "path a phase's cell gives it"
    )
    assert rounds < order.index(RUNS) < order.index("`agentic gate --preflight`"), (
        "the orchestrator's runs on the real path no longer stand between the "
        "rounds and the broad run"
    )
    runs = flattened(section(read(*BEFORE_PREFLIGHT), RUNS_HEADING))
    for fact in (
        # The framer's paragraph, which the orchestrator resolves for which
        # runs a *Verified by* cell gives it.
        REAL_PATH,
        # The label of a run a phase or a fix pass hands back, which the
        # orchestrator takes at the same place.
        "handed back `unverified`",
        # The file and heading of the row that records each run.
        "`gaps.md` `## Not verified`",
        # The section whose form the orchestrator closes the row in.
        "`skills/implement/SKILL.md` *4. The closing memo holds only what the diff "
        "cannot show*",
        # The file that holds a run no party's machine can take as a
        # person's row.
        "`frame/questions.md`",
    ):
        assert fact in runs, f"the runs on the real path no longer name {fact!r}"
    # The sentence that stood beside the order, which design `## Removes`
    # takes out.
    assert "spawns the inspector only once" not in order, (
        "the order still holds the run in a sentence beside it"
    )
    # Where the framer's paragraph, in `skills/implement/framing.md` since
    # #1772, sends the reader for when the orchestrator takes the run, in
    # place of a timing of its own.
    assert (
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*"
        in (framing_rule(REAL_PATH_LEAD))
    ), "the framer's paragraph no longer cites the order for the orchestrator's run"
    assert "after the build and before" not in flattened(
        section(read(*PLAN_TEMPLATE), "## Phases")
    ), "the plan template still times the orchestrator's run itself"


def test_the_order_places_the_runs_on_the_real_path_where_no_round_runs():
    """#1702, design *Scope* item 39 and F21, on round 3. The order placed
    the orchestrator's runs on the real path by the last round alone, so a
    work item routed `straight to the PR`, which has no round, found no
    place for them, and its orchestrator went from the build to the
    preflight. The sentence places the runs for such an item too, once
    the build's last phase has closed and before the preflight (#1743), and
    says that a fix a
    failing run causes there is the build's unless the route is raised.
    Whether the place agrees with the raise of
    `skills/implement/agentic-route.md` *Under agentic* is the proofer's to
    read. The fix a failing run causes stands in
    `skills/implement/before-the-preflight.md` since #2032, and cites the
    raise where it stands since the route under `agentic` left the routing
    section."""
    order = the_order()
    rounds = order.index("The proofer's rounds follow")
    # The route that runs no round, named before the citation the runs are
    # given by, and after the rounds the other case of the sentence names.
    assert "`straight to the PR`" in order[rounds:], (
        "the order no longer names the route that runs no round"
    )
    no_round = order.index("`straight to the PR`", rounds)
    assert no_round < order.index(RUNS) < order.index("`agentic gate --preflight`"), (
        "the order no longer places the runs of a work item with no round"
    )
    span = order[rounds : order.index("`agentic gate --preflight`")]
    # The record committed before the runs where no round runs.
    assert "once the build's last phase has closed" in span, (
        "the order no longer names when the runs come where no round runs"
    )
    # The section that raises the route of a fix a round should read.
    fix = flattened(section(read(*BEFORE_PREFLIGHT), RUNS_HEADING))
    fix = fix[fix.index("A fix that a failing run causes") :]
    assert (
        "`skills/implement/agentic-route.md` *Under agentic*, the paragraph "
        "opening **A route is raised when the work outgrows it**" in fix
    ), "the runs no longer say how a fix a failing run causes reaches a round"


def test_the_proofer_names_the_runs_on_the_real_path_before_the_broad_run():
    """#1702, design *Scope* item 27, round 2's finding 2. The proofer's
    hand-back named the broad run as what comes due once a round leaves
    nothing open, where the order puts the orchestrator's runs on the real
    path first, so the orchestrator choosing its next act met no run. The
    sentence names the runs, then the broad run, and cites the order.
    Whether the rest of the paragraph agrees is the proofer's to read."""
    lead = "**The broad gate is not yours, and its label is.**"
    found = [
        p
        for p in (flattened(p) for p in read(*PROOFER).split("\n\n"))
        if p.startswith(lead)
    ]
    assert len(found) == 1, (
        f"`agents/proofer.md` holds {len(found)} paragraphs opening {lead!r}"
    )
    rule = found[0]
    due = rule.index("what comes due")
    # The orchestrator's runs, named before its broad run.
    assert (
        due < rule.index("runs on the real path", due) < rule.index("broad run", due)
    ), "the proofer no longer names the runs on the real path before the broad run"
    # The section whose sentence orders the acts, which the proofer cites in
    # place of an order of its own.
    assert (
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*"
        in rule[due:]
    ), "the proofer no longer cites the order for what comes due"


def test_the_steps_from_the_preflight_on_wait_for_the_runs_on_the_real_path():
    """#1702, design *Scope* items 36 and 40, round 3's finding 4 and round
    4's finding 1. The orchestrator's file for the steps after the last
    round gave the preflight's condition as the changelog's state and the
    drained rows, and named no run on the real path, where the order puts
    the orchestrator's runs before the preflight. So did each sentence
    that orders a repair a round reads: the repair path, the stated limit's
    summary of it, and the repair after a failing broad run, each of which
    went from the round to the broad run. The repair path names the runs
    before the broad run and cites the order for them, the summary names
    them, and the repair after a failing broad run takes the repair path
    by its lead (#1925). Whether the steps the paragraphs list read with
    them is the proofer's to read."""
    text = flat(*PREFLIGHT_STEPS)
    order = (
        "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*"
    )
    # The condition on the steps from the preflight on: the runs, named
    # before the changelog's state, and the section that places them.
    start = text.index("The orchestrator takes them once")
    condition = text[start : text.index("has reached its destination", start)]
    assert "runs on the real path" in condition, (
        "the steps from the preflight on no longer wait for the runs on the real path"
    )
    assert condition.index("runs on the real path") < condition.index(
        "`changelog.md`"
    ), "the condition no longer names the runs first"
    assert order in condition, "the condition no longer cites the order for the runs"
    # The stated limit's summary of the repair path: the runs, listed
    # between the verifying round and the broad run taken again.
    text = flat(*OPEN_PR)
    start = text.index("it takes the repair path below")
    limit = text[start : text.index("Nothing else is built for it", start)]
    assert "runs on the real path" in limit, (
        "the stated limit's summary of the repair path no longer lists the runs "
        "on the real path"
    )
    assert (
        limit.index("verifying round")
        < limit.index("runs on the real path")
        < limit.index("broad run again")
    ), "the stated limit lists the broad run again before the runs on the real path"
    # The repair after a failing broad run takes the repair path below, by
    # the lead of the paragraph that holds it (#1925, design row A12), so
    # the runs that path orders are the ones it takes.
    text = flat(*BROAD_RUN)
    start = text.index("**On the broad run's exit 1 spawn nothing more.**")
    failing = text[start : text.index("On the broad run's exit 2", start)]
    assert (
        "the paragraph opening **Commit `inspection.md`; a verdict other than "
        "`cleared` opens no pull request.** of "
        "`skills/code-review/after-the-inspection.md` gives it"
    ) in failing, "the repair after a failing broad run no longer takes the repair path"
    # The repair path, which the inspector's verdict sends a repair to: the
    # runs, taken between the round's record and the broad gate taken
    # again, and the section that places them. The repair path is found by
    # its own lead first.
    text = flat(*AFTER_INSPECTION)
    start = text.index("Where the core's row gives it to a round")
    start = text.index("once that round leaves no finding open", start)
    repair = text[start : text.index("start the inspector", start)]
    assert "runs on the real path" in repair, (
        "the repair a round reads no longer takes the runs on the real path"
    )
    assert repair.index("runs on the real path") < repair.index("broad gate again"), (
        "the repair takes the broad gate again before the runs on the real path"
    )
    assert order in repair, "the repair no longer cites the order for the runs"


def test_the_framer_folds_a_decision_it_is_sent():
    """#1442, Scope item 5. The framer is spawned again with the decisions
    made after its frame was committed. The rule cites the sections and the
    contract rules the framer opens to answer them, and the table it writes
    a rejected decision into. The regression route keeps its own half of the
    rule, which rule 16 of `RULES` reads.

    #1473 moved the rule to `skills/implement/fold-and-reframe.md`, so a first
    frame does not preload it, and `agents/framer.md` names that file. Its
    four citations that resolved only inside the definition now name
    `agents/framer.md` or the contract.

    #1786, design row A2: every fold is a fresh framer spawn, so neither the
    fold file nor the definition's step that names it says a framer is
    resumed, and the fold file says what a framer spawned for a fold
    reads.

    #1772 moved the sentence that names the file from a paragraph of
    *Rules* into step 3 of *Order of work*, beside the file a first frame
    follows, and moved a first frame's order and rules to
    `skills/implement/framing.md`, which the fold file now cites for them."""
    path = "/".join(FOLD)
    framer = flat(*FRAMER)
    # The path of the file a framer sent a fold opens.
    assert f"`{path}`" in framer, (
        f"`agents/framer.md` no longer names `{path}`, so a framer sent a "
        "fold does not know where the rule stands"
    )
    names = framer_step(3)
    assert f"`{path}`" in names, (
        f"step 3 of `agents/framer.md` no longer names `{path}`"
    )
    text = flat(*FOLD)
    # No fold resumes the framer (#1786), so neither text offers it the resume.
    for where, said in (
        (f"the step of `agents/framer.md` that names `{path}`", names),
        (f"`{path}`", text),
    ):
        assert "resum" not in said, f"{where} still says a framer may be resumed"
    lead = "You have two routes back: a decision's fold, and the review chain's regression."
    start = text.index(lead)
    rule = text[start : text.index("check:", start)]
    for fact in (
        # What every framer spawned for a fold reads (#1786).
        "Spawned for a fold, you read `frame/design.md`, `frame/grounding.md`, "
        "`frame/plan.md` and `frame/questions.md`",
        # The section the framer resolves for how it answers a decision.
        "`skills/implement/framing.md` *An orchestrator's reading of the "
        "frame is answered in one exchange*",
        # The table the framer writes a rejected decision into.
        "`plan.md`'s *Alternatives considered*",
        # The contract rules the framer resolves for opening what a decision
        # cites, and, since #1939, for making a list its answer states.
        "contract rule 5",
        "contract rule 12",
        # The table whose rows the framer does not write, which the fold
        # names since #1939 took out its read of the orchestrator's row.
        "*Judgments of the run*",
        # The steps a framer spawned for a fold does not repeat: #1702
        # split the reading into what every work item reads and what is read
        # for a question the plan turns on, and moved the tree's reading to
        # the step after them; #1772 moved the three to
        # `skills/implement/framing.md` as its steps 2 to 4.
        "`skills/implement/framing.md` *Order of work* steps 2 and 3",
    ):
        assert fact in rule, f"the framer's fold no longer says {fact!r}"


def test_a_fold_is_a_fresh_framer_spawn():
    """#1786, design row A1. The orchestrator spawns a fresh framer for each
    fold and resumes none, and the rule gives its grounds: what a resume
    carries into the fold's calls and writes to the cache again, the frame
    every fold reads whole, and where what a fresh fold gives up stands. It
    copies no token count, since every orchestrator reads the file whole.
    Whether the sentences state those grounds is the proofer's to read."""
    lead = "A fold is a fresh framer's, whether or not the session that framed still exists."
    rule = [
        flattened(p)
        for p in section(read(*DECISIONS), DECISIONS_HEADING).split("\n\n")
        if flattened(p).startswith(f"**{lead}**")
    ]
    assert len(rule) == 1, (
        f"*Orchestrator: a decision made after the frame is committed* holds "
        f"{len(rule)} rules led {lead!r}"
    )
    rule = rule[0]
    missing = [
        fact
        for fact in (
            "spawns a fresh framer for each fold and resumes none",
            # What the spawn prompt hands the framer.
            "the decisions and the commit at which the frame was last written",
            "`skills/implement/fold-and-reframe.md`",
            # The grounds: the context a resume carries, and its cache write.
            "into every call of the fold",
            "at the price of a cache write",
            # Where what a fresh fold gives up stands.
            "`frame/grounding.md`",
            "`frame/plan.md` *Alternatives considered*",
            "a gap of the frame",
            # The reading at the spawn is no fold.
            "*The frame is read against the issue at the spawn*",
        )
        if fact not in rule
    ]
    assert not missing, f"the rule of a fold's spawn no longer says {missing}"
    counts = re.findall(r"(?<![#\d])\d{1,3}(?:,\d{3})+|(?<![#\d])\d{4,}", rule)
    assert not counts, f"the rule of a fold's spawn copies the counts {counts}"


def test_the_framer_reads_the_guide_before_its_first_step():
    """#1702, design *Scope* items 9 and 13. The guide stood as a paragraph
    of *Rules* below steps written before it, so a framer met the steps
    first. It stands in *Job*, above *Order of work*, and the steps are
    written to it; whether each step reads that way is the proofer's to
    read."""
    lead = "**A frame states the plan and leaves the code to the build.**"
    # The guide's bold lead, which every citation of the guide names, in the
    # body of `## Job`, the section
    # `tests/text/test_every_agent_reads_the_contract.py` holds above
    # `## Order of work`.
    assert lead in flattened(section(read(*FRAMER), "## Job")), (
        "`agents/framer.md` does not state the guide in *Job*, above the steps"
    )


def framer_step(n):
    """Step N of `agents/framer.md` *Order of work*, flattened."""
    order = section(read(*FRAMER), "## Order of work")
    steps = re.split(r"\n(?=\d+\. )", order)
    return flattened(next(step for step in steps if step.startswith(f"{n}. ")))


def framer_rule(lead):
    """The one paragraph of `agents/framer.md` opening with the bold LEAD,
    flattened."""
    found = [
        p
        for p in (flattened(p) for p in read(*FRAMER).split("\n\n"))
        if p.startswith(lead)
    ]
    assert len(found) == 1, (
        f"`agents/framer.md` holds {len(found)} paragraphs opening {lead!r}"
    )
    return found[0]


# The steps and rules of a first frame stand in `skills/implement/framing.md`
# since #1772: its steps 1 to 6 were steps 3 to 7 and 9 of the definition's
# *Order of work*, and its step 7 the list of the definition's step 10.


def framing_step(n):
    """Step N of `skills/implement/framing.md` *Order of work*, flattened."""
    order = section(read(*FRAMING), "## Order of work")
    steps = re.split(r"\n(?=\d+\. )", order)
    return flattened(next(step for step in steps if step.startswith(f"{n}. ")))


def framing_rule(lead):
    """The one paragraph of `skills/implement/framing.md` opening with the
    bold LEAD, flattened."""
    found = [
        p
        for p in (flattened(p) for p in read(*FRAMING).split("\n\n"))
        if p.startswith(lead)
    ]
    assert len(found) == 1, (
        f"`skills/implement/framing.md` holds {len(found)} paragraphs opening {lead!r}"
    )
    return found[0]


def test_the_framer_reads_the_bounded_sources_for_every_work_item_and_the_rest_for_a_question():
    """#1702, design *Scope* item 17, round 1's finding 11. A framer read
    every source for every work item, and an order the issue set between
    two work items fell outside the items the spawn named. Step 2 of a first
    frame's order reads the bounded sources that show a question the framer
    cannot know to ask, each work item the issue orders this one against
    among them, and step 3 reads the rest for a question the plan turns on.
    Which source belongs to which step is the proofer's to read."""
    every, question = framing_step(2), framing_step(3)
    for fact in (
        # The paths the framer opens for every work item.
        "`agentory/follow-up.md`",
        "`<policy root>/README.md`",
        # The work items read beside those the spawn names.
        "the issue orders this work against",
    ):
        assert fact in every, f"step 2 no longer names {fact!r}"
    # The condition step 3's sources are read under.
    assert "only for a question the plan turns on" in question, question
    # The table of the way of working, read for every work item before the
    # narrowing and for a question since.
    assert "`### Process changes`" in question, question
    assert "`### Process changes`" not in every, every
    # The plan template's section on the same work items: the set it reads,
    # and the step it cites for when two items meet.
    overlap = flattened(section(read(*PLAN_TEMPLATE), "## Overlap with the release"))
    for fact in (
        "as the issue orders this work against them",
        "`skills/implement/framing.md` *Order of work* step 2",
    ):
        assert fact in overlap, f"*Overlap with the release* no longer says {fact!r}"


def test_grounding_holds_only_what_the_plan_stands_on():
    """#1702, design *Scope* item 18, round 1's finding 12. A measured
    *Grounding* held a policy table and facts that no edge, decision or
    order of its frame stood on. The reading's last step says what goes
    into `frame/grounding.md` and where a source that gave nothing is named,
    and the grounding template asks the same of a session framing from it
    alone (#2069 moved the section out of the design).
    Whether a row stands on the plan is the proofer's to read. The tree's
    reading is step 4 of `skills/implement/framing.md` since #1772, and the
    report's list its step 7."""
    tree = framing_step(4)
    # The section the reading lands in, and the condition it lands under.
    assert (
        "into `frame/grounding.md` only where a *Scope* edge, a decision or a "
        "phase's order stands on it"
    ) in tree, tree
    # The step whose report line names a source that gave nothing.
    assert "(step 7)" in tree, tree
    # The same condition, in the placeholder a framer and a session fill.
    grounding = flattened(
        section(read("templates", "records", "sdd-grounding.md"), "## Facts")
    )
    assert "a *Scope* edge, a decision or a phase's order stands on" in grounding, (
        grounding
    )


def test_the_scope_cites_the_results_the_scenario_table_holds():
    """#1702, design *Scope* item 19, round 1's finding 4. The design
    template asked for the results a person sees in *Scope* and again in
    *User scenarios & acceptance*, so a frame stated each twice. *Scope*
    cites the row that holds each. What else the placeholder asks is the
    proofer's to read."""
    scope = flattened(section(read(*DESIGN_TEMPLATE), "## Scope"))
    # The section whose rows hold each result, which *Scope* cites.
    assert "by its row of *User scenarios & acceptance*" in scope, scope
    # The request that stated the results a second time.
    assert "sees once the work is built" not in scope, scope


def test_a_question_that_changes_nothing_built_is_no_row_of_the_questions():
    """#1702, design *Scope* item 20, round 1's finding 3. The residue rule
    told a framer to write down an assumption whose answers change nothing
    built, which the judging step gives to the build. The rule cites that
    step. #1712, design *Scope* item 6: such a question that is a choice of
    format or structure is a `left to the build` row, so the residue rule
    no longer says it is written in no file of the frame, and the judging
    step names the row. That step is step 5 of `skills/implement/framing.md`
    since #1772, and the residue rule, which stays in `agents/framer.md`,
    cites it by that file. Whether the two read as one is the proofer's to
    read."""
    residue = framer_rule("**`questions.md` is the residue, not a collection.**")
    # The sentences that asked for the assumption in the frame, and that
    # kept every such question out of the frame (#1712, design `## Removes`).
    for gone in ("write the assumption down", "is written in no file of the frame"):
        assert gone not in residue, f"the residue rule still says {gone!r}"
    # The step the rule cites for such a question.
    assert "as step 5 of `skills/implement/framing.md` *Order of work* states" in (
        residue
    ), residue
    # The row the judging step gives a choice the frame leaves, in the
    # verdict opening of design *Data & interfaces* H3.
    assert "a `left to the build` row" in framing_step(5), framing_step(5)


def test_the_guide_names_what_a_frame_decides_leaves_hands_over_and_stands_on():
    """#1712, design *Scope* items 1, 3 and 6. A silence of the frame read
    two ways, a phase stood on another with no stated handover, and a plan
    rested on a structure nobody read. The guide in *Job* asks its question
    of a later phase too, names the choices left to the build, the
    handovers and the structural assumptions in its first column, bounds
    the code it leaves by a handover and a decision, and the writes name
    where each part stands. Whether the paragraphs read as the guide does
    is the proofer's to read."""
    job = flattened(section(read(*FRAMER), "## Job"))
    missing = [
        fact
        for fact in (
            # The third reader the guide's question names.
            "another person, another program or a later phase",
            # The verdict opening that names a choice left to the build
            # (design *Data & interfaces* H3), and the column that names a
            # handover a phase stands on (H1).
            "`left to the build`",
            "`Stands on`",
            # The table's first column on the handovers, the phases'
            # order and the plan's assumptions.
            "The handovers:",
            "the handovers each stands on",
            "The structural assumptions of the plan",
            # The bound of the second column, in each of its two rows.
            "Outside a handover and a decision, the names and arguments of functions",
            "Outside a handover and a decision, internal constants",
            # The section a handover is a numbered row of (H2).
            "`H<n>` row of *Data & interfaces*",
            # Both citations of a phase's row, by number.
            "the handovers by number",
        )
        if fact not in job
    ]
    assert not missing, f"`agents/framer.md` *Job* no longer says {missing}"
    # The words the guide's table and the writes used before #1712, which
    # the handovers and the `Stands on` cell replace (design `## Removes`).
    stale = [
        gone
        for gone in (
            "The formats that cross a boundary",
            "what each waits for",
            "what it waits for",
        )
        if gone in job
    ]
    assert not stale, f"`agents/framer.md` *Job* still says {stale}"


def test_the_framer_places_each_new_subject_in_a_module_of_its_own():
    """#1727, design A16 and *Scope* item 7. Each frame named a new unit as
    a method of one class, and the class grew with each work item. The
    framer's rule says what a subject is, places each new one in a module
    of its own named by its file in a *Scope* item, has a frame that adds
    a unit to another subject's class or file say why in a `chosen` row
    beside a row of `## Alternatives dropped` for the module of its own, and
    says a feature's
    size is no reason for a file to grow; the guide's table names where
    each new subject lives among what a frame states. Seen red against the
    definition before the rule was written, and by `agentic mutate` with
    each fact below broken in turn. Whether the rule reads as a placement a
    round can hold is the proofer's to read."""
    rule = framer_rule(SUBJECT_LEAD)
    missing = [
        fact
        for fact in (
            # D10's three kinds of subject and the root that wires them,
            # which the proofer reads through its citation of this rule.
            "one kind of input it handles",
            "one judgment it makes",
            "one effect it carries out",
            "wires parts together and decides nothing is a subject of its own",
            # Where a new subject lives, and the place the frame names it.
            "a module of its own",
            "names that module's file in a *Scope* item",
            # The rows a frame writes where it places a unit in another
            # subject's class or file, which a round holds word for word.
            "a class or a file that answers for another subject",
            "`chosen` row",
            "row of `## Alternatives dropped` for the module of its own",
            # The reason the rule takes away.
            "The size of a feature is no reason for a file to grow",
        )
        if fact not in rule
    ]
    assert not missing, f"`agents/framer.md` *{SUBJECT_LEAD[2:-2]}* lost {missing}"
    # The row of the guide's first column, in `## Job`, that names the
    # placement among what a frame states.
    assert "| Where each new subject lives" in section(read(*FRAMER), "## Job"), (
        "the guide's table in `agents/framer.md` *Job* has no row for where "
        "each new subject lives"
    )


def test_the_framer_reads_each_assumption_and_reports_what_it_leaves():
    """#1712, design *Scope* items 5 and 6. The tree's reading step reads
    each structural assumption into its own row of `frame/grounding.md` `## Facts`; a structural
    assumption a few steps of the product's path show is run as every
    probe is; and the report names the handovers and the choices left.
    That the units inside the files are the build's outside a handover and
    a decision is the guide's table in *Job*, which
    `test_the_guide_names_what_a_frame_decides_leaves_hands_over_and_stands_on`
    holds, and since #1748 the tree's reading step no longer says it a
    second time. Since #1772 that step and the report's list are steps 4
    and 7 of `skills/implement/framing.md`, and the probe rule stays in
    `agents/framer.md`. Whether each step reads that way is the proofer's to
    read."""
    probe = framer_rule("**A question a command answers is answered by running it.**")
    missing = [
        f"{where}: {fact!r}"
        for where, text, fact in (
            ("step 4", framing_step(4), "structural assumption"),
            ("step 4", framing_step(4), "a row of its own"),
            ("the probe rule", probe, "structural assumption"),
            ("the probe rule", probe, "the product's own path"),
            ("step 7", framing_step(7), "The handovers"),
            ("step 7", framing_step(7), "The choices left to the build"),
        )
        if fact not in text
    ]
    assert not missing, f"a first frame's method no longer says {missing}"


def test_a_coordinate_names_the_places_without_a_count():
    """#1712, design *Scope* item 6. The coordinate paragraph counted the
    places a unit of code is named in, a count a later place makes false
    (contract rule 19), and said nothing of the code a handover or a
    `chosen` row states. Which places the list holds is the proofer's to
    read."""
    text = read(*FRAMER)
    lead = "A coordinate in a frame names the file"
    paragraph = flattened(text[text.index(lead) :].split("\n\n", 1)[0])
    # The count the paragraph stated (design `## Removes`).
    assert "Three places" not in paragraph, paragraph
    # The two places that state code as what they decide, and what that is.
    for fact in ("A handover or a `chosen` row", "which is no coordinate"):
        assert fact in paragraph, f"the coordinate paragraph no longer says {fact!r}"


def test_the_plan_template_asks_for_the_verdicts_the_handovers_and_the_grounding():
    """#1712, design *Scope* items 2, 4, 5 and 7, *Data & interfaces* H1
    and H3. The plan template's placeholders ask a framer, or a session
    framing alone, for the three verdict openings and the line under the
    table where nothing is left, for what each of the two citing cells of
    a phase holds. The plan holds no `rejected` row and no *Technical
    context*, which `frame/grounding.md` took (#2069). What else each
    placeholder asks is the proofer's to read."""
    raw = read(*PLAN_TEMPLATE)
    missing = [
        f"{heading}: {fact!r}"
        for heading, fact in (
            # The three openings of a *Verdict* cell (H3), and the line a
            # frame that leaves nothing writes under the table.
            ("## Alternatives considered", "`chosen`"),
            ("## Alternatives considered", "`left to the build`"),
            ("## Alternatives considered", "in lower case"),
            ("## Alternatives considered", "`No choice is left to the build.`"),
            # What the `Stands on` cell and the *Delivers* cell hold (H1, H2).
            ("## Phases", "*Stands on* cites"),
            ("## Phases", "`nothing`"),
            ("## Phases", "the handovers the phase delivers"),
            # #1842 *Scope* item 8: the cell opens in a reader's words, since
            # `agentic path` and the pull request body copy it.
            ("## Phases", "in words a person who has not opened the design reads"),
        )
        if fact not in flattened(section(raw, heading))
    ]
    assert not missing, f"the plan template no longer says {missing}"
    assert "`rejected`" not in flattened(section(raw, "## Alternatives considered"))
    assert [line for line in raw.split("\n") if line.startswith("## ")] == [
        "## Alternatives considered",
        "## Phases",
        "## Overlap with the release",
        "## Operational impact",
        "## Judgments of the run",
    ]


def test_the_framers_fold_answers_a_gap_and_a_handover_the_build_could_not_keep():
    """#1712, design *Scope* items 8 and 13, S8 and S9. A gap a builder
    named, and a handover or a `chosen` row a builder could not build as
    stated, reach the framer as decisions. The fold answers a gap with a
    handover, a `chosen` row or a `left to the build` row, names the phase
    that rebuilds a choice that differs from what was built, and rewrites
    the handover or the row. The unit fold
    speaks of a handover where it spoke of a format another person or
    program reads. Whether the paragraphs read that way is the proofer's to
    read."""
    text = flat(*FOLD)
    lead = "You have two routes back: a decision's fold, and the review chain's regression."
    start = text.index(lead)
    routes = text[start : text.index("check:", start)]
    unit_lead = "A fold sent for a unit a fix needs designs the unit before the build"
    start = text.index(unit_lead)
    unit = text[start : text.index("check:", start)]
    missing = [
        f"{where}: {fact!r}"
        for where, paragraph, fact in (
            ("the routes", routes, "a gap of the frame"),
            (
                "the routes",
                routes,
                "a handover, a `chosen` row or a `left to the build` row",
            ),
            ("the routes", routes, "the phase that rebuilds"),
            # #1939: the framer adds a row in its place.
            (
                "the routes",
                routes,
                "a handover or a `chosen` row you add in its place",
            ),
            # The orchestrator sends a `chosen` row the build could not keep
            # to the framer too (#1712, design *Scope* item 13).
            (
                "the routes",
                routes,
                "a handover or a `chosen` row a builder could not build as stated",
            ),
            ("the unit fold", unit, "the handover"),
        )
        if fact not in paragraph
    ]
    assert not missing, (
        f"`skills/implement/fold-and-reframe.md` no longer says {missing}"
    )
    # The words the unit fold used for a handover before #1712.
    assert "the format another person or program reads" not in unit, unit


def builders_reading():
    """`skills/implement/SKILL.md` from the bold lead of the builder's
    reading of the frame to the next bold lead, flattened: the lead's
    paragraph and the one that goes on under it."""
    reading = flattened(
        section(
            read(*IMPLEMENT),
            "### 1. Read the documents that outrank the code first",
        )
    )
    return reading[reading.index("**The frame is judged before it is built to.**") :]


def test_the_builder_reads_the_frames_silence_by_one_rule():
    """#1712, design *Scope* item 11, S6, S7 and S9. A builder met a choice
    the frame did not name and could not tell a choice left to it from a
    gap of the frame, so it filled gaps unnamed. The builder's rule says
    which choices are the builder's, what a gap is, how a gap is filled
    and where it is named, and that a handover or a `chosen` row the build
    cannot keep is a departure. Whether the sentences read as one rule is
    the proofer's to read."""
    rule = builders_reading()
    missing = [
        fact
        for fact in (
            # The two forms a builder builds as stated (design *Data &
            # interfaces* H3 and H2).
            "A `chosen` row and a handover are built as stated",
            # The choices that are the builder's: a row left to it, a
            # question given to the work, and a silence no reader meets.
            "A choice a `left to the build` row names is the builder's",
            "`the work`",
            # The guide's own question, so a choice the guide's second
            # column leaves to every build is no gap.
            "no other person, no other program and no later phase breaks when it changes",
            # What a gap is, and the section the builder names it in.
            "is a gap of the frame",
            "`## What this phase found` as a gap, with what it took and who reads the result",
            # The record a fix pass names a gap in, since it writes no phase
            # record (round 1's finding 3, design S11).
            "so it writes such a gap",
            "in the `answer:` of the close block of the finding whose fix met it",
            # A fix pass that answers no finding names the gap in its last
            # close block, or in the closing memo where it appends none
            # (round 2's finding 1, design S11).
            "otherwise in the `answer:` of the last close block the pass appends",
            "and where the pass appends none, as in a repair an inspector's",
            "`withheld` verdict asks for, in `gaps.md` `## Not done`",
            # The departure a handover or a `chosen` row the build cannot
            # keep is.
            "that the build cannot keep as stated is such a *no*",
            # The guide the rule cites for what a frame states (H4), the
            # fix pass's stop it defers to, and the section that sends a gap
            # to the framer.
            FRAME_GUIDE,
            UNIT_STOP,
            "`skills/implement/decisions-after-the-frame.md` *Orchestrator: a "
            "decision made after the frame is committed*",
        )
        if fact not in rule
    ]
    assert not missing, f"the builder's reading of the frame no longer says {missing}"
    # The clause that kept a *no* from the framer, which a handover the
    # build cannot keep now reaches through the orchestrator.
    assert "never sends it back to the framer" not in rule, (
        "the builder's reading of the frame still keeps a *no* from the framer"
    )


def test_the_closing_memo_holds_what_a_fix_pass_with_no_close_block_writes():
    """#1712, design *Scope* item 15. A fix pass that appends no close block
    sends a gap it filled and the account of its read to `gaps.md`
    `## Not done`, while the memo's definition gave that section only what
    was deliberately not taken, so a filled gap read as work not done. The
    definition, its row in the file set and the template's placeholder each
    hold both. Whether the sentences agree is the proofer's to read."""
    memo = flattened(
        section(
            read(*IMPLEMENT),
            "### 4. The closing memo holds only what the diff cannot show",
        )
    )
    memo = memo[: memo.index("**A row of the memo is one `aicd` block")]
    row = next(
        line
        for line in read(*IMPLEMENT).splitlines()
        if line.startswith("| `gaps.md` | `templates/records/sdd-gaps.md` |")
    )
    placeholder = flattened(
        section(read("templates", "records", "sdd-gaps.md"), "## Not done")
    )
    missing = [
        f"{where}: {fact!r}"
        for where, part, fact in (
            # Item 2's new sentence, with the two things a close block would
            # have carried and the sections that send each.
            (
                "item 2",
                memo,
                "A fix pass that appends no close block also writes here what a "
                "close block would have carried",
            ),
            (
                "item 2",
                memo,
                "the account of its read of the range "
                "(`skills/implement/fix-pass.md` *The narrow set, then the read "
                "of the range*)",
            ),
            (
                "item 2",
                memo,
                "each gap of the frame it filled (*The frame is judged before it "
                "is built to* above)",
            ),
            (
                "the file set's row",
                row,
                "what a fix pass that appends no close block would have written in one",
            ),
            (
                "the template",
                placeholder,
                "for a fix pass that appends no close block, also the account of "
                "its read and each gap of the frame it filled",
            ),
        )
        if fact not in part
    ]
    assert not missing, (
        f"the closing memo no longer holds a fix pass's close: {missing}"
    )


def test_a_second_rung_work_item_holds_a_plan_of_its_judgments_alone():
    """S23 of #1888, `frame/design.md` H6 and *Scope* item 14. The closing
    memo's section of `skills/implement/SKILL.md` says a work item on the
    ladder's second rung holds a `frame/plan.md` there too, begun from the
    template, with its title line and `## Judgments of the run` alone and
    every other section deleted, and that the scope confirmation stands in
    place of the plan's phases and alternatives and not in place of the file.
    The file-set row of `frame/plan.md`, the second row of the ladder in the
    order's file, and the placeholder of the closing memo's template say the
    same and none says a scope confirmation replaces the plan. Seen red
    against the four texts as they stood, which said it replaces the plan."""
    skill = read(*IMPLEMENT)
    start = skill.index("On the ladder's second rung")
    memo = flattened(
        skill[start : skill.index("**A row of the memo is one `aicd` block", start)]
    )
    for fact in (
        "stands in place of `plan.md`'s phases and alternatives, and not in "
        "place of the file",
        "holds a `frame/plan.md` there too, begun from `templates/records/sdd-plan.md`",
        "its title line and the section `## Judgments of the run` alone and "
        "every other section of the template deleted",
    ):
        assert fact in memo, f"the closing memo's section lost {fact!r}"
    row = next(
        flattened(line)
        for line in read(*IMPLEMENT).splitlines()
        if line.startswith("| `frame/plan.md` |")
    )
    assert "On the second rung the orchestrator begins the file" in row, row
    ladder = next(
        flattened(line)
        for line in read(*START_IMPL).splitlines()
        if line.startswith("| It alters none of that and is more than one line")
    )
    assert "`plan.md` holding its title and *Judgments of the run* alone" in ladder
    gaps = flat("templates", "records", "sdd-gaps.md")
    assert (
        "beside a `frame/plan.md` that holds its title and *Judgments of the run* alone"
    ) in gaps, gaps
    for name, text in (
        ("the closing memo's section", memo),
        ("the file-set row", row),
        ("the ladder's row", ladder),
        ("the closing memo's template", gaps),
    ):
        for gone in (
            "replaces `plan.md`",
            "replaces the plan",
            "that replaces",
        ):
            assert gone not in text, f"{name} still says {gone!r}"


def test_a_gap_and_a_handover_the_build_could_not_keep_are_written_into_the_frame():
    """#1712, design *Scope* item 13, S8 and S9. The orchestrator folded
    alone each frame statement a crafter's hand-back named, by removing or
    narrowing it, so a handover a later phase stood on could vanish and a
    gap never reached the frame. The order names a gap and such a handover
    among the decisions.

    #1939, design rows A1, A3 and A11 and H5: each such decision reaches a
    framer only where it leaves a design choice open, by the test the
    `Planning` row of *Under agentic* gives, or where a fix needs a unit the
    frame does not name. The removal and the narrowing are gone. #2065, design
    H1: every other decision is the orchestrator's rewrite in place alone.
    Whether each sentence draws the line in the same place is the proofer's
    to read. #2032 moved the paragraphs to
    `skills/implement/decisions-after-the-frame.md`."""
    order = the_decisions()
    lead = "**A framer answers a decision only where it leaves a design choice open.**"
    assert lead in order, f"the rules on a decision no longer hold {lead!r}"
    answer = order[order.index(lead) :]
    answer = answer[: answer.index("**", len(lead))]
    missing = [
        f"{where}: {fact!r}"
        for where, text, fact in (
            ("the decisions", order, "a gap of the frame a builder filled"),
            (
                "the decisions",
                order,
                "a handover or a `chosen` row the build could not keep as stated",
            ),
            ("the decisions", order, BUILDERS_READING),
            # The test that sends a decision to a framer (H5).
            (
                "the framer's answer",
                answer,
                "more than one answer meets the words of the finding, the "
                "hand-back or the owner",
            ),
            (
                "the framer's answer",
                answer,
                "a result a person or another program sees, in the cases that "
                "fail, or in what a phase not yet built builds",
            ),
            ("the framer's answer", answer, "*Under agentic*"),
            ("the framer's answer", answer, UNIT_STOP),
            (
                "the framer's answer",
                answer,
                "Every other decision is the orchestrator's rewrite alone",
            ),
            (
                "the read of the named files",
                order,
                "or sends it to a framer where it leaves a design choice open",
            ),
            (
                "the builder's read of the range",
                flat(*IMPLEMENT),
                "or sends it to a framer where it leaves a design choice open",
            ),
        )
        if fact not in text
    ]
    assert not missing, (
        f"a gap or a handover is no longer written into the frame in place: {missing}"
    )


def test_the_orchestrator_hands_a_fold_to_a_framer_in_the_spawn_prompt():
    """#2065, design H1 and S4. The orchestrator gives a framer the decision
    in the spawn prompt, with its coordinates, and leaves no row uncommitted
    for it; the framer rewrites in place each statement its answer changes
    and names each by coordinate; a rejected decision stands as one row of
    *Judgments of the run* that corrects nothing. Shown red with each
    sentence deleted. Whether the paragraphs read that way is the proofer's
    to read. #2032 moved the paragraphs to
    `skills/implement/decisions-after-the-frame.md`."""
    order = the_decisions()
    lead = (
        "**The orchestrator hands a decision to a framer in the spawn prompt, "
        "and commits the fold before the next spawn or resume.**"
    )
    assert lead in order, f"the rules on a decision no longer hold {lead!r}"
    # The paragraph cites another by its bold lead, so it ends at the lead
    # of the paragraph after it.
    row = order[order.index(lead) :]
    row = row[: row.index("**A decision the framer rejects stands as its judgment")]
    fold = flat(*FOLD)
    missing = [
        f"{where}: {fact!r}"
        for where, text, fact in (
            (
                "the spawn prompt",
                row,
                "the orchestrator leaves no row uncommitted for it",
            ),
            (
                "the fold's commit",
                row,
                "commits the frame files the framer changed and its own rewrites "
                "in one commit",
            ),
            (
                "the framer's answer",
                fold,
                "Then rewrite in place, with `Edit`, each statement your answer "
                "changes in every section of every frame file",
            ),
            (
                "the framer's hand-back",
                fold,
                "Name in your hand-back each frame statement you rewrote, by "
                "coordinate",
            ),
            (
                "a rejected decision",
                order,
                "A rejected decision changes no frame statement, so its row "
                "corrects nothing.",
            ),
        )
        if fact not in text
    ]
    assert not missing, f"the fold no longer reads: {missing}"
    assert "correction row" not in fold, "the fold still names a correction row"


def test_the_batch_neither_asks_nor_writes_a_question_that_changes_nothing_built():
    """#1702, design *Scope* item 29, round 2's finding 1. The orchestrator's
    batch told it to write into `questions.md` an assumption whose answers
    change nothing built, which the framer's judging step gives to the
    build. The bullet cites that step. Round 3's finding 1, design *Scope*
    item 33: the bullet's last sentence then made the work wait where
    different answers mean different code, which the step's example gives
    the build, so the sentence names the step's class. Whether the bullet
    reads as the step does is the proofer's to read."""
    batch = flattened(
        section(
            read(*START_IMPL),
            "## Orchestrator: what needs a person is asked in one batch, before the first edit",
        )
    )
    # The sentences that wrote the assumption into the frame, and the test
    # of code the guide replaced, which made the work wait on the class the
    # step gives the build.
    for gone in (
        "Assume, in writing",
        "State the assumption in `questions.md`",
        "mean different code",
    ):
        assert gone not in batch, f"the batch still says {gone!r}"
    # The step that owns the class, the file the batch leaves it out of, and
    # the class the work waits on, in the step's words.
    # The judging step is step 5 of `skills/implement/framing.md` since #1772.
    for fact in (
        "`skills/implement/framing.md` *Order of work* step 5",
        "neither asks it nor writes it into `questions.md`",
        "different answers change what gets built",
    ):
        assert fact in batch, f"the batch no longer says {fact!r}"


def test_a_promise_a_file_states_is_run_by_a_case_that_reads_the_file_in_the_tree():
    """#1702, design *Scope* item 23, round 1's finding 10. One frame gave a
    promise that a file states something to a suite case, another to a
    spawned agent. The framer's paragraph, in `skills/implement/framing.md`
    since #1772, and the plan template say which run each kind of promise
    takes. Whether a frame's cells read that way is the proofer's to read."""
    rule = framing_rule(REAL_PATH_LEAD)
    for fact in (
        # The run of a promise that a file states something.
        "a case that reads that file in the tree and no copy of it",
        # The run of a promise of what a party or a program does.
        "the run starts that party or program",
    ):
        assert fact in rule, f"the framer's paragraph no longer says {fact!r}"
    phases = flattened(section(read(*PLAN_TEMPLATE), "## Phases"))
    for fact in ("a case reading that file in the tree", "a run that starts it"):
        assert fact in phases, f"the plan template's *Phases* no longer says {fact!r}"


def test_each_party_that_writes_or_reads_the_row_of_a_later_acts_promise_says_so():
    """#1830, design *Scope* items 2 to 7, plan *Alternatives considered*
    row 11. The inspector's step clears the open row of a promise that a
    later act first applies only where the framer wrote the cell (H1) and
    the builder the row (H2), and each text of the party that writes, reads
    or closes that row had named the orchestrator or a person as its only
    answerer. Whether each sentence holds H1 and H2 is the proofer's to
    read."""
    rule = framing_rule(REAL_PATH_LEAD)
    for fact in (
        "a later act first applies",
        "runs only after the pull request merges",
    ):
        assert fact in rule, f"the framer's paragraph no longer says {fact!r}"
    phases = flattened(section(read(*PLAN_TEMPLATE), "## Phases"))
    assert "a later act first applies" in phases, phases
    for path, fact in (
        (("agents", "crafter.md"), "run the cell gives to a later act"),
        (FIX_PASS_PROCEDURE, "run the cell gives to a later act"),
        (SKILL, "the cell gives the run to a later act"),
        (BEFORE_PREFLIGHT, "cell gives its run to a later act"),
    ):
        assert fact in flattened(read(*path)), f"{path} no longer says {fact!r}"


def test_the_order_leaves_a_later_acts_row_open_for_the_party_the_cell_names():
    """#1879, design *Scope* items 1 and 2. Step 2 of the order named the
    settling session as the party a later act's row stays open for, and a
    spawn prompt drawn from it wrote that party where the cell named
    another. Step 2 says the row names the act and the party the cell names,
    as `skills/code-review/SKILL.md` *A promise is read four ways* does.
    The sentence stands in `skills/implement/before-the-preflight.md` since
    #2032."""
    order = flattened(read(*BEFORE_PREFLIGHT))
    step = order[order.index("has no run here:") :]
    step = step[: step.index("A fix that a")]
    for fact in (
        "stays open naming the act and the party the cell names",
        "`skills/code-review/SKILL.md` *A promise is read four ways*",
    ):
        assert fact in step, f"the runs on the real path no longer say {fact!r}"
    assert "settling session" not in step, step


def test_the_framer_writes_a_persons_row_for_a_run_no_machine_of_the_run_has():
    """#1702, design *Scope* item 30, round 2's finding 4. The order holds a
    run whose platform the orchestrator's machine lacks too as a person's
    row of `frame/questions.md`, and the inspector lets such a row stand
    open, beside the row of a promise that a later act first applies
    (#1830). No sentence had the framer write it, and the file set's
    values left a framer to write it as a measurement's row. The framer's
    paragraph writes the row, and the value names the run. Round 3's
    finding 3, design *Scope* item 35: the value named the run and left out
    the act that leaves the machine, which `docs/running/the-run.md` *The
    run* gives the same value, so the value names that act and cites the
    section. Whether the framer's environment stands for the orchestrator's
    machine is the proofer's to read. The paragraph stands in
    `skills/implement/framing.md` since #1772."""
    rule = framing_rule(REAL_PATH_LEAD)
    for fact in (
        # The file and the value of the row the framer writes.
        "a row of `frame/questions.md` that `a person` answers",
        # The platform the run needs, which the framer judges in its own
        # environment.
        "your own environment lacks too",
    ):
        assert fact in rule, f"the framer's paragraph no longer says {fact!r}"
    values = flattened(section(read(*IMPLEMENT), "### 3. The SDD file set"))
    person = values[values.index("**a person**") : values.index("**a measurement**")]
    # The value's own sentence, without the sentence after it on a row under
    # `Automation`, which cites `docs/running/the-run.md` *The run* too.
    person = person[: person.index("Where the work item's `Automation` row")]
    # The run and the act the value names beside a product decision and an
    # accountable value, and the section that gives each row.
    for fact in (
        "a run on the real path",
        RUNS,
        "an act that leaves the machine",
        "`docs/running/the-run.md` *The run*",
    ):
        assert fact in person, f"the value `a person` no longer names {fact!r}"


def test_a_handoff_file_is_written_only_to_move_the_work():
    """S9 of #945. Where a work item stands is in the records it already
    has, so a `handoff.md` lives only as long as a move between sessions.
    When it is written and deleted is the proofer's to read."""
    order = the_order()
    for said in (
        # The file the orchestrator writes to move the work.
        "`handoff.md`",
        # The records a work item's standing is read from.
        "`plan.md`",
        "`gaps.md`",
    ):
        assert said in order, f"the order no longer says {said!r}"


def test_a_recurring_problem_gets_a_prevention_home():
    """S9 of #945. A problem met twice in one run gets the place that
    prevents it before the next spawn or resume, and the issue records
    where. Where
    the home goes is the proofer's to read."""
    order = the_order()
    for said in (
        # The paragraph's lead, which the fold paragraph of the same section
        # cites in italics.
        "A problem that recurs within a run gets a prevention home at once",
        # #1442, Scope item 2: the home is a decision; #2065 has the
        # orchestrator write it into the frame in place. The paragraph it
        # cites.
        "*A decision made after the frame is committed is written into the "
        "frame in place*",
    ):
        assert said in order, f"the order no longer says {said!r}"


def sentences(text):
    """`text`, flattened, cut after each full stop: the unit a pinned
    relation has to stand in together."""
    return re.split(r"(?<=\.)\s+", text)


@pytest.mark.rule("rounds-end-with-verifying-round")
def test_a_close_that_does_not_hold_reopens_it():
    """S9 and S26 of work item 1791933022, and #1476. A verifying round
    answers each closed finding on one of three line keywords, `confirms:`,
    `regression:` and `reopens:`, which `lib/fields.py` spells and the
    chain check reads. `skills/code-review/SKILL.md` defines them, so it
    names the first two in one sentence, and the other three carriers owe
    no such sentence. Any sentence of the four that names the first two
    names the third in it too, so no carrier hands the proofer a channel
    with a keyword missing. When a close reopens, and how the rounds end, are
    the proofer's to read."""

    def both(carrier):
        return [
            s for s in sentences(flat(*carrier)) if confirms in s and regression in s
        ]

    # The three line keywords `lib/fields.py` spells, which the proofer
    # writes and the chain check reads.
    confirms, regression, reopens = LINE_KEYWORDS
    assert both(SKILL), f"{'/'.join(SKILL)} names the channel nowhere"
    for carrier in (RECORD, PROOFER, SKILL, ORCH):
        for s in both(carrier):
            # The third line keyword of the same channel, which the proofer
            # writes and the chain check reads.
            assert reopens in s, (
                f"{'/'.join(carrier)} names the channel by {confirms} and "
                f"{regression} alone: {s}"
            )


JUDGMENTS = "`frame/plan.md` *Judgments of the run*"


def test_the_orchestrators_run_judgments_are_rows_of_the_plan():
    """#1167, *Scope* item 11. The cap, the second regression on one unit
    and a decision folded after the frame are judgments the orchestrator
    weighs, and each goes to one row of the plan's table, which the
    settle's dry run reads. Each place the orchestrator acts from cites
    that table, and the citation is what this reads; the signals the cap
    names are the proofer's to read. This reads the two skill files the
    orchestrator acts from, not `docs/running/the-run.md` *The run*."""
    run = flattened(
        opening_of(
            read(*ROUNDS), "## Orchestrator: the rounds end with a verifying round"
        )
    )
    regression = flattened(section(read(*ROUNDS), REGRESSION))
    # The citation the orchestrator resolves to write a judgment at the cap.
    assert JUDGMENTS in run, run
    row = regression[
        regression.index("| the unit already had a regression") : regression.index(
            "The framer's route:"
        )
    ]
    # The citation the orchestrator resolves to write a second regression's
    # route.
    assert JUDGMENTS in row, row
    # The citation the orchestrator resolves to write a decision folded into
    # the frame.
    assert JUDGMENTS in the_order(), "a folded decision's grounds have no home"


# --- #1743 and #1771: `pr.md` is written after the rounds, and the frame's two
# sections reach the body by copy ---------------------------------------------

README = ("README.md",)
README_KO = ("README.ko.md",)
RECORDS_README = ("agentory", "README.md")
RECORDS_README_TEMPLATE = ("templates", "setup", "agentory-README.md")
VERIFY_ORCH = ("skills", "verify", "orchestration.md")
THE_ORDER = (
    "`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*"
)
THE_REVIEW_CHAIN_CONDITION = "where the work runs through the review chain"


def paragraph(parts, lead):
    """The one paragraph of the file at PARTS that opens with LEAD, flattened."""
    found = [
        p
        for p in (flattened(p) for p in read(*parts).split("\n\n"))
        if p.startswith(lead)
    ]
    assert len(found) == 1, (
        f"{'/'.join(parts)} holds {len(found)} paragraphs opening {lead!r}"
    )
    return found[0]


def pr_md_owner():
    """The owner's paragraph of what `pr.md` holds, flattened, with the list
    that stands under it in the file, cut from `ORCH` in #2032."""
    text = read(*PR_FIRST_PART)
    lead = "**The pull request body's first part is the work item's `pr.md`"
    start = text.index(lead)
    return flattened(text[start : text.index("\n\n**Where `config.json`", start)])


def test_a_changed_quote_is_named_by_agentic_replace():
    """#2119, design A14. The orchestrator rewrites a quote whose source
    changed, which `agentic replace` names after the edit of the source."""
    text = flattened(read(*PR_FIRST_PART))
    fact = "`agentic replace` names it after the edit of its source"
    assert fact in text


def test_the_policy_states_what_agentic_replace_does_and_that_it_gates_nothing():
    """#2119, design A15. *The checks* holds the command's row, with what it
    reads and refuses and that it gates nothing, and the section's `check:`
    line names the command's cases."""
    checks = section(read("docs", "running", "what-a-script-gates.md"), "## The checks")
    row = [
        line for line in checks.split("\n") if line.startswith("| `agentic replace` (")
    ]
    assert len(row) == 1, row
    for fact in (
        "`skills/implement/scripts/record_replace.py`",
        "`lib/stale_copies.py`",
        "does not stand in the record at one place",
        "writing nothing",
        "gates nothing",
    ):
        assert fact in row[0], fact
    held = [line for line in checks.split("\n") if line.startswith("check:")]
    assert any("tests/skills/test_record_replace.py" in line for line in held), held


def test_the_owner_lists_the_lines_pr_md_holds_and_no_other_quote():
    """S10 of #1743, `frame/design.md` H2. `pr.md` holds six kinds of line,
    and the owner lists each: the `Closes` and `Part of` lines, the two
    quote lines of the title's prefix judgment, the question and default of
    each `a person` row, the framer's judgment left standing, the
    sentence of `routing.md` that says the two language keys are a default,
    and the attribution line. It says `pr.md` holds no other quote, and that
    `agentic pr-body` copies the two frame sections, so no quote of them
    stands in `pr.md`. Whether each line of the list is what the quote
    rule meant is the inspector's to read."""
    owner = pr_md_owner()
    for fact in (
        "`Closes`",
        "`Part of`",
        "`frame/plan.md` *Judgments of the run*",
        "`Judgment` cell",
        "`Grounds` cell",
        "`frame/questions.md`",
        "`Who can answer`",
        "`a person`",
        "`Question` cell",
        "`Default until answered`",
        "`Status` cell",
        "`frame/grounding.md` `## Alternatives dropped`",
        "`Approach` cell",
        "`Why dropped` cell",
        "`routing.md` *Why this way*",
        "the attribution line",
        "no other quote",
        "`## Removes` of `frame/design.md`",
        "*Operational impact* of `frame/plan.md`",
        "`agentic pr-body`",
    ):
        assert fact in owner, f"the owner of what `pr.md` holds lost {fact!r}"
    # Each line the list gives is a line of the rule: a quote "of the work
    # item's records" is the free choice the list replaced.
    assert "quotes of the work item's records" not in owner, (
        "the owner still lets `pr.md` quote any record"
    )
    assert "What the owner must see before the fold is quoted from the record" not in (
        owner
    ), "the owner still orders a quote of whatever the owner must see"


def test_the_owner_cites_the_order_for_the_moment_and_names_no_reader():
    """S10 and S13 of #1743, S22 of #1888. The owner of what `pr.md` holds
    states neither the moment nor a round that reads the file: it cites step
    2 of the order for the moment, which is once `inspection.md` reading
    `cleared` is committed, and says no round and no inspection reads
    `pr.md` or `pr.<lang>.md`. Where `Destination` reads `stop before the
    pull request`, it has the orchestrator write and commit `pr.md` after the
    verdict as for a pull request, and read a person's row in
    `frame/questions.md` on the branch. The paragraph on `pr.<lang>.md` names
    no reader and carries no sentence of a round that reads it."""
    owner = pr_md_owner()
    assert THE_ORDER in owner, "the owner no longer cites the order for the moment"
    assert "before it spawns the first round" not in owner, (
        "the owner still gives the moment as before the first round"
    )
    assert "Every round reads `pr.md`" not in owner, (
        "the owner still has every round read `pr.md`"
    )
    assert "No review round reads `pr.md` or `pr.<lang>.md`" in owner, (
        "the owner no longer says no round reads the two files"
    )
    assert "the inspector reads" not in owner, (
        "the owner still names the inspector as their reader"
    )
    for fact in (
        "no inspection reads either",
        "once `inspection.md` reading `cleared` is committed",
        "Where `routing.md`'s `Destination` row reads `stop before the pull "
        "request`, the orchestrator writes and commits `pr.md` after the "
        "verdict as for a pull request, and a person's row is read in "
        "`frame/questions.md` on the branch handed back",
    ):
        assert fact in owner, f"the owner of what `pr.md` holds lost {fact!r}"
    language = paragraph(
        PR_FIRST_PART, "**Where `config.json`'s `Commit and pull request"
    )
    assert "every round reads it whole" not in language, (
        "the paragraph on `pr.<lang>.md` still has every round read it"
    )
    assert "the inspector reads it" not in language, (
        "the paragraph on `pr.<lang>.md` still names the inspector as its reader"
    )
    owed = paragraph(
        DISPATCH, "**A commit after the newest broad run that changes only"
    )
    assert "owes the inspector again and then the body's write" in owed, (
        "the paragraph on a commit after the newest broad run no longer has a "
        "record outside the closing records owe the inspector, then the body"
    )
    assert (
        "No run of `agentic pr-body` on a body file comes before that inspection"
        in (owed)
    ), "the paragraph still lets a body file be written before that inspection"
    fold = paragraph(
        PR_FIRST_PART, "**Where a fix pass or a fold changes a sentence that"
    )
    assert "before it spawns the next round" not in fold, (
        "the paragraph on a changed rendering still gives a round as the next act"
    )
    assert "round finding located in" not in fold, (
        "the paragraph on a changed rendering still holds a round finding in `pr.md`"
    )
    assert "before it runs `agentic pr-body` again" in fold, (
        "the paragraph on a changed rendering no longer says when the rewrite is made"
    )


def test_the_order_writes_the_prefix_row_before_the_preflight_and_pr_md_after_the_verdict():
    """S11 and S12 of #1743, `frame/design.md` H3, and S20 of #1888. Step 2
    of the order puts the prefix row of `frame/plan.md` *Judgments of the
    run* after the last round leaves no finding open, after the
    orchestrator's runs on the real path and the drain, and before
    `agentic gate --preflight`, for every work item whichever route it takes
    and whichever rung it stands on; where no round runs, the runs come once
    the build's last phase has closed. Then come `agentic pr-body <item>
    --records` on the working tree, the commit of the records, the preflight
    at that commit (#1938), the record and the inspector with no
    body file, started together (#1925), and,
    once `inspection.md` reading `cleared` is committed, `pr.md`, the run of
    `agentic pr-body` and the open pull request. No sentence gives `pr.md` a
    place before the preflight. Whether the sentences say who writes and who
    commits is the proofer's to read."""
    order = the_order()
    rounds = order.index("The proofer's rounds follow")
    preflight = order.index("`agentic gate --preflight`")
    real_path = order.index(RUNS)
    drain_cite = (
        "`skills/implement/before-the-preflight.md` *Orchestrator: drain the rows "
        "before the broad run, and keep the records*"
    )
    prefix_row = "the prefix row of `frame/plan.md` *Judgments of the run*"
    for fact in (drain_cite, prefix_row):
        assert fact in order, f"the order no longer names {fact!r}"
    drain = order.index(drain_cite)
    prefix = order.index(prefix_row)
    assert rounds < real_path < drain < prefix < preflight, (
        "the order no longer places the prefix row after the runs on the real "
        "path and the drain, and before `agentic gate --preflight`"
    )
    records = order.index("`agentic pr-body <item> --records`")
    inspector = order.index(
        "starts `agentic gate --record` and spawns the inspector at the same "
        "commit, with no body file in its spawn"
    )
    cleared = order.index("Once `inspection.md` reading `cleared` is committed")
    written = order.index("`pr.md`, the pull request body's first part", cleared)
    body = order.index("runs `agentic pr-body` to write the pull request body", written)
    opens = order.index("the pull request opens", body)
    assert records < preflight < inspector < cleared < written < body < opens, (
        "the order no longer runs the records' check, then the preflight, then "
        "the inspector, then writes `pr.md` and the body once the inspection is "
        "cleared"
    )
    assert "`pr.md`" not in order[:cleared].split("The orchestrator then drains")[1], (
        "the order still gives `pr.md` a place before the verdict"
    )
    for gone in (
        "before the first round",
        "once `pr.md` is committed",
        "commits them before `agentic gate --preflight`",
        "which the orchestrator runs to write the pull request body from `pr.md`",
    ):
        assert gone not in order, f"the order still holds {gone!r}"
    assert "once the build's last phase has closed where" in order, (
        "the order no longer gives the build's last phase as the no-round moment"
    )
    assert (
        "whichever rung of `skills/implement/start-of-a-run.md` *Orchestrator: "
        "when a work item is required*" in order
    ), "the order no longer writes the prefix row on either rung"
    # The step that sends the body's `Closes` line does not condition the
    # writer on the route.
    assert THE_REVIEW_CHAIN_CONDITION not in order, (
        "step 3 of the order still conditions `pr.md` on the review chain"
    )


def test_each_text_that_names_who_writes_pr_md_names_the_orchestrator_with_no_condition():
    """S13 of #1743. Every work item with a directory has a `pr.md`, so a text
    that names its writer or its moment names the orchestrator with no
    condition on the route and cites the owner of the moment, step 2 of the
    order. The case reads each text of `frame/design.md` *Scope* item 6 that
    an agent reads."""
    row = next(
        flattened(line)
        for line in read(*IMPLEMENT).splitlines()
        if line.startswith("| `pr.md` |")
    )
    assert THE_REVIEW_CHAIN_CONDITION not in row, (
        "the `pr.md` row of the file set still conditions its writer on the route"
    )
    assert THE_ORDER in row, "the `pr.md` row no longer cites the order for its moment"
    assert "before the first round" not in row, (
        "the `pr.md` row still gives the first round as its moment"
    )

    body = paragraph(CONVENTION, "**A work item has a body in two parts")
    assert THE_ORDER in body, "the convention no longer cites the order for the moment"
    assert "before the first round" not in body, (
        "the convention still gives the first round as `pr.md`'s moment"
    )
    convention = flat(*CONVENTION)
    assert "A work item routed through the review chain has a body" not in convention, (
        "the convention still limits the body of two parts to the review chain"
    )
    assert "`pr.md` states a round's fact only as a quote" not in convention, (
        "the convention still has `pr.md` state a round's fact"
    )
    why = convention[convention.index("**Why there**") :]
    assert "so every round reads it" not in why[:400], (
        "the convention still has every round read `pr.<lang>.md`"
    )
    assert "the inspector reads it" not in why[:400], (
        "the convention still has the inspector read `pr.<lang>.md`"
    )

    config = flat(*CONFIG_TEMPLATE)
    assert "In the body of a pull request routed through the review chain" not in (
        config
    ), "the language template still limits the key's reach to the review chain"
    assert "In the body of a work item's pull request" in config

    outside = flat(*OUTSIDE_THE_REVIEW)
    assert "리뷰 체인을 거친 작업 항목의 PR 본문은 두 부분" not in outside, (
        "the writing style still limits the body of two parts to the review chain"
    )
    assert "리뷰 체인을 거치지 않은 PR 본문에 적용된다" not in outside, (
        "the writing style still tells the two kinds of body apart by the chain"
    )
    assert "`## Removes`" in outside and "`## Operational impact`" in outside, (
        "the writing style no longer lists the two sections the copy holds"
    )

    for parts in (RECORDS_README, RECORDS_README_TEMPLATE):
        assert "read by every round" not in flat(*parts), (
            f"{'/'.join(parts)} still has every round read `pr.md`"
        )
    assert "whose first part every round reads" not in flat(*VERIFY_ORCH), (
        "the verify orchestration still has every round read the body's first part"
    )


def test_the_proofer_names_neither_pr_md_nor_its_rendering_and_reads_the_frames_two_sections():
    """S14 of #1743. No round reads `pr.md` or `pr.<lang>.md`, so neither
    file stands in `agents/proofer.md`. The round reads `## Removes` of
    `frame/design.md` and *Operational impact* of `frame/plan.md`, which the
    body copies, also against what the repository's contribution guide and
    its pull request template ask of a pull request. The row promises what
    the file states: no run starts a proofer under it."""
    text = flat(*PROOFER)
    for name in ("`pr.md`", "`pr.<lang>.md`"):
        assert name not in text, f"`agents/proofer.md` still names {name}"
    rule = paragraph(
        PROOFER, "**A round reads the records a later step acts on, for what"
    )
    item = next(
        part
        for part in read(*PROOFER).split("\n- ")
        if part.startswith("of `frame/design.md`, *Scope*")
    )
    item = flattened(item)
    for fact in (
        "`## Removes`",
        "*Operational impact*",
        "also against what the repository's contribution guide and its pull "
        "request template ask of a pull request",
    ):
        assert fact in item, f"the proofer's list item lost {fact!r}"
    assert "A line of `pr.<lang>.md`" not in rule, (
        "the proofer still holds a finding on a rendering of `pr.<lang>.md`"
    )


def test_the_frames_two_sections_are_where_a_pull_requests_answers_stand():
    """#1743, `frame/design.md` *Scope* item 8. The plan template's
    *Operational impact* placeholder asks for what the repository's
    contribution guide and its pull request template ask a pull request to
    state, and says `agentic pr-body` copies the section whole into the body.
    `CONTRIBUTING.md` says the failure direction, the prompt budget, the
    platforms not tested and what the gate reads stand in
    `frame/plan.md` *Operational impact*, what the change removes in
    `frame/design.md` `## Removes`, and that `agentic pr-body` copies both;
    and, for a contribution that writes no frame, that its own pull request
    body states them (S17, round 1's finding 1)."""
    template = section(read(*PLAN_TEMPLATE), "## Operational impact")
    template = flattened(template)
    assert "`agentic pr-body` copies the section whole into the body" in template
    assert "pull request template" in template
    gate = flattened(
        section(read(*CONTRIBUTING), "## What a change to a gate must carry")
    )
    for fact in (
        "`frame/plan.md` *Operational impact*",
        "`frame/design.md` `## Removes`",
        "`agentic pr-body` copies",
    ):
        assert fact in gate, (
            f"`CONTRIBUTING.md` *What a change to a gate must carry* lost {fact!r}"
        )
    # S17 of #1743: the second home. A contribution writes no frame, so the
    # guide tells it to state the answers in its body in its own words, in
    # the closing sentence and in the bullet on what a change removes.
    for fact in (
        "A contribution writes no frame",
        "so its pull request body states the answers itself",
        "by that copy or in the contribution's own words",
        "A contribution with no frame lists it in the pull request body",
    ):
        assert fact in gate, (
            f"`CONTRIBUTING.md` no longer says where a contribution with no "
            f"frame answers: {fact!r} is gone"
        )
    assert "answered in those two sections or they are not answered" not in gate, (
        "`CONTRIBUTING.md` makes the frame the one home of the answers"
    )


def test_the_readmes_do_not_have_the_proofer_read_pr_md():
    """#1743, `frame/design.md` *Scope* item 6. The records the proofer reads
    whole no longer include `pr.md`, in the English and in the Korean
    README."""
    assert "`changelog.md` and `pr.md` among them" not in flat(*README)
    assert "`changelog.md`, `pr.md` 등" not in flat(*README_KO)
    assert "본문은 `pr.md`, 기록의 원문, 작업 항목이" in flat(*README_KO)


# --- #2120: three facts stated in two ways, and the agents' models -----------

HELD_BYTE = (
    "`skills/core/SKILL.md` *A document is cut by who opens it and at which "
    "step, so a party opens only what its step needs*"
)
AGENT_SET = ("docs", "running", "the-agent-set.md")
THE_AGENT_SET_SECTION = (
    "`docs/running/the-agent-set.md` *One contract every agent receives, and "
    "one definition each*"
)
MODELS_LEAD = "**Each agent's model is stated here.**"
MODEL_NAME = re.compile(r"\b(Opus|Sonnet|Fable)\b")


def paragraph_holding(parts, words):
    """The one paragraph of the file at PARTS that holds WORDS, flattened."""
    found = [
        flat_p
        for flat_p in (flattened(p) for p in re.split(r"\n\s*\n", read(*parts)))
        if words in flat_p
    ]
    assert len(found) == 1, (parts, words, len(found))
    return found[0]


def test_what_a_held_byte_costs_is_the_cores_statement():
    """#2120 S1. The core says every spawn pays for each byte it holds on each
    later model call, and each other place that argues from the fact cites
    that paragraph."""
    core = paragraph_holding(
        ("skills", "core", "SKILL.md"), "**A document is cut by who opens it"
    )
    assert (
        "Every spawn pays for each byte its context holds on each later model call."
        in core
    )
    citing = (
        (CONTRACT, "A command's output stays in your context"),
        (AGENT_SET, "**A spawn's payload is measurable"),
        (AGENT_SET, "**A section marked for one role"),
        (AGENT_SET, "**Every agent prints a search over more than one file"),
        (("docs", "running", "measuring-a-run.md"), "**A work item's reading"),
        (("docs", "running", "measuring-a-run.md"), "**A segment's reading"),
        (ORCH, "**Where a crafter builds, each phase"),
        (RECORD, "**A request's run starts"),
        (("skills", "verify", "SKILL.md"), "No call reads the run's output"),
    )
    for parts, words in citing:
        paragraph = paragraph_holding(parts, words)
        assert HELD_BYTE in paragraph, (parts, words, "does not cite the core")


@pytest.mark.rule("rounds-end-with-verifying-round")
def test_the_rounds_end_and_the_run_end_are_two_statements():
    """#2120 S2. The rule of *The run* is about the rounds, and it cites the
    measurement's paragraph, which states where the run ends."""
    rule = paragraph_holding(RECORD, "**The rounds end with a verifying round.**")
    assert rule.startswith("**The rounds end with a verifying round.**"), rule
    assert (
        "`skills/verify/orchestration.md` *Measure the run, and feed the flow "
        "log*, in the paragraph opening **The run ends when the work item's last "
        "segment has handed back**"
    ) in rule
    end = paragraph_holding(
        ("skills", "verify", "orchestration.md"),
        "**The run ends when the work item's last segment has handed back**",
    )
    assert "the inspector's where one runs" in end


def test_each_agents_model_is_stated_in_the_agent_set():
    """#2120 S4. One paragraph states each agent's model and its exception; the
    inspector's paragraph and the parties tables state no model."""
    models = paragraph_holding(AGENT_SET, MODELS_LEAD)
    for fact in (
        "The framer runs on Opus at the least.",
        "It runs on Fable only where the person said yes to that in the run's batch",
        "The crafter runs on Sonnet.",
        "It runs on Opus only where a phase leaves real judgment to the builder",
        "The proofer and the inspector run on Opus.",
        "A definition's `model:` field sets its agent's model.",
        "The spawn's `model` argument sets the model where the definition holds "
        "no such field, and takes precedence over the field where it holds one.",
        "`agents/inspector.md`, holds `model: opus`.",
    ):
        assert fact in models, fact
    audit = paragraph_holding(AGENT_SET, "**The last party audits the others")
    assert not MODEL_NAME.search(audit), audit
    for readme in ("README.md", "README.ko.md"):
        rows = [
            line
            for line in read(readme).splitlines()
            if line.startswith(("| **framer**", "| **crafter**"))
            or line.startswith(("| **proofer**", "| **inspector**"))
        ]
        assert len(rows) == 4, (readme, rows)
        assert not [r for r in rows if MODEL_NAME.search(r)], readme


def test_the_orchestrator_cites_the_models_at_the_spawn_and_at_the_batch():
    """#2120 S5. The two places the orchestrator acts on the models cite the
    agent set's paragraph, and neither names a model."""
    lead = MODELS_LEAD.replace(".**", "**")
    for home, words in (
        (
            ORCH_IMPL,
            "**Each spawn runs on the model the agent set states for its agent**",
        ),
        (START_IMPL, "**Collect what needs a person before the first edit"),
    ):
        paragraph = paragraph_holding(home, words)
        assert THE_AGENT_SET_SECTION in paragraph, (words, paragraph)
        assert lead in paragraph, (words, paragraph)
        assert not MODEL_NAME.search(paragraph), (words, paragraph)
