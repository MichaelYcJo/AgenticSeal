# Implementation Plan: a failed git in follows is not read (#1885)

## Technical context

The tree as read at `8757ac56d`.

The work builds on `skills/code-review/scripts/chain_check.py`, its reading of the commits after a recorded commit and the sentence its arms refuse with; on `skills/code-review/scripts/pr_body.py`, its reading of a cleared inspection; on `skills/code-review/scripts/run_path.py`, its reading of a lapse; and on the docstrings of `hooks/ask-under-automation.py` and `skills/code-review/scripts/pr_merge.py`. The commands the reading starts are `frame/design.md` G3, its readers G4, and the structural assumption that each reader already refuses or names an answer outside `LATER` is G5. The cases stand in `tests/skills/test_chain_check.py`, `tests/skills/test_pr_body.py`, `tests/skills/test_run_path.py`, `tests/skills/test_pr_merge.py` and `tests/hooks/test_ask_under_automation.py`.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The reading answers a new kind, outside `LATER`, for a git command that exits non-zero with an exit that is no answer, and each reader answers it on the path it already takes for `unseen` and `off` (H1) | A reader that matches the kinds by spelling and does not know the new one answers it as it answers `unseen` and `off`: `cleared_at_head` would say not cleared with no note, which S5 closes | chosen: it is the answer the issue asks for, a fact not read that each reader answers in its own way, and G5 shows that only `follows_reason` and `cleared_at_head` gain a line |
| The reading raises `lib/gitcmd.py#Exited` by asking git with `check=True` | `chain-check` ends at exit 2 at the first failure and names no arm and no record; `agentic pr-body` ends instead of writing no mark, which `pr_body.py#inspection_mark`'s docstring rules out; `run_path.py`'s round and gate readings catch `Exception` alone, so `agentic path` ends, against its row's exit 0 (G6) | rejected |
| The failure counts as a commit after the recorded one, a member of `LATER`, as a merge whose resolution cannot be read does | The inspection arm says the inspection has lapsed and the inspector runs again, which changes nothing where git fails; the records arm owes a verifying round and `agentic path` draws a round, a run of the gate and an inspection that no commit owes | rejected |
| Keep the base reads of `cleared_at_head`, of `run_path.py`'s lapse reading and of `pr_merge.py`'s read 6, which resolve the base before the reading, and rewrite only the reasons their docstrings give (`frame/design.md` *Removes*) | none found: each gives the answer its policy states, the named note of `docs/forms/the-inspection.md` *The inspection*, `agentic path`'s line on stderr, and `agentic pr-merge`'s exit 2 of `docs/running/what-a-script-gates.md` *The checks* (read), and none of those answers stands on the old reading | chosen: the premise that keeps them is that each answer is stated by policy apart from the reading, checked against the two documents |
| Remove those base reads, since the reading now names a `rev-list` that cannot resolve the base | The three readers would print git's `bad revision` line in place of the named base, and `agentic pr-merge` would refuse at exit 1 where its row gives exit 2, so two policy rows change and nothing more is caught | rejected |
| The reading reads the exit of its own ancestry check, and `lib/gitcmd.py#is_ancestor` stays as it is | A later reader of `is_ancestor` still meets exit 128 as "not an ancestor", which is out of scope (`frame/design.md` *Scope*, Out) | chosen: `is_ancestor` has six other callers (G8), and changing its answer changes theirs |
| Change `is_ancestor` to answer exit 128 as no answer for every caller | The stamp, the settle, the rule-changes reader and the plugin directory check change what they answer, which the issue does not ask and no case of this work holds | rejected |
| `agentic pr-merge` refuses at exit 1 on the inspection arm's problem for a reading git did not answer, as on every arm problem (S2) | The orchestrator reads exit 1 as "a read did not hold" where git failed; the arm's line names git's line, so the cause is in front of it | chosen: the arm answered, its answer is *not cleared*, and the command reads the arm's problems as lines |
| `agentic pr-merge` recognises that problem and exits 2 | It reads the arm's sentence by its words, a second reading of one answer that changes when the sentence changes | rejected |
| The form of the case that makes a git command of the reading exit non-zero, such as an object removed from a scratch repository or a runner that stands in for git | none: each case pins the answer of S1 to S8, and no reader reads how the case made git fail | left to the build: no other person, program or later phase reads how a case provokes the failure |
| The spelling of H1's new kind, what its `<commit>` holds for each command, and whether the reading reads the exits through a helper | none: the readers that match kinds by spelling are built in phase 1, and #1884 and #1888 read the kind from the merged tree | left to the build: no other person, program or later phase breaks on either way |
| Each further place outside the policy root that states the old answer of the reading, beyond the three lines `frame/design.md` G9 printed | A docstring, a comment or a test that still says a failed `rev-list` reads as no later commit misleads its next reader | left to the build: the proofer of round 1 reads, in `trail/phases/phase-1.md` under `## What this phase found`, each such place the build found and what it made of it |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A git command that exits non-zero while the plugin reads the commits after an inspection, a gate run or a review round is named as not read, so the pull request's check, `agentic pr-merge`, `agentic pr-body`, the `AskUserQuestion` hook and `agentic path` each refuse or say so instead of passing. *Scope* items 1 to 7; H1 | `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/skills/test_pr_merge.py tests/hooks/test_ask_under_automation.py -q` and `bin/test tests/text tests/behaviour -q`, each new case seen red as its row of `frame/design.md` *User scenarios & acceptance* states. On the real path, in a scratch repository whose branch holds a cleared inspection, a gate run and a round record, with the tree object of a commit after them removed as in G1: `python3 skills/code-review/scripts/chain_check.py --baseline <base> --root <scratch repository>` prints S2's, S3's and S4's problems (S1 to S4); `bin/agentic pr-body` on the work item prints S5's line and writes no mark (S5); the hook run with an `AskUserQuestion` payload whose `cwd` is that repository refuses (S6); `bin/agentic path` on the work item prints S7's line, draws S8, and exits 0 (S7, S8); the same runs with the object in place answer as at `8757ac56d` (S9). `## Rule changes` is first applied by the settle after the release that carries this work, which the orchestrator of that settle takes; before the merge the round reads each operation against the two documents | `34902666e` |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1884, `fix/1884-a-clean-base-merge-owes-no-round` | `skills/code-review/scripts/chain_check.py`: #1884 makes the records arm and the broad gate arm read a merge of the base by its resolution, and both arms read the answer of `follows` that this work changes (H1). Read from the issue on 2026-12-08; its frame stood uncommitted on its branch that day | #1884 | The milestone `release: 0.53.0` orders #1884 first, since a merge of the base meets every later item. This work's change to the arms is one sentence in `follows_reason`, so the round after the orchestrator merges the base, once #1884 has landed there, re-reads S3 and S4 over #1884's arms |
| #1888, `feat/1888-pr-body-composes-the-quote-lines` | `skills/code-review/scripts/chain_check.py`, the inspection arm and the closing records it lets follow a cleared verdict, and `skills/code-review/scripts/pr_body.py`, where this work changes `cleared_at_head` and #1888 changes how the body is composed. Read from the issue on 2026-12-08; its frame stood uncommitted on its branch that day | #1885 | The milestone orders this work before #1888. This work's diff is the smaller, and #1888's rounds then read its arm and its body over H1 |
| #1886, `fix/1886-current-branch-reads-the-full-ref` | `tests/skills/test_chain_check.py`, where #1886 adds a case and this work adds the cases of S1 to S4. Read from #1886's `frame/plan.md` at its branch's commit `b47934775` on 2026-12-08 | #1886 | #1886 changes no line of `chain_check.py` and adds one case, so it is likelier to be cleared first, and its frame states the same order |

The release's other items, #1879, #1880 and #1883, change no file this work changes and add no check that reads what it adds (read from their issues and the milestone's description on 2026-12-08).

## Operational impact

No migration, no variable and no dependency. A pull request whose check meets a git command of the reading that exits non-zero now fails naming git's line, where it passed before; `agentic pr-merge` refuses it at exit 1, `agentic pr-body` writes no inspection mark and says why, and the `AskUserQuestion` hook keeps the work item.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against the issue at the spawn propose? 1 proposals: 0 agreed, 1 agreed with a change, 0 rejected. | the frame as committed at `f8445e340` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
