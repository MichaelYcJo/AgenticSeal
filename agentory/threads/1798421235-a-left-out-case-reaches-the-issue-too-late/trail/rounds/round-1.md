# Review round 1: 1798421235-a-left-out-case-reaches-the-issue-too-late

```aicd
target: a4cb5ae6d against origin/release/next
```

## Findings

### 1. An exception stays in the issue's item when its row ends as not deferred and not built

```aicd
severity: should
kind: frame gap
location: `skills/implement/frame-reading.md:179`, `skills/implement/frame-reading.md:193`, `skills/implement/frame-reading.md:197`
evidence: executed `git grep -n -E "takes the exception out|exception out of the item" -- skills agents docs templates`; read `skills/implement/frame-reading.md:173`, `agents/inspector.md:30`, `skills/code-review/SKILL.md:149`
```

Why it matters: the change writes the exception before the *Decision* cell, so an exception can now stand in the issue for a row that is not deferred. The search printed one line, `skills/implement/frame-reading.md:194`, and it takes the exception out only "where the case is built". The section leaves three states in which the exception stays and the cell reads `open`:

- A run stopped between the two writes, and the session that resumes keeps the row `open`, because a bar holds or the base's result cannot be shown. The sentence at line 193 names what follows for a deferred row and for a built one, and nothing for this third outcome, which the same section allows.
- A case departs from several items, the first edit lands and the second is refused or fails. Line 179 says that the row is not deferred, and nothing speaks of the exception that the first item already holds.
- A missed exception is found once the build has begun, and only one of several items lacks it. Line 197 sets the cell back to `open`, and the other items keep theirs.

The reader that breaks is the inspector. `agents/inspector.md` *Job* takes an exception as part of the item where its time is before the branch's first commit outside `agentory/`, and these exceptions meet that. The inspector opens no frame, so it does not see that the cell reads `open`. It then reads the item as excepting a case that nobody deferred. A finding round still runs an `open` row, so the harm is largest on a work item routed `straight to the PR`, where no round runs.

The build took the words of rows A8, A9 and A10 of `frame/design.md`, which leave the same outcome out. The search is on the words of the act and is a sample. This finding changes neither the order nor the content of the exception that H5 states.

```text
The choice the frame leaves open: what becomes of an exception that already
stands in an item of the issue when its row ends as neither deferred nor
built. The answer has to cover each way there:

- the resumed session keeps the row `open`;
- one of several items took the exception and the edit of another was
  refused or failed;
- the build has begun, and one of several items lacks the exception while
  the others hold it.

One answer that covers all three is that the orchestrator takes the exception
out of each item that holds it wherever the row is not deferred, whatever the
row reads instead. The answer also says what happens where that edit is
itself refused, as the second way can bring.

The places that state it: the *Deferred* bullet and the two paragraphs after
it in `skills/implement/frame-reading.md`, and the case
`test_a_stopped_or_missed_deferral_leaves_an_open_row`, which pins the
sentence at line 193.
```

```aicd
verdict: fixed 220b401e3
answer: Built frame *Scope* item 10 and H6 rather than a rule per way. `skills/implement/frame-reading.md` *Each case left out is decided before the build* states once that an item holds the exception only while the cell reads `deferred` or between the two writes, and what follows where it cannot be taken out; the refused-edit sentence, the stopped-run paragraph (three outcomes, and the build-begun one) and the missed-exception paragraph follow it. `docs/running/the-agent-set.md` and `changelog.md` say it. The `evidence:` command, run again, prints `skills/implement/frame-reading.md:195`, the rule itself, and `:212`, the stopped-run paragraph pointing to the rule; both stand. Cases for A8, A9, A10, A12, A13 and the policy paragraph were red by `agentic red --from a4cb5ae6d` over the two documents (6 failed, 21 passed; exit 0 at 220b401e3); `test_a_stopped_or_missed_deferral_leaves_an_open_row` was split into the A9 and A10 cases, its assertions kept or replaced by the new sentence. At 220b401e3 `bin/test tests/text tests/behaviour tests/skills/test_pact_check.py -q` gave 2537 passed, 32 skipped, exit 0, and the `Fast checks` command exit 0. No unit of code is added, so no mutation run was taken. The run on the kept frame is not taken again, as `frame/plan.md` *Phases* states. Read of the range at 220b401e3: `agentic range agentory/threads/1798421235-a-left-out-case-reaches-the-issue-too-late --from a4cb5ae6d --out <scratch>/range.txt` printed `range: a4cb5ae6d68fe66367e76415ac60886f9ff20904..220b401e317b229bf54cac14c9535fc06ef97347`, 426 lines, `bytes: 53854 in the file, 49050 in its hunks, 4594 in its records`, `bound: 40 lines, printed hunks cut at it: 0`, and routing.md, design.md, plan.md and questions.md as not printed whole; read to line 426; no sentence HEAD contradicts found. Sample searches, not a complete list: `git grep -n -E "takes the exception out|exception out of the item|where the case is built|stopped between the two writes|refused or fails" -- skills agents docs templates tests README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'`, `git grep -n -i -E "keeps? (an|the|such an) exception|exception (stands|in the item|in an item)|item excepts|orchestrator deferred" -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'`, `git grep -n -E "raises? (a|the) route|raised to the review chain|takes the review chain" -- skills agents docs templates README.md README.ko.md CONTRIBUTING.md ':!docs/experiments'`. Left standing: `agents/inspector.md` *Job*, whose rule on the time the frame keeps; `docs/running/the-run.md` *The run*, which speaks of a deferred case; `skills/implement/agentic-route.md` *Under agentic*, whose raise the new rule cites and whose listed triggers stay true. A sentence stating these facts in none of the searched words is not reached. Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose changed cases read files of the tree.
```

## Confirmations

What matched: the change does what the two issues ask. For #2189 it was read in these cases: an issue with a tracker, a body in a file, a case that departs from several items, an exception written as a note or a comment, an edit that fails, a stop between the writes, and a build that has begun (`skills/implement/frame-reading.md:173` to `:200`). `agents/inspector.md` has no diff. For #2190 it was read in these cases: a filled cell, an empty one, a table with no column, a result with nothing that shows it, evidence that does not show the result, a case in what the work first adds, a result that cannot be shown, and a row that first came with the framer's answer (`skills/implement/frame-reading.md:141` to `:160`, `templates/records/sdd-design.md:11`). Finding 1 is the one state in which the text leaves a wrong result.

What matched: what worked before still works. The three bars, the spelling of the *Decision* cell, the home of a deferred case, the bound of one exchange and the finding round's reading of a row read as they did. No script reads the table, so the new column breaks no reader.

What matched: the tests protect the change in each case the diff changes. Thirteen breaks, each of one statement alone, were each red, and `## Probes` names them. The diff touches no seam: it moves no unit, and each assertion it reworded was replaced by one on the new sentence.

Cases that drive another program: none in `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, whose added and changed cases read files of the tree, some through `agentic section` run to its exit.

The run on the kept frame was read in its repository and not taken again. The frame before and after, the issue's file and the session's report agree with the closure of row 1 of `gaps.md`. The exception stands in the *Done when* item, and the file was last written at 11:17:07, before the commit of 11:17:31 that holds the filled *Decision* cells. The cost of that run and the cases that one decision brought are #2193's, and no finding here is on them.

## Nits

| What differs | Location |
|---|---|
| The section says that a row that still lacks its content after it was sent once is decided as built or keeps `open`. H4 says only that each row is sent once. The phase record hands this gap over as filled by the build, and the frame does not hold it yet. | `agentory/threads/1798421235-a-left-out-case-reaches-the-issue-too-late/frame/design.md` *Data & interfaces* |
| *What the run costs* says that the session's part was not measured. The run has been taken since, and `gaps.md` row 1 gives its cost. `agentic pr-body` copies this section into the pull request body. | `agentory/threads/1798421235-a-left-out-case-reaches-the-issue-too-late/frame/plan.md` *Operational impact* |

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate skills/implement/frame-reading.md`, one `--replace` for each of nine statements, with `--tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py -x -q -p no:xdist"` | 9 red, 0 survived. The file that holds the body, the note or comment outside the item, and the end of both writes before the build failed `test_the_exception_stands_in_the_item_before_the_cell_and_the_build`. The bar on what worked at the base, and running nothing, failed `test_a_row_is_held_against_what_worked_at_the_base_before_it_is_deferred`. A result with nothing that shows it, and sending a row once, failed `test_a_row_that_lacks_the_base_goes_to_the_framer_to_be_filled`. The reading's list failed `test_the_reading_of_the_frame_looks_for_each_case`. Taking the exception out where the case is built failed `test_a_stopped_or_missed_deferral_leaves_an_open_row` |
| `bin/agentic mutate templates/records/sdd-design.md`, two pairs, the same `--tests` | 2 red, 0 survived. The cell that cannot be shown failed `test_the_template_asks_what_the_base_gives_and_what_shows_it`, and the header without the column failed `test_one_command_prints_the_table_of_cases_left_out_alone` |
| `bin/agentic mutate skills/implement/framing.md`, two pairs, the same `--tests` | 2 red, 0 survived. The case that worked at the base failed `test_the_framer_handles_or_lists_each_case_and_reads_past_a_later_act`, and adding the column failed `test_a_row_that_lacks_the_base_goes_to_the_framer_to_be_filled` |
