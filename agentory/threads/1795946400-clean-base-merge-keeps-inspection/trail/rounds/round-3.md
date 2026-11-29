# Review round 3: 1795946400-clean-base-merge-keeps-inspection

```iadd
target: bfac365a, fixes 11825745..bfac365a
```

A verifying round over the diff of the last fixes, `11825745..bfac365a`. The range holds a merge of the base, `bfac365a`, so the code reviewed is the branch's own commits, as `git log --ignore-submodules=none --no-merges -p 11825745..bfac365a ^1aac3b61` prints them, and the merge's resolution, as `git show --ignore-submodules=none bfac365a` and `git show --remerge-diff --ignore-submodules=none --format= --name-only bfac365a` print it (`executed`). The branch's own commits are the fix pass's `0498c0b6` (code and guidance), its `c9492c13` (records), the framer's fold `c34626a9` and the close blocks `0469079d`. The work was read in a `git clone --no-local` of the branch worktree checked out at `bfac365a`. The records step 3 of `agents/proofer.md` names were read whole at that commit: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, both phase records and rounds 1 and 2. `Commit and pull request language` is English, so no `pr.<lang>.md` is owed. `pr.md`'s two quotes stand word for word as the first cells of the first two *Judgments of the run* rows (`read`).

The merge's resolution is empty. The remerge-diff command printed nothing and exited 0, so `bfac365a` is git's own merge of #1690's pull request at `1aac3b61` (`executed`). The merge comes before any verdict, since the work item holds no `inspection.md` yet. So it owes nothing beyond the broad run still to come. This answers round 2's *Not judged* row on that merge. The merged tree was held against this work item's diff and records. #1690 changed `CONTRIBUTING.md`, `docs/running/what-a-script-gates.md`, `skills/implement/orchestration.md` and `tests/behaviour/test_chain_hooks_hardening.py`, among other files. Every coordinate this work item's records cite in those files still stands there at the target. The coordinates checked are: the paragraph of G17 opening **A script under `lib/`, `skills/` or `hooks/` starts no git command** (`docs/running/what-a-script-gates.md:70`); `CONTRIBUTING.md` *What a contribution is asked for* and the paragraph opening **A contributor names a module** (lines 40 and 110), which the plan's *Technical context* cites; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, its paragraph opening **A decision made after the frame is committed is folded** and *Under agentic* (lines 21, 68 and 450), which `routing.md` and the plan's *Judgments of the run* rows cite; and `test_every_spec_directory_that_reached_the_ladder_has_an_overview`, which `trail/phases/phase-1.md` cites (`tests/behaviour/test_chain_hooks_hardening.py:646`) (`executed`, `grep -n` at the target). `routing.md:20` still holds: it names #1690 and #1688 as the release's other items and states the merge order by role. G19 is dated to `0167cd11` and `d21b9d92` and stays. The *Rule changes* `from` lines of R1, R2 and R4 stand in `docs/forms/the-inspection.md` and `docs/method/iadd.md` at the target once runs of whitespace are collapsed, and the merge changed neither file (`executed`). The release's other frames hold no `## Rule changes` entry on a section R1 to R4 change. `1795860048-what-iadd-claims`, which edits `docs/method/iadd.md` *The principles* where R2 also changes it, declares `nothing` there (`executed`, `grep -n -F` over `agentory/threads/*/frame/design.md` outside this work item's directory on each section heading R1 to R4 name).

Carried from round 2 and not run again: the coordinates of `pr_body.py#BASE_GIVEN_UNSEEN` (lines 386 to 391) and `#_cleared_at_head` (line 675), which the range does not change. Also carried: the paragraph of `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* that round 2 confirmed as round 1's finding 1, which neither the range nor the merge changes (lines 385 to 400, read again for finding 4 below). Round 2's probe was not written again, since its fact is now a case of `Test_main`, which this round ran.

## Findings

None. Each fix of round 2 holds against its finding and the tree, and no unit the fix pass added or changed opens a defect a reader would act on.

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `trail/phases/phase-1.md:7` now says that `_cleared_at_head` names a base it cannot resolve with `BASE_GIVEN_UNSEEN` where `--base` gave it, and with `BASE_UNSEEN` where the inspection's `target:` line did. That is what `pr_body.py:675` picks (`read`). The finding's search `git grep -n -F 'BASE_UNSEEN' bfac365a -- agentory/threads/1795946400-clean-base-merge-keeps-inspection ':!*/trail/rounds/*'` printed design lines 35, 60 and 64 and `phase-1.md:7`, and all four agree with the code (`executed`).

```iadd
confirms: round-2#2
```
What holds: `Test_main.test_names_a_given_base_that_does_not_resolve_as_given` (`tests/skills/test_pr_body.py:1131-1147`) runs `PR.main([item, "--body", body, "--base", "no-such-ref"])`, asserts that the body holds no mark, and asserts the printed sentence. That is what *Scope* item 1 and S7 name (`frame/design.md:35`, `:60`). The `Test_inspection_mark` case is gone, and `git grep -n -F 'test_names_a_given_base' bfac365a` prints the new case and history in rounds 1 and 2 alone (`executed`). `agentic mutate` with `unseen = BASE_UNSEEN` in place of line 675 printed `red`, and the case failed at `tests/skills/test_pr_body.py:1143`, the comparison of the given-base sentence, which named the inspection's base in its place (`executed`, `## Probes`). Read against its group, the case covers a fact no other case of `Test_main` covers: that `main` prints the given-base note. Its neighbour `test_keeps_the_mark_across_a_clean_merge_of_a_moved_base` covers a base that resolves, and `Test_inspection_mark.test_refuses_an_inspection_whose_base_does_not_resolve` covers `BASE_UNSEEN` (`read`).

```iadd
confirms: round-2#3
```
What holds: step 2 of `agents/inspector.md` now gives `<base>` as "the commit the opening resolved the prompt's base to, the commit the `base` row of `agentic gate`'s report names" (lines 74 to 77). That agrees with the opening, where every `<base>` "is the commit it prints, never the ref" (lines 42 to 47). The fold `c34626a9` carries the same reading into *Scope* item 5, D1, S5, *Scope* item 1 ("the ref or the commit") and `frame/questions.md:9` (`read`). The equality the step states holds on the documented path. `skills/code-review/gate-to-pull-request.md:169-173` has a clone that cannot resolve the base withhold, and the inspector is then spawned again in the branch worktree, where `origin/<base>` is the ref the gate read (`read`). `git grep -n -F 'remote-tracking ref, such as' bfac365a -- agents skills agentory/threads/1795946400-clean-base-merge-keeps-inspection ':!*/trail/rounds/*'` printed nothing. `git grep -n -E 'the base (its|the) prompt names|base it names'` over the same paths printed S5 alone, which reads "the commit it resolves from the base its prompt names" (`executed`). `tests/behaviour/test_the_inspector_inspects.py` passes with the new step (`executed`, the narrow run below).

```iadd
confirms: round-2#4
```
What holds: `agentory/follow-up.md:51` reads the counts "from the *Judgments of the run* rows that section has the orchestrator write for such a merge where an inspector is spawned after it". It ends on why the merges themselves are read: "since a merge after the verdict that owes no inspector writes no row". That clause is now the ground for the merges' listing and corrects no sentence beside it. The section writes a row before an inspector is spawned after a merge past the newest broad run, and none for a merge that owes no inspector (`skills/code-review/orchestration.md:389-400`) (`read`). `git grep -n -F 'for each such merge' bfac365a` printed round 2 alone (`executed`).

```iadd
confirms: round-2#5
```
What holds: in `changelog.md:3`, "the inspector's re-run sentence says the same" now follows the sentence on when a merge owes the inspector again, and the sentence on the row follows it. The re-run sentence names a merge whose resolution changed a path other than `trail/gate.md` and `inspection.md` (`agents/inspector.md:207-213`) (`read`). `git grep -n -F 'says the same'` over the work item outside its rounds printed `changelog.md:3` alone (`executed`).

What matched: the new fourth *Judgments of the run* row (`frame/plan.md:59`). It says that finding 3 went to the framer and the rest to the fix pass, and that finding 2's case moved into `Test_main`. Both hold at the target. Its claim that round 2's five findings are each a regression of round 1's fixes matches the `regression:` line each of them carries. The sections it cites stand: `skills/implement/orchestration.md:21` and `skills/code-review/orchestration.md:263` (`read`).

What matched: the narrow run over the modules the fixes touch. `bin/test tests/skills/test_pr_body.py tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py -q` printed 177 passed. `uvx ruff check` and `uvx ruff format --check` over `tests/skills/test_pr_body.py` exited 0 (`executed`).

A sentence weighed and left without a finding: the plan's *Technical context* says that `agentic pr-body --base` "is given the ref the gate's report names on its `base` row" (`frame/plan.md:11`). The fold left it as it was, though the inspector now passes the commit on that row. Either spelling resolves to the one commit the row names, and no party's act turns on which of them the sentence names. *Scope* item 1 and D1 state both. The same holds for "the design's three rule changes" (`trail/phases/phase-2.md:9`). Phase 2 wrote it before R4 was added, and it still counts the three changes that carry the old merge rule, which is the rule that sentence is about.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, labelled `unverified` in `gaps.md`. Nothing is open after this round, so the broad run comes due, and the inspector's spawn after it | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:7` | the orchestrator |
| Whether an orchestrator follows the rewritten paragraph in a run, carried from rounds 1 and 2. A round reads the text, not an agent's run | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/gaps.md:8` | the repository owner, through `agentory/follow-up.md`'s counting row |
| The framer's `git ls-remote` and `git log --merges refs/pull/1684/head ^main` (G21), and its `gh` reads and count (G2, G9, G17), carried and not run again | `agentory/threads/1795946400-clean-base-merge-keeps-inspection/frame/design.md:22` | the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    unseen = BASE_GIVEN_UNSEEN if base else BASE_UNSEEN' '    unseen = BASE_UNSEEN' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k test_names_a_given_base_that_does_not_resolve_as_given"`, in the clone | `red: the cases failed against the mutation (exit 1)`. The case failed at `tests/skills/test_pr_body.py:1143`, where the printed sentence named the inspection's base, `no-such-ref`, in place of the given `--base`. The clone's tree was clean after the run |
