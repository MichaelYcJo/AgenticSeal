# Review round 2: 1796017518-a-person-delegates-the-merge

```iadd
target: de45eecc0, fixes cd5dfeb14..de45eecc0
```

A verifying round. The range holds the orchestrator's fold `f17d31ef5`, the fix pass's commits `8284d76eb`, `22286cdd1`, `075de9067`, `f5194fa55` and `5ca769fb0`, the close record `ac38003bf`, the fold `f2855837d`, and the merge `de45eecc0` of `origin/release/next` at `198d5d89d`, which brought #1672. The code reviewed is what `git log --ignore-submodules=none --no-merges -p cd5dfeb14..de45eecc0 ^origin/release/next` prints, and the merge's resolution, which `git show --ignore-submodules=none de45eecc0` prints. #1672's own text was not reviewed. This work item's diff and records were held against the tree as merged.

The records read whole at `de45eecc0` were `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `frame/keep-2.txt`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md`, `trail/phases/phase-2.md` and `trail/rounds/round-1.md`. No `pr.<lang>.md` stands, since `agentory/config.json` names English for both language keys. No `agentory/parity.json` is declared.

Facts carried from round 1, not established again: the list of other work items' unsettled designs that change a section this work changes, built with `grep -l -F` at `11626a4c9`. The one design the merge added, `1796017517-an-ended-run-keeps-the-hook-on`, was read here, and its `## Rule changes` reads `nothing`. Also carried: design F3's reading of `gh`'s `merge.go`, which this round opened again only at the lines named under round-1#2, and `chain_check.py#follows`'s exclusion of the base and of merge commits (`chain_check.py:1007-1033`).

## Findings

### 1. The command's docstring says the base's tip is read last, and read 9 now reads the base after it

```iadd
severity: should
location: `skills/code-review/scripts/pr_merge.py:90`
evidence: executed `git grep -n -i -e 'tip is read last' -e 'tip last' -e 'read last' -e 'reads 1 to 8' -e 'reads 7 and 8' -- skills docs lib tests agentory/threads/1796017518-a-person-delegates-the-merge ':!agentory/threads/1796017518-a-person-delegates-the-merge/trail/rounds'`; read `skills/code-review/scripts/pr_merge.py:46-55`, `:90-104`, `:371-386`
regression: round-1#2
```

Why it matters: the unit is the module docstring of `skills/code-review/scripts/pr_merge.py`, which `8284d76eb` changed. Its bullet heading at `:90` says "**The base's tip is read last, from GitHub.**" That held at `11626a4c9`, where the compare was read 8 and the last read. `8284d76eb` added read 9 after the compare (`pr_merge.py:371-386`). It also wrote "So read 9 takes the base last" into the next bullet (`:103`) and "Reads 7 to 9 are made in order" (`:51`). The docstring now names two different reads as the last one.

Frame `frame/design.md` D4 read 9 says the base is "taken again last", and *Scope* item 1 asks for a docstring that "gives each read and why it is there". The fix added read 9 to the docstring's list and its reason to the squash bullet. It left the tip bullet's heading, which states the order the fix changed. The defect came from round 1's finding 2. Its paste-ready prose named the list and the squash bullet and not the tip bullet, and the fix pass searched for mentions of `pr-merge` outside the script. Nothing searched the script's own docstring for the old order.

An agent that edits the command reads the docstring for the order of the reads. Taking the heading at its word, it could move a new read after the compare and before read 9, or move read 9 ahead of the compare. Either change widens the window round 1's finding 2 closed.

The search printed `pr_merge.py:90` and `trail/phases/phase-1.md:46`. The phase line records phase 1's decision at its own commit and stays. `pr_merge.py:103` and `:371` already say read 9 is last. A sentence that states the order in other words escapes the search, so the search is a sample.

```python
- **The base's tip is read after the checks, from GitHub.** The pull
  request's checks tested HEAD merged into the base as the base stood at
  the push, and a squash puts HEAD's tree onto the base as it stands now.
  GitHub's compare of the base with HEAD says, with no fetch, whether the
  base's tip is in HEAD; `baseRefOid` is not that tip once the base has
  moved. `behind` or `diverged` means another merge moved the base past the
  checks, and the refusal says to merge the base in.
```

The block replaces `pr_merge.py:90-96` whole, rewrapped inside the docstring. It changes no code. No case pins the docstring's text, so it needs no case.

```iadd
verdict: fixed 60cb7522a
answer: The finding holds. 60cb7522a replaces the bullet at `skills/code-review/scripts/pr_merge.py:90-96` with the paste-ready text, word for word, its last two lines broken one word earlier inside the bullet's width. The text was read against the code before it was applied: `reads` calls `_checks`, the wait of read 7, and then `_compare`, the compare of read 8 (`pr_merge.py:365-370`), and read 9 follows the compare (`:371-386`), so the tip is read after the checks and is no longer called the last read. No code changed and no case pins the docstring, so no case was added. The finding's search, run again after 60cb7522a, was `git grep -n -i -e 'tip is read last' -e 'tip last' -e 'read last' -e 'reads 1 to 8' -e 'reads 7 and 8' -- skills docs lib tests agentory/threads/1796017518-a-person-delegates-the-merge ':!agentory/threads/1796017518-a-person-delegates-the-merge/trail/rounds'`. It prints only `trail/phases/phase-1.md:46`, which records phase 1's decision at its own commit and stands. The module was then searched for every other sentence that names a read's place in the order, with `grep -n -i -E '\blast\b|\bfinal\b|in (this )?order|once more' skills/code-review/scripts/pr_merge.py`. It prints `:28` and `:51`, which give the order of reads 1 to 9; `:46`, `:55` and `:371`, which say read 9 and the state are read once more; `:103`, which says read 9 takes the base last; and `:76` and `:217`, where "last" names the last of a list and the last part of read 5. Each agrees with `reads`. `bin/test tests/skills/test_pr_merge.py tests/text -q` passed, 301 cases, and `uvx ruff check` and `uvx ruff format --check` passed on `pr_merge.py` (executed).
```

### 2. `frame/plan.md` *Overlap with the release* says this work merged the release branch in before its first round, to resolve a conflict in `lib/routing.py`

```iadd
severity: should
location: `agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md:56`
evidence: executed `git merge-tree --write-tree --name-only f2855837d 198d5d89d`, `git log --graph --oneline 11626a4c9^..HEAD`, `git grep -n -F -e "before its first round" -e "conflict in" -- agentory/threads/1796017518-a-person-delegates-the-merge ':!agentory/threads/1796017518-a-person-delegates-the-merge/trail/rounds'`; read `agentory/threads/1796017518-a-person-delegates-the-merge/frame/plan.md:56`
```

Why it matters: the `Grounds` cell of the #1672 row says "this work merges the release branch in before its first round, so the conflict in `lib/routing.py` is resolved inside rounds this work spends anyway". That sentence says what the work does, so it is read against the target, and the target contradicts both parts.

- **The order.** #1672 reached the release branch at `198d5d89d`, after round 1's target `11626a4c9`. This work merged it in at `de45eecc0`, after round 1 and its fixes (`git log --graph`, executed).
- **The file.** `git merge-tree` over the merge's two parents (executed) lists one conflict, in `docs/running/what-a-script-gates.md`. It reports `lib/routing.py` as auto-merged.

The inspector reads this row to judge the merge of the base. As written, the row sends that reader to `lib/routing.py` for a resolution that does not exist there, and it does not name the file that was resolved. The `Merges first` cell, #1672, held, and the `Where both change` cell is true at the target. Only the `Grounds` cell is wrong.

The search printed only `frame/plan.md:56`. It is a sample, because a sentence that states the order in other words escapes it. The frame is the orchestrator's to fold. The cell below states the merge at the commits that made it:

```markdown
| #1672 | `lib/routing.py`, where #1672's reading of an ended run and this work's `Merge` row meet in one module; `docs/running/what-a-script-gates.md` *The checks*, where #1672 changes the hook's row and this work adds a row; `README.md` and `README.ko.md` *What runs on your machine* | #1672 | its issue names a hook firing where it should not, and its scope is the hook and its reader, likelier to be cleared first. #1672 reached the release branch at `198d5d89d`, after this work's round 1, and this work merged the release branch in at `de45eecc0`. That merge's one conflict was in `docs/running/what-a-script-gates.md` *The checks*, resolved by keeping both rows, and round 2 read it; `lib/routing.py` merged with no conflict, and the `parse` key stands beside what #1672 left |
```

```iadd
verdict: fixed fe4f40c6f
answer: The orchestrator's repair. fe4f40c6f replaces the #1672 row of `frame/plan.md` *Overlap with the release* with the paste-ready row above, word for word (`frame/plan.md:56`); it changes no other line. This fix pass read the diff in `agentic range agentory/threads/1796017518-a-person-delegates-the-merge --from de45eecc0` at 60cb7522a and wrote no frame file. The finding's search, run again after the last fix commit, was `git grep -n -F -e "before its first round" -e "conflict in" -- agentory/threads/1796017518-a-person-delegates-the-merge ':!agentory/threads/1796017518-a-person-delegates-the-merge/trail/rounds'`. It printed nothing and exited 1 (executed).
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `_delegation` reads the chosen `routing.md` once, through `CHAIN.read_record(top, rel)` (`pr_merge.py:267`), which is `git show HEAD:<rel>` while `chain_check.py#WORKTREE` stays `False` (`chain_check.py:380`, `:520-531`). The same parse gives the `Branch` compared at `:273` and the `Merge` row `_merge_row` reads (`:216-238`), and no file on disk is opened. Round 1's probe, written again, ran with `Merge` absent at HEAD and with `the person` at HEAD, each with `the orchestrator` on disk alone. `main(["12"])` exited 1 both times and never called `gh pr merge`, where at `11626a4c9` it exited 0 (executed). `bin/agentic mutate` with `text = CHAIN.read_record(top, rel)` replaced by a read of the file on disk turned both members of `test_refuses_a_merge_row_only_the_working_tree_holds` red on their assertion at `tests/skills/test_pr_merge.py:323`. The mutation with `said["branch"]` replaced by `_parsed["branch"]` turned `test_refuses_a_branch_row_only_the_working_tree_holds` red at `:339` (executed). The finding's search, run again at `de45eecc0`, prints the places the close names and no new one (executed). The new sentences say HEAD at `docs/running/what-a-script-gates.md:107`, `lib/routing.py:121-126`, `docs/running/the-run.md` *The run* and `changelog.md:3`, and `frame/design.md` D4 read 5 and *Data & interfaces*, folded at `f17d31ef5`, match the code (read).

The departure that read 5 is not made at a local root holds (read). At a local root git carries no declaration, so the read could only add a second refusal beside the root's. The command still refuses at exit 1 with the root's line (`pr_merge.py:353-357`). `f2855837d` folded the departure into D4 read 4, and the docstring (`:49-52`, `:66-69`) and the case's docstring (`tests/skills/test_pr_merge.py`, `test_refuses_a_local_records_root`) say the same.

```iadd
confirms: round-1#2
```
What holds: read 9 (`pr_merge.py:371-386`) reads `gh pr view <N> --json baseRefName` after the compare and refuses a base that moved. Round 1's probe, written again, prints the calls under `main` as `view, repo, wait, checks, runs, checks, compare, base, merge, state`. `baseRefName` is read at call 0 and at call 7, after the first wait call at 2 and right before the merge at 8 (executed). A third probe case served the second read as `main` and got exit 1 with no merge call (executed). `bin/agentic mutate` with `if again != base:` replaced by `if False:` turned `test_refuses_a_base_that_moved_while_the_checks_were_read` red at `tests/skills/test_pr_merge.py:388` (executed). Finding 1 above is the one sentence of the fix's docstring that still states the old order.

The departure that read 9 reads `baseRefName` alone holds. `frame/design.md` D4 read 9 and *Data & interfaces*, as `f17d31ef5` folded them, name that one field, and `--match-head-commit` pins the head. A pull request closed during the wait is not read again. For one merged during the wait, `merge.go` at v2.92.0 (`<scratchpad>/1796017518-a-person-delegates-the-merge/framer/merge.go:282-284`, `:385-395`, `:527`, read) returns before the merge call and exits 0. The command then reads `MERGED` and prints "merged into `<base>`, squashed". The base is the one read 9 read, and the release ruleset allows the squash alone (design G9). So the line holds except where a push and a person's merge both fall after read 7, which is the person's act. The close says this case belongs to the `gaps.md` row on a real pull request. That row names a merge queue and a branch protection and not this case, but its first clause, that no case or probe ran `gh pr merge`, covers it. D4 read 9's "still not the default branch" holds by the comparison with read 1's base, which read 2 compared. That holds unless the default branch itself changes during the wait, a setting only the owner changes.

```iadd
confirms: round-1#3
```
What holds: `test_refuses_two_declarations_of_the_checked_out_branch` (`tests/skills/test_pr_merge.py:363`) is red under `bin/agentic mutate` with `if len(found) > 1:` replaced by `if False:`. It fails on `assert (0 == 1)` with the refusal list empty, at `:375`, which is the guard's own assertion (executed). The departure, leaving the second declaration uncommitted, holds. `own_declarations` counts the declarations on disk (`pr_merge.py:245`), so the uncommitted one is counted, and the first item's inspection stays cleared at HEAD. That keeps the case's red on the count's guard and not on a lapsed inspection. Counting from disk refuses more and never grants: a second declaration that HEAD does not carry can only add the refusal, and the declaration read 5 reads is still HEAD's (read). `grep -c "more than one routing.md" tests/skills/test_pr_merge.py` prints 1 (executed).

```iadd
confirms: round-1#4
```
What holds: `frame/plan.md:68`, the first bullet of *Operational impact*, is round 1's paste-ready text word for word (`git diff cd5dfeb14 f2855837d`, executed). It states what the run decided and names each item by its role. The dated row of *Judgments of the run* still names #1672 and #1702 (read).

```iadd
confirms: round-1#5
```
What holds: `pr.md:4` quotes the `Grounds` cell of the title-prefix row right after the `Judgment` cell at `:3`. `git grep -n -A1 "title takes"` over the item's `pr.md` prints both lines (executed). `bin/agentic pr-body` exited 0 at `de45eecc0`, so the quote's words stand in the file it cites (executed).

```iadd
confirms: round-1#6
```
What holds: `pr.md:13-18` quote the failure direction's grounds, the two *Alternatives considered* rows with their verdicts, and D3's sentence that the orchestrator writes the row from the person's answer. Each is word for word, since `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/round-2/body.md --base origin/release/next` exited 0 and printed the line naming the body it wrote. The composed body holds each line above the fold (executed).

```iadd
confirms: round-1#7
```
What holds: `README.ko.md:474` reads "`agentic pr-merge` 밖에서 친 머지를 막는 것은 없습니다.", where "nothing" is what blocks the merge, as `README.md:478` "Nothing refuses a merge typed outside `agentic pr-merge`." says. The rest of the bullet is unchanged (read).

What matched: the merge's resolution. `git merge-tree --write-tree --name-only f2855837d 198d5d89d` (executed) lists one conflict, in `docs/running/what-a-script-gates.md`. The committed tree differs from that automatic merge only in that file. The diff removes the conflict markers and the older text of the `PreToolUse` hook's row, and keeps #1672's hook row with this work's `agentic pr-merge` row above it (`git diff <merge-tree> de45eecc0`, executed). `tests/lib/test_gitcmd.py`, which reads that document, `tests/behaviour/test_docs_line_wrap.py` and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` passed at `de45eecc0` (executed).

What matched: this work's diff and records against the merged tree. #1672 renamed `pr_body.py#_cleared_at_head` to `cleared_at_head`, and this work calls neither (`git grep -n '_cleared_at_head' -- ':!agentory'` prints nothing, executed). #1672's sentences in `docs/running/the-run.md` *The run*, `lib/routing.py:103-109` and `README.md` say that a work item cleared at HEAD has ended its run, so the hook drops it. Under this work the run goes on after the verdict to `agentic pr-merge`. In that window the hook lets a question through without the marker. This work's refusal path asks nothing, though: D5 and *The run* have the orchestrator name the refusal in its report. So no sentence of this work's diff or records is contradicted. `lib/routing.py`'s `Merge` comment (`:115-126`) and `parse` docstring stand beside #1672's `Automation` text without contradicting it (read). `tests/hooks/test_ask_under_automation.py` passed in the narrow run (executed).

What matched: the new cases against their group. Each case in the fix diff holds a guard no earlier case holds: HEAD against disk for the `Merge` row, HEAD against disk for the `Branch`, a declaration HEAD does not carry, the count of declarations, a base that moved, and the `base again` member of `test_refuses_a_value_gh_does_not_name`. Four of them were seen red here under mutation, as the confirmations above give. `test_refuses_a_declaration_head_does_not_carry` asserts its refusal with `in`, since the untracking commit also lapses the inspection. The fix pass showed it red by emptying the refusal's text, which leaves the assertion failing on that text (read). `uvx ruff check` and `uvx ruff format --check` passed on `pr_merge.py` and `test_pr_merge.py` (executed).

## Not judged

| What | Location | Who answers |
|---|---|---|
| Carried from round 1, unchanged by the fixes: read 6 takes the inspection arm's reading, and `chain_check.py#follows` lists no merge commit. A merge of the base whose resolution changed code after the verdict therefore reads as cleared to the command | `skills/code-review/scripts/pr_merge.py:283-294`, `skills/code-review/scripts/chain_check.py:1024-1026` | the orchestrator, routing it as a follow-up if the owner wants it held by a script |
| `gh pr merge` against a real pull request, a merge queue, or a protection rule that refuses the squash. No probe ran it, as the spawn ordered | `agentory/threads/1796017518-a-person-delegates-the-merge/gaps.md:8` | the orchestrator, at the first delegated merge, as `gaps.md` names |
| The broad gate: the full suite, the repository-wide lint and the format check. This round ran seven modules and checked two files (`unverified`) | the tree at `de45eecc0` | the orchestrator's broad run, after the findings above are closed and the round that reads their fixes, then the inspector's spawn |
| Linux and Windows. The narrow runs ran on macOS alone | `skills/code-review/scripts/pr_merge.py` | the `tests` workflow's legs at the pull request, read by the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_merge.py tests/lib/test_routing.py tests/behaviour/test_waiver_decided_at_start.py tests/hooks/test_ask_under_automation.py -q -p no:xdist` | 166 passed |
| `bin/test <scratch>/round-2/test_tmp_pr_merge_probe.py -q -p no:xdist -s -p no:cacheprovider` | 4 passed. With the committed `Merge` row absent, and with it reading `the person`, and `the orchestrator` on disk alone, `main(["12"])` exited 1 and never called `gh pr merge`. Under `main`, the calls ran `view, repo, wait, checks, runs, checks, compare, base, merge, state`, with `baseRefName` read at calls 0 and 7. With the second base read answering `main`, the command exited 1 and never called `gh pr merge`. `gh` was the case's `Hub` throughout, so no real `gh` ran |
| `bin/agentic mutate skills/code-review/scripts/pr_merge.py --replace <old> <new> --tests "bin/test tests/skills/test_pr_merge.py -q -p no:xdist -k <case>"`, four runs: `if len(found) > 1:` to `if False:` (`two_declarations`); `if said["branch"] != branch:` to `if _parsed["branch"] != branch:` (`branch_row_only_the_working_tree`); `text = CHAIN.read_record(top, rel)` to `text = open(path, encoding="utf-8").read()` (`merge_row_only_the_working_tree`); `if again != base:` to `if False:` (`base_that_moved`) | each printed `red`, failing on the case's own assertion; `git status --short` was empty after them |
| `bin/test tests/lib/test_gitcmd.py tests/behaviour/test_docs_line_wrap.py -q -p no:xdist` | 130 passed |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q -p no:xdist` | 5 passed |
| `uvx ruff check` and `uvx ruff format --check` on `skills/code-review/scripts/pr_merge.py` and `tests/skills/test_pr_merge.py` | both passed |
| `git merge-tree --write-tree --name-only f2855837d 198d5d89d` | one conflict, `docs/running/what-a-script-gates.md`; `lib/routing.py`, `README.md`, `README.ko.md`, `docs/running/the-run.md` and `skills/implement/orchestration.md` auto-merged |
| `bin/agentic pr-body agentory/threads/1796017518-a-person-delegates-the-merge --body <scratch>/round-2/body.md --base origin/release/next` | exit 0; the body as the confirmations of round-1#5 and round-1#6 read it, with no inspection mark, since no `inspection.md` stands yet |
