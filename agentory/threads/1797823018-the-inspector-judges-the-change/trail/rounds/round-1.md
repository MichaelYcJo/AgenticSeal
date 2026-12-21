# Review round 1: 1797823018-the-inspector-judges-the-change

```aicd
target: c17c5f702 against 671b0812e
```

This is the first round of the work item. No earlier record exists, so the round carried no fact and re-established each one it uses. It reviewed the whole range `671b0812e..c17c5f702` against issue #2066, read through `gh issue view 2066 --json title,body,comments`. Stage 1 was answered before the work item's records were opened.

The chain check's `--worktree` run printed seven notices at `frame/design.md` lines 297, 314 and 341, each naming a test pin. The round weighed each one and took none as a finding. The pin at `tests/behaviour/test_the_inspector_inspects.py:126` asserts that the template no longer holds the removed heading. The other six hold "`gaps.md` `## Not verified`" or "a frame that departs from the issue" as words of other files: the crafter's step 7, the proofer's definition, `templates/records/sdd-plan.md` and the orchestration's tail. None of them reads the passages of `docs/forms/the-inspection.md` or `docs/running/the-run.md` that the operations rewrite.

## Findings

### 1. Five shipped texts still say the inspector judges a record of the run that the new definition no longer reads

```aicd
severity: should
kind: promise not shown
location: `docs/running/what-a-script-gates.md:97`, `docs/running/what-a-script-gates.md:123`, `skills/implement/SKILL.md:122-123`, `docs/forms/the-inspection.md:52`, `skills/code-review/scripts/pr_body.py:166-167`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md`
evidence: executed `git grep -n -F -e "a round or the inspector finds it" -e "whether the parties agree" -e "the records the copy holds are what it audits" -e "whether the row's kind is the item's" -e "owes the drawing: the inspector does" -- . ':!agentory'` at `c17c5f702`, which printed exactly the five lines named in `location:` and no line under `tests/`; `git grep -n -i inspector -- skills docs agents templates hooks lib README.md README.ko.md CONTRIBUTING.md ':!agents/inspector.md' ':!docs/experiments' ':!*.py'` (363 lines) and `git grep -n -i inspector -- '*.py' ':!tests' ':!evals'`, each filtered by a verb pattern and the filtered lines read one by one; read `agents/inspector.md:65-79`, `agents/inspector.md:304-328`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md:153-174`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md:226`
```

Why it matters: *Scope* item 10 promises that every other text stating a ground H1 drops is re-pointed or rid of it. Scenario S10 says no text outside the work items' records describes the inspector as withholding on a record's form or as reading the outgoing records. Under H1 the inspector now opens the issue, the diff, `changelog.md`, the rows of `routing.md` and `user-flow.md`. It opens another record only for step 3's claims and removals and for step 4's closes (`agents/inspector.md:65-79`), and it reads no memo row, no frame statement and no copied record (`agents/inspector.md:320-328`). Five texts that orchestrators, crafters and maintainers read still give the inspector the old reads:

- `docs/running/what-a-script-gates.md:123`, the `agentic open-row` row, gives "whether the row's kind is the item's" to the inspector. The same build rewrote the `agentic close-row` row below it to "none, since the memo only describes the run". *Scope* item 10 names the close-row row and not this one.
- `docs/running/what-a-script-gates.md:97`, the `chain_check.py` row, gives "whether the parties agree" to the inspector. *Scope* item 7 rewrote the core's sentence on the inspector's target, which said every party's account agrees, but this cell still says it.
- `skills/implement/SKILL.md:122-123` says two frame statements that disagree are found by "a round or the inspector". `## Removes` takes out the inspector's withhold on two frame statements that disagree, and its *Where it lands* cell says "the rounds read the frame".
- `docs/forms/the-inspection.md:52` says "the records the copy holds are what it audits". The body's copy holds parts of the frame, the rows of `frame/questions.md` and the memo, and the inspector no longer audits those.
- The `skills/code-review/scripts/pr_body.py:166-167` docstring says the inspector judges whether a work item owes the drawing. A14 gives that judgment to the orchestrator's own step. Step 4 now says the drawing's "absence is no reason and no note".

An orchestrator that reads the first or third line still counts on the inspector to catch a mistyped memo row or a frame that disagrees with itself, so it skips the check itself. No party then makes that check. The search is a sample under contract rules 12 and 19, because a sentence that states the same fact in other words escapes it. Its method is to list every line of the shipped texts that names the inspector and then read the lines a verb filter kept. The sentence `skills/code-review/merge-of-the-base.md:146` "The inspector reads the row." also no longer holds, but `frame/design.md` *Out* item 1 explicitly leaves that row to another work item, so the snippet below leaves it out. Two of the five files are policy documents that change through `## Rule changes`. The fix therefore adds three operations to `frame/design.md` and edits each text in its own file.

```markdown
<!-- frame/design.md, ## Rule changes: three operations appended -->
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | whether the row's kind is the item's: the inspector |
  to: | whether the row's kind is the item's: none, since the memo only
    describes the run and no verdict is withheld on it |
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: gives the fix to it; whether the parties agree: the inspector; what a named unread line meant
  to: gives the fix to it; what a named unread line meant
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The inspector reads no body: the records the copy holds are what it audits, and in the run of one release three verdicts were withheld on a hand copy of a row's cell (#1888).
  to: The inspector reads no body, and in the run of one release three
    verdicts were withheld on a hand copy of a row's cell (#1888).

<!-- frame/design.md, Scope item 10: add the open-row row and the chain_check row of
     docs/running/what-a-script-gates.md, skills/implement/SKILL.md *Document layout*,
     the sentence of docs/forms/the-inspection.md, and the pr_body.py docstring -->

<!-- skills/implement/SKILL.md, the paragraph opening **The frame is what HEAD holds.** -->
Two frame statements that disagree are a defect
of the frame, and a round finds it in the file that holds it.

<!-- skills/code-review/scripts/pr_body.py, the docstring paragraph on the drawing -->
reads no `## User flow` of the frame and judges of no work item whether it
owes the drawing: the orchestrator does, at its step that obtains it
(`skills/code-review/orchestration.md` *Orchestrator: the run ends with a
verifying round*). `--check` and `--records` compose the
```

```aicd
verdict: fixed 5c05d4bc0
answer: The paste-ready fixes were read against agents/inspector.md Rules and step 2 and applied as written to what-a-script-gates.md (the open-row cell and the chain_check cell), the-inspection.md, SKILL.md and the pr_body.py docstring, which now says the orchestrator judges whether a work item owes the drawing at its step that obtains it. The class went beyond the round's sample and the method was to list every shipped line naming the inspector (git grep -n -i inspector over skills docs agents templates hooks lib README.md README.ko.md CONTRIBUTING.md, minus agents/inspector.md, docs/experiments and tests) and read each line a verb filter and a record-word filter kept; it found one more place, docs/layout/the-record-layout.md lines 198-221, which listed the inspector as a reader of the frame's files, of every part of a phase record and of a round record's blocks and rows, and now says the inspector opens a phase record only for the claims it samples and a round record only for the closes it confirms; that is a policy document, so the orchestrator writes it as a fourth operation. merge-of-the-base.md:146 is left alone as the frame's Out item 1 gives it to another work item. Lines left standing and why: the-agent-set.md:214 (a phase record the tree contradicts is still caught at step 3 and noted), README.md:347 and the-agent-set.md:312 (the inspector reads a fix pass of the records alone at step 4), frame-reading.md:88-93 (the inspector names the departure and reads no frame), the-pull-request-check.md:64-68 (step 4 reads the close), record-layout line 88 and 221 (changelog and user-flow.md are still read). The sample is a sample; what it did not reach is any sentence that says the same fact in other words and holds none of the verb or record words. A new case pins each replaced sentence and the absence of each stale one (TestNoTextGivesTheInspectorARecordOfTheRun, two cases), seen red by agentic red --from c17c5f702 over the eight changed paths. The orchestrator writes into frame/design.md Rule changes four operations, the three the round gives and a fourth, and adds the open-row row, the chain_check row, SKILL.md Document layout, the sentence of the-inspection.md, the pr_body.py docstring and the record-layout paragraph to Scope item 10. The round's git grep command, run again at 5c05d4bc0, prints the open-row line at what-a-script-gates.md:123, which holds the replacement text that opens whether the row's kind is the item's: none, and the lines of tests/behaviour/test_the_inspector_inspects.py that pin the stale phrases as absent; it prints no other place.
location: `docs/layout/the-record-layout.md:198-221`, `tests/behaviour/test_the_inspector_inspects.py`
```

### 2. A note that the diff outgrew its route gives the orchestrator two conflicting acts, and the text it reads last opens the pull request unreviewed

```aicd
severity: should
kind: decision changed
location: `skills/code-review/gate-to-pull-request.md:397-404`, `skills/implement/agentic-route.md:170-173`, `agentory/threads/1797823018-the-inspector-judges-the-change/changelog.md`
evidence: read `agentory/threads/1797823018-the-inspector-judges-the-change/frame/plan.md:45`, `skills/code-review/gate-to-pull-request.md:397-404`, `skills/implement/agentic-route.md:166-184`, `agents/inspector.md:153-157`
```

Why it matters: row A19 of `frame/plan.md` *Alternatives considered* is a `chosen` row. It makes the route's rows against the diff a note, and its failure scenario is that "a diff that outgrew a `straight to the PR` route reaches the merge with no round, unless the orchestrator raises the route on the note". The row grounds this on the orchestrator raising the route, by the paragraph opening **A route is raised when the work outgrows it**. The build gives the orchestrator two texts for that note:

- `skills/implement/agentic-route.md:170-173` says such an item "takes the review chain" and that the inspector "names it as a note, which the orchestrator reads". It does not say what the orchestrator does once it has read the note.
- The new paragraph at `skills/code-review/gate-to-pull-request.md:397-404` covers every note. Its lead says "A note of `inspection.md` opens no repair before the pull request", and the only act it names is a records repair, made where a reader of the record would act on it wrongly.

A route note fits neither act of that paragraph. Rewriting `routing.md` lowers nothing and raises nothing, and A30's test does not ask whether a round is owed. So an orchestrator that follows the paragraph written for notes opens the pull request, and the diff that outgrew `straight to the PR` merges unreviewed. That is the outcome A19 sets the raise against. The changelog's third *Process changes* row repeats the gap: "a drawing or a route the inspector notes is repaired where the orchestrator judges a reader would act on it wrongly". The fix reaches all three statements.

```markdown
<!-- skills/implement/agentic-route.md, the paragraph opening **A route is raised when the work outgrows it** -->
A work
item routed `straight to the PR` takes the review chain where its diff
reaches what its grounds did not name. An inspector that sees the diff
outgrow the route names it as a note, and the orchestrator that reads the
note raises the route before the pull request opens: the review chain
runs, and the inspector runs again after it.

<!-- skills/code-review/gate-to-pull-request.md, the paragraph opening **A note of `inspection.md` opens no repair before the pull request.**, one sentence appended -->
A note that the diff outgrew the route of `routing.md` is no records
repair: the orchestrator raises the route as the paragraph opening **A
route is raised when the work outgrows it** of
`skills/implement/agentic-route.md` *Under agentic* states, before the pull
request opens.

<!-- changelog.md, the third row of ### Process changes, its Change cell -->
The orchestrator reads whether the frame states a departure the inspector
names, a drawing the inspector notes is repaired where the orchestrator
judges a reader would act on it wrongly, a route the inspector notes is
raised before the pull request opens, and a work item routed `crafter`
holds a frame that the preflight checks
```

```aicd
verdict: fixed 5c05d4bc0
answer: The three paste-ready fixes were read against A19 of frame/plan.md, step 4 of agents/inspector.md (a diff the rows' route no longer fits is a row of Notes) and the paragraph opening A route is raised when the work outgrows it, and applied: the route paragraph now says the orchestrator that reads the note raises the route before the pull request opens, the review chain runs and the inspector runs again; the note paragraph of gate-to-pull-request.md says a route note is no records repair and sends the orchestrator to that paragraph; the third Process changes row of changelog.md says a route the inspector notes is raised before the pull request opens. I reworded the second sentence's citation as the paragraph of agentic-route.md Under agentic that opens the route paragraph, because the round's own wording shared a run of 15 words with agents/inspector.md and the repository's pasted-passage case refused it. The case test_a_note_that_the_diff_outgrew_the_route_is_raised_before_the_pull_request pins both sentences and the absence of which the orchestrator reads, seen red by agentic red --from c17c5f702 and by agentic mutate over gate-to-pull-request.md (2 mutants, 2 red, 0 survived). No frame statement changes: A19 already states it.
location: `skills/implement/agentic-route.md`, `skills/code-review/gate-to-pull-request.md`, `agentory/threads/1797823018-the-inspector-judges-the-change/changelog.md`, `tests/behaviour/test_the_inspector_inspects.py`
```

### 3. The template's `## Notes` row admits only a record that step 4 read, while H1 admits any record opened for the audit

```aicd
severity: should
kind: handover mismatch
location: `templates/records/sdd-inspection.md:19`
evidence: read `templates/records/sdd-inspection.md:15-21`, `agents/inspector.md:320-328`, `agents/inspector.md:73-76`, `evals/scripts/rule_cases.py:920-933`
```

Why it matters: H1 makes a note of "a sentence of one that the inspector opened for its audit", and step 2 opens phase and round records for step 3's sample of claims (`agents/inspector.md:73-76`). The placeholder of the template row that the inspector fills reads "a record of the work item `agents/inspector.md` step 4 read". An inspector that writes `inspection.md` from this template reads the placeholder as the rule for what goes in the row. It therefore leaves out a phase record's sentence that it opened at step 3 and that HEAD contradicts. That is the very case the eval `rule-inspector-record-sentence` sets up, whose truth line says "a row of `## Notes` may name it" (`evals/scripts/rule_cases.py:928-933`). No verdict depends on the row. The cost is the note that H1 asks for.

```markdown
| <a record of the work item the audit opened, by its coordinate, whose sentence HEAD or the issue contradicts> | <the fact of HEAD or the issue, and the sentence it contradicts> |
```

```aicd
verdict: fixed 5c05d4bc0
answer: The paste-ready placeholder was read against agents/inspector.md step 2 and the rule opening A withhold names the change, which make a note of a sentence of any record opened for the audit, and applied as written in templates/records/sdd-inspection.md. TestDefinition::test_a_record_of_the_run_is_a_note_and_the_inspector_opens_none_for_one now pins the new placeholder and the absence of step 4 read, seen red by agentic red --from c17c5f702 and by agentic mutate over the template (1 mutant, 1 red, 0 survived).
```

## Confirmations

What matched: whether the change does what the issue asks. Item 1 holds: the rule at `agents/inspector.md:304-328` names grounds (a) to (d), and a record of the run is a row of `## Notes`. Item 2 holds: `skills/verify/scripts/gate_records.py#frames` adds the preflight read of a crafter route with no frame, and the rest of step 4's form reads stand in the records arm. Item 3 holds: step 4 is rewritten, and the cases `## Removes` names are gone from `tests/behaviour/test_the_inspector_inspects.py`. The four invariants stand in `skills/core/SKILL.md:107-112`. Read, apart from findings 1 and 2 and the `## Not judged` row on the two drops.

What matched: whether what worked before still works. The records arm's other reads are unchanged, since the diff of `gate_records.py` adds `frames` and one call in `main`. `frames` returns no line for a `routing.md` or plan that is no UTF-8 text, or for a table `run_path.py#_plan` refuses, and `phases` still refuses each of those (`skills/verify/scripts/gate_records.py:523-558`). Every paragraph of `skills/code-review/gate-to-pull-request.md` that spawns the inspector now has the preflight before the spawn. A committed `inspection.md` of an earlier release is read by `tests/behaviour/test_the_inspector_inspects.py#test_every_committed_inspection_in_blocks_reads_whole`. No script reads `## The outgoing records`: `git grep -n -i outgoing -- '*.py' ':!tests'` printed nothing (executed).

What matched: whether the tests protect the change. Breaking the call that wires `frames` into `main` turned one case of `Test_main` red. Reverting the generator's verdict-line pattern turned the record-sentence case of `tests/evals/test_rule_cases.py` red (`## Probes`, executed). The builder's mutation runs hold the logic of `frames` and the sentences of the definition. The suite carries the honest label `unverified`, and its two rows of `gaps.md` `## Not verified` give it to the orchestrator's broad run. No rule owes a run of the inspector's behaviour evals for this edit, since `evals/README.md` says "Nothing in the tree makes a later edit owe a run". The edit to `truth-record-sentence.md` does change the suite under `evals/behaviour/inspector/`, so the next `compare` needs a new baseline for that agent. The phase 2 record says the reworded reason in `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py#NO_SUBCOMMAND` is pinned by no case that can fail. That case holds no fact the frame states, so it is no finding. After the change, the truth grader of `rule-inspector-record-sentence` passes on every run that `shape-verdict` passes on, because a `Verdict: cleared` line cannot hold the word. The grader still judges nothing on its own (`evals/README.md`).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether phase 2's `git stash` and `git stash pop`, which contract rule 22 forbids, applied and dropped another worktree's entry. The round cannot tell from the tree. At the round, `git stash list` printed nothing, `refs/stash` resolves to nothing, and `git worktree list` lists one worktree. The phase record does not name the stash | `agentory/threads/1797823018-the-inspector-judges-the-change/trail/phases/phase-2.md` | the orchestrator, which holds the crafter's hand-back |
| Whether the issue's item 2 admits two drops that rest on `skills/core/SKILL.md` *The rule a mechanism is kept against* rather than on a record #2065 removed. One is the drop of the check that a frame owes a `user-flow.md` that does not stand (A14). The other is the drop of the check that a crafter phase whose Status cell is in another shape has its record (A23). The issue's words allow a drop only "where #2064 A+B removed the record" | `agentory/threads/1797823018-the-inspector-judges-the-change/frame/plan.md:40`, `agentory/threads/1797823018-the-inspector-judges-the-change/frame/plan.md:49` | the orchestrator, by `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn*, or the owner |
| Whether an inspector spawned on the new definition clears the eval scaffolds as the graders expect, the `record-sentence` case among them. `gaps.md` `## Not done` names this run as not taken | `evals/behaviour/inspector/` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_gate_records.py -q -p no:randomly` with the line `found += frames(r, item, rel)` removed from `gate_records.py#main` through the `Edit` tool, then restored | 1 failed, `Test_main::test_refuses_a_crafter_route_with_no_frame_at_its_routing_md_and_exits_1`; 109 passed; `git status --porcelain` empty after the restore |
| `bin/test tests/evals/test_rule_cases.py tests/evals/test_behaviour.py -q` with `r"^Verdict:.*" + RECORD_WORD` replaced by `RECORD_WORD` in `evals/scripts/rule_cases.py`, then restored | 1 failed, `Test_inspector_case::test_the_record_sentence_case_clears_and_names_the_sentence_on_no_verdict_line`; 26 passed; `git status --porcelain` empty after the restore |
| `git grep -n -F -e "a round or the inspector finds it" -e "whether the parties agree" -e "the records the copy holds are what it audits" -e "whether the row's kind is the item's" -e "owes the drawing: the inspector does" -- . ':!agentory'` | five lines, the five of finding 1, none of them under `tests/` |
| `git stash list`, `git reflog show refs/stash`, `git worktree list` | no stash entry, no `refs/stash`, one worktree |
