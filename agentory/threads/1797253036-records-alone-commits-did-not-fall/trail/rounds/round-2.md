# Review round 2: 1797253036-records-alone-commits-did-not-fall

```iadd
target: 9e10231c1, fixes ad163ab1c..9e10231c1
```

A verifying round over `ad163ab1c..9e10231c1`, whose range holds a merge of the base, so it was read as `skills/code-review/merge-round.md` states. The branch's own commits are round 1's record `b9f63e2d0`, the orchestrator's in-place rewrite of the two `## Rule changes` `to` texts and of a `## Removes` row with H1's correction row `468447c05`, the nit's correction row `7ec943543`, the fix commit `1b228dcdd`, and round 1's closes `16a8ab3c7`. The merge `9e10231c1` brings in the release branch's squashes of #1969, #1968 and #1970 (`df8b823c`, `e58f1b5a`, `c2520eb8`). `git show --remerge-diff 9e10231c1` names only `frame/plan.md`, where the merge commit adds a row of *Judgments of the run*. The round worked in a `git clone --no-local` of the branch's worktree under its scratch directory, written `<scratch>` here; `<clone>` is that clone. It read round 1's record first, then issue #1938 with its comments and `routing.md`, then the fix diff and the merge's resolution with the code they send a reader to, then the merged-in text of `agents/`, `skills/`, `templates/` and `docs/`. Only after that did it read `frame/plan.md` (*Judgments of the run* first, whose correction rows it read the frame by), `frame/design.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and round 1's record whole at the target. The repository declares no `agentory/parity.json`, no `Pact` key and no `File length` key, and the fix diff adds no case that drives a window or a process it does not own.

Carried from round 1 and not re-established: what `chain_check.py#records`, `pr_body.py#read_item` and `lib/routing.py#declarations` read, and the three breaks of phase 1's seams, which the fix diff does not touch. Re-run: finding 1's two searches, finding 2's two searches, and finding 3's settle probe with the texts the orchestrator wrote (`## Probes`).

The merged tree was held against this work item. The merged-in lines of `agents/`, `skills/`, `templates/` and `docs/` that name a commit (`git diff 16a8ab3c7 9e10231c1` over those paths) are the inspector's audited commit and the layout's never-committed root. None of them orders a commit of records at a step that is no point of the paragraph opening **The orchestrator commits its records at the points**. #1969's new paragraph of *Under agentic* writes a row of *Judgments of the run* before the first round, and the round's spawn is a point. One merged-in rule contradicts this work item's records: #1970's `docs/` row of `skills/implement/SKILL.md` *Document layout* has the build write its design's operations into the policy root in its own pull request (finding 1).

The fix diff's new case, `test_a_persons_correction_row_waits_for_the_next_point`, was read against `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py`, whose case pins the same new sentence. The new case's assertion that the old sentence is gone holds what that case does not, since the other case would pass with both sentences standing.

## Findings

### 1. The build leaves its two `## Rule changes` operations to the settle, where the merged tree has the build write them in this pull request

```iadd
severity: must
kind: acted-on record
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/plan.md:68`, `docs/checks/the-routing-check.md:14-17`, `docs/forms/the-round-record.md:114`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/gaps.md:14`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:127`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/plan.md:52`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/questions.md:14`
evidence: read `skills/implement/SKILL.md:62` at 9e10231c1, the `docs/` row as `c2520eb8` wrote it; read `agentory/threads/1797253035-policy-documents-state-the-old-rule-until-the-settle/frame/plan.md:50`; executed `git show --remerge-diff 9e10231c1`; executed `grep -n -i settle` over this work item's `frame/*.md`, `gaps.md` and `changelog.md` at 9e10231c1; executed in `<clone>` both `to` texts written into `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md`, then `bin/test` over seven modules that read those files (177 passed), `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <clone> --worktree` (no notice on the design) and `bin/agentic rules --check` (exit 0), then restored
```

Why it matters: the merge brings #1970's rule into this branch. The `docs/` row of `skills/implement/SKILL.md` *Document layout* now says that a work item whose subject is the code "states the rules its work changes in `## Rule changes`, and its build writes each operation into the policy root in the work item's own pull request". It adds: "The build is not finished while an operation's `to` does not stand there", and "a round reads an operation the diff does not hold as a departure from the frame". This work item's subject is the code, its design holds two operations, and its diff writes neither into `docs/`.

The row the merge commit added to *Judgments of the run* answers "At the settle, as before". Its ground is that phase 1 and the fix pass ended before #1970 merged, and that the rule's last sentence gives the settle "an operation no build wrote, as in a design built before this rule". That sentence says what the settle does with an operation it meets unwritten. It gives no open work item leave to skip the write, and this pull request merges after the rule. #1970's own plan put #1970 first for this reason: "With this work merged first, its frame reads the builder among the readers of `## Rule changes` in the tree" (its `frame/plan.md:50`). `skills/code-review/merge-round.md` adds that "No part of this read is left to the settle".

Left to the settle, the two documents state the orders this work removes, from this merge until the settle. `docs/checks/the-routing-check.md:14-17` says the orchestrator "writes and commits `routing.md` before it edits anything else". `docs/forms/the-round-record.md:114` says the orchestrator commits the round record "before it reads whether a round follows the pass". A reader of the form who follows it makes the records commit this work removes from the skills. That is the defect #1970's title names: "the policy documents stated the old rule from a merge until the settle".

The write is safe to make now. With both `to` texts written into `docs/`, the copy check, the line wrap check and the five other modules that read the two files passed, the chain check printed no notice on the design, and `agentic rules --check` exited 0 (`## Probes`).

The `grep` above printed four other statements of the same fact, and the fix reaches each. It is a search on one word, so it is a sample (contract rules 12 and 19).

- `gaps.md:14`, under `## Not done`, says the two documents "are unchanged: the frame's `## Rule changes` gives their two sentences to the settle". This is the fix pass's.
- H1's `Read by` cell (`frame/design.md:127`) names "the settling session, which writes the `to` of both operations". This takes a correction row.
- The #1970 row of *Overlap with the release* (`frame/plan.md:52`) names this work as the one that "Merges first". It also says "Merged before #1970, this work's operations reach `docs/` at the settle under the rule in force". The merge `9e10231c1` brought #1970's rule into this branch first, so this also takes a correction row.
- Q1's options (`frame/questions.md:14`) say "two policy sentences change at the settle". The row's keeper rewords it.

The two document edits, the fix pass's:

```markdown
<!-- docs/checks/the-routing-check.md:14-17 -->
declaration is written before the first edit because the orchestrator
writes `routing.md` before it edits anything else and commits it in
the work item's first commit (`skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket*, the paragraph opening **The
orchestrator commits its records at the points**). No check stands
between a session and its first edit.
```

```markdown
<!-- docs/forms/the-round-record.md:114, the sentence's first clause; the rest of the line stays -->
commits it, once for the whole pass, at the point that follows the pass, which the paragraph opening **The orchestrator commits its records at the points** of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* names: before a verifying round's spawn, since that round can read only what a commit holds, and otherwise in the commit before the preflight.
```

```markdown
<!-- gaps.md:14, under ## Not done -->
- closed: `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md` hold the two `to` texts of `frame/design.md` `## Rule changes`, written by this work item's build as the `docs/` row of `skills/implement/SKILL.md` *Document layout* states.
```

The orchestrator's row at `frame/plan.md:68`, rewritten in place, and one correction row after it:

```markdown
| 2026-12-15 | How does this work item's `## Rule changes` reach the policy root, now that the release branch holds #1970's rule that a build writes its design's operations in its own pull request? The build writes both operations into `docs/` in this pull request. | The rule binds this pull request, which merges after it. Its sentence on "an operation no build wrote, as in a design built before this rule" says what the settle does with an operation it meets unwritten. Left to the settle, `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md` would state the orders this work removes from this merge until the settle (`trail/rounds/round-2.md` finding 1) | `skills/implement/SKILL.md` *Document layout*, the `docs/` row, as the release branch holds it at the merge |
| 2026-12-15 | Which frame statement this corrects: `frame/design.md` *Data & interfaces* H1, its `Read by` cell's "the settling session, which writes the `to` of both operations of `## Rule changes`", and `frame/plan.md` *Overlap with the release*, the #1970 row's "Merges first" cell, "this work", and its grounds, "Merged before #1970, this work's operations reach `docs/` at the settle under the rule in force". What holds in their place: the merge `9e10231c1` brought #1970's rule into this branch before this work merged, and this work item's build writes both `to` texts into `docs/` in its own pull request, as the `docs/` row of `skills/implement/SKILL.md` *Document layout* states. | `trail/rounds/round-2.md` finding 1, at target `9e10231c1` | `skills/implement/SKILL.md` *Document layout*, the `docs/` row; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
```

```iadd
verdict: fixed 09a2cb3dc
answer: The three `to` texts of `frame/design.md` `## Rule changes` are written into `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md` (twice) in `09a2cb3dc`, and the `gaps.md` `## Not done` bullet says so. Shown written: `bin/agentic settle --released-at HEAD` at the branch's HEAD prints `from not found, to found` for each of this design's three operations (`frame/design.md:131`, `:146` and `:151`). The frame side (the row at `frame/plan.md`, the correction row for H1 and the *Overlap* row) is the orchestrator's at `2397e0bfc`. The case `test_the_policy_documents_state_the_points_this_build_writes` pins the three sentences; `agentic mutate` of each (the first clause of the routing check, and both round-record sentences) ended red.
```

### 2. On the repair path after a `withheld` verdict, a verifying round's record is still committed before the runs on the real path, apart from the one commit before the preflight

```iadd
severity: should
kind: promise not shown
location: `skills/code-review/gate-to-pull-request.md:292-298`, `tests/text/test_the_rules_have_one_owner.py:1306-1316`
evidence: executed `git grep -n -F "round's record is committed" -- .` at 9e10231c1 (two lines: the gate's sentence and the case's anchor); executed round 1's `git grep -n -i -P "\b(and|then|,) commits?\b|\bcommits? (the|that|its|this|each|them|both|those|it)\b|is committed (before|once|at|alone)" -- agents 'skills/**/*.md' templates docs/running` at 9e10231c1 (144 lines, and this sentence is not among them); read `skills/implement/orchestration.md:59-90`; read `skills/code-review/gate-to-pull-request.md:136-141`
reopens: round-1#1
```

Why it matters: round 1's finding 1 named a commit of records made apart from the one commit that row A5 puts before the preflight. The fix rewrote that one step, the `agentic unverified` repair. Its answer reran the finding's search, "a sample, by wording". The search's pattern does not match a passive "is committed take", so it missed a second step of the same kind in the same section.

The paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.** gives a repair outside the records that the core's row sends to a round. It says: "spawn a verifying round on its diff, and once that round's record is committed take the runs on the real path that `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* places before the preflight, ..., then run `agentic pr-body <item> --records`, start the broad gate again and spawn the inspector beside it at the same commit, as above".

No reader reads the committed tree between that commit and the preflight. The runs on the real path run the code, and `agentic pr-body --records` reads the working tree. Each run closes its row of `gaps.md` after the round's commit, so this path makes two commits of records where row A5 gives one. The case at `tests/text/test_the_rules_have_one_owner.py:1308` takes "once that round's record is committed" as the anchor of the slice it reads, so the old order stands in a case too, and the fix moves the anchor.

```markdown
<!-- skills/code-review/gate-to-pull-request.md:292-298 -->
Where the core's row gives it to a round it is a fix nobody reviewed: spawn
a verifying round on its diff, and once that round leaves no finding open take
the runs on the real path that `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* places before the preflight, since
the pass that made the fix can hand one back `unverified`, then run
`agentic pr-body <item> --records`, commit every record written since the
last point, the round's record among them, in one commit, run the preflight
at that commit, and on its exit 0 start the broad gate again and spawn the
inspector beside it at the same commit, as above.
```

```python
# tests/text/test_the_rules_have_one_owner.py:1307-1308
    start = text.index("Where the core's row gives it to a round")
    start = text.index("once that round leaves no finding open", start)
# and, in tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py,
# test_the_records_check_runs_on_the_working_tree_before_the_one_commit:
    assert "once that round's record is committed" not in gate
    assert "the round's record among them, in one commit" in gate
```

```iadd
verdict: fixed 09a2cb3dc
answer: Applied the paste-ready sentence in `skills/code-review/gate-to-pull-request.md`: after the verifying round leaves no finding open, the runs on the real path, then `agentic pr-body --records`, then one commit holding every record written since the last point with the round's record among them, then the preflight at that commit. The case at `tests/text/test_the_rules_have_one_owner.py` now anchors on "once that round leaves no finding open", and `test_the_records_check_runs_on_the_working_tree_before_the_one_commit` pins both the new sentence and the absence of "once that round's record is committed"; both mutants ended red. Removed sentence for `## Removes`: "once that round's record is committed take the runs on the real path", `skills/code-review/gate-to-pull-request.md`, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**. Round 1's sweep missed this step because its pattern had no passive "is committed take"; the class is still a sample.
```

### 3. Four more sentences order a commit of records at a step that is no point: three in the skills and one in the round record's form

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:1278-1280`, `skills/code-review/orchestration.md:297-300`, `skills/code-review/orchestration.md:441`, `docs/forms/the-round-record.md:115-117`, `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:129-150`, `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:128-130`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py`
evidence: executed `git grep -n -i "commit" -- agents 'skills/**/*.md' templates docs/running` at 9e10231c1 (720 lines; each line outside the two narrower searches read where it states a commit); executed `git grep -n -i -E "\b(orchestrator|it|then|and|session|builder|crafter) commits?\b|is committed (before|once|at|alone|first)|commit (it|them|that|the record|what)" -- docs ':!docs/running' ':!*.ko.md' ':!docs/experiments'`; executed `git grep -n -i -E "reach(es)? the branch|lands? on the branch|a commit of its own|in its own commit" -- agents 'skills/**/*.md' templates docs`; executed `git grep -n -i -e "close blocks of" -e "such block" -e "in a new commit" -- tests` (one case, `test_a_correction_the_person_gives_is_kept_in_the_repository.py:129`); read `skills/implement/orchestration.md:124-166`
reopens: round-1#2
```

Why it matters: round 1's finding 2 named two sentences and said its listing was a sample. The fix rewrote both, and its answer gives a reason for each line round 1's pattern printed. The class is every sentence that orders a commit of records at a step where no reader reads the committed tree. Each line of the four files and directories that names a commit was read, and four more members turned up. Its answer reads one of them as "the close blocks of a stop that go to the gate", which does not hold, as the second item below says.

- `skills/implement/orchestration.md:1278-1280`, beside the sentence the fix rewrote: "the orchestrator removes the row in a new commit if the work item's inspection is not cleared at HEAD". The person's answer can arrive at any step, so this is a commit of records alone at that step. The row it removes now reaches the branch at the next point, and its removal can wait in the same way.
- `skills/code-review/orchestration.md:297-300`, the stop: "commits the close blocks of that step together". After a stop the orchestrator takes its runs on the real path, drains the rows and writes the prefix row, and each of these writes a record. The next point is the commit before the preflight, so a commit at the stop is a second commit of records before it.
- `skills/code-review/orchestration.md:441`, the framer's route, step *The record*: "commits every such block in one commit". The next step spawns the framer, and the points paragraph says "A framer's spawn is no point". The next point is the redesign's `crafter` spawn, whose commit holds the framer's rewrite.
- `docs/forms/the-round-record.md:115-117`, in the policy root, is the form of the two skill sentences above. For a finding closed with no fix pass, "the orchestrator writes and commits the close block of every finding it closes at that step together". *Scope* item 6 says `## Rule changes` changes "the two policy sentences that state a record's commit at its own step". This is a third. It takes an operation of the design, rewritten in place, and by finding 1 the build writes that operation into `docs/`.

A case pins the first item's old sentence, `test_a_correction_the_person_gives_is_kept_in_the_repository.py:129`. No case pins the two `skills/code-review/orchestration.md` sentences. The searches are a sample (contract rule 12): a sentence that orders a commit without the word "commit" escapes them. The search for "reaches the branch" and "a commit of its own" printed only sentences the points paragraph already names.

```markdown
<!-- skills/implement/orchestration.md:1278-1280 -->
**The person's answer to that reply is taken up when it comes.** Where the
person says the correction was for this run alone, the orchestrator removes
the row if the work item's inspection is not cleared at HEAD, and the
removal reaches the branch at the next point, as the row did.
```

```markdown
<!-- skills/code-review/orchestration.md:297-300 -->
orchestrator stops, every finding still open takes a home: the orchestrator
appends its close block, its `verdict:` reading `deferred <home>` and its
`answer:` saying why the run stopped there, and the close blocks of that
step reach the branch together at the next point, the commit before the
preflight.
```

```markdown
<!-- skills/code-review/orchestration.md:441, the row's second cell -->
| The record | the orchestrator appends a close block to every open finding, its `verdict:` reading `deferred the frame` and its `answer:` naming the regression that sent the work item back, and every such block waits uncommitted for the commit before the redesign's `crafter` spawn, the next point |
```

```yaml
# frame/design.md ## Rule changes, a third operation, the orchestrator's rewrite in place
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: and the orchestrator writes and commits the close block of every finding it closes at that step together.
  to: and the orchestrator writes the close block of every finding it closes at that step, and those blocks reach the branch together at the next point.
```

```python
# tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:128-130
            "Where the person says the correction was for this run alone, the "
            "orchestrator removes the row if the work item's inspection is not "
            "cleared at HEAD, and the removal reaches the branch at the next "
            "point, as the row did. Where it is cleared, the orchestrator "
            "changes no record",

# tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py, a new case
def test_the_orchestrators_own_closes_wait_for_the_next_point():
    """Round 2 finding 3. The close blocks of a stop and of the framer's route
    reach the branch at the next point, not at their own step."""
    review = flattened(read(REVIEW))
    assert "commits the close blocks of that step together" not in review
    assert "and commits every such block in one commit" not in review
    assert (
        "the close blocks of that step reach the branch together at the next point"
    ) in review
    assert (
        "every such block waits uncommitted for the commit before the redesign's "
        "`crafter` spawn"
    ) in review
```

```iadd
verdict: fixed 09a2cb3dc
answer: The three skill sentences and the form's sentence are rewritten, each citing the points paragraph by its prefix: `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written* (removal of a kept row reaches the branch at the next point); `skills/code-review/orchestration.md` the stop's close blocks (reach the branch together at the next point, the commit before the preflight) and the framer's route row *The record* (every such block waits uncommitted for the commit before the redesign's `crafter` spawn); and `docs/forms/the-round-record.md` through the third operation of `## Rule changes`, written into `docs/`. The case `test_a_correction_the_person_gives_is_kept_in_the_repository.py` quotes the new removal sentence, and `test_the_orchestrators_own_closes_wait_for_the_next_point` pins the other two; the mutants of each old order ended red. Sentences taken out, for `## Removes`: "the orchestrator removes the row in a new commit if the work item's inspection is not cleared at HEAD" (`skills/implement/orchestration.md`, the paragraph opening **The person's answer to that reply is taken up when it comes.**); "commits the close blocks of that step together" (`skills/code-review/orchestration.md`, the paragraph opening **A chain of findings that reaches its third finding stops the fixes**, the stop's step); "commits every such block in one commit" (`skills/code-review/orchestration.md`, *The framer's route*, row *The record*); "writes and commits the close block of every finding it closes at that step together" (`docs/forms/the-round-record.md`, the paragraph opening **Each finding's close block has one writer**). The earlier `## Removes` rows of round 1's fix are the orchestrator's, as finding 4 says. The searches of the finding are a sample; a sentence that orders a commit without the word "commit" escapes them.
```

### 4. `## Removes` names none of the three commit orders the fix pass removed

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:152-161`
evidence: read `CONTRIBUTING.md` *What a change to a gate must carry*, the item **What it removes**; executed `git show 1b228dcdd -- skills` (three order sentences taken out); read `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:152-161` at 9e10231c1
```

Why it matters: `agentic pr-body` copies `## Removes` into the pull request body. `CONTRIBUTING.md` says that for a work item "what goes is listed under its `frame/design.md`'s `## Removes`, which the review reads against the diff", with what each removed rule caught against what it cost. The fix `1b228dcdd` took out three orders:

- "on 1 it repairs the section the output names and commits it", in the gate's `agentic unverified` step;
- "commit what it changed in the records, run `agentic pr-body <item> --records`", in the repair after a `withheld` verdict;
- "The orchestrator commits the row before its next spawn or resume of that work item", for a person's correction row.

The table holds a row, with what it caught and what it cost, for each order the phase took out, and holds none for these three. A reader of the body cannot weigh them. The fixes of findings 2 and 3 take out four more, whose rows the same table owes. The table is the frame's, which the fix pass did not touch, so this finding takes no `regression:` line.

```markdown
| The commit of the `agentic unverified` repair at its own step | `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "on 1 it repairs the section the output names and commits it" | Row A5: the repair waits for the one commit before the preflight. It caught nothing: `agentic unverified` reads the files and not HEAD. It cost a commit of records alone before that one (round 1 finding 1) |
| The commit before `agentic pr-body --records` on the repair after a `withheld` verdict | the same section, the paragraph opening **Commit `inspection.md`; a verdict other than `cleared` opens no pull request.**, "commit what it changed in the records, run `agentic pr-body <item> --records`" | Row A5: the check runs on the working tree first and the repair is one commit. It caught nothing the check did not, and it cost a second commit where the check refused a record (round 1 finding 2) |
| The commit of a person's correction row before each spawn or resume | `skills/implement/orchestration.md` *Orchestrator: where a decision or a lesson is written*, "commits the row before its next spawn or resume of that work item" | H1: the row rides in the next point's commit. It caught nothing: a framer reads the row uncommitted. It cost a commit of its own where the next spawn was a framer's (round 1 finding 2) |
```

```iadd
verdict: fixed 2397e0bfc
answer: Met by the orchestrator's three `## Removes` rows in `frame/design.md` at `2397e0bfc`; this pass changed no line of the frame. The sentences findings 2 and 3 take out are named in their closes for the rows they owe.
```

## Confirmations

```iadd
confirms: round-1#3
```
What holds: both `to` texts of `frame/design.md:139-150` cite the points paragraph by its prefix, and the correction row at `frame/plan.md:66` corrects H1's citation. This round wrote both texts into `docs/` in `<clone>`. The copy check `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed among 177, and the chain check printed no `repeats a passage` notice, executed (`## Probes`).

```iadd
confirms: round-1#4
```
What holds: the `## Removes` row on "In a commit of its own" at `frame/design.md:159` now says it caught nothing and cost a commit apart from the other records of the same point, read.

What matched: whether the fix diff does what the issue asks, which is that no records commit stand at a step of its own. The three sentences the fix rewrote no longer commit at their own step, read at `skills/code-review/gate-to-pull-request.md:119-122` and `:272-277` and `skills/implement/orchestration.md:1270-1273`. Findings 2 and 3 name the rest of the class.

What matched: whether what worked before still works. The merge resolved with no conflict, and `git show --remerge-diff 9e10231c1` names only `frame/plan.md`, executed. No merged-in sentence orders a commit of records outside the points, read in `git diff 16a8ab3c7 9e10231c1`. The chain check over `<clone>` exited 0 and named only what round 1 left owed, executed.

What matched: whether the tests protect the fix. The fix diff rewrote three sentences that cases hold and changed the quote of one case. This round put each old sentence back in `<clone>`, and each break turned a case red, executed (`## Probes`).

## Nits

| What differs | Location |
|---|---|
| G10 says that the sentence on a person's correction row "holds", since "the next spawn or resume and the inspector's spawn ... are points of H1"; the fix `1b228dcdd` rewrote that sentence to the next point | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:74` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the commits of records alone fall on a real run under these rules (row A1) | `agentory/threads/1797253036-records-alone-commits-did-not-fall/gaps.md` `## Not verified` | the session that runs #1940's three issues again on the release that carries this work |
| The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck. This round ran narrow modules only, and the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |
| `docs/running/the-broad-gate.md:16` still says the orchestrator "commits the record, and then spawns the inspector". G9 gives that section to the unsettled design of `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/`, and this round did not read whether that design's operation still stands unwritten under #1970's rule | `docs/running/the-broad-gate.md:16` | the orchestrator, for that work item's design |

## Probes

| Command | Result |
|---|---|
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <clone> --worktree` at 9e10231c1, before this record | exit 0; it named round 1's findings 1 and 2 as owing a verifying round, and `trail/gate.md` and `inspection.md` as not yet written |
| Break: `bin/agentic mutate skills/implement/orchestration.md` with the correction row's new sentence put back as "commits the row before its next spawn or resume of that work item and before it spawns the inspector", `--tests` over the points case file and `test_a_correction_the_person_gives_is_kept_in_the_repository.py`, `--out <scratch>/mut1` | red: 2 failed, `test_a_persons_correction_row_waits_for_the_next_point` and `test_the_row_is_written_once_and_the_person_is_asked_nothing` |
| Break: `bin/agentic mutate skills/code-review/gate-to-pull-request.md` with two pairs, "and commits it" put back into the `agentic unverified` step and the commit put back before `agentic pr-body --records` in the `withheld` repair, `--tests` over the points case file, `test_the_inspector_inspects.py` and `test_the_rules_have_one_owner.py`, `--out <scratch>/mut2` | 2 mutants, 2 red: each failed `test_the_records_check_runs_on_the_working_tree_before_the_one_commit`, at lines 221 and 233 |
| Settle probe: both `to` texts of `frame/design.md` `## Rule changes` written into `docs/checks/the-routing-check.md` and `docs/forms/the-round-record.md` in `<clone>`, then `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_review_axes.py tests/text/test_the_record_is_written_in_words.py -q`; restored | 177 passed |
| The same tree: `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <clone> --worktree`, and `bin/agentic rules --check`; restored | no notice on the design; `agentic rules --check` exit 0 |
| `git grep -n -i "commit" -- agents 'skills/**/*.md' templates docs/running` at 9e10231c1, the lines outside round 1's pattern and the passive search read | 720 lines; four members of round 1 finding 2's class beyond its fix (finding 3) and one of finding 1's (finding 2) |
