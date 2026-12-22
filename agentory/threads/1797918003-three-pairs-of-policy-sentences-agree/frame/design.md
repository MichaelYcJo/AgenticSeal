# Design: three pairs of policy sentences agree, and the agents' models have one statement

The tree as read at `2a5d61294`.

## Scope

Three facts are each stated in more than one way, and one rule has no statement in the tree. The work gives each fact one statement, in the file that owns it, and has every other place cite that file. The scenarios are S1 to S7 below. Each place this section names is read at `2a5d61294`. The build rewrites it as the base it starts from holds it, and each further statement that the release's other items wrote is a place of the `left to the build` row of `frame/plan.md` *Alternatives considered*.

In:

1. **What a held byte costs has one statement, in the core.** In `skills/core/SKILL.md`, the paragraph opening **A document is cut by who opens it and at which step, so a party opens only what its step needs.** has its second sentence say this, in one sentence because the hook that prints the core stands a few characters under the harness's cap of 10,000 characters (`tests/lib/test_core.py`): every spawn pays for each byte its context holds, a file it read or a command's output, on each later model call of that spawn, which the sentence words as "Every spawn pays for each byte its context holds on each later model call.", naming no kind of byte, since a byte the harness writes in, the definition, a preloaded skill or the prompt, is paid for as a file read is. The paragraph's bold lead stays as it is, because `docs/method/aicd.md` cites it (S1).
2. **The other statements of item 1's fact cite it.** Each place below keeps its point and states the payment per model call only by citing item 1's paragraph (S1):
   - `skills/agent-contract/SKILL.md`, rule 24, the sentence opening "A command's output stays in your context".
   - `docs/running/the-agent-set.md` *What a spawn costs*: in the paragraph opening **Every agent prints a search over more than one file as paths before lines**, the sentence "A command's output stays in the context and is paid for on every later turn."; and the paragraph opening **A spawn's payload is measurable, and it is paid on every spawn.**, whose lead says the payload is written into the context of every spawn and cites item 1's paragraph for what that costs.
   - `docs/running/measuring-a-run.md` *The unit is a segment, and a segment has its own transcript*, in the paragraph opening **A segment's reading carries the largest context any one of its turns read.**, the sentence "A resumed agent pays its whole earlier context again on every turn".
   - `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the last sentence of its first paragraph: "a resumed crafter pays its whole earlier context again on every turn".
   - `tests/skills/test_session_cost.py`, the comment block that opens `#945: the largest context any one turn read`.
3. **A run's rounds end with a verifying round, and the run itself ends where the measurement says.** The rule at the top of `docs/running/the-run.md` *The run* now opens "The rounds end with a verifying round." in place of "A run ends with a verifying round." The same paragraph cites `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, at its paragraph opening **The run ends when the work item's last segment has handed back**, for where the run ends. That paragraph keeps its words and is the one statement of where a run ends (S2). The `docs/README.md` row for `docs/running/the-run.md` now reads "the rounds it owes and how they end" in place of "the rounds it owes and its end".
4. **The section that states the rounds' end is renamed (H1).** `skills/code-review/orchestration.md` gets its new heading, and its body sentences that use "the run" for the rounds now say the rounds. Those sentences are: "So a run ends with a **verifying round**"; "since the run does not end on a fix that the row"; the paragraph opening "The run does not end on the condition that a round found nothing"; and "The run ends only on a round whose record holds no finding without a close block". Every citation of the old heading is changed to the new one, including citations wrapped across lines (S3). The phase starts from a merge of the base that holds the release's other items (`frame/plan.md` *Overlap with the release*), and renames each citation of the old heading that base holds, which phase 1's second search lists. At `2a5d61294` the citations stand in these files:
   - `agents/crafter.md`; `docs/forms/the-round-record.md`, three citations; `docs/running/the-agent-set.md` *What each party writes, and when*; `docs/running/the-run.md` *The run*, two citations;
   - `README.md` *The review chain* and the citation in `README.ko.md`'s matching section *리뷰 체인*;
   - `skills/code-review/SKILL.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/agentic-route.md`, `skills/implement/before-the-preflight.md`, `skills/implement/fix-pass.md`, `skills/implement/orchestration.md` (two citations), `templates/records/sdd-plan.md`;
   - the docstrings of `lib/chain_stop.py`, `lib/finding_chain.py`, `skills/code-review/scripts/chain_check.py`, `skills/code-review/scripts/pr_body.py` and `skills/implement/scripts/close_blocks.py`;
   - the tests that read the section by its heading or by the opening of a paragraph item 4 rewrites: `tests/behaviour/test_the_inspector_inspects.py`, `tests/text/test_a_later_round_resumes_its_agent.py`, `tests/text/test_review_axes.py` (two heading reads, and the `startswith` on "The run does not end on the condition"), and `tests/text/test_the_rules_have_one_owner.py` (its heading read, and the docstring words "how the run ends").
5. **The rule's check id is renamed (H2).** The id changes in the `check:` line under item 3's rule and in each `@pytest.mark.rule` of `tests/skills/test_chain_check.py` and `tests/text/test_the_rules_have_one_owner.py` that names it (S7).
6. **README says the rounds end with a verifying round.** In `README.md` *The review chain*, the sentence "The run ends with a verifying round, which reads the last fixes" now says the rounds end with one. In `README.ko.md` *리뷰 체인*, the sentence "실행은 마지막 수정과 작업 항목의 기록을 다시 읽는 검증 회차로 끝납니다" now says the same of the rounds (회차), as the house rule that both READMEs move together asks.
7. **The merge no longer claims to end the run.** In `skills/code-review/gate-to-pull-request.md`, the sentence "At exit 0 the pull request is merged into the release branch, and the run ends there." keeps its first clause and drops "and the run ends there". Item 3's paragraph says the run ended earlier, at the inspector's hand-back.
8. **The agents' models have one statement.** `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each* gets a new paragraph with a bold lead, placed after the paragraph opening **The agents are the framer, the crafter, the proofer and the inspector**. It states each agent's model (S4):
   - The framer runs on Opus at the least. It runs on Fable only where the person said yes to that in the run's batch, because Fable costs much more.
   - The crafter runs on Sonnet. It runs on Opus only where a phase leaves real judgment to the builder, which the orchestrator reads off that phase's row of `frame/plan.md` when it spawns the crafter.
   - The proofer and the inspector run on Opus.
   - How each model is set, as a rule and not as a count of the definitions: a definition's `model:` field sets its agent's model, and the spawn's `model` argument sets it where the definition holds no such field and takes precedence over the field where it holds one; the inspector's definition, `agents/inspector.md`, holds `model: opus`.
9. **The inspector's paragraph follows item 8.** In `docs/running/the-agent-set.md` *What each party writes, and when*, the paragraph opening **The last party audits the others, and is independent of them.** loses its clause "and it runs on Opus, the level of the agents it audits". If the paragraph names the inspector's model at all, it does so by citing item 8's paragraph (S4).
10. **README's parties table names no model.** In `README.md` *The parties*, the inspector row's "(subagent, Opus)" becomes "(subagent)", as in the other three rows. The inspector row of `README.ko.md` *누가 무엇을 하나* changes the same way: "(서브에이전트, Opus)" becomes "(서브에이전트)" (S4).
11. **The orchestrator reaches item 8 at the steps that act on it.** `skills/implement/orchestration.md` cites item 8's paragraph in two places, and states no model in either (S5):
    - in *Orchestrator: the order inside a ticket*, beside the paragraph opening **The spawn prompt is text an agent reads.**, for the model each spawn runs on;
    - in *Orchestrator: what needs a person is asked in one batch, before the first edit*, in the paragraph opening **Collect what needs a person before the first edit, and ask it in one batch.**, for a model that item 8 gives an agent only on the person's yes.
12. **Cases hold the rewritten statements.** Each paragraph of the policy root that items 3, 8 and 9 write names its cases on a `check:` line. The cases read the files in the tree and hold S1, S2, S4 and S5.

Out:

- **A `model:` field on the framer, the crafter and the proofer.** Their definitions get no field, and the inspector's `model: opus` stays. A field would change the model every user's spawn of that agent runs on. The spawn's `model` argument overrides a field where one stands (`frame/grounding.md` F12), so the models paragraph holds either way. `frame/questions.md` Q2 holds the question.
- **Whether the session builds where a crafter could.** The tree gives who builds to the `Implementation` row (`skills/implement/agentic-route.md` *Under agentic*). Where that row reads `crafter`, `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* already has a fresh crafter build each phase. Item 8 therefore restates neither. `frame/questions.md` Q1 holds the owner's wider rule.
- **The sentences that use "the run" for the whole run.** They agree with item 3's paragraph, and `frame/grounding.md` F7 lists them.
- **`docs/method/aicd.md`'s bullet "Each party pays for every byte of each file it opens".** It cites item 1's paragraph and gives no frequency of payment (F3).
- **The evals' model settings, `docs/experiments/`, and the records under `agentory/threads/`.** An eval case names the model its run is measured on, which is not the rule an agent runs under. A dated measurement and a record each keep what they said when they were written (F8).

The kinds of line that phase 1's first search keeps, which `frame/keep-1.txt` holds:

| Kind | Why it stays |
|---|---|
| The model comparison of `tests/evals/test_noninferiority.py` | It names the models an eval compares, which is the measurement's own subject and not a rule an agent runs under |
| A line of the paragraph of *Scope* item 8 | That paragraph is the one statement of the agents' models |
| A line of the paragraph of *Scope* item 1 that the pattern matches | That paragraph is the one statement of what a held byte costs |
| A line of a case of *Scope* item 12 that quotes item 1's or item 8's words | The case pins the one statement |

The lines that the same search prints at `2a5d61294` and that the phase changes are named by *Scope* items 1, 2, 9 and 10.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 What a held byte costs | Given the tree after the phase, when a party reads what a byte in its context costs, then `skills/core/SKILL.md` *A document is cut by who opens it and at which step, so a party opens only what its step needs* says every spawn pays for each byte its context holds on each later model call, whatever put the byte there. Each place of *Scope* item 2 cites that paragraph and gives no frequency of payment of its own. | A case reading those files in the tree; phase 1's first search (`frame/plan.md` *Phases*) |
| S2 Where a run ends | Given the tree after the phase, then `docs/running/the-run.md` *The run* opens with the rule that the rounds end with a verifying round, and cites `skills/verify/orchestration.md` *Measure the run, and feed the flow log* for where the run ends. Outside the records, no text says that a run ends with a verifying round. | A case reading both files in the tree; phase 1's second search, which prints nothing |
| S3 Every citation of the renamed heading resolves | Given the heading of H1, when the suite reads every tracked file outside the records, then each citation of the section names H1's heading, a citation wrapped across lines or `#` comment lines among them | `tests/behaviour/test_a_cited_section_stands_in_its_file.py` |
| S4 The models have one statement | Given the tree after the phase, then the paragraph of *Scope* item 8 names each of the four agents with its model and its exception. The inspector's paragraph and the parties tables of both READMEs state no model. No other text under `skills/`, `agents/`, `docs/` (outside `docs/experiments/`), `templates/`, `hooks/`, `lib/` or the READMEs says which model an agent runs on. | A case reading `docs/running/the-agent-set.md` in the tree; phase 1's first search against `frame/keep-1.txt` |
| S5 The orchestrator reaches the models | Given the tree after the phase, then both paragraphs of *Scope* item 11 cite the paragraph of item 8 and name no model | A case reading `skills/implement/orchestration.md` in the tree |
| S6 An older record | Given a work item's record written before the rename that cites the old heading, when the suite runs, then nothing refuses the record, since the citation readers leave out the prefixes `tests/censuses.py#RECORDS` lists | `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, as it stands |
| S7 The renamed check id resolves | Given H2, when `agentic rules --check` reads the `check:` line under *Scope* item 3's rule, then the id resolves to the tests that carry its mark | `bin/agentic rules --check`, part of `Fast checks` |

## User flow

The work changes no flow a user follows: it rewrites sentences, a heading and a check id, and no command, prompt or record form.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The heading of `skills/code-review/orchestration.md` that was `## Orchestrator: the run ends with a verifying round` is spelt `## Orchestrator: the rounds end with a verifying round`, and every citation of it is written `*Orchestrator: the rounds end with a verifying round*` | the citation readers of `tests/behaviour/test_a_cited_section_stands_in_its_file.py`; the tests that read the section by its heading; each later work item that cites the section |
| H2 | The rule id `run-ends-with-verifying-round` is spelt `rounds-end-with-verifying-round`, on the `check:` line of `docs/running/the-run.md` *The run* and in each `@pytest.mark.rule` that named the old id | `agentic rules --check` and `agentic rules <doc>` (`skills/settle/scripts/rules.py`), which resolve a `check:` id to the tests that carry its mark |

## Rule changes

| Rule | Document |
|---|---|
| A run's rounds end with a verifying round, and where the run itself ends is the measurement's statement, which this rule cites | `docs/running/the-run.md`, the heading *The run* |
| Each agent's model is stated once: the framer on Opus at the least and on Fable only with the person's yes in the batch, the crafter on Sonnet and on Opus only where a phase leaves real judgment to the builder, and the proofer and the inspector on Opus | `docs/running/the-agent-set.md`, the heading *One contract every agent receives, and one definition each* |
| The inspector's model is the one the models paragraph gives, and the claim that it runs at the level of the agents it audits goes | `docs/running/the-agent-set.md`, the heading *What each party writes, and when* |
| What a spawn pays for its payload and for a command's output on each model call is the core's statement, which the three paragraphs of that section cite | `docs/running/the-agent-set.md`, the heading *What a spawn costs* |
| What a resumed agent pays on each turn is the core's statement, which the reading of the largest context cites | `docs/running/measuring-a-run.md`, the heading *The unit is a segment, and a segment has its own transcript* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The reason "the level of the agents it audits" for the inspector's model | `docs/running/the-agent-set.md` *What each party writes, and when* | Nothing needs it. It is false: crafters run on Sonnet, and a framer can run on Fable. The inspector's model lands in the paragraph of *Scope* item 8 |
| The model in the inspector rows of the parties tables | `README.md` *The parties*, and `README.ko.md` *누가 무엇을 하나* | The paragraph of *Scope* item 8 |
| The clause "and the run ends there" | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* | `skills/verify/orchestration.md` *Measure the run, and feed the flow log*, which states where a run ends |
| The heading's old spelling, and every citation of it | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round* | H1 |
| The rule id `run-ends-with-verifying-round` | `docs/running/the-run.md` *The run*, and the marks of `tests/skills/test_chain_check.py` and `tests/text/test_the_rules_have_one_owner.py` | H2 |

Framed 2026-12-22 by framer, before the build.
