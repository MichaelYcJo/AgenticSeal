# Review round 2: 1796181342-the-pr-body-copies-what-the-thread-holds

```iadd
target: 6ff48437d, fixes 36bd9b422..6ff48437d
```

A verifying round over the commits after round 1's record: `eedfd4825`, the framer's fold of round 1's findings 1 and 3 into *Scope* items 8, 10 and 13, S17, S18, A14 and its rejected row; `4ec75676e` and `5adc2ed2d`, the fix pass; `258e6773b`, the changelog fragment; and `6ff48437d`, round 1's close blocks. This round follows the rule the work writes (H3, stated at the target in `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2): `pr.md` and the prefix row come after the rounds, so their absence at the target is no finding, and this round read neither file.

Carried from round 1 and not established again, since the fix range leaves each unit unchanged: H1's layout in `pr_body.py`, the owner's list of H2 in `skills/code-review/orchestration.md`, H3 in step 2 of `skills/implement/orchestration.md`, the rewritten texts of *Scope* item 6, and the weighing of the test-pin notices on `## Rule changes`. The chain check prints those seven notices at `frame/design.md:124`, `:129` and `:134`. The fold moved them three lines down, and they name the same pins at `tests/text/test_the_rules_have_one_owner.py:2049`, `:2084`, `:2090` and `:2126`, which the fix pass did not touch. Every verdict below is this round's own.

## Findings

### 1. Round 1's close of finding 1 names `258e6773b`, a commit that touches none of the finding's paths, so the records arm refuses it

```iadd
severity: must
kind: acted-on record
location: `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/trail/rounds/round-1.md:47`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 47ff8bac1 --root . --worktree` in the round's clone at `6ff48437d`, which prints the refusal quoted below; executed `git show --stat 4ec75676e 5adc2ed2d 258e6773b`; read `skills/code-review/scripts/chain_check.py:1548-1581`, `:1645-1653`
regression: round-1#1
```

Why it matters: the unit is the close block of round 1's finding 1, which the fix pass wrote and `6ff48437d` committed. The frame asked, through the fold `eedfd4825` (*Scope* item 8, S17, A14), for the two `CONTRIBUTING.md` sentences and a case holding both homes. The fix pass wrote the sentences in `4ec75676e` and pinned the last one in `5adc2ed2d`, then named the changelog commit `258e6773b` on the `verdict:` line. The defect comes from the close and not from the frame. `258e6773b` changes only `changelog.md`, and that path is on none of the finding's `location:` lines. `verdict_problems` puts this into the records arm's problems, not its notices (`chain_check.py:1548-1581`, called at `:1653`). At `round-1.md:47` the check prints that the close "reads `verdict: fixed 258e6773b`, and `258e6773b` touches no path its `location:` names (`CONTRIBUTING.md`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md`, `tests/text/test_the_rules_have_one_owner.py`): it changed `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/changelog.md`".

The orchestrator's `agentic gate --preflight` holds the records arm before the pull request opens (`skills/core/SKILL.md` *Judgment is not licence to skip a party*), so this field stops the preflight until it is repaired. The class was listed by the check itself, which reads every `fixed` close of every record. Findings 2 to 4 of round 1 name `4ec75676e`, which changes `agents/inspector.md`, `templates/setup/config.md` and `tests/skills/test_pr_body.py`, one path of each finding's `location:`, and the check prints nothing for them. The fix names the commit that changed `CONTRIBUTING.md`, the defect's place, on the `verdict:` line of round 1's finding 1 at `round-1.md:47`. The `answer:` line stays as it is.

```markdown
verdict: fixed 4ec75676e
```

```iadd
verdict: fixed ec9f5633c
answer: The `verdict:` line of round 1's finding 1 now reads `fixed 4ec75676e`, the commit that wrote the `CONTRIBUTING.md` sentences, and the commit `ec9f5633c` changes that line alone. The form takes one commit on a `fixed` line (`lib/fields.py`, a verdict is `fixed <commit>`), so `5adc2ed2d`, which pinned one phrase in the case, is not named; it is in the history, and its path `tests/text/test_the_rules_have_one_owner.py` is on the finding's `location:` line besides. The `answer:` line of that block is unchanged. `python3 skills/code-review/scripts/chain_check.py --baseline 47ff8bac1 --root . --worktree` no longer prints a refusal at `round-1.md:47` (executed). The class the finding names, every `fixed` close of every record, was listed by that check: it prints nothing else for a close block of this work item, and the lines it still prints are this round's two open findings before these blocks, the missing gate record, the missing inspection and the seven test-pin notices at `frame/design.md:124`, `:129` and `:134`, which were open before.
```


### 2. Design *Scope* item 10 still says each case on `pr_body.py` for S1 to S9 was seen red, and S9's case never was and is now deleted

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md:65`
evidence: read `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md:65`, `:90`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/trail/phases/phase-1.md:17`; executed `git grep -n -F 'S1 to S9' 6ff48437d -- .` and `git grep -n -F 'S9' 6ff48437d -- tests agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds`
```

Why it matters: *Scope* item 10 reads "Cases on `pr_body.py` hold S1 to S9, each seen red against the code at `c9e938665` (contract rule 15)" (`frame/design.md:65`). The fold `eedfd4825` rewrote this item and kept that sentence. S9's own row names its proof as "read: the diff adds no state; the existing cases on the write" (`frame/design.md:90`). Phase 1 records that the S9 case passed against the old code (`trail/phases/phase-1.md:17`), and the fix of round 1's finding 4 deleted it in `4ec75676e`. The case that holds S9 now is `test_accepts_pr_md_above_the_heading_whatever_the_body_held`, which predates the work and was never shown red against `c9e938665`. The inspector reads *Scope* items as promises. A promise that a red-seen case holds S9 has no case behind it, so the inspector would withhold for it or spend a question on it, although the frame's own S9 row asks for no such case.

The search on `S1 to S9` printed three statements in this work item. `frame/design.md:41` says the results are S1 to S9, which is true. `frame/plan.md:56` says phase 1 delivers "the cases of item 10 that hold S1 to S9", which stays true, because the existing case holds S9. Only `:65` says every case was seen red. The search is a sample under contract rules 12 and 19, since a statement in other words escapes it. The repair is the framer's, through a fold, since the sentence is a *Scope* item.

```markdown
10. **Cases hold the results and the texts.** Cases on `pr_body.py` hold S1 to S8, each seen red against the code at `c9e938665` (contract rule 15), and S9 rests on the read its row names and on the existing case on the write.
```

The rest of item 10 stays as the fold left it.

```iadd
verdict: fixed f168481d5
answer: The framer's fold `f168481d5` rewrote design *Scope* item 10 and S9's *Verifiable how* cell, and plan *Phases* row 1's *Delivers* cell, so no sentence outside the frame changes for this finding. After the fold `grep -n 'S1 to S9\|S1 to S8'` over `frame/design.md` and `frame/plan.md` prints the places the fold states, and `git grep -n -F 'S1 to S9' -- . ':!agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/trail/rounds'` prints, besides the frame's own lines, `frame/design.md:41`, which says the results are S1 to S9 and states no red claim, the judgment row of this fold, and the records of two other work items; none says that every case of S1 to S9 of this work item was seen red (executed; a sample, since a statement in other words escapes it). `trail/phases/phase-1.md` still says the S9 case passed against the old code, which was true of the case when it stood.
```


## Confirmations

```iadd
confirms: round-1#1
```
What holds: `CONTRIBUTING.md:424-435` says a work item's frame holds the answers and `agentic pr-body` copies them. It says "A contribution writes no frame (*What a contribution is not asked for*), so its pull request body states the answers itself". The closing sentence now reads "Both are answered in the pull request body, by that copy or in the contribution's own words, or they are not answered". The bullet *What it removes* at `CONTRIBUTING.md:404-407` names the frame for a work item and the body for a contribution. The bullets above still say "The pull request says", and `.github/PULL_REQUEST_TEMPLATE.md` sends a contributor to the section and states no home of its own, so the section reads one way for both kinds of pull request. A search for other statements that make the frame the one home printed only `CONTRIBUTING.md:429` and `:433` outside the work item and the tests. That search is a sample. The case `test_the_frames_two_sections_are_where_a_pull_requests_answers_stand` pins the four phrases and keeps the absence guard on the old closing sentence. With `CONTRIBUTING.md` at `36bd9b422` it fails (executed). Finding 1 above concerns only this close's `verdict:` line.

```iadd
confirms: round-1#2
```
What holds: step 2 of `agents/inspector.md:84` lists `frame/questions.md` and `routing.md` beside `frame/design.md` and `frame/plan.md`. These are the sources of H2's lines (c) and (e), and lines (b) and (d) come from `frame/plan.md`, which step 2 already listed. No other sentence of the definition lists what step 2 reads. The case `test_the_inspector_reads_pr_md_against_the_owners_list_and_each_rendering_at_its_coordinate` gained both names. With `agents/inspector.md` at `36bd9b422` it fails (executed).

```iadd
confirms: round-1#3
```
What holds: `templates/setup/config.md:147-150` lists `## Operational impact` of `frame/plan.md` and `## Removes` of `frame/design.md` beside `## Phases`, as headings `agentic pr-body` copies a section under. `_literal_strings` in `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py:987-988` reads `body.REMOVES` and `body.OPERATIONAL`, which are `pr_body.py:279-280`. The case asserts each literal backticked inside the section, so a longer entry cannot satisfy it. With the template at `36bd9b422`, the case fails for `## Operational impact` and for `## Removes`, each by name (executed). The places *Scope* item 13 says cite the list and restate none of it hold: a search for the three backticked headings outside the work item, the tests and `docs/` printed no other list of the headings a checker reads.

```iadd
confirms: round-1#4
```
What holds: `test_writes_the_same_bytes_at_each_run_and_replaces_a_cut_short_file` is gone from `tests/skills/test_pr_body.py`. `test_accepts_pr_md_above_the_heading_whatever_the_body_held` still writes over a stale file and a fresh one and asserts each result (read). `bin/test tests/skills/test_pr_body.py` passes in the narrow run below (executed). The frame sentence that still claims a red-seen S9 case is finding 2 above. It is the framer's to fold, and it stood before the fix.

What matched: the fold. Design *Scope* item 8, S17, the Grounding row on `CONTRIBUTING.md` and plan A14 with its rejected row say what `CONTRIBUTING.md` now says (read). *Scope* item 13 and S18 say what `templates/setup/config.md` and the case now hold (read). The new sentence of *Operational impact* *What it reads* says both headings stay English and the template lists them, which holds at `templates/setup/config.md:147-150` (read). The new item 10 clause on S17 and S18 says their cases were seen red against round 1's target, and the probe below shows it (executed).

What matched: the changelog fragment's new sentences. `CONTRIBUTING.md` has a contribution with no frame state the answers in its body. The inspector reads `frame/questions.md` and `routing.md` because two of H2's lines come from them. The template lists the two copied headings. Each holds at the coordinates above (read). The records' language and the pull request language are both English in `agentory/config.json`, so no `pr.<lang>.md` is owed.

What matched: `gaps.md` changed in no commit of the fix range, so no row of `## Not verified` left it (executed: `git diff --stat 36bd9b422..6ff48437d`).

## Not judged

| What | Location | Who answers |
|---|---|---|
| S15: the inspector suite's compare in the orchestrator's scratch names `36bd9b422` as its suite for both runs, round 1's target. `4ec75676e` changed step 2 of `agents/inspector.md` after it, so the runs measured step 2 without `frame/questions.md` and `routing.md`. Whether that run still answers the row is the orchestrator's call (read: `inspector-phase-2.md`, the `New suite` row) | `gaps.md` `## Not verified`, the S15 row | the orchestrator, whose result row is not written at the target |
| S7 at the pull request: the body arm on GitHub's runner | `gaps.md` `## Not verified`, the S7 row | the orchestrator, with `agentic pr-wait <N>` |
| The broad gate. Both phases label it `unverified` and each `gaps.md` row names the orchestrator, so the label is honest. With finding 1 and finding 2 open, the orchestrator's runs on the real path, its broad run and the inspector's spawn come after the round that leaves none open, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives | `gaps.md` `## Not verified` | the orchestrator, by contract rule 2 |
| S14 as behaviour. This round's proofer was spawned under the installed release's definition, and its prompt carried the new rule, so this round is no run under the new text. The S14 row of `gaps.md` still names "the proofer of the first round" as its answerer | `agents/proofer.md`, `gaps.md` `## Not verified`, the S14 row | the orchestrator, at the first proofer spawn of a release that carries this text |
| How GitHub renders the two sections above the fold | `gaps.md` `## Not verified` | the orchestrator, at the open pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py tests/skills/test_pr_body.py tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/text/test_review_axes.py -q`, in a `git clone --no-local` at `6ff48437d` | exit 0, 393 passed |
| `bin/agentic rules --check`, same clone | exit 0, all 193 check lines in 69 rule files hold |
| `CONTRIBUTING.md`, `agents/inspector.md` and `templates/setup/config.md` checked out at `36bd9b422`, then `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q -rf -k "two_sections_are_where or inspector_reads_pr_md or exclusion_list_holds"`, then the three files restored to `6ff48437d` | exit 1, 4 failed: the S17 case, the inspector's step 2 case, and the exclusion-list case for `## Operational impact` and for `## Removes`; 24 passed. `git status` was clean after the restore |
| `python3 skills/code-review/scripts/chain_check.py --baseline 47ff8bac1 --root . --worktree`, same clone, before the record | exit 0; the refusal at `round-1.md:47` that finding 1 quotes, the verifying-round lines for round 1's findings 2 to 4, the notices for no gate record and no inspection, and the seven test-pin notices at `frame/design.md:124`, `:129` and `:134` |
