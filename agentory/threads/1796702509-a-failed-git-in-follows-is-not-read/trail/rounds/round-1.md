# Review round 1: 1796702509-a-failed-git-in-follows-is-not-read

```iadd
target: 8ac08f7ec against 60534c859
```

This is the first round of the work item, so no fact was carried from an earlier record of it. Every coordinate below was opened at `8ac08f7ec`, and every command ran in a `git clone --no-local` of the branch worktree at that commit. The base is `origin/release/next` at `60534c859`. The branch merged it at `cab3d64a9`, before the build. `git show --cc cab3d64a9` prints no hunk, so the merge's resolution changed nothing, and the code this round reviews is `git diff cab3d64a9 8ac08f7ec`. The work item's records were read against the merged tree, as `skills/code-review/merge-round.md` asks. The repository declares no `agentory/parity.json`, so no comparison with an original is owed. `agentory/config.json` holds no `File length` key.

**Compliance.** H1 holds word for word. `follows` still answers `None` or a triple, and the five old kinds keep their meaning (`skills/code-review/scripts/chain_check.py:1131-1190`). The new kind is `FAILED = "failed"`, outside `LATER` (`chain_check.py:1069`, `chain_check.py:2092`). Its text is `lib/gitcmd.py#Exited`'s line (`chain_check.py:1072-1081`). Exit 1 of `rev-parse --verify --quiet` still answers `unseen`, and exit 1 of `merge-base --is-ancestor` still answers `off` (`chain_check.py:1154-1163`). S1 to S8 each have a case. I ran all fifteen new cases against the five source files restored from `cab3d64a9`, and each failed on the line its guard names (`## Probes`). The run on the real path stands in `trail/phases/phase-1.md:21` with the label the cell asks for. The three `## Removes` sentences are gone from `hooks/ask-under-automation.py`, `skills/code-review/scripts/pr_body.py#cleared_at_head` and `skills/code-review/scripts/pr_merge.py`. Each `from:` of `## Rule changes` stands once in its document at the target, its whitespace joined (`docs/forms/the-inspection.md:104-107`, `docs/forms/the-inspection.md:234-235`, `docs/running/what-a-script-gates.md:113`). Each `to:` states what the code now does.

**The two moves the phase record names.** Both are judged against the issue's `Asked:` line, which says that `follows` reads the exit of each git command it runs and that a non-zero exit is "not read". Both are also judged against H1.

- *`merge_owing` answers `FAILED` for a failed `rev-list --merges`* (`chain_check.py:1202-1229`). #1884 took the reading of the merges after the last record's `target:` out of `follows` into `merge_owing`. Its docstring says why: `follows` stops at the first commit that does not hold. So the defect the issue names, a failed git read as "nothing follows", stood in that unit too. Contract rule 12 owes the fix there. `merge_owing` has one caller, the records arm (`git grep -n "merge_owing(" -- . ':!agentory'` printed `chain_check.py:1800` and nothing more outside the tests). So reusing H1's kind changes nothing for any other program. The code is right. The frame does not state it: finding 1.
- *The records arm gains a branch for `FAILED`* (`chain_check.py:1799`, `chain_check.py:1829`). Without the branch the loop over `owing` would add `VERIFYING_ROUND` to a failure. `run_path.py#_round_owed` (`run_path.py:986`) reads those words as a round owed, which breaks S3 and S8. The skip at `chain_check.py:1799` keeps one failure to one line. The code is right. The frame's G5 conclusion, its `chosen` row and its *Overlap* row for #1884 all say that no reader's branch changes. They are contradicted: finding 1.

**What the `exiting` stand-in proves.** `tests/skills/test_chain_check.py#exiting` replaces `chain.GITCMD.git` for commands that hold the given words. So the six parametrised cases of `Test_follows.test_names_a_git_command_that_exits_with_no_answer` prove how `follows` maps an exit code to an answer, and how it words the line. They do not prove that a real git gives those codes at those calls. My probe with git 2.50.1 shows that real git gives code 128 at each call the stand-in covers. With an unresolvable base, `rev-list` exited 128 in both of `follows`'s forms and in `merge_owing`. With an intermediate commit object removed, `merge-base --is-ancestor` exited 128. Outside a repository, `rev-parse --verify --quiet` exited 128. Each case answered `failed` with git's real line. The stand-in's codes 2 and 129 are not ones git gives for these fixed arguments, and they cost nothing. The cases that use the real `diff-tree` failure, S1's tree case and S2 to S7, prove the whole path through real git. Together the stand-in and the real-git cases cover every command of the frame's G3.

**`agentic pr-merge`'s exit.** `docs/running/what-a-script-gates.md:112` says "a `gh` or `git` call that fails ... are exit 2". A failed `diff-tree` inside the inspection arm now gives exit 1, as the frame's `chosen` row at `frame/plan.md:20` decides. This is no finding. `skills/code-review/gate-to-pull-request.md:57-61` has the orchestrator take the same act at exit 1 and at exit 2. Before this work, `rev-parse` exiting 128 inside the arm already reached exit 1 as `unseen`.

**Tests against their groups.** Each new case pins an answer no older case of its class pins. The two `merge_owing` cases of `Test_records` pin different guards. `test_names_a_listing_of_the_merges_git_did_not_answer` pins the suffix branch at `chain_check.py:1829`. `test_names_a_failed_listing_once_not_once_for_each_reading` pins the skip at `chain_check.py:1799`.

## Findings

### 1. The frame says no reader's branch changes and leaves `merge_owing` out, while the build changed the records arm and `merge_owing`

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/frame/design.md:21`, `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/frame/design.md:32`, `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/frame/design.md:42`, `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/frame/plan.md:13`, `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/frame/plan.md:36`
evidence: read `skills/code-review/scripts/chain_check.py:1202-1229`, `skills/code-review/scripts/chain_check.py:1794-1831`, `skills/code-review/scripts/run_path.py:986`; executed `git grep -n -F -e "no reader's branch changes" -e "gain a line" -e "one sentence in \`follows_reason\`" -e "Other calls of \`git()\`" -e "merge_owing" 8ac08f7ec -- agentory/threads/1796702509-a-failed-git-in-follows-is-not-read`; executed `git grep -n "merge_owing(" 8ac08f7ec -- . ':!agentory'`; executed `python -m pytest test_tmp_follows_real.py -q -s` in the round's clone (see `## Probes`)
```

Why it matters: the inspector withholds its inspection on a frame sentence that HEAD contradicts and that says what the work does or concludes (`agents/inspector.md` step 4). These frame sentences say what the work does, and the target contradicts each one:

- `frame/design.md:21`, G5, concludes that the new answer "needs a sentence in `follows_reason` and a note in `cleared_at_head`, and no reader's branch changes". At the target, the records arm's skip of `merge_owing` gains `FAILED` (`chain_check.py:1799`), and its loop over `owing` gains a branch (`chain_check.py:1829`).
- `frame/plan.md:13`, the `chosen` row, gives the grounds "G5 shows that only `follows_reason` and `cleared_at_head` gain a line".
- `frame/plan.md:36`, the *Overlap with the release* row for #1884, says "This work's change to the arms is one sentence in `follows_reason`".
- `frame/design.md:42`, *Scope* Out, keeps "Other calls of `git()` there", which "read `None` in their own ways", out as other readings. At the target, the call in `merge_owing` is one the work changed (`chain_check.py:1215-1219`).
- `frame/design.md:32`, *Scope* item 1, names the git commands of G3 as those the work reads. G3 lists `follows`'s commands alone, so the item does not name `merge_owing`'s `rev-list --merges`, which now answers `(FAILED, sha, line)`.

The code is right on both counts, as the prose above the findings says. A failed `rev-list --merges` read as "no merge" is the defect the issue's `Asked:` line names, in the unit #1884 split from `follows`. The records arm's new branch is what keeps S3 and S8 true. The phase record states both moves (`trail/phases/phase-1.md:7-8`), but no later step acts on the phase record. The frame is what the inspector and the fold read.

The search above printed these five frame lines, `changelog.md:3`, and the phase record. `changelog.md:3` already names `merge_owing` correctly. The phase record is not a record a later step acts on. The search runs on the fact's words, so it is a sample under contract rules 12 and 19: a frame sentence that states the same fact in other words would not show up in it. The fold owes a whole read of the frame for such a sentence.

```markdown
frame/design.md, G5, the last sentence of the Fact cell, after the fold:
  At `8757ac56d` a new answer of that kind needs a sentence in
  `follows_reason` and a note in `cleared_at_head`, and no reader's branch
  changes. On the tree after #1884, the records arm also asks
  `chain_check.py#merge_owing`, whose loop adds `VERIFYING_ROUND` to each
  answer: there the arm skips `merge_owing` after a `FAILED` answer of
  `follows`, and adds no `VERIFYING_ROUND` to a `FAILED` entry (S3, S8).

frame/design.md, Scope item 1, a sentence added after the first:
  `chain_check.py#merge_owing`'s `rev-list --merges`, the part of the same
  reading #1884 took out of `follows` for the records arm, is read the
  same way: a non-zero exit gives the one entry `(FAILED, <commit>, <line>)`.

frame/design.md, Scope Out, the first item's third sentence:
  Other calls of `git()` there, `merge_owing`'s listing of the merges
  aside, read `None` in their own ways.

frame/plan.md, Alternatives considered, the first row's Verdict cell, its
last clause:
  and G5 shows that `follows_reason` and `cleared_at_head` gain a line, and
  the records arm a branch for `merge_owing`

frame/plan.md, Overlap with the release, the #1884 row's Grounds cell, its
second sentence:
  This work's change to the arms is one sentence in `follows_reason`, and
  in the records arm `merge_owing`'s `FAILED` entry and its skip after a
  `FAILED` answer of `follows`, so the round after the orchestrator merges
  the base re-reads S3 and S4 over #1884's arms
```

```iadd
verdict: fixed 82679234b
answer: The framer's fold 82679234b answers each location. `frame/design.md:21` (G5) now says the no-branch conclusion holds at `8757ac56d` and that the records arm as #1884 left it does not, with G11 stating where. `frame/design.md:32` (Scope item 1) holds `merge_owing`'s listing of the merges and S1, S3. `frame/design.md:42` (Scope Out) leaves `merge_owing`'s listing out of the other readings. `frame/plan.md:13` (the first chosen row) names G5 and G11 for each place that gains a line. `frame/plan.md:36` (the #1884 Overlap row) states the records arm change as well. The fold also edited S3, H1, Technical context, the H1-spelling left-to-the-build row and questions.md, which the finding did not name. The pass edited no frame text.
```

### 2. The changelog says a failed `rev-parse` or `merge-base` used to read as "no later commit" and pass the arms, but it read as `unseen` or `off` and was refused

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796702509-a-failed-git-in-follows-is-not-read/changelog.md:3`
evidence: executed `git show cab3d64a9:skills/code-review/scripts/chain_check.py`, lines 1111-1116; executed the fifteen new cases against the source files restored from `cab3d64a9` (see `## Probes`), where the `rev-parse` cases failed on `('unseen', ...)` and the `merge-base` cases on `('off', ...)`; executed `git show cab3d64a9:skills/code-review/scripts/chain_check.py`, lines 2070-2078, the inspection arm's branch for an answer outside `LATER`
```

Why it matters: the settle copies `changelog.md` into the release notes. A reader uses the notes to decide which earlier pull requests passed a gate they should not have, and which to audit. The fragment says `follows` answered `None` "when the `rev-parse` or the `merge-base --is-ancestor` of the recorded commit exited with a code that is no answer". It then says the three arms "passed a work item whose later commits nobody had read", and that `agentic pr-body`, the hook and `agentic path` "read the inspection as standing".

For those two commands, that is false. At `cab3d64a9`, `git()` read any non-zero `rev-parse` as `None`, and `follows` answered `("unseen", sha, "")`. `GITCMD.is_ancestor` read exit 128 as `False`, and `follows` answered `("off", sha, "")`. All three arms refused both answers. The inspection arm refused them as *not cleared*, and `cleared_at_head` refused them with `NOT_IN_HISTORY`. This work changes only the wording of those refusals, so that they name git's line. The passes the fragment names came from the `rev-list` and `diff-tree` failures and from `merge_owing`'s listing. The frame's S1 states the old answers correctly, as does the docstring of `test_names_a_git_command_that_exits_with_no_answer`.

The fact stands in this one sentence of the fragment. `frame/design.md:53` and `tests/skills/test_chain_check.py` state it correctly.

```markdown
changelog.md, the sentence opening `skills/code-review/scripts/chain_check.py#follows` answered `None`, and the one after it, replaced by:
  `skills/code-review/scripts/chain_check.py#follows` answered `None`, which
  says only the allowed paths follow, when the `rev-list` of the commits
  after the recorded one exited non-zero and when a `diff-tree` of one of
  them did, and `merge_owing` answered no merge when its `rev-list` of the
  merges did. The inspection arm, the records arm and the broad gate arm
  then passed a work item whose later commits nobody had read, and
  `agentic pr-body`, the `AskUserQuestion` hook and `agentic path` read the
  inspection as standing. A `rev-parse` or a `merge-base --is-ancestor` of
  the recorded commit that exited with a code that is no answer was already
  refused, as a commit the repository cannot resolve or one HEAD does not
  descend from; it is now refused naming git's line.
```

```iadd
verdict: fixed 0bb04f4e6
answer: `changelog.md:3` now says `follows` answered `None` only for the failed `rev-list` and the failed `diff-tree`, and that a `rev-parse` or `merge-base --is-ancestor` with a code that is no answer was already refused (`unseen`, `off`) and is now refused naming git's line. Checked against `git show cab3d64a9:skills/code-review/scripts/chain_check.py`: lines 1111-1116 answer `unseen` and `off` for those two, and `merge_owing` (line 1153) read a failed `rev-list --merges` as an empty list. So the same sentence on `merge_owing` also changed, from "answers the same kind" alone to "answered no merge ... and the records arm then passed; it now answers the same kind". The rest of the fragment is kept. Read against HEAD for the fact in other words: `gaps.md:10`, `phase-1.md:12-17` and `frame/design.md` state the old answers as `unseen` and `off` or say nothing of a pass, so no other sentence says that those two passed. `git grep` of `rev-parse` and `merge-base` over the work item's directory printed only those, the round record and the changelog.
```

## Confirmations

What matched: H1, word for word, at `skills/code-review/scripts/chain_check.py:1063-1190` and `chain_check.py:2092`, executed through the narrow modules and the real-git probe.

What matched: S2, the inspection arm, opens with `the work item is not cleared` and says neither `has lapsed` nor `runs again` (`chain_check.py:2137-2145`). S4, the broad gate arm, does not hold `BEHIND` (`chain_check.py:2041-2043`). S5, `cleared_at_head` answers `NOT_READ` (`skills/code-review/scripts/pr_body.py:889-890`). S6, the hook's code is unchanged, and it refuses through `cleared_at_head`. S7, `run_path.py#_lapsed` answers with `follows_reason`'s sentence (`skills/code-review/scripts/run_path.py:1057-1059`). Each was executed by its new case, which is green at the target and red against `cab3d64a9`.

What matched: S8 at `skills/code-review/scripts/run_path.py:986` and `run_path.py:1079`. Neither `_round_owed` nor `_gate_owed` meets its words in a `FAILED` sentence. Executed by `test_draws_no_round_and_no_run_for_a_reading_git_did_not_answer`, which is green at both commits, as its row asks.

What matched: the phase record's `seen red` claim, 15 failed and 17 passed, which I reproduced in the round's clone. Its mutation account is read and was not re-run.

What matched: `gaps.md` `## Not verified`. Its rows name the orchestrator for the broad gate, for `agentic pr-merge` on a real pull request and for an older git. They name the settle for `## Rule changes`, as the phase's *Verified by* cell gives them. The `## Rule changes` row asks this round to read each operation against the two documents, and this round did, above the findings.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the new cases that remove a loose tree object (`tests/skills/test_chain_check.py#without_tree`, and the copies in `tests/skills/test_pr_body.py`, `tests/skills/test_run_path.py` and `tests/hooks/test_ask_under_automation.py`) pass on the Windows legs, where `chmod` and `unlink` of a git object behave differently | `tests/skills/test_chain_check.py:2058-2065` | The orchestrator, through the pull request's CI |
| The broad gate: the full suite, the repository-wide lint and the typecheck at HEAD, which contract rule 2 keeps from this round; the suite stands `unverified` | the work item at `8ac08f7ec` | The orchestrator, through `agentic gate` after the last round |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/skills/test_pr_merge.py tests/hooks/test_ask_under_automation.py -q` in the round's clone at `8ac08f7ec` | exit 0, 764 passed |
| `bin/test tests/behaviour/test_this_repository_passes_its_own_checks.py tests/behaviour/test_every_tracked_file_meets_every_census.py tests/text/test_a_cited_commit_outlives_the_squash.py -q` in the round's clone | exit 0, 23 passed |
| In the round's clone, `git checkout cab3d64a9 --` the five source files, then `bin/test tests/skills/test_chain_check.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/hooks/test_ask_under_automation.py -q -p no:xdist -k "no_answer or tree_git or did_not_answer or once_not_once or later_commits_git_cannot_read or git_command_of_it_exits or git_command_of_the_reading"`, then the files restored from `8ac08f7ec` | exit 1, 15 failed and 17 passed. Every new case failed: `rev-parse` on `('unseen', ...)`, `merge-base` on `('off', ...)`, the `rev-list` and `diff-tree` cases on `None`, the arms on no problem, `pr-body` on no note, `agentic path` on no line, and the hook letting the call through. `git status --porcelain` was empty afterwards |
| `python -m pytest test_tmp_follows_real.py -q -s -p no:xdist` in the round's clone, git 2.50.1: `follows`, with and without `merges`, and `merge_owing` against an unresolvable base; `follows` with an intermediate commit object removed; `follows` outside a repository | exit 0, 3 passed. Every answer was `failed` with git's real line: `` `git rev-list --reverse --no-merges HEAD ^<sha> ^no-such-base` exited 128: fatal: bad revision '^no-such-base' ``, the same for `--parents` and `--merges`, `` `git merge-base --is-ancestor <sha> HEAD` exited 128: error: Could not read <sha> ``, and `` `git rev-parse --verify --quiet <sha>^{commit}` exited 128: fatal: not a git repository ... `` |
