# Review round 2: 1796177255-a-frame-names-what-the-build-fills

```iadd
target: ace110094, fixes 4a9a904b0..ace110094
```

This is the verifying round after round 1, whose target was `4a9a904b0`. The fix range `4a9a904b0..ace110094` holds the round-1 record and its close blocks (`45cfddd29`, `3db738c9b`), the orchestrator's repair of `pr.md` (`ea5eae6a5`), the framer's fold of round-1#1 into `frame/design.md` and `frame/plan.md` (`b705f5b30`), the fix pass's commits (`76e5ccfd7`, `df20da8ff`), three rewraps (`7bf1b661b`, `066923c8f`, `5f71bf448`) and the orchestrator's close of the S13 row of `gaps.md` (`ace110094`). The base has not moved since round 1: `git log 321e6108f..origin/release/next` printed nothing, so no merge of the base stands in the range.

Carried from round 1 and not re-derived, since no check of them failed: that `agentory/config.json` holds no `File length` key and that the H1 lead resolves where phase 2 cites it (`tests/behaviour/test_a_cited_section_stands_in_its_file.py` passed again in this round's narrow run). Re-derived: every verdict below, the claims of each close block, and the claims of the `gaps.md` close. Round 1's search on the second ground was run again at the target.

Axes named for this range: whether each sentence the fix rewrote has one reading; whether each clause design S6 gained in the fold is held by a case that can fail; whether the rewraps change line breaks only; and whether the records a later step acts on, as the fold and the closes left them, say what the target holds.

## Findings

### 1. No case holds that the guide's sentence on what is named as left covers only what the frame does not state

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_a_frame_names_what_the_build_fills.py:182-196`, `agents/framer.md:36-38`
evidence: executed the probe `test_tmp_round2_mutants.py`, mutant M4; executed `git grep -n -F 'the frame does not state' ace110094 -- agents skills templates docs tests evals`; read `agentory/threads/1796177255-a-frame-names-what-the-build-fills/frame/design.md:84`, `tests/text/test_a_frame_names_what_the_build_fills.py:182-196`
regression: round-1#1
```

Why it matters: the unit is `test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader`, which commit `76e5ccfd7` changed to hold the guide's new conditions. The fold `b705f5b30` wrote into design S6 three clauses for the guide and the rule: the guide's sentence that a frame states what a reader breaks on excepts the fact it cannot state before the build; "its sentence on what is named as left covers only what the frame does not state"; and the rule and its S3 item offer the row only under that condition. Phase 1's *Verified by* cell in `frame/plan.md` asks each case of *Scope* item 5 to go red with the sentence it holds removed. The fix pass added the clause ", that the frame does not state," at `agents/framer.md:37` and cases for the other two clauses, but no case for this one, so the defect came from the fix pass pinning the round-1 paste-ready fix's two phrases and not each clause the fold added to S6. The close of round-1#1 claims five mutants on `agents/framer.md` and that none survived. That holds for the phrases its cases pin, and this phrase is not one of them. Mutant M4 removed ", that the frame does not state," from `agents/framer.md:37`, and every case of the module stayed green. Without the clause, the guide's sentence is the one round-1#1 named: a choice the frame states could also be named as left. The search printed `agents/framer.md:37` alone, so the guide is the one statement of this clause. A search on words is a sample (contract rules 12 and 19).

```python
# tests/text/test_a_frame_names_what_the_build_fills.py,
# in test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader,
# beside the two assertions of the condition. Seen red with ", that the frame
# does not state," removed from agents/framer.md (contract rule 15).
    assert (
        "that the frame does not state, and that the table's second column does not already leave"
        in guide
    )
```

```iadd
verdict: fixed d996958df
answer: The finding holds. The guide's clause ", that the frame does not state," at `agents/framer.md:37` is now held by an assertion in `test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader`, the one the record gives, and `agentic mutate` removing the clause fails that assertion at `tests/text/test_a_frame_names_what_the_build_fills.py:221`, the line that names it. The class is every clause of the built text that the fold `b705f5b30` wrote or that design S6, *Scope* item 2, S1 to S4 and H2 state, in the guide's paragraph, the checklist rule's paragraph and the rule's four items. Method, contract rule 12's second method: the probe `test_tmp_sentences.py` in the scratch directory took those paragraphs apart into every sentence and every clause between commas, colons and semicolons of four words or more, removed each one in turn from `agents/framer.md`, ran the module, and restored the file's bytes. At the start 52 removals left the module green; I sorted them against the frame's clauses. Those that state a clause of S6, item 2, S1 to S4 or H2 were pinned by an assertion added in `d996958df`, `335341192` and `74a0e2e2c`, in the case of the item or paragraph that holds them: the guide's `that the frame does not state` clause, its exception and `which the second ground below leaves`, the reader and the record of H2, `and no row leaves it`, the fix pass's record, and the choice named as left; the rule's first-ground opening, `so a reader finds no row...`, the record sentence and the sentence on a gap of a kind not listed; item 1's members and `Where the list cannot be made whole before the build`; item 2's sample, its policy-root sentence and its search; item 3's spelling and cite; item 4's reading of the checks, its limit and its cut. The probe rerun in a clone at `c79350f8b` (the first run rewrote the repository's own file and restored it, which contract rules 7 and 17 do not allow, so the rerun used a clone under the scratch directory) left 16 removals green, not the 19 first written. One of them was new text that a design row states: item 1's clause `a result or a placement by a list:`, which design S1 states as "Given a frame that states a rule, a result or a placement by a list" and which no case held. It is pinned in `e01f85f3c` in `test_a_list_the_frame_states_is_built_from_what_produces_its_members`, and `agentic mutate` replacing it with `a list:` fails that assertion. Each of the other 15 was checked against `agents/framer.md` at the merge base `321e6108f` with a whitespace-flattened search: 14 stand there word for word, the guide's reason for leaving the code, its sentences on what a frame states and what a choice is, and its closing sentences. The fifteenth, `What the table's second column names is left to every build,`, is phase 1's rewording of the base's `What that column names is left to every build,` and no design row states it, since design S5 holds the table's cells and not this sentence. The list is a sample where a clause is stated in other words than the sentences taken apart, which the method does not reach; no clause of the built text was found that the design does not state, so no file outside `tests/` changed. The narrow run: `bin/test tests/text/test_a_frame_names_what_the_build_fills.py -q` 11 passed, `bin/test tests/text tests/behaviour -q` 1034 passed and 11 skipped, `uvx ruff check` and `uvx ruff format --check` clean on the module. Account of the read: no file but a test module changed in this range, `git diff 485ffb22d..HEAD --stat` printed that module alone, and the work item's records stand as the round-2 target read them.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: the guide (`agents/framer.md:33-42`), the checklist rule (`agents/framer.md:343-347`), its second item (`agents/framer.md:371-373`) and its third item (`agents/framer.md:377-381`) now give the second ground only for a fact the frame cannot state before the build. The third item no longer offers the row as an equal of the handover. Round 1's search, run again at the target, printed the guide, the rule, item 3 and the cases that pin them, each with the condition. The search reads by line, so it misses the guide's condition at `agents/framer.md:41-42`, which spans a line break; that clause was read. Mutants M2, M3, M5, M6 and M7 of this round's probe each removed one of those conditions, and each turned the case that names it red. The first and fourth items are bound by the rule's opening sentence, which now carries the condition. Item 1 also says the list cannot be made whole before the build. Design S1 and S4, as folded, ask only "on a ground H2 allows", and the opening sentence gives that. The table row at `agents/framer.md:67` and the placeholder at `templates/records/sdd-plan.md:11` summarize the grounds and cite the guide. Design S6 asks the condition of the guide and the rule, not of those two, so neither is a finding. The comment that round 1 named outside its findings is corrected at `tests/text/test_the_rules_have_one_owner.py:1313`. The clause the close did not pin is finding 1 above. Executed and read.

```iadd
confirms: round-1#2
```
What holds: `test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds` now reads the one line that opens `| The choices the framing met` (`agents/framer.md:67`) and asserts "never another program or a person outside the run" in that row alone. The guide's paragraph holds the same phrase, so this matters: the case cannot be satisfied by the paragraph. Mutant M1 of this round's probe, the round-1 mutant written again, removed the phrase from the row and failed that case. Executed.

```iadd
confirms: round-1#3
```
What holds: `pr.md` quotes the two sentences of `frame/design.md` `## Removes`. A whitespace-collapsed containment check, the comparison `agentic pr-body` makes, found each of the four quotes of `pr.md` in the file its path names. The `## Removes` answer is no table row, so no naming cell is owed beside it. Both language keys are English, so no `pr.<lang>.md` is owed. Executed and read.

What matched: commits `7bf1b661b`, `066923c8f` and `5f71bf448` change line breaks and no word. For each file each commit touched, the text before and after, split on whitespace, gave the same hash. The fix pass's account says the same. Executed.

What matched: the fold's acted-on sections agree with the target. Design H2, S1 to S4, S6 and *Scope* item 2 state the condition on the second ground that `agents/framer.md` now holds. Plan D1 states it too, and the new row of *Judgments of the run* records why round-1#1 went to the framer. `changelog.md` carries the condition in its Fixed entry and in its process row (`df20da8ff`). Read.

What matched: the close of the S13 row of `gaps.md` says the run read phase 1's text at `e9ca04df0`, before the fold narrowed the second ground. It also says the run's one row that names a reader leaves further places a search cannot list. In the orchestrator's scratch clone, `8e5e3de8f` holds that frame. Its `frame/plan.md` row L4 leaves each further place beyond its G8 sample, names the proofer as reader and points to `trail/phases/phase-1.md` under `## What this phase found`. Its other three `left to the build` rows take the first ground. Item 2 as rewritten still allows such a row, so the close reads the target correctly. Read.

What matched: in the guide, "except a fact the frame cannot state before the build, which the second ground below leaves" (`agents/framer.md:35-36`) could be read as reaching a fact an outside program stands on. The same paragraph then says that what such an outside reader stands on "is stated, as a result, a handover or a decision, and no row leaves it" (`agents/framer.md:45-47`). That is the narrower sentence and the one the reader acts on, and design D2 chose it with that failure scenario. This round reads the paragraph one way, and no finding is opened. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The framer eval suite's two `noninferiority.py run` runs and their `compare`, which `frame/plan.md` *Phases* row 1 gives to the orchestrator. The row stands open at the target | `agentory/threads/1796177255-a-frame-names-what-the-build-fills/gaps.md:8` | the orchestrator |
| An orchestrator and a builder acting on phase 2's sentences under a frame whose row names a reader | `agentory/threads/1796177255-a-frame-names-what-the-build-fills/gaps.md:9` | the orchestrator of the next work item whose frame holds such a row |
| The full suite, the repository-wide lint and the format check: `unverified`. This round ran only the modules named under `## Probes` (contract rule 2) | `agentory/config.json` `Broad gate` | the orchestrator's broad run |

When finding 1 above is closed, and a verifying round has read its fix, the orchestrator's remaining run on the real path comes next. Then come its broad run and the inspector's spawn, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_frame_names_what_the_build_fills.py tests/text/test_a_choice_left_to_the_build_owes_no_fold.py tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`, in a `git clone --no-local` at `ace110094` | exit 0, 161 passed |
| `python3 test_tmp_round2_mutants.py`, run once. In the clone, it removes or rewrites one phrase of `agents/framer.md` per mutant, matched across line breaks, runs `bin/test tests/text/test_a_frame_names_what_the_build_fills.py -q -p no:xdist`, then restores the file | M1, the row's ", never another program or a person outside the run" removed: exit 1, `test_the_guides_row_on_what_a_frame_leaves_gives_both_grounds` failed. M2, the guide's "and that the frame cannot state before the build" removed: exit 1, `test_the_guide_gives_a_left_row_two_grounds_and_never_an_outside_reader` failed. M3, the guide's exception clause removed: exit 1, the same case failed. M4, the guide's ", that the frame does not state," removed: exit 0, no case failed. M5, the rule's condition removed: exit 1, `test_the_rule_names_where_a_row_that_names_a_reader_points` failed. M6, item 3 restored to "match by spelling or cite, or leave it": exit 1, `test_a_spelling_a_phase_matches_is_a_handover_or_names_its_reader` failed. M7, item 2's "the frame cannot name each further place before the build, and" removed: exit 1, `test_another_place_that_states_what_the_work_changes_is_named_or_left` failed. `git status --short` in the clone was empty after the run |
| `git show <c>^:<f>` and `git show <c>:<f>`, each split on whitespace and hashed, for each file of `7bf1b661b`, `066923c8f` and `5f71bf448` | the same words in each pair |
| `git log --oneline 321e6108f..origin/release/next` | nothing printed |
