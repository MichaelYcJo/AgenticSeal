# Review round 2: 1797904838-a-status-cell-keeps-the-tables-cells

```aicd
target: 5f3155204, fixes 1161d9f96..5f3155204
```

This is a verifying round, taken by the proofer of round 1 after it was resumed. It works in a clone at the target, written `<clone>` in the commands. The range holds a merge of the base, `aafad949c`, which carries #2097. So the code reviewed is the branch's own commits, `git log --ignore-submodules=none --no-merges -p 1161d9f96..5f3155204 ^origin/release/next`, and the merge's resolution, `git show --ignore-submodules=none aafad949c`. The work item is held against the merged tree. `git show --remerge-diff aafad949c` printed no hunk, so the merge resolved nothing by hand.

This round carries where round 1 looked: the readers `status_cell.py` calls, and the 33 lines its search printed. It carries no verdict from round 1. Each verdict below was reached again at the target. The only code the branch changed since round 1 is `status_cell.py`'s refusal sentence and its docstrings, together with that sentence's case. The command's other behaviour, and the texts of crafter step 8 and the task-list paragraph of `skills/implement/SKILL.md`, are unchanged since round 1 (`git diff --stat 1161d9f96 HEAD`). They stand against the merged tree as round 1 found them.

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/implement/decisions-after-the-frame.md:37-39` now says a rewrite of a *Phases* row leaves the Status cell "to `agentic status-cell`, as `skills/implement/SKILL.md` *3. The SDD file set* states". That paragraph has the builder write the commit and the party that defers a phase write `deferred #N`, both through the command, so the two files no longer disagree. The fix pass did not use round 1's words, because an orchestrator that builds also writes the commit, and that ground holds. The pin at `tests/text/test_the_rules_have_one_owner.py:1055` changed with the sentence. Its seen-red claim, `agentic red --from 286c06aee`, was read as a claim. At that commit the old sentence stood, so the pin fails there. The search of round 1's `evidence:` line was run again at the target and printed 33 lines. Each line that names a writer of the cell agrees with the task-list paragraph. The merge moved `docs/layout/the-record-layout.md:192` to `:198` and changed nothing that line says. The search stays a sample under contract rules 12 and 19.

```aicd
confirms: round-1#2
```
What holds: `status_cell.py:69-72` now refuses with "git warns that `<rev>` is ambiguous, so name the commit another way, such as by its hash". Round 1's probe was written again from its row and run: a branch and a tag `x` on one commit exited 1 with that sentence, which is true. The fix pass gave a ground for not using round 1's words. A new probe case checked it: one branch named as another commit's 9-character hash also draws git's warning, and only one ref holds that name. So round 1's "a name more than one ref holds" would have been false there, and the fix's words are true in both cases. The class is covered:
- the module docstring (`status_cell.py:16-18`) and the docstring of `resolved` (`:99-100`);
- the row of `docs/running/what-a-script-gates.md:125`;
- the parametrized case `test_refuses_a_name_two_refs_hold`, which holds a branch and a tag on two commits and on one;
- `frame/design.md` A4, which the orchestrator rewrote in place (5b3682a25).

What matched: the fix diff touches two seams, the refusal sentence against its case and the decisions-after-the-frame.md sentence against its pin. The fix pass's `agentic red --from 286c06aee` claims hold each one. Reading settles them, because both old texts stood at that commit, so no break was run again.

What matched: the merged tree contradicts no unit of this work item's diff and no sentence of its records. #2097's lines outside `agentory/threads/` change `docs/layout/the-record-layout.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/orchestration.md` and `skills/implement/sentences-against-the-code.md`, and they add a case. Their sentences on deferred rows name the orchestrator as the writer of the changelog fragment, and none of them says how a `deferred #N` cell is written. This answers round 1's row of `## Not judged`: `frame/plan.md` *Overlap with the release* expected #2097 to write sentences on that cell, and it wrote none, so no sentence of #2097 has to name the command. `skills/implement/sentences-against-the-code.md:30` at the target still has the orchestrator defer the rows. The task-list paragraph still has that party write `deferred #N` with the command, so the two agree.

The crafter asked about two sentences of `trail/phases/phase-1.md` that are untrue at the target:
- "A revision is read as more than one commit where git warns that the name is ambiguous" is the build's account of a choice it made. No later step acts on it, so it grounds neither a finding nor a nit. Round 1's record, its close, and the *Judgments of the run* row of 5b3682a25 state the choice as it now stands.
- The list of further places that state how a Status cell is written is the one row of the record that a later step reads. The `left to the build` row of `frame/plan.md` *Alternatives considered* sends the proofer and the inspector to it. It is a nit below and no finding: the place it misses, decisions-after-the-frame.md:37, now agrees with the task-list paragraph, so an inspector that stands on the list would settle nothing wrongly.

`gaps.md` row 2 now reads "the full suite over the finished tree", which corrects round 1's nit. Row 2 still names the broad run, so the suite's `unverified` label is honest. This round leaves nothing open. What comes due is the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Nits

| What differs | Location |
|---|---|
| The list of further places that state how a Status cell is written still says "none beyond step 8 of `agents/crafter.md` and the task-list paragraph". At the target, `skills/implement/decisions-after-the-frame.md:37-39` also states it, and round 1's close of finding 1 lists the whole search. | `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/trail/phases/phase-1.md` *What this phase found* |
| The row added in 5b3682a25 ("What does A4 refuse ...") records a rewrite of the frame. So does the earlier row on the crafter's *Job*, which round 1 did not name. `skills/implement/decisions-after-the-frame.md:43-44` writes no row of *Judgments of the run* as a correction of the frame, and `:51` keeps a row only for a judgment that no frame statement holds. A4 and *Scope* item 2 now hold both judgments, and each commit's body holds the decision. | `agentory/threads/1797904838-a-status-cell-keeps-the-tables-cells/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_tmp_status_cell_probe.py -q -s -n0` in `<clone>`, two cases in one file run once. p1 is round 1's case written again: a branch and a tag `x` at HEAD, then `--commit x`. p6: a branch named as the first commit's 9-character hash, pointing at a later commit, then `--commit` with that hash. | 2 passed. p1 exit 1 with `git warns that `x` is ambiguous, so name the commit another way, such as by its hash`. p6 exit 1 with the same sentence for the hash. |
| `git grep -n -i "status cell" -- agents skills docs` in `<clone>` at 5f3155204, round 1's `evidence:` line | 33 lines. decisions-after-the-frame.md:37 now reads as fixed, and no line names another writer of the cell. |
| `git show --remerge-diff aafad949c` in `<clone>` | no hunk |
