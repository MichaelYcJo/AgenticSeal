# Review round 2: 1798421235-a-left-out-case-reaches-the-issue-too-late

```aicd
target: 220b401e3, fixes a4cb5ae6d..220b401e3
```

## Findings

### 1. A missed deferral is promised a finding round that no text brings on a work item without one

```aicd
severity: should
kind: promise not shown
location: `skills/implement/frame-reading.md:215`, `skills/implement/frame-reading.md:212`, `tests/text/test_a_case_the_frame_leaves_out_is_run.py`
evidence: executed `git grep -n -E "round judges( the case)?|judges the case|round has read the row" -- skills agents docs/running templates agentory/threads/1798421235-a-left-out-case-reaches-the-issue-too-late`; read `skills/implement/frame-reading.md:199`, `skills/implement/agentic-route.md:165`, `skills/implement/orchestration.md:107`
```

Why it matters: row A10 of `frame/design.md` and the paragraph at line 215 promise that a missed exception sets the cell back to `open`, "so that the finding round judges the case before the inspector meets it". That round is a later act, and the text does not say what happens where it does not come. It does not come in two states:

- The work item is routed `straight to the PR`, where no round runs.
- The miss is found after the finding round. A verifying round reads the fix diff, so it does not take the row.

In both states the orchestrator sets the cell to `open`, the item holds no exception, and the inspector is spawned. The inspector then withholds on a departure the orchestrator already knew of, which is the harm #2189 describes. A stopped run found once the build has begun (line 212) ends the same way, since its exception is taken out.

The fix pass wrote the missing step for one state alone. Lines 199 to 205 hold the inspector back until a finding round has read the row, and raise the route, only where taking the exception out failed twice. Where the edit lands, or where no item held an exception, nothing does either. So a refused edit now leads to a round, and a successful one leads to a known `withheld`.

The promise was built in phase 1, and round 1 did not raise it. The search printed the same promise in `changelog.md`, in the entry on #2189, and in A10 and H6 of `frame/design.md`. D4 and D10 of `frame/plan.md` state it in other words. The fix reaches each of them. The search is a sample. The last paragraph of the section says the same of every other `open` row. That sentence stood at the base, and its rows never held a deferral, so this finding does not ask for a change of it.

```text
In `skills/implement/frame-reading.md`, the rule on a kept exception, replace
"Where it fails again and the row reads `open`, the inspector is not spawned
until a finding round has read the row, and a work item routed ..." with:

  Where it fails again and the row reads `open`, and where a stopped or a
  missed deferral leaves the row `open` once the build has begun, the
  inspector is not spawned until a finding round has read the row, and a
  work item routed `straight to the PR` is raised to the review chain for
  it, as the paragraph of ... (the rest of the sentence stays)

In the paragraph on a missed exception, replace "so that the finding round
judges the case before the inspector meets it" with:

  and the rule on a kept exception above has a finding round read the row
  before the inspector is spawned

The case on a stopped deferral, the case on a missed exception and the case
on an exception that cannot be taken out pin the changed sentences. A9, A10
and H6 of `frame/design.md`, D4 and D10 of `frame/plan.md`, and the entry on
#2189 in `changelog.md` follow.
```

```aicd
verdict: fixed fa8397d75
answer: Built frame *Scope* item 11 and H7 in its own words, not the paste-ready wording, which adds a finding round by a list of ways (`frame/grounding.md` *Alternatives dropped*). `skills/implement/frame-reading.md` *Each case left out is decided before the build* states once that an `open` row waits only for a finding round still to come, and that the orchestrator otherwise has the case handled or puts it to the owner before the inspector is spawned, with no route raised. The end of the rule on a kept exception, the stopped-run paragraph, the missed-exception paragraph and the last paragraph point to it, and the promises of a finding round are gone. `changelog.md` says it in the entries on #2189 and #2190. The `evidence:` command, run again, prints: `changelog.md:3`, which says a round judges the rows of an earlier release's frame where one is to come; `frame/design.md:168` to `:183`, R5's search and table quoting the tree at 220b401e3; `frame/grounding.md:27` and `:54`, F12 read at 220b401e3 and a dropped alternative; `frame/plan.md:34` and `:66`, the pass's instruction and the earlier-release note, both true with the rule; `skills/implement/frame-reading.md:205` and `:207`, the rule itself. All stand. Cases for A9, A10, A13, A14 to A16 and the barred row were red by `agentic red --from 220b401e3` over the section (5 failed, 23 passed; exit 0 at fa8397d75). At fa8397d75 `bin/test tests/text tests/behaviour tests/skills/test_pact_check.py -q` gave 2539 passed, 32 skipped, exit 0, and the `Fast checks` command exit 0. No unit of code is added, so no mutation run was taken. The run on the kept frame is not taken again, as `frame/plan.md` *Phases* states. Read of the range at fa8397d75: `agentic range agentory/threads/1798421235-a-left-out-case-reaches-the-issue-too-late --from 220b401e3 --out <scratch>/range.txt` printed `range: 220b401e317b229bf54cac14c9535fc06ef97347..fa8397d758a1b81bfb0a1122c68e78ac64a3e6fa`, 552 lines, `bytes: 80725 in the file, 75759 in its hunks, 4756 in its records`, `bound: 40 lines, printed hunks cut at it: 0`, and routing.md, design.md, plan.md and questions.md as not printed whole; read to line 552; no sentence HEAD contradicts found. Sample searches, not a complete list: `git grep -n -E "judges the case before|it as a case nobody|round has read the row|raised to the review( chain for| .$)|finding round (runs each|raises every other)|row that reads .open. or has no" -- . ':!agentory/threads' ':!docs/experiments'` and `git grep -n -E "review round judges|round (reads|judges) (the|a|each) (row|case)|judged by (a|the) (finding |review )?round|No person is asked|keeps .open." -- skills agents docs templates tests README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'`. Left standing: the places R5's table marks `stands`; `agents/framer.md` *No person is asked from the routing batch to the pull request*, which speaks of what the framer asks; `skills/implement/frame-reading.md`, the sentences that have a row keep `open`, which the rule now holds. A sentence stating the fact in none of the searched words is not reached. Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose added and changed cases read files of the tree.
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/implement/frame-reading.md:193` states the rule by the state of the row and not by a list of ways, so it covers the three ways the finding named and a row that is decided anew before the build. The refused-edit sentence, the stopped run and the missed exception each follow it. The fix replaces no mechanism, is of no race and adds no unit of code, so it owes none of the lists of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*. The finding's `evidence:` command, run again, printed lines 195 and 212, as the close says, and the `agentic red` claim gave the same six failing cases.

What matched: the frame's answer, H6 with D9 and D10, meets the two issues and the tree in each state but the one finding 1 names. The inspector's rule on the time of an exception is unchanged, and `agents/inspector.md` has no diff. The item is true by itself, which is what a reader that opens no frame needs. The round that H6 calls for does not take the orchestrator's deferral as a ground (`skills/code-review/SKILL.md:149`), so it judges the case even where the exception still stands.

What matched: what worked before still works. A row that is deferred in time, with its exception in each item, goes the same way as at `a4cb5ae6d`, so the path the run on the kept frame took is unchanged and the reason `frame/plan.md` gives for not taking it again holds.

What matched: the tests protect the fix in each state it changes. Ten breaks, each of one statement alone, were each red. The diff touches no seam: `test_a_stopped_or_missed_deferral_leaves_an_open_row` was split in two, and each of its assertions was kept or replaced by one on the new sentence.

The line of a deferred case in `gaps.md` `## Not done`, which goes stale where its cell is set back to `open`, needs no sentence of its own. `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* give a line there only to a case whose cell reads `deferred`. `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* sends a statement found in `gaps.md` to a fix pass before the next round, and contract rule 19 has a change of a fact correct each statement of it.

Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose added and changed cases read files of the tree.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `git grep -n -E "takes the exception out\|exception out of the item" -- skills agents docs templates` | `skills/implement/frame-reading.md:195` and `:212` |
| `bin/agentic red --from a4cb5ae6d --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -q -p no:xdist" skills/implement/frame-reading.md docs/running/the-agent-set.md` | red: 6 failed and 21 passed with the paths as `a4cb5ae6d` holds them, exit 0 at `220b401e3`. The failing cases are those of A8, A9, A10, A12, A13 and the policy paragraph |
| `bin/agentic mutate skills/implement/frame-reading.md`, one `--replace` for each of nine statements of the fix, with `--tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -x -q -p no:xdist"` | 9 red, 0 survived. The rule once the build has begun, between the two writes, and the owner's words failed `test_an_item_keeps_an_exception_only_for_a_deferred_row`. The refused edit failed `test_a_refused_edit_takes_out_what_another_item_took`. The row that keeps `open`, and the build that has begun, failed `test_a_stopped_deferral_has_three_outcomes`. The other items failed `test_a_missed_exception_sets_the_cell_back_and_takes_the_others_out`. The second edit and the finding round failed `test_an_exception_that_cannot_be_taken_out_reaches_a_round` |
| `bin/agentic mutate docs/running/the-agent-set.md`, the new sentence taken out, the same `--tests` | red: one case failed, `test_the_policy_root_states_what_a_row_says_and_when_a_deferral_stands` |
