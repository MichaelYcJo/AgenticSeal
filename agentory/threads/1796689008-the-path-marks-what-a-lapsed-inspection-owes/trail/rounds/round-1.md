# Review round 1: 1796689008-the-path-marks-what-a-lapsed-inspection-owes

```iadd
target: f62826dee against e8a519ff1
```

This is the work item's first round, so no earlier record carries a coordinate or a close. The orchestrator's prompt, the commit messages, `trail/phases/phase-1.md`, `gaps.md` and the docstrings were read as claims. The range `e8a519ff1..f62826dee` holds no merge, and the repository declares no `agentory/parity.json`. The orchestrator's two rows of *Judgments of the run* at `frame/plan.md:69` name two frame statements phase 1 departed from. This round read both against the build and found each departure as the phase record states it, so each is a finding below of the kind `acted-on record`, located in the frame, which sends it to the framer's fold. Findings 3 and 4 are this round's own, in frame sentences too, and take the same kind.

## Findings

### 1. A4's failure scenario says a merge reached through another merge gives no base, and the build gives that merge's branch tip and reads a lapse it brings as none

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/plan.md:21`
evidence: executed `bin/test tests/skills/test_tmp_round1.py -q -s -p no:xdist` in the round's scratch clone at the target, its cases `test_tmp_a4_merge_of_another_branch` and `test_tmp_a4_merge_reached_through_another_merge`; executed `git grep -n -F -e 'reached through another merge' -e 'gives no base' -- .` at the target; read `lib/merged_base.py:16-19`, `lib/merged_base.py:40-47`
```

Why it matters: A4 is the `chosen` row that H2 and the base of the lapse stand on. Its failure scenario is the cost the fold weighs the choice by. It says that "a merge of the base made somewhere other than HEAD's first-parent line, as a merge reached through another merge, gives no base, and the base's commits it brought read as following the verdict". The build does otherwise, and the probe shows it.

- A branch `other` merged in after a `cleared` verdict, with a commit of its own outside the records: `second_parent` gives `other`'s tip, and the drawing ends at `inspection 1` with no step marked and nothing on stderr. The commit of `other` is a commit after the verdict that touches a path outside the closing records, and the inspection arm, asked with the pull request's base, reads it as a lapse.
- The base merged into `other` and `other` merged into the branch after the verdict, A4's own example: `second_parent` gives `other`'s tip and not None, and the drawing again ends at `inspection 1` with nothing on stderr.

So the edge is the opposite of what A4 says. It is no false lapse from the base's commits. It is a lapse not read, a drawing that ends at `end` while the pull request's check says the inspector runs again, which is #1856's defect in a narrower case. `lib/merged_base.py:16-19` already states it that way ("A merge of another branch gives that branch's tip"), and so does the hook's docstring among its wrong allows ("one after a merge of a branch other than the base"). The fold weighs A4 against the corrected scenario. The search printed only `frame/plan.md:21` and the phase record, which no later step acts on. It is a sample under contract rules 12 and 19.

```markdown
| A4. The lapse is read against the base `lib/merged_base.py` gives, the second parent of the newest merge on HEAD's first-parent line, or the base the verdict's `target:` line names where that line holds no merge (H2) | Nothing judges that the newest merge brought the base. Where the newest merge on HEAD's first-parent line merged another branch, the base is that branch's tip, so that branch's own commits, and whatever it merged from the base, read as the base's and not as following the verdict: a lapse they bring is not read, and the drawing ends at `end` while the pull request's check, asked with the pull request's base, says the inspector runs again. The hook reads the same base and has the same wrong allow | chosen: it is the base the hook already reads to tell a run that has ended (G6), and it reads a clean merge of a moved base as no lapse (G3), as `docs/forms/the-inspection.md` *The three states* defines it |
```

```iadd
verdict: fixed ec91c5a18
answer: The fold rewrote A4's failure scenario to the wrong allow a merge of another branch gives (ec91c5a18), and `gaps.md` `## Not done` no longer holds the row that asked for the fold. `lib/merged_base.py`'s docstring already said so after 75ac396ab. The build changed no code for this finding.
```

### 2. S8 and H1 say a lapse is not read where git fails, and a `rev-list` or `diff-tree` of the reading that exits non-zero reads as no later commit

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md:62`, `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md:70`
evidence: executed `bin/test tests/skills/test_tmp_round1.py -q -s -p no:xdist` in the round's scratch clone at the target, its case `test_tmp_s8_rev_list_exits_non_zero`; executed `git grep -n -F 'git fails' -- .` at the target; read `skills/code-review/scripts/chain_check.py:444-448`, `skills/code-review/scripts/chain_check.py:1056-1063`, `skills/code-review/scripts/chain_check.py:1110-1134`, `skills/code-review/scripts/run_path.py:972-1002`
```

Why it matters: S8 and H1 both list "git fails" among the cases where whether the inspection has lapsed is not read, with no step to come and one line on stderr. The build holds that for a git that does not start or does not finish (`GITCMD.Failed` at `run_path.py:994-995`), for the base's `rev-parse` (`run_path.py:988-992`), and for a reading that raises (`run_path.py:996-997`). Inside `chain_check.py#follows`, `git()` returns None on a non-zero exit (`chain_check.py:444-448`). The `rev-list` then reads as no commit (`(out or "")`, `chain_check.py:1114-1123`), and `touched` reads as no path (`chain_check.py:1131`). With the `rev-list` made to exit non-zero, the probe drew the run ending at `inspection 1`, no step marked and no line on stderr. The inspector withholds on a frame sentence that HEAD contradicts. The phase record and `gaps.md` `## Not done` say why the build stops there: the repair is a change of `follows`, which the pull request's check asks too, and *Scope* leaves it untouched. The search printed S8, H1, the `gaps.md` row and the phase record. The fix below covers S8 and H1, and the row already states the narrowed fact. The search is a sample under contract rules 12 and 19.

```markdown
In S8's *Given / When / Then* cell and H1's **Not read** clause, in place of "git fails":
git does not start or does not finish, the `rev-parse` of the base exits non-zero, the reading raises,
and add, after each: A `rev-list` or `diff-tree` that `chain_check.py#follows` starts and that exits non-zero reads there as no later commit, as it does for the pull request's check and the hook, so the verdict reads as held (`gaps.md` `## Not done`).
```

```iadd
verdict: fixed 46dddc4a5
answer: The fold narrowed S8 and H1 to the failures the build reads (ec91c5a18) and names a non-zero rev-list or diff-tree inside the reading as out of scope; the build already read it so. `gaps.md` `## Not done` row 1 now says the frame names it out of scope, and drops its claim that S8 lists it. The build changed no code for this finding.
```

### 3. *Scope* item 5 says the case G7 names holds S1 and S6, and the rebuilt case holds S6 and S7

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md:40`
evidence: read `tests/skills/test_run_path.py:739-760`, `tests/skills/test_run_path.py:762-778`; executed `git grep -n -F 'holds S1 and S6' -- .` at the target, which printed `frame/design.md:40` alone
```

Why it matters: *Scope* item 5 says the case's "`cleared` members move to verdict blocks that name a base no later commit reaches, so the case holds S1 and S6". The build left every verdict base at the first commit and gave the `cleared` members no repair (`repair=[]`, `test_run_path.py:742-744`). The case's docstring names S6 and S7, and its `undecided` member keeps the two-file repair and holds S7 (`test_run_path.py:744`, `750-754`). S1 is held by a new case, `test_accepts_the_round_the_gate_and_the_inspection_a_lapse_owes` (`test_run_path.py:762`). This round reads that split as sound, since each promise has a case that can fail. But the inspector reads *Scope* item 5 as what the work did, and HEAD contradicts it. The fix restates the item as built. S6's *Verifiable how* cell (`frame/design.md:60`) cites the item and needs no change of its own.

```markdown
5. **The places G7 names**, each rewritten where it stands: the paragraph on the marked step of `run_path.py`'s module docstring, the comment above the two arms in its flow, and the case of `tests/skills/test_run_path.py` that G7 names. Its `cleared` members are followed by no commit but the closing records, so the case holds S6, and its `undecided` member keeps the repair and holds S7. S1 is held by a case of its own. S1, S6, S7.
```

```iadd
verdict: fixed ec91c5a18
answer: The fold rewrote Scope item 5 as built: the cleared members are followed by no commit but the closing records and hold S6, the undecided member holds S7, S1 has a case of its own. HEAD's case and the item agree; no other file needed a change.
```

### 4. `## Rule changes` leaves the hook's row saying it keeps a work item where `pr_body.py` or a module it loads is absent, and the hook now also keeps one where `lib/merged_base.py` is absent

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md:73-84`, `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md:28`
evidence: read `docs/running/what-a-script-gates.md:113`, `hooks/ask-under-automation.py:65-70`, `hooks/ask-under-automation.py:228-232`, `tests/hooks/test_ask_under_automation.py:320-341`; executed `git grep -c -F 'where `pr_body.py` or a module it loads is absent or raises' -- docs` at the target, which printed `docs/running/what-a-script-gates.md:1`
```

Why it matters: the hook's row of `docs/running/what-a-script-gates.md` *The checks* says the hook "keeps a work item, and so refuses as it would without the inspection, where `pr_body.py` or a module it loads is absent or raises". After this work the hook loads `lib/merged_base.py` beside `pr_body.py` (`hooks/ask-under-automation.py:238-241`), and its absence also keeps the work item. The hook's docstring says so (`hooks/ask-under-automation.py:65-70`, `228-232`), and `test_refuses_where_the_plugin_holds_no_merged_base_module` pins it. `lib/merged_base.py` is no module `pr_body.py` loads, so after the settle the policy row lists one fewer cause of a refusal than the gate has. A reader who weighs the gate by that row, as `CONTRIBUTING.md` *What a change to a gate must carry* asks of a change to a gate, misses it. G8 (`frame/design.md:28`) says the hook's row is kept, and the two operations change only the `agentic path` row. The `from` text below occurs once in the policy root.

```markdown
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: keeps a work item, and so refuses as it would without the inspection, where `pr_body.py` or a module it loads is absent or raises, or a git command of that reading does not start;
  to: keeps a work item, and so refuses as it would without the inspection, where `pr_body.py`, `lib/merged_base.py` or a module either loads is absent or raises, or a git command of that reading does not start;
```

G8's sentence on the hook's row then reads: "The row of the hook in the same table states the base the hook reads, which this work keeps, and the modules whose absence keeps a work item, to which this work adds `lib/merged_base.py`."

```iadd
verdict: fixed 46dddc4a5
answer: The fold added a third operation on the hook's row (ec91c5a18), and G8 names both rows. `gaps.md` `## Not verified` row 3 now says three operations over the two rows. The hook's own docstring and its absent-module case already stated the cause. The policy row of the docs still holds the old text once, as the settle rewrites it by the third operation.
```

## Confirmations

What matched: the narrow set of phase 1's *Verified by* cell passed in the round's scratch clone at the target: `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q` printed `393 passed`, and `bin/agentic layout --check` exited 0, executed. `uvx ruff check` and `uvx ruff format --check` over the six changed Python files passed, executed. That narrow lint is no stand-in for the broad gate.

What matched: S1, S2, S3, S4, S5 and S8 each have a case in `tests/skills/test_run_path.py:762-907`, and S6 and S7 have the rebuilt case at `tests/skills/test_run_path.py:739-760`, read. Each case asserts the steps and the stderr lines that its scenario's row names. The S1 case asserts that the verdict's decision stays `("cleared?", "yes")` (`test_run_path.py:776-777`), as H1 states. The build claims S5 was seen red with the base of H2 replaced by the verdict's own. The probe `test_tmp_s5_red_without_the_merged_base` ran the S5 case with `MERGED_BASE.second_parent` returning None, and the case failed, executed. The phase record says S1 to S4 and S8 were seen red against `89e63d3af`, which adds only records to `66ce00fd8`. That claim was read and not re-run: the S8 members assert one line opening with `LAPSE_NOT_READ`'s words, which no code before #1856 writes.

What matched: the real-path runs that phase 1's *Verified by* cell gives the build, S1, S3, S5 and S9, show in `trail/phases/phase-1.md:26-33` with their output, read. The before-this-work side of S9 is held by the hook's existing cases of a clean merge and a merge resolved by hand, which passed in the narrow set.

What matched: H2 matches `lib/merged_base.py:40-47` word for word, read. It gives the third id of `git rev-list -n 1 --merges --first-parent --parents HEAD`, or None for fewer than three ids, a non-zero exit among them. It starts git through `lib/gitcmd.py`, so a git that does not start raises `Failed`. The floor census holds it to Python 3.9, and the floor case passed in the narrow set. The hook passes `merged.second_parent(cwd)` to `cleared_at_head` (`hooks/ask-under-automation.py:241`). `NEWEST_MERGE` is gone from the hook and stands only in `lib/merged_base.py`, as `## Removes` row 1 states, executed: `git grep -n NEWEST_MERGE` at the target. `run_path.py` and the hook reach the module through `sibling.load`, which runs one instance per process (`lib/sibling.py`, `load`). So `GITCMD.Failed` at `run_path.py:995` is the class `second_parent` raises, read.

What matched: H1's three answers hold in `run_path.py:972-1002` and `run_path.py:1063-1069`, except for "git fails", which is finding 2, read. **Lapsed** is a kind in `CHAIN.LATER`. Then an inspection to come numbered `len(inspections) + 1` is appended, which is one past the last verdict block, since a newest `cleared` block appends nothing in `_inspections`. Then the two arms are asked with the bases they are asked with after `withheld`. **Held** is `behind is None`. **Not read** covers `_checkout`'s reasons, the base not resolving, `Failed`, any other raise, `unseen` and `off`. Each appends one `LAPSE_NOT_READ` note, which `main` prints after `agentic path:` (`run_path.py:1306`). A newest `undecided` verdict passes neither branch. The body's section, `flow(item, closing=False)`, reaches none of it, so S10 holds, read. Only `_lapsed` reads `Step.base` of an inspection (`run_path.py:987`, `1071`, `1079`), as the phase record says, read.

What matched: the two operations of `## Rule changes` were read against the `agentic path` row of `docs/running/what-a-script-gates.md:117`, as phase 1's *Verified by* cell gives this round. Each `from` occurs once in the file, executed: `git grep -c -F` of each at the target printed `1`. Each `to` states what `run_path.py` does at the target. Finding 4 names the row that the operations leave out.

What matched: `## Removes` row 2 holds. The module docstring's paragraph on the marked step (`run_path.py:74-118`) and the comment in `flow` (`run_path.py:1056-1062`) now state H1 where the old sentences stood, read. A16's `left to the build` row was read against the phase record's search. This round also ran `git grep -n -i -E` for a cleared verdict near "end", "ends" or "no step", and `git grep -n -E "second parent|first-parent line"`, outside `agentory/` and the changelog, at the target. The searches printed the hook's base in `README.md:386`, `docs/running/the-run.md:66`, `lib/routing.py:109` and `lib/routing.py:407`, none of which states the base's command or that no arm is asked, and the hook's row named in finding 4, executed. Both searches are samples under contract rule 12. A sentence stating the fact in other words outside them stays unread.

What matched: phase 1's `left to the build` choices are judged as code and hold, read. `_lapsed` repeats `_asked`'s `rev-parse` of the base because it computes the base from the checkout first. The case of `test_merged_base.py` on two merges covers an order that the case on one merge cannot, and each of its four cases covers a branch of `second_parent` that the hook's and the drawing's cases reach only through the whole reader.

What matched: `gaps.md` labels the broad gate `unverified` and names the orchestrator, which is honest, read. Its row says phase 1 ran "the *Phase boundary* set `trail/phases/phase-1.md` names". `trail/phases/phase-1.md` names no such set and records no `tests/behaviour` run. The row's reader runs the broad gate either way, so that sentence changes nothing it does and is no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The Linux and Windows legs of the `test.yml` dispatch on the branch, run 47957313220 at `f62826dee`, still in progress when this round was written | `gaps.md` `## Not verified`, row 2 | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the format check of `agentory/config.json`'s `Broad gate` key | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| Whether `agentic path`, run for a work item from a checkout of a branch other than its own, such as the release branch after the work item merged, owes a reading the frame states. There the lapse is read against that checkout's newest first-parent merge, which can be another work item's tip, where before this work the drawing ended at `end`. The frame names that reader nowhere, and this round did not probe it | `skills/code-review/scripts/run_path.py:986-987` | the orchestrator, at the fold that answers findings 1 to 4 |
| The first application of the two operations of `## Rule changes`, and of finding 4's where the fold takes it | `gaps.md` `## Not verified`, row 3 | the settling session, in the settle after the release |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_round1.py -q -s -p no:xdist`, in the round's scratch clone at the target, the probe file under `tests/skills/` | exit 0. The run also collected the imported `Test_flow` class and printed `123 passed`. `test_tmp_s5_red_without_the_merged_base`: the S5 case raised `AssertionError` with `second_parent` returning None. `test_tmp_a4_merge_of_another_branch`: `second_parent == other's tip: True`, last steps `['fix 1', 'gate 1', 'inspection 1']`, notes `[]`. `test_tmp_a4_merge_reached_through_another_merge`: `second_parent is None: False`, `== other's tip: True`, last steps `['fix 1', 'gate 1', 'inspection 1']`, notes `[]`. `test_tmp_s8_rev_list_exits_non_zero`: last steps `['fix 1', 'gate 1', 'inspection 1']`, notes `[]` |
| `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q` | exit 0, `393 passed in 33.75s` |
| `bin/agentic layout --check` | exit 0, `178 files read, 0 refused, 74 declare no TARGET` |
