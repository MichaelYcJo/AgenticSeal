# Implementation Plan: 1796017517-an-ended-run-keeps-the-hook-on (#1672)

## Technical context

The tree as read at `2c80cd96b`.

- `hooks/ask-under-automation.py#main` (lines 169 to 199) keeps each pair `lib/routing.py#own_declarations` gives whose `automation` reads `yes`, and returns where it keeps none. #1681 changes that comparison to "is not `no`" (design F10). This work adds one step after it: the pairs whose run has ended are dropped before the hook decides.
- `hooks/ask-under-automation.py#_reason` (lines 119 to 166) holds the sentence on a run that has ended (lines 139 to 142), which `tests/hooks/test_ask_under_automation.py` `test_refuses_a_question_under_automation_yes_with_the_rule` pins (lines 124 to 128).
- `lib/routing.py#own_declarations` (lines 359 to 408) reads the declarations under the root of the worktree `cwd` stands in whose `Branch` is the branch checked out there. Its docstring's lines 373 to 376 state the cost this work removes.
- `skills/code-review/scripts/pr_body.py#_cleared_at_head` (lines 654 to 698) reads `inspection.md` from the work item's directory on disk through `lib/fields.py`, takes the newest block, requires `cleared`, resolves the base, and asks `chain_check.py#follows` whether only the closing records follow the target, merges and the base's commits left out. Its one caller is `inspection_mark` (line 748). `pr_body.py` loads `lib/routing.py`, `lib/config.py`, `lib/gaps.py`, `lib/closing.py`, `lib/tables.py` and `chain_check.py` through `lib/sibling.py` (lines 213 to 218).
- `lib/sibling.py#load` names a module by its file's stem, so the hook's `import routing` and `pr_body.py`'s load share one module (design F3).
- The hook's command in `hooks/hooks.json` ends with `|| exit 0`, and its `__main__` block turns every raise into exit 0. The new step catches its own raise, so D4's direction holds inside `main` and not through the outer catch.

Failure scenario of the chosen approach, six months on: a work item's run is cleared, its pull request waits, and the owner leaves a review comment. The orchestrator, resumed in that worktree, asks the owner how to take the comment before it commits anything. The hook reads the work item as ended and lets the question through, although the run has resumed. It costs one question that should have waited, and the refusal returns with the run's first commit outside the closing records. A second scenario: a `stop before the pull request` run, or one abandoned before its inspection, keeps refusing in its worktree as it does today, and the person switches the branch or writes the marker.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A work item whose `inspection.md` is cleared at HEAD, read by `pr_body.py#cleared_at_head` against the newest merge's second parent, is dropped (design D1, D2) | a run resumed after its verdict asks before its next commit, and the question goes through; a run that ends without an inspection keeps refusing | chosen: G2 places a run's end at the inspector's hand-back, the reading is the one the inspection mark already uses, and a resumed run's first commit restores the refusal |
| The same, read against the inspection's own base alone | after a clean merge of a moved base, which #1689 lets stand with no new inspection and #1682's delegated merges make routine, the work item reads lapsed and the worktree refuses as it does today (design F1 result 5) | rejected: it leaves the common case of G4 refusing |
| The newest verdict block reads `cleared`, whatever follows its target | a run resumed after its verdict, for a failed check or a review comment, asks freely through its fix rounds until the inspector runs again | rejected: D1's reading costs the same file read and gets the refusal back at the run's first commit |
| The branch's tip tree equals the tree of a commit on a remote-tracking ref that HEAD does not reach, the issue's second candidate | a squash merged after the base moved has a tree other than the branch's tip, so the work item stays open; the remote-tracking refs are as old as the last fetch; and the hook walks every remote ref's history at each call | rejected: it reads the merge only where the base did not move, which G4 makes the uncommon case |
| The remote branch's absence after the pull request merged | it needs a fetch with pruning, a network act the hook does not make, and a repository that keeps merged branches never reads one as ended | rejected: G5 |
| The orchestrator switches the worktree off the branch when the run ends, a rule with no reading | a run that ends with the session closed, or a person's run, leaves the branch checked out, and the branch is still needed for fixes after the pull request opens | rejected: a rule held by no mechanism, and it fails in the case the issue reports |
| The reading inside `lib/routing.py#own_declarations` | `lib/routing.py` would load `pr_body.py`, which loads `lib/routing.py` | rejected: design D3 |
| Replace the structure the hook stands on, the branch checked out in the calling worktree, by the session that wrote the `routing.md` | no record ties a `routing.md` to a session, so the hook would read the transcript's words | rejected: #1690's design, *Out*. The structure is kept on its premise, that the orchestrator makes a work item's branch with `git switch` in the worktree it runs in (design G8), which `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 1 states at `2c80cd96b` |
| Remove the hook, since a cleared run no longer needs it and a live run keeps the rule anyway | a live run asks at minute thirty, as #1608's run did after reading the rule | rejected: #1681's frame keeps the hook on that premise (its design F5), read in the hook's docstring at `2c80cd96b` |
| A failure of the new reading lets the call through, as the hook's other paths do | a copy of the plugin without `pr_body.py`, or a `pr_body.py` that raises at load, reads every work item as ended, and the hook refuses nothing anywhere | rejected: design D4; the reading only removes refusals |

## Phases

| Phase | Delivers | Verified by | Status |
|---|---|---|---|
| 1 | design *Scope* items 1 to 7, built after the release branch, with #1681 in it, is merged into this branch | the S1, S3 and S5 cases red against the hook as #1681 leaves it, and green after; `bin/test tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/lib/test_routing.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q`; `bin/test tests/text tests/behaviour -q`, the tree-wide files `CONTRIBUTING.md` *What a contribution is asked for* names; `uvx ruff check` and `uvx ruff format --check` on the Python files the phase changed; *Command P1* below prints nothing | `3efc22cd` |

The repository has one suite, `tests/` under `bin/test`, which `.github/workflows/test.yml` runs as `pytest tests/`; the cell names its modules the phase changes and the tree-wide files.

*Command P1*, run from the repository's top level. Its pattern is the underscore name *Scope* item 1 retires, over the whole tree, and `frame/keep-1.txt` holds the lines it keeps, of the one kind design *Lines the phase 1 search keeps* gives.

```
git grep --no-color --no-line-number -P '_cleared_at_head' -- . ':!agentory/threads/1796017517-an-ended-run-keeps-the-hook-on' | LC_ALL=C sort | diff - agentory/threads/1796017517-an-ended-run-keeps-the-hook-on/frame/keep-1.txt
```

## Overlap with the release

The spawn names two other work items of the release, #1681 with #1675 and #1682. #1681's frame was read at `10eccdf1f` and its build at `95caad4ea` on 2026-11-30; #1682's branch held its `routing.md` alone at `b6a79bb3b` on 2026-11-30, and its issue body was read the same day. Both meet this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1681 | `hooks/ask-under-automation.py#main`, `#_reason` and its docstring; `lib/routing.py`, the comment above `AUTOMATION` and `parse`'s docstring; `tests/hooks/test_ask_under_automation.py`, the reason-text case among them; and the statements of design *Scope* item 6 | #1681 | the owner's order of 2026-11-30; and #1681 sets the condition the hook refuses on, a row that does not read `no`, so this work adds its fact of an ended run once, to that condition, and its S5 reads an absent row as #1681 does |
| #1682 | #1682 delegates the merge into the release branch once the inspection is cleared as the chain check's inspection arm reads it, and each such merge moves the base for the items beside it; this work reads the same cleared state, through `pr_body.py#cleared_at_head`, and reads a base merged in after the verdict (design D2). Should #1682 read the state through `pr_body.py`, it meets the rename of *Scope* item 1 | #1672 | both merge after #1681. This work is the smaller diff and likelier to be cleared first, and #1682's frame, not yet written, then reads `cleared_at_head` by the name it keeps. The owner set no order between the two |

What the build stands on, as #1681 leaves it: the hook keeps each work item whose `Automation` row does not read `no`, an absent row among them, keeps `MARKER` and every path that prints nothing, and prints the paragraph of `docs/running/the-run.md` *The run* that opens at its new `LEAD`. The build merges the release branch first and writes each sentence of *Scope* items 3, 5 and 6 over the text it finds there.

## Operational impact

No migration, environment variable or dependency. The release branch carries no version number, and a pull request into it does not touch `.claude-plugin/plugin.json` (`CONTRIBUTING.md` *Opening a pull request*), so this pull request carries no version move.

- A worktree left on the branch of a work item whose inspection is cleared at HEAD no longer refuses an `AskUserQuestion` call made from it. One whose run ended without a cleared inspection refuses as before.
- The hook allows more (design D4). Prompt budget: the change adds no question (design D7).
- Platforms: the build runs on macOS. Linux and Windows run in CI on the pull request; the hook's `py -3` half, which no leg starts, stays as `README.md` *Limits* names for every hook.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-11-30 | Whether a verifying round follows the fix of round 2's one finding: no, the inspector reads it. | The fix at `9c441463d` adds three quote lines to `pr.md` and changes no code, test or frame sentence; round 2 confirmed both of round 1's closes and opened nothing else. Two finding rounds ran. | `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No fix that no round reads*; `docs/running/the-run.md` *The run* |
| 2026-11-30 | `pr.md` keeps `Closes #1672`. The cases of the issue's *Done when* the design leaves under *Scope*, *Out* (a run that ends without a cleared inspection, and another work item's row read while its branch is checked out) take no follow-up issue: no fact the hook reads tells such a run apart, so a follow-up would hold no buildable ask. The body quotes *Out* so the owner reads the limit at the merge. | Round 1's *Not judged* row asked whether the issue closes on this reading; `gaps.md` *Not done* reads `nothing` | `docs/running/the-run.md` *The run*, the leftover-finding homes |
| 2026-11-30 | Which prefix the pull request's title takes: `fix:`. | The automation hook refused a question in a worktree whose run had ended, which it was not meant to do; the work corrects that refusal and adds no behaviour a run did not have. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
