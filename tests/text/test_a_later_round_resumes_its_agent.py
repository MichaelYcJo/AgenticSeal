"""A verifying round, an inspection after the work item's first and a fix
pass each resume one agent, and the texts that start those acts and the
parties that are resumed say so (#2082). No context threshold and no read
of the agent's context stands before the resume (#2117).

The cases hold the sentences in the files the tree holds. Whether the
orchestrator resumes is no text's to show. Each was seen red with its
sentence deleted or with the removed sentence back.
"""

import re

from conftest import flat, flattened, read, section
from test_review_axes import led

# No TARGET: its cases hold sentences of the review skill's orchestrator half, the pull request gate, the proofer's and the inspector's definitions and two cost statements.

ORCH = "skills/code-review/orchestration.md"
# The rounds, cut from `ORCH` in #2155.
ROUNDS = "skills/code-review/the-rounds.md"
GATE = "skills/code-review/preflight.md"
AFTER = "skills/code-review/after-the-inspection.md"
ROUTE = "skills/implement/agentic-route.md"
PROOFER = "agents/proofer.md"
INSPECTOR = "agents/inspector.md"
LATER = "skills/code-review/later-inspection.md"
MEASURING = "docs/running/measuring-a-run.md"
MERGE = "skills/code-review/merge-of-the-base.md"
RULE = "A verifying round and an inspection after the work item's first each resume one agent"


def test_the_rule_names_who_is_resumed():
    """S1: the proofer that wrote the record the round answers, and the
    inspector that ran last for the work item, each of the work item."""
    rule = led(ORCH, RULE)
    for fact in (
        "resumes the proofer that wrote the round record the round answers",
        "resumes the inspector that ran last for the work item",
        "two work items run side by side resume none of each other's",
    ):
        assert fact in rule, f"{ORCH} *{RULE}* lost {fact!r}"


def test_no_context_threshold_stands_before_a_resume():
    """#2117: the paragraphs that say who is resumed state no threshold and no
    read of an agent's context, and the cost document says its largest
    context gates nothing. The ban stops at those paragraphs, so a threshold
    on a crafter's context within one phase can be written above them."""
    section_text = flattened(
        section(
            read(ORCH),
            "## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer",
        )
    )
    resume = section_text[
        section_text.index("**A fix pass resumes the implementer") : section_text.index(
            "**Every close block the orchestrator writes"
        )
    ]
    for gone in (
        "threshold",
        "agentic cost --segments",
        "largest context",
        "per-turn context",
    ):
        assert gone not in resume, f"{ORCH}: the resume waits on {gone!r} again"
    # A token count in digits, by its form: the removed number written here
    # would be a line the search for it prints.
    count = re.search(r"\d{1,3}(?:,\d{3})+|\d{5,}", resume)
    assert count is None, f"{ORCH}: the resume waits on the count {count[0]} again"
    measuring = flat(MEASURING)
    assert "It is measured, and it gates nothing: no resume waits on it." in measuring
    assert "reads it before it resumes" not in measuring


def test_the_rule_names_each_fresh_spawn():
    """S2: a finding round, an agent the harness cannot resume, an act after
    the cost reading is posted, and a new phase."""
    rule = led(ORCH, RULE)
    for fact in (
        "A finding round is a fresh proofer: the work item's first round, and the first round that reviews a new design",
        "An agent the harness can no longer resume, on a new day or another machine",
        "A fix pass, a verifying round or an inspection after the work item's cost reading has been posted",
        "A new phase stays a fresh crafter",
    ):
        assert fact in rule, f"{ORCH} *{RULE}* lost {fact!r}"
    # The fix pass's own paragraph names the same case, so the two give one
    # answer for a fix pass after the cost reading is posted.
    fix_pass = flattened(
        section(
            read(ORCH),
            "## Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer",
        )
    )
    assert "and where the work item's cost reading has been posted" in fix_pass, (
        f"{ORCH}: the fix pass's fresh spawns leave out the posted cost reading"
    )


def test_the_steps_that_start_the_acts_cite_the_rule():
    """S3: the verifying round's spawn sentence and the inspector's
    preflight paragraph cite the rule's paragraph."""
    cite = f"the paragraph opening **{RULE}**"
    ending = flattened(
        section(read(ROUNDS), "## Orchestrator: the rounds end with a verifying round")
    )
    assert cite in ending, f"{ROUNDS}: the verifying round's spawn cites no rule"
    spawn = led(GATE, "Every spawn of the inspector follows the preflight")
    assert "the paragraph opening **A verifying round and an inspection**" in spawn, (
        f"{GATE}: the inspector's spawns cite no rule"
    )
    assert "`skills/code-review/merge-of-the-base.md`" in spawn


def test_the_resumed_proofer_reads_what_the_range_changed():
    """S4: the order of its reading, the clone of the new round, the
    diff of the records since its last target, the closed findings' runs,
    no file reopened, no verdict carried, every verdict reached again."""
    rule = led(PROOFER, "A proofer resumed for a verifying round")
    for fact in (
        "in the new round's scratch directory",
        "the record of the round before, then the issue, then the fix diff with the code it calls",
        "git diff <your last target>..<target> -- agentory/threads/<item>/",
        "Run again the `evidence: executed` line of each closed finding",
        "Open again no file of the plugin that your context holds",
        "*Earlier rounds carry coordinates, never verdicts*",
        "no verdict of it stands",
        "Reach each verdict again at the new target",
        "judge each record sentence your context holds against the fix diff",
    ):
        assert fact in rule, f"{PROOFER} lost {fact!r}"


def test_the_resumed_inspector_takes_its_context_as_a_place_to_look():
    """S5: it reads what the re-run rule gives, and no row of its earlier
    audit is a result at HEAD."""
    text = flat(LATER)
    for fact in (
        "An inspector resumed for a re-run reads what this rule gives, as one spawned fresh does",
        "no row of it is a result at HEAD",
        "each read and each run this rule gives is taken again at HEAD",
        "a claim of the earlier audit that this rule does not reach stands as it stands for an inspector spawned fresh",
    ):
        assert fact in text, f"{LATER} lost {fact!r}"


def test_the_cost_statements_name_the_proofer_that_runs_the_round():
    """S6: a verifying round run by a fresh proofer runs close to a finding
    round, in both sentences."""
    target = flat(ROUNDS)
    assert "a verifying round run by a fresh proofer pays the frame" in target
    assert (
        "so it runs close to a finding round, and one run by a resumed proofer pays its held context instead"
        in target
    )
    assert (
        "a verifying round run by a fresh proofer costs close to a finding round"
        in flat(ROUTE)
    )


def test_each_sentence_that_starts_a_later_round_starts_it_by_the_rule():
    """The five sentences that ordered a verifying round with "spawn" now
    start it, and cite the rule where no paragraph that cites it stands on
    the path: the gate's repair of a record the core gives to a round, the
    merge of the base, the weighing of a small change and the review whose
    HEAD moved. Seen red with each sentence put back."""
    for path, fact in (
        (
            AFTER,
            "start a verifying round on its diff, as the paragraph opening **A verifying round and an inspection** of `skills/code-review/orchestration.md` gives",
        ),
        (
            GATE,
            "start the verifying round it owes, as `skills/code-review/the-rounds.md`",
        ),
    ):
        assert fact in flat(path), f"{path} lost {fact!r}"
    merge = flat(MERGE)
    assert (
        "It starts a verifying round on the resolution, as the paragraph opening **A verifying round and an inspection** of `skills/code-review/orchestration.md` gives"
        in merge
    ), f"{MERGE} lost the citation at the verifying round's start"
    rounds = flat(ROUNDS)
    for fact in (
        "where either fails, it starts the verifying round as above",
        "it starts the round again on the new HEAD, as the paragraph opening **A verifying round and an inspection after the work item's first each resume one agent** of `skills/code-review/orchestration.md` gives",
    ):
        assert fact in rounds, f"{ROUNDS} lost {fact!r}"


def test_the_word_spawn_of_another_text_means_the_rule():
    """Round 2 and phase 2: where a text names the start of a verifying
    round, a fix pass or a later inspection a spawn, the policy root's
    sentence of the run says the start is a resume or a fresh spawn as the
    rule's paragraph gives, once, and the rule's paragraph cites it. And the
    fold's return to a fix pass names the paragraph that gives a fresh
    spawn. Seen red with each sentence put back."""
    rule = led(ORCH, RULE)
    assert "is `docs/running/the-run.md` *The run*'s" in rule, (
        f"{ORCH} *{RULE}* does not cite the policy root for the word spawn"
    )
    assert "that start is a resume or a fresh spawn as this paragraph" not in rule
    assert (
        "and neither calls it fresh nor sets it against a resume, means the start that `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gives it"
        in flat("docs/running/the-run.md")
    ), "docs/running/the-run.md *The run* lost the meaning of the word spawn"
    orch = flat(ORCH)
    assert (
        "spawns it fresh where the paragraph opening **A fix pass takes a fresh spawn** above gives a fresh spawn"
        in orch
    )
    # The inspector's description no longer says it is spawned once.
    description = flat(INSPECTOR)
    assert "Spawn for the work item's first inspection" in description
    assert "Spawn once per work item" not in description


def test_the_segments_row_counts_the_rows_of_the_cost_command():
    """Phase 2: a resumed agent writes one transcript and hands back once
    per resume, so the run's table takes its count of segments from the
    rows of the cost command, never from a count of the transcripts. Seen
    red with the sentence put back."""
    row = flat("skills/verify/orchestration.md")
    assert (
        "| Segments: count, minutes and tokens per kind | the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript"
        in row
    ), "the Segments row does not take its count from the cost command's rows"
    assert "never a count of the subagent transcripts" in row
    assert "the agent completion notices, or the subagent transcripts" not in row
    assert "which is one per completion notice" not in row
    assert "cuts at each coordinator message" in row


def test_the_readme_says_a_verifying_round_resumes_its_proofer():
    """#2082 *Asked* 1 in the READMEs' *The review chain*: only a finding
    round's proofer starts cold, and a verifying round resumes the proofer
    whose round it answers. Seen red against the sentence that had every
    proofer start cold."""
    for name, phrase in (
        ("README.md", "A verifying round resumes the proofer whose round it answers"),
        ("README.ko.md", "검증 회차는 그 회차가 답하는 기록을 쓴 proofer 를"),
    ):
        assert phrase in flat(name), (
            f"{name} no longer says a verifying round resumes its proofer"
        )


def test_the_proofers_every_round_sentences_name_the_resumed_one_apart():
    """Round 6: the definition's step 5 and two rules say each record is read
    whole of a finding round and a fresh verifying round, and the resumed
    proofer's paragraph gives its own reading; the two stages' order binds a
    finding round; the READMEs cite the rule's cases for the resume."""
    proofer = flat(PROOFER)
    for fact in (
        "each whole at the target, in a finding round and in a verifying round run by a fresh proofer, and in a verifying round you were resumed for as the paragraph opening **A proofer resumed for a verifying round** gives",
        "A finding round and a verifying round run by a fresh proofer read these records at the commit the target names",
        "or a resumed proofer in the order of the paragraph below",
    ):
        assert fact in proofer, f"{PROOFER} lost {fact!r}"
    stages = flat("skills/code-review/SKILL.md")
    assert (
        "The order binds a finding round, which holds a build to its frame. A verifying round reviews the fix diff against the findings it answers, and one run by a resumed proofer reads that diff with the frame in context"
        in stages
    )
    assert "in the cases `skills/code-review/orchestration.md` gives" in flat(
        "README.md"
    )
    assert "가 정한 경우에 이어 받아" in flat("README.ko.md")
    assert "while that agent's context is small" not in flat("README.md")


def test_the_agent_set_gives_the_reading_order_to_a_finding_round_and_breakage_to_every_round():
    """Round 7 of #2082: the lead of `docs/running/the-agent-set.md` that
    narrows the reading order to a finding round keeps every round's breakage
    at the seams its diff touches. Seen red with the lead's second clause
    giving the breakage to a finding round alone."""
    assert (
        "A finding round reads the change against the issue and the code before it "
        "opens the work item's frame, and every round aims its breakage at the seams "
        "its diff touches." in flat("docs/running/the-agent-set.md")
    )
