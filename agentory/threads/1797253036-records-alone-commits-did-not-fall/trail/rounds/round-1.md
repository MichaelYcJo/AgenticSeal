# Review round 1: 1797253036-records-alone-commits-did-not-fall

```iadd
target: ad163ab1c against release/next
```

A finding round over the whole branch, `99a5f12ed..ad163ab1c`: the routing commit `8dc9c7ad8`, the frame `bdf9d120a`, the reading's row `4a1271e9c`, phase 1 in `ea62c4fdf` and `d7ea1b321`, its close `177cb0c4b`, and the Q1 repair `ad163ab1c`. The round worked in a `git clone --no-local` of the branch's worktree under its scratch directory, written `<scratch>` here; `<clone>` is that clone. It read issue #1938 with its nine comments and `routing.md` first. It then read the diff of `agents/`, `skills/` and `tests/`, with the code the changed sentences send a reader to: `skills/code-review/scripts/chain_check.py#records`, `skills/code-review/scripts/pr_body.py#read_item`, `lib/routing.py#declarations`, `skills/verify/scripts/unverified_check.py` and `skills/verify/scripts/broad_gate.py#LINES_UNCOMMITTED`. Only after that did it read `frame/plan.md` (*Judgments of the run* first, which holds no correction row), `frame/design.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, each whole at the target. No earlier round exists, so nothing is carried. The repository declares no `agentory/parity.json`, no `Pact` key and no `File length` key. The diff adds no case that drives a window or a process it does not own.

The crafter's account was read as claims. Claimed in `trail/phases/phase-1.md:7`: "The two `## Rule changes` operations of `frame/design.md` cite the full opening, which still names the same paragraph, so they stand as written." Found: the two `to` texts repeat each other, and the copy check refuses them once the settle writes them (finding 3). The other claims checked held: the Status cell `d7ea1b321` is the last commit of the phase's code and tests (`git log`), and the three seams this round broke each turned a case red (`## Probes`).

The new case file, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`, was read against its group. Its cases pin the points paragraph and the sentences that cite it, which no existing case covered; it declares no `TARGET`, so `agentic layout --pairs` names no pair for it.

## Findings

### 1. The `agentic unverified` step still commits its repair at its own step, before the one commit that row A5 puts before the preflight

```iadd
severity: should
kind: promise not shown
location: `skills/code-review/gate-to-pull-request.md:119-121`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:203-222`
evidence: executed `git grep -n -i -P "\b(and|then|,) commits?\b|\bcommits? (the|that|its|this|each|them|both|those|it)\b|is committed (before|once|at|alone)" -- agents 'skills/**/*.md' templates docs/running` at ad163ab1c; executed `git grep -n -F "names and commits it" -- .` (one line, `skills/code-review/gate-to-pull-request.md:121`, and no case); read `skills/verify/scripts/unverified_check.py:1-40`; read `skills/implement/orchestration.md:124-127`
```

Why it matters: row A5 of `frame/design.md` promises that, between the last round and the preflight, the orchestrator "commits every record written since the last point in one commit". The paragraph that the build placed in `skills/implement/orchestration.md:124-127` adds that "no step of this section or of the files it cites commits a record at that step alone". `skills/code-review/gate-to-pull-request.md` is one of those files. Its `agentic unverified` step, which runs after the drain and before the records check, still says: "on 1 it repairs the section the output names and commits it". An orchestrator that follows that line makes a commit of records alone at that step, apart from the commit before the preflight. That is the kind of commit #1938 was reopened to remove. No reader needs the repair committed at that step: `agentic unverified` reads each `gaps.md` from the files (`unverified_check.py`, "this command walks a tree for every `gaps.md`"), not from HEAD. The new case file pins the gate paragraph's new order and does not hold this line, so the suite passes with it standing.

The listing above is a search on wording, so it is a sample (contract rules 12 and 19). It printed this line and the two of finding 2. The other lines it printed order a commit at a point of the paragraph, or are the closing records after the verdict.

```markdown
Then it runs `agentic unverified <item>`, `<item>` being the work item's
directory, and reads the exit code directly; on 1 it repairs the section
the output names, and the repair waits uncommitted for the one commit of
the paragraph opening **Run `agentic pr-body <item> --records` on the working
tree** below, since the command reads the files and not HEAD. Each row the
command prints as open whose
```

```python
# tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py,
# in test_the_records_check_runs_on_the_working_tree_before_the_one_commit
    assert "the output names and commits it" not in gate
    assert "the repair waits uncommitted for the one commit of the paragraph opening" in gate
```

```iadd
verdict: fixed 1b228dcdd
answer: Applied the paste-ready sentence in `skills/code-review/gate-to-pull-request.md`, rewrapped; the `agentic unverified` repair now waits uncommitted for the one commit of the records-check paragraph. The case pins it in `test_the_records_check_runs_on_the_working_tree_before_the_one_commit`; with "the output names and commits it" put back, `agentic mutate` ended red. Reran the finding's `git grep -n -i -P` at HEAD (a sample, by wording); the lines that still order a commit stand for these reasons. `skills/code-review/orchestration.md:107` commits a repair before a fix pass, a crafter spawn and so a point. Its `:192`, `:300` and `:537` are the fold's commit before the resumed pass, the close blocks of a stop that go to the gate, and the gate's own record. `skills/code-review/gate-to-pull-request.md:216` repairs a record the body refused after the verdict, closing records that owe no inspector. `skills/implement/orchestration.md:218`, `:353` and `:386` commit rows and folds before the spawn or resume of a crafter or a proofer that reads them, and `:473`, `:692` and `:700` cite the points paragraph. `skills/implement/SKILL.md:554` says a phase's records stand in no commit of their own. `skills/implement/multi-repository.md:19` and `skills/legacy-parity/SKILL.md:41` commit files outside the records, and `templates/setup/config.md:765` is setup.
```

### 2. Two more sentences order a commit of records at a step that is not one of the points

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/gate-to-pull-request.md:268-274`, `skills/implement/orchestration.md:1241-1242`
evidence: executed the `git grep -n -i -P` of finding 1 at ad163ab1c; executed `git grep -n -F "commits the row before its" -- .` and `git grep -n -F "commit what it changed in the records" -- .` (no case pins either); read `skills/implement/orchestration.md:138-141`; read `skills/code-review/gate-to-pull-request.md:133-136` and `:169-171`
```

Why it matters: each sentence gives the orchestrator a commit of records alone that the points paragraph does not give.

- `skills/code-review/gate-to-pull-request.md:268-274`, the repair after a `withheld` verdict: "commit what it changed in the records, run `agentic pr-body <item> --records`, and spawn the inspector again". That is the old order that row A5 replaced on the main path. The build's own paragraph says why the check now runs first: "so a record the body would refuse is repaired inside that commit, before the inspector reads it" (`:169-171`). On this path a record that `agentic pr-body` refuses still costs a second commit before the inspector's spawn.
- `skills/implement/orchestration.md:1241-1242`, a correction the person gave that is kept for later runs: "The orchestrator commits the row before its next spawn or resume of that work item". A framer's spawn is a spawn, and the points paragraph says "A framer's spawn is no point: a fold's framer reads the rows uncommitted" (`:138-141`). Where the next spawn is a fold's framer, the row gets a commit of its own.

`frame/design.md` G10 lists the second sentence as one that "holds", on the ground that the next spawn and the inspector's spawn are points. The framer's spawn is the case that ground misses. The first sentence is a further place, which the `left to the build` row of `frame/plan.md` *Alternatives considered* gives to the build.

```markdown
<!-- skills/code-review/gate-to-pull-request.md:271-274 -->
reaches every statement of the fact* states for a change of the
orchestrator's own to the records, run `agentic pr-body <item> --records` on
the working tree and repair what it refuses, commit what it changed in the
records in one commit, and spawn the inspector again at the new
HEAD, giving a repaired body to a pull request already open once the verdict
```

```markdown
<!-- skills/implement/orchestration.md:1241-1242 -->
in progress, never a copy in two. The orchestrator commits the row at the
next point the paragraph opening **The orchestrator commits its records at
the points** of *Orchestrator: the order inside a ticket* gives, and at the
latest in the commit before the preflight.
```

The fix pass runs `tests/text/test_no_passage_is_pasted_into_a_second_file.py` after the second edit, since the citation also stands in other files.

```iadd
verdict: fixed 1b228dcdd
answer: Both sentences rewritten. The repair after a `withheld` verdict runs `agentic pr-body <item> --records` on the working tree first and commits once, in `skills/code-review/gate-to-pull-request.md`. A person's correction row is committed at the next point and before the inspector's spawn, citing the points paragraph by its prefix, in `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written*, since a framer's spawn is no point. The wording differs from the paste-ready fix, which said "at the latest in the commit before the preflight": the row can be written after the preflight, and the old sentence's "before it spawns the inspector" had to stay. Cases: the first sentence in the gate case, the second in new `test_a_persons_correction_row_waits_for_the_next_point`; `agentic mutate` of each old order put back ended red. `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py` quoted the old second sentence and now quotes the new one. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` ran after the edit and failed once on a 17-word run shared with `skills/implement/fix-pass.md`; the sentence was reworded and the check passes.
```

### 3. The two `## Rule changes` texts repeat each other, and the copy check refuses them once the settle writes them

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:139-146`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:151`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:127`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 99a5f12ed --root <clone> --worktree`; executed in `<clone>` both `to` texts written into `docs/checks/the-routing-check.md:14-17` and `docs/forms/the-round-record.md:114`, then `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q` (1 failed), then restored; executed the same with the texts of the fix below (with `tests/behaviour/test_docs_line_wrap.py`, 59 passed), and the chain check again over the design holding them (no `repeats a passage` notice), then restored; read `trail/phases/phase-1.md:7`
```

Why it matters: the settling session writes each `to` into `docs/` as it stands. The chain check names both, and this round's run printed:

- At `frame/design.md:139`: this `to` repeats a passage of `docs/forms/the-round-record.md`: 6 of its runs of 15 words stand there, one of them "as the paragraph opening the orchestrator commits its records at the points where a committed".
- At `frame/design.md:151`: this `to` repeats a passage of `docs/checks/the-routing-check.md`: 6 of its runs of 15 words stand there, one of them "as the paragraph opening the orchestrator commits its records at the points where a committed".

With both texts written into `docs/`, the copy check failed: "docs/checks/the-routing-check.md and docs/forms/the-round-record.md share 6 runs of 15 words; the longest is 20 words". So the settle that applies these operations turns the suite red. The cause is H1's second sentence (`frame/design.md:127`), which tells every other place to cite the paragraph by its whole opening sentence. The build met the same refusal in the skill files and cited a shorter prefix there (`trail/phases/phase-1.md:7`), but it left both `to` texts and H1 as they were.

A `## Rule changes` text is rewritten in place, with a correction row for H1, as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives the orchestrator. These texts passed the copy check and cleared the chain check's notice in the probe:

```yaml
  to: The
    declaration is written before the first edit because the orchestrator
    writes `routing.md` before it edits anything else and commits it in
    the work item's first commit (`skills/implement/orchestration.md`
    *Orchestrator: the order inside a ticket*, the paragraph opening **The
    orchestrator commits its records at the points**). No check stands
    between a session and its first edit.
```

```yaml
  to: commits it, once for the whole pass, at the point that follows the pass, which the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* names: before a verifying round's spawn, since that round can read only what a commit holds, and otherwise in the commit before the preflight.
```

The correction row for H1 says that each other place cites the paragraph as "the paragraph opening **The orchestrator commits its records at the points**", the prefix the skill files already use.

```iadd
verdict: fixed 468447c05
answer: Met by the orchestrator's rewrite of both `## Rule changes` `to` texts in `frame/design.md` and its correction row for H1, as the coordinator's message names; this pass changed no line of them. The tree's own citations already use the prefix.
```

### 4. A row of `## Removes` names where the removed rule lands and not what it caught against what it cost

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:160`
evidence: read `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes**; read `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:157-162`
```

Why it matters: `agentic pr-body` copies `## Removes` into the pull request body. `CONTRIBUTING.md` asks that a change adding a rule name what each removed rule "caught against what it costs". The rows for `routing.md`, the reading's row, the round record and the gate's two commits each say what the rule caught and what it cost. The row for "In a commit of its own" for a correction or a repair says only where it lands: "H1: the commit before the spawn that reads it, or before the close that names it (rows A4 and A8)". A reader of the body cannot weigh that removal.

```markdown
| "In a commit of its own" for a correction or a repair that a builder's hand-back names | `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*; `skills/implement/fix-pass.md` *The narrow set, then the read of the range*; `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* | H1: the commit before the spawn that reads it, or before the close that names it (rows A4 and A8). It caught nothing: the spawn and the close still read the correction committed. It cost a commit apart from the other records of the same point (G1 rows e and g) |
```

```iadd
verdict: fixed 468447c05
answer: Met by the orchestrator's rewrite of the `## Removes` row on "In a commit of its own" in `frame/design.md`, which now says what it caught and cost; this pass changed no line of it.
```

## Confirmations

What matched: whether the change does what the reopened issue asks. The reopening reports that the commits of records alone did not fall and asks which parties' records still stand in commits of their own. The diff replaces each step-level commit order that design G10 lists with one paragraph of points (`skills/implement/orchestration.md:124-166`) and has each listed step cite it, read in the diff at ad163ab1c. Findings 1 and 2 name the steps it leaves.

What matched: whether what worked before still works. The chain check's records arm reads each round's `target:` line and each `fixed` commit, not the commit that carries a record (`skills/code-review/scripts/chain_check.py#records`). `agentic pr-body --records` reads the record files (`pr_body.py#read_item`). The `PreToolUse` hook finds `routing.md` in the worktree's files (`lib/routing.py#declarations`). So a record that waits uncommitted is read the same, read. The narrow runs and the tree-wide text checks passed, executed (`## Probes`).

What matched: whether the tests protect the change. The diff moves or rewrites three sentences that existing cases held. This round broke each one in its clone, and each break turned a case red, executed (`## Probes`).

## Nits

| What differs | Location |
|---|---|
| *Scope* item 3 places the phase's one-commit sentence in the paragraph opening **`plan.md`'s Phases table is the task list**; the build put it in a paragraph of its own right after it (`skills/implement/SKILL.md:551-558`), which every builder reads the same | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md` *Scope* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the commits of records alone fall on a real run under these rules (row A1) | `agentory/threads/1797253036-records-alone-commits-did-not-fall/gaps.md` `## Not verified` | the session that runs #1940's three issues again on the release that carries this work |
| The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck; this round ran narrow modules only, and the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_frame_names_what_the_build_fills.py tests/text/test_the_rules_have_one_owner.py -q -p no:randomly` in `<clone>` at ad163ab1c | 149 passed |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_docs_line_wrap.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_broad_gate_rule.py -q` | 112 passed |
| Break: `skills/code-review/gate-to-pull-request.md` "in one commit." put back as "in one commit or in two.", then the new case file, `test_the_inspector_inspects.py` and `test_the_rules_have_one_owner.py`; restored | 2 failed: `test_the_records_check_runs_on_the_working_tree_before_the_one_commit`, `TestDefinition::test_the_gate_and_the_inspector_start_together` |
| Break: `skills/code-review/orchestration.md` "That commit holds `trail/rounds/round-N.md` alone." put back, then the new case file and `test_the_rules_have_one_owner.py`; restored | 1 failed: `test_a_round_record_waits_for_its_fix_pass_and_reaches_the_branch_once` |
| Break: `skills/implement/framing.md` "hand the frame back" put back as "commit the frame", then the new case file and `test_a_frame_names_what_the_build_fills.py`; restored | 2 failed: `test_a_phase_commits_its_records_in_one_commit_and_the_framer_commits_nothing`, `test_a_commit_the_branch_does_not_hold_is_named_only_where_a_main_or_release_ref_holds_it` |
| Settle probe: both `to` texts of `frame/design.md` `## Rule changes` written into `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md`, then `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`; restored | 1 failed: the two files share 6 runs of 15 words (finding 3) |
| The same with finding 3's texts, adding `tests/behaviour/test_docs_line_wrap.py`; restored | 59 passed |
| `python3 skills/code-review/scripts/chain_check.py --baseline 99a5f12ed --root <clone> --worktree` over the design holding finding 3's texts; restored | no `repeats a passage` notice |
| `python3 skills/code-review/scripts/chain_check.py --baseline 99a5f12ed --root <root> --worktree` in the branch's worktree, with this record written and not committed | it read the uncommitted record and named its four findings as open; it did not exercise whether a verifying round is owed after closes, which the second row of `gaps.md` `## Not verified` still gives the orchestrator |
