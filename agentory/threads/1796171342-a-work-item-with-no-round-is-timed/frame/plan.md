# Implementation Plan: a work item with no review round is timed like one with rounds (#1710)

## Technical context

The tree as read at `25c8efa25`.

The work rewrites text and adds cases. The files it builds on:

- `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2, the owner of the moment for both cases (`frame/design.md` *Grounding* G1, G2).
- `skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records*; `skills/code-review/SKILL.md`, its opening paragraph (G4); `skills/verify/orchestration.md` *The broad gate* and `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*: the three texts the issue names and the label one of them quotes.
- The other texts of the class, each listed in `frame/design.md` *Scope* item 5, as G5, G6 and G7 found them.
- `pr.md` is written in both routes and before the broad run (G3), which is what lets the owner's no-round case, and the sentences on the broad run's figures, name it.
- The test files whose cases read these texts, `tests/text/test_the_rules_have_one_owner.py` and `tests/text/test_broad_gate_rule.py` among them, and the modules' own files `tests/skills/test_agentic.py` and `tests/skills/test_broad_gate.py` for the two help texts (G8).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1 The owner of the moment is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2's sentence, and the other texts cite it | A citing text names a heading that a later change renames, so its citation points nowhere. `tests/behaviour/test_a_cited_section_stands_in_its_file.py` reads such citations. | chosen: the sentence already names both cases (G1), the section is the one that orders the drain's neighbours, the runs, the preflight, the broad run and the inspector, and the orchestrator reads it in every route. Its two pinned cases stay the record of both cases. |
| A2 The owner is `skills/verify/orchestration.md` *The broad gate*, whose paragraph already defines the moment as a row | The order of the ticket would then cite verify for its own step 2, and #1702's sentence, which two cases pin, would be rewritten to a citation. A reader of the order meets the moment one file away from the steps it orders. | rejected: the order places four steps at the moment and verify places one. |
| A3 A new section of its own that states the moment, cited by the order and the three texts | One more heading to keep, and the order, which already states both cases, would restate or cite it. | rejected: it adds a place and removes none. |
| A4 Keep "after the rounds settle" as a defined term, and widen the definition in `skills/verify/orchestration.md` to cover a work item with no round | A reader of `agentic gate --help`, of contract rule 2 or of the `Broad gate` row of `skills/config/SKILL.md` reads "rounds" and opens no definition. A work item with no round reads no moment there, which is the defect the issue names. | rejected: the premise that keeps the term, that each reader opens its definition, is false for those three readers, which G8 and `frame/design.md` *Scope* item 5 name. |
| A5 Each text restates the owner's two conditions | One fact in many files. A later change to the moment has to find each copy, and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` can name a pair that shares the sentence (G11). | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against*. |
| A6 A paragraph for the no-round case beside each sentence | Two sentences per text for one moment, kept in step by hand. | rejected: the issue asks each sentence to be rewritten in place, and nothing added beside it. |
| A7 The texts that only describe when the broad run comes, and the label of `skills/verify/SKILL.md`, use one phrase, "once the build and any review rounds have ended", the phrase of the first operation of `frame/design.md` `## Rule changes` | The phrase is less exact than the owner's two conditions, so a reader who must act on the exact moment has to open the owner. | chosen: those texts do not time an act of the reader's, or cite the owner beside the phrase. One phrase for one moment is one reading (`skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다*); two phrases would read as two moments. |
| A8 The descriptive texts cite the owner with no phrase of their own | `agentic --help` and contract rule 2 would carry a path and a heading where a person reads one line, and an agent that never opens the orchestrator's file would read a citation it cannot follow. | rejected: a phrase that holds in both cases says enough there. |
| A9 Rewrite `README.md` and `README.ko.md` too | Six sentences across two editions change for readers who take no moment from them, since each narrates the route through the review chain (G9). | rejected: those sentences time the broad run for the route they narrate, and the class is the texts a work item with no round reads for its moment. |
| A10 Take the texts that time `pr.md` by the first round into this work | The scope grows by a script's refusal texts and their cases, for a moment the issue does not name: `pr.md`'s own moment stands for both routes (G3). | rejected: `frame/design.md` *Scope* item 8 names them for an issue of their own. |
| A11 A case or a script that refuses a round-only wording anywhere in the tree | It would decide from words whether a sentence times a step, which `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* forbids, and it would have caught nothing on the day it is added. | rejected: the phase's search with `frame/keep-1.txt` holds the absence at the phase's close, and the round reads the rest. |
| A12 The two sentences of `docs/running/the-broad-gate.md` go to `## Rule changes`, for the settle | Until the settle, the policy root's baseline holds the old wording, and the policy in force is the baseline plus this design's operations. | chosen: `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes*; this work's subject is the plugin's texts, not the policy root. |
| A13 The build edits `docs/running/the-broad-gate.md` directly | Work items running beside this one each rewrite the same section; two unsettled designs already carry operations on that file (G10). | rejected: the rule A12 cites. |
| A14 One phase | One crafter rewrites every text and adds every case, so its range is wide but holds one kind of change. | chosen: the texts share one decision and one search, and no later reader stands on a part of them before the rest. |
| A15 Two phases, the three named texts first and the rest of the class second | The first phase's close would leave the class half rewritten, with two phrases for one moment in the tree, and the search's keep file split across two phases. | rejected: no handover separates the parts. |
| A16 Whether step 2 of the owner's section also names the drain and the opening of `skills/code-review/gate-to-pull-request.md` at its moment | | left to the build: the drain section and `skills/code-review/SKILL.md` cite the owner for the moment either way, so neither the orchestrator nor a case reads a different moment. |
| A17 Which test files hold the new cases | | left to the build: each case reads the file it holds in the tree, and the suites phase 1's cell names run every file under `tests/text` and `tests/behaviour` and the modules' own files. |
| A18 The wording of each rewritten sentence, beyond A7's phrase, the citation of the owner and the two `to` values of `frame/design.md` `## Rule changes` | | left to the build: the result each sentence must hold is stated in `frame/design.md` *Scope* items 2 to 5, and the cases of item 7 and the round read it. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `frame/design.md` *Scope* items 1 to 7 | Suites: `bin/test tests/text tests/behaviour -q`, and `bin/test tests/skills/test_agentic.py tests/skills/test_broad_gate.py tests/test_run_tests.py -q` for the modules whose text the phase changes. The search below, run from the top level, prints nothing and exits 0; the instances of G6 and G7, which it cannot print, are read at the phase's close. The issue's first *Done when* line, on the real path: the text cases of *Scope* item 7, which read the three texts and the owner in the tree, run by `bin/test` on their files. The second line: the search above over the tree, and `bin/agentic --help` and `bin/agentic gate --help` run from the top level, whose gate line and description name no round as the moment alone. No run spawns an agent or needs another platform. | `a22e2b487` |

The search of phase 1, from the form of `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*:

```
git grep --no-color --no-line-number -P -i 'rounds? (have )?settled?|after the (last |review )?rounds?\b|once the (last |review )?rounds?\b|last round( record)? (has|leaves)|last `trail/rounds/round-N\.md`|now that the rounds' -- . ':!agentory' ':!agentory/threads/1796171342-a-work-item-with-no-round-is-timed' | LC_ALL=C sort | diff - agentory/threads/1796171342-a-work-item-with-no-round-is-timed/frame/keep-1.txt
```

## Overlap with the release

The release's other items were read on 2026-12-02 at the heads named in each row.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1739 | `tests/skills/test_broad_gate.py`, where its build commit `2d78573a2` adds cases and where phase 1 may pin the parser's description; and `skills/code-review/scripts/chain_check.py`, which its commit changes and whose comment line `frame/keep-1.txt` keeps. Its diff changes no line the search prints. | #1739 | Its build is committed and its diff is three code files, so it is the likelier to be cleared first. Merging it first puts the integration, at most a hunk in that test file and a re-run of the search, inside this item's rounds. |
| #1769 | `skills/implement/orchestration.md`: its issue changes *Orchestrator: what needs a person is asked in one batch, before the first edit*, and this work changes *Orchestrator: drain the rows before the broad run, and keep the records* and may change *Orchestrator: the order inside a ticket*. Its frame, uncommitted at `c17c1fdff`, also names `docs/layout/the-record-layout.md`, which holds a line `frame/keep-1.txt` keeps. | #1710 | The sections differ, so the merge of the base is expected to hold no conflict. #1769 is a feat whose issue names several documents and a new release script, so this item is the likelier to be cleared first, and merging it first leaves its keep file unmoved by #1769's text. |

#1740 meets this work nowhere: its issue changes `.github/scripts/` and `.github/workflows/hygiene.yml`, which this work does not touch, and adds no check that reads the files this work changes.

## Operational impact

None: no migration, no environment variable, no dependency and no break. This pull request does not carry the release's version move, which the release takes in a pull request of its own (`routing.md` *Why this way*).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the reading of the frame against the issue propose? 0 proposals; agree 0, agree with a change 0, reject 0 | the frame at `e59fe0ae4`, read against #1710's *Asked*, *Rewritten in place, not added to* and *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | Which prefix the pull request's title takes: `fix:`. | A work item routed `straight to the PR` already took the drain, the preflight and the broad run, and the texts that time them named only the last round record, so an orchestrator placed those steps by guessing; the change gives the steps it already takes a moment and adds no behaviour. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-02 | Does round 1's fix pass go to the inspector's confirmation in place of a verifying round? Yes | The chain check names both code closes of round 1 with the words of `CONFIRMATION_OWED`, so the counted clause holds: the pass changes tests and the work item's records alone. The changed cases are the behaviour, and each fails against the texts at `869b67870` on a positive assertion, and `agentic mutate` killed the four mutants of the clauses finding 2 added. No format another program reads changes: the pass deletes assertions and lines of the phase's keep file and adds assertions | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*; `skills/implement/orchestration.md` *A small change* |
