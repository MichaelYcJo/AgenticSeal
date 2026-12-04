# Review round 1: 1796356983-a-pushed-commit-is-never-rewritten

```iadd
target: e5767b4cc against origin/release/next
```

The range is `a7563addb..e5767b4cc`, the whole branch against the release branch's tip `a7563addb`, which is also the merge base. The round read every hunk of the six texts and the new test module, and the work item's records at `e5767b4cc`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`. The build is `b8c1c2d02..e5767b4cc`. `78070ddd4` and `e5767b4cc` change only the Status cell of `frame/plan.md` *Phases*. `cc22f367d` rewords the sentence on the rows of *Judgments of the run* in `skills/implement/orchestration.md` and the first item of the phase record. The round read both of its hunks in the tree at `e5767b4cc`, not only as a diff. This is the first round, so no fact is carried from an earlier record.

No *Scope* item places a subject in a module of its own, so no placement is read. The new case is read against its group: `tests/behaviour/test_a_commit_names_its_repository.py` holds the paragraph before H1's paragraph and none of the new ones, so the case covers nothing its group already covers.

## Findings

### 1. The rule says `git show` or `git log` shows whether the branch holds a commit, and neither does for a rewritten one

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/SKILL.md:114`, `agentory/threads/1796356983-a-pushed-commit-is-never-rewritten/frame/design.md:53`
evidence: executed `sh test_tmp_orphan.sh` (see `## Probes`); executed `git grep -n -F 'which also shows whether' -- .` at `e5767b4cc`; read `skills/implement/SKILL.md:112-127`
```

Why it matters: the second home says a record reads a commit "through `git show` or `git log`, which also shows whether the work item's branch holds it". It then lists "that the branch holds it" among the facts "that output printed". Neither command shows that. `git show <sha>` and `git log <sha>` print any commit object git still keeps, and an amended or rebased-away commit stays in the object store until garbage collection. The probe amended a commit and then ran both commands on the old hash. Each exited 0 and printed it, while `git merge-base --is-ancestor <old> work` exited 1 and `git branch --contains <old>` listed no branch. So a party that follows the sentence runs `git show` on a commit a rewrite has orphaned, sees it printed, and writes that the branch holds it. That is the same orphaned record the first rule exists to prevent, and the rule's own reading does not catch it.

The search printed `skills/implement/SKILL.md:114` and *Scope* item 3 of the frame (`frame/design.md:53`). S6 (`frame/design.md:83`) and `changelog.md:3` name the two commands but claim nothing about the branch, so the fix owes them nothing. The search runs on these words only, so it is a sample. *Scope* item 3 is the framer's. Where the fix pass changes the paragraph, the orchestrator's fold of *Scope* item 3 owes the same words. `tests/behaviour/test_a_work_items_branch_is_never_rewritten.py` pins only `` `git show` `` in this paragraph, and the snippet keeps it.

```markdown
**A record names a commit, a pull request or a workflow's run only after a
command read it.** The command runs in the session that writes the record: a
commit through `git show` or `git log`, and that the work item's branch holds
it through `git merge-base --is-ancestor <commit> HEAD`, whose exit 0 says the
branch holds it, since `git show` and `git log <commit>` still print a commit
a rewrite took out of the branch; a pull request through `gh pr view <N>`; and
a workflow's run, such as the one a merge's row names as standing in for the
broad run, through `gh run view`. A fact the record states of the commit,
the pull request or the run, such as that it exists, that the branch holds
it, what it changed, the pull request's state or the run's result, is one
that output printed.
```

The precondition at the OS boundary: `git merge-base --is-ancestor` runs in a checkout of the work item's branch, where `HEAD` is that branch's tip. Where it runs elsewhere, the branch's name replaces `HEAD`.

```iadd
verdict: fixed 26d931577
answer: Applied the paste-ready paragraph in `skills/implement/SKILL.md` as *Scope* item 3 now words it: `git show` and `git log` read that a commit exists, and `git merge-base --is-ancestor <commit> HEAD`, run in a checkout of the branch, reads that the branch holds it, with the sentence that the first two still print a commit a rewrite took out. The case now pins `git merge-base --is-ancestor <commit> HEAD` and the clause `still print a commit a rewrite took out of the branch`. `git grep -n -F 'which also shows whether' -- .` at `2cd2e64c6` prints nothing outside the round record. The two other places the finding names, S6 and `changelog.md`, name the commands and claim nothing of the branch, as the finding says; S6 now names the merge-base command in the fold, and the changelog carries the sentence. The search runs on those words, so a sentence claiming the same in other words is outside it, and I read the paragraph and its two neighbours in *Document layout* for one and found none. Seen red: the case failed on the merge-base command before the paragraph was edited, and `agentic mutate` removing the clause `still print a commit a rewrite took out of the branch` was red on the same case. A first mutant that only reworded the line before it survived, which showed it was no mutant of the guard, and it was replaced.
```

### 2. Contract rule 6 makes a probe's commit "a new commit", which binds a probe's clone the rule leaves free

```iadd
severity: should
kind: promise not shown
location: `skills/agent-contract/SKILL.md:69`
evidence: read `skills/agent-contract/SKILL.md:64-72`, `skills/implement/SKILL.md:333-336`, `agentory/threads/1796356983-a-pushed-commit-is-never-rewritten/frame/design.md:81`
```

Why it matters: the paragraph reads "A commit you do make, a probe's included, writes the repository's absolute path after `git -C` … It is a new commit and rewrites none of the work item's branch". The subject of "It" is every commit an agent makes, a probe's included. So one reading says a probe's commit is never an amend. S4 says the rule does not bind a probe that commits or amends in a clone under its scratch directory. H1's paragraph also says that clone "is not that branch" (`skills/implement/SKILL.md:334-336`). Every agent reads contract rule 6 at every spawn. A proofer or a tracer whose probe builds a rewritten history in its scratch clone, as one testing `chain_check.py`'s records arm would, reads a rule that forbids the amend. It also reads a second rule that allows it. Two readings of the one sentence every agent reads break the frame's S4. The case holds only that the contract cites H1's paragraph, so it does not see this.

```markdown
and spawn no agent. A commit you do make, a probe's included, writes the
repository's absolute path after `git -C` in a command of its own, as
`skills/implement/SKILL.md` *A commit names its repository in the command
that makes it* states. A commit you make on the work item's branch is a new
commit and rewrites none of the branch, as `skills/implement/SKILL.md` *A
work item's branch is never rewritten, and a correction is a new commit*
states. Your final output is the report, and what is done with it is the
caller's act.
```

```iadd
verdict: fixed 26d931577
answer: Applied the paste-ready sentence in `skills/agent-contract/SKILL.md`: the clause now reads `A commit you make on the work item's branch is a new commit and rewrites none of the branch`, and it no longer hangs on the sentence whose subject is every commit, a probe's included. The new case asserts that clause and that `It is a new commit and rewrites none` is gone. It failed against the tree before the edit, and `agentic mutate` putting the old sentence back was red on that case. `skills/implement/SKILL.md` *A work item's branch is never rewritten, and a correction is a new commit* already says the probe's clone is not the branch (contract rule 7), so the two texts now agree with S4 as the fold words it.
```

### 3. The rule on naming a commit does not reach the framer, which writes rows the rule names

```iadd
severity: should
kind: frame gap
location: `skills/implement/SKILL.md:112`, `skills/implement/framing.md:9`
evidence: read `skills/implement/framing.md:9-13`, `skills/implement/framing.md:36-48`, `agents/framer.md:89-90`, `agents/framer.md:221-224`, `agentory/threads/1796356983-a-pushed-commit-is-never-rewritten/frame/plan.md:28`
```

Why it matters: the build put the second home in `skills/implement/SKILL.md` *Document layout*, as the `chosen` row A10 places it. The paragraph names "the rows … of `frame/questions.md`" as records it binds. A10's grounds say the orchestrator writes those rows and that the builder and the orchestrator both read the file. The framer also writes `frame/questions.md` (`agents/framer.md:89-90`). Its step 2 also has it write `frame/plan.md` *Overlap with the release* from each other item's frame "committed on its branch or merged on the release branch" (`skills/implement/framing.md:36-48`). That is a statement of another branch's commit and of a pull request's state. This frame's own *Overlap with the release* names `e967cca5e`, PR #1836 and PR #1835. Step 1 of `skills/implement/framing.md` has the framer read three sections of `skills/implement/SKILL.md`, and *Document layout* is none of them. `agents/framer.md:221-224` sends it there only for a policy document that step 3 has it read. So the framer can name a pull request as merged from its spawn prompt, which is a summary, and no text it opens says to read the pull request first. The orchestrator then reads the frame at the spawn and acts on that row. The frame decides where the rule lives. It does not decide, or leave to the build, how the framer is reached.

```text
The choice the frame leaves open: how the paragraph of *Scope* item 3 reaches
the framer, which writes rows of `frame/questions.md` and the
*Overlap with the release* section of `frame/plan.md`, each of which names
commits and pull requests of other branches. The options are a citation
of the paragraph's lead in `skills/implement/framing.md` step 2, where the
framer reads each other item's branch and pull request; a fourth section in
the framer's list of step 1; or a decision that the framer's frame rows stay
outside the rule, stated in the frame's Out list with its reason.
```

```iadd
verdict: fixed 26d931577
location: `agents/framer.md:163`
answer: Took the option the fold chose, *Scope* item 12: the paragraph of `agents/framer.md` *Rules* opening **A question a command answers is answered by running it** now ends with a sentence that a commit, a pull request or a workflow's run the frame names, in *Overlap with the release* and in a row of `questions.md` among other places, is read by command first, citing `skills/implement/SKILL.md` *A record names a commit, a pull request or a workflow's run only after a command read it*. The paragraph of *Document layout* names `frame/plan.md` *Overlap with the release* beside the rows. The case holds the citation in `agents/framer.md`: it failed before the edit, and `agentic mutate` shortening the citation was red on it. No text under `skills/implement/framing.md` changed, as A21 and A22 reject. Whether the framer acts so at a live step is read by the next round. The phase record's sentence `No chosen row and no handover needed a change` and its count of the case's 11 tests state the commit its Status cell names and stay as they read; HEAD holds the fold's failure scenario in A10, rows A20 to A23 and a case of 13 tests. `gaps.md` states nothing the round's fixes make false, and its four rows stay open as they read.
```

## Confirmations

What matched: each home stands where the frame places it. H1's paragraph follows **A commit names its repository in the command that makes it** in *2. Implement test-first, and let each rule name its test* (`skills/implement/SKILL.md:313`). *Scope* item 3's paragraph follows **A record that says what the tree held names the commit that held it** (`skills/implement/SKILL.md:112`). *Scope* item 4 rewrites the closing-memo paragraph in place (`skills/implement/SKILL.md:597-609`) and keeps that no check judges the cell. Read, and held by the case.

What matched: H1's lead matches the handover word for word after whitespace is folded. The citations of *Scope* items 2, 5, 8 and 9 each cite it exactly: `skills/agent-contract/SKILL.md:69-71`, `skills/implement/orchestration.md:36-38`, `skills/code-review/orchestration.md:413-415` and `skills/implement/fix-pass.md:182-185`. The `to` of `## Rule changes` cites it too. Executed: the case and `tests/behaviour/test_a_cited_section_stands_in_its_file.py` pass at `e5767b4cc`.

What matched: both `## Removes` rows are gone from the tree. "because a rebase orphans" and "naming the command it ran and the commit it ran at" each print nothing outside the records under `git grep` at `e5767b4cc`, and the case asserts both. Executed.

What matched: the phase record's claim of the seen red holds where the round re-ran it. With `skills/` checked out at `b8c1c2d02` and the case kept, all 11 tests failed. The four mutants of `skills/implement/orchestration.md` were each read for their failing line, which the phase record says it did not do. Removing step 1's citation of H1's paragraph failed `test_each_text_where_a_commit_is_made_cites_the_first_home[orchestration step 1]` on its citation assert. Removing step 1's or the rows paragraph's citation of the second home failed `test_the_orchestrator_reads_a_commit_by_command_before_a_row_names_it` on `assert 1 >= 2`. Removing step 2's citation of the closed-row paragraph failed `test_a_closed_row_cites_the_home_of_what_its_second_cell_names`. Each mutant fails on the line that names its guard. Executed (see `## Probes`).

What matched: step 1 keeps "a file it opened" (`skills/implement/orchestration.md:46-47`) only for "any other fact it states of a run or of the tree". That is *Scope* item 5's second bullet and the `chosen` row A12 word for word ("Any other fact of a run or of the tree stays as it reads"). The facts of a commit, a pull request and a workflow's run go to the second home in the clause before it. The phase record's account of that choice holds. Read.

What matched: the rows paragraph after `cc22f367d` (`skills/implement/orchestration.md:271-276`) says a row names each commit, pull request and workflow's run only after the orchestrator read it by command, and cites the second home. That is *Scope* item 7. The fix pass's opening sentence (`skills/implement/fix-pass.md:182-185`) is *Scope* item 9, and the verify skill's close (`skills/verify/SKILL.md:328-330`) is *Scope* item 11. Read.

What matched: the G1 search, re-run at `e5767b4cc` over `agents skills templates docs CONTRIBUTING.md README.md`, printed the frame's places and the new lines alone. The phase record says the same. A search for `git reset`, `squash`, `fixup`, `cherry-pick`, `filter-branch` and `commit --amend` in `agents`, `skills` and `templates` printed no text that has a party rewrite a branch. `skills/config/SKILL.md:167` unstages paths and writes no commit. Executed, and a sample by contract rule 12.

What matched: the operation of `## Rule changes` parses and applies at `e5767b4cc`. The framer's probe `test_tmp_rule_change.py`, re-run against this round's clone, printed one `change` operation with no error, its `from` found in *Before starting* of `docs/releasing/release-checklist.md:24-26`. The applied lines lose the item's six-space indent, as design G9 says, and the settling session restores it. This answers the round's part of the `gaps.md` row for S9. The settling session's part stays open. Executed.

What matched: the chain check printed three notices at `frame/design.md:99`. One reads: "a test pins text this operation takes out of `docs/releasing/release-checklist.md`: `tests/text/test_the_rules_have_one_owner.py:104` holds "`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*", and the `to` does not". The other two name lines 905 and 2341 of the same module. Line 104 is the constant `AFTER_THE_INSPECTION`, which the module holds against `skills/implement/orchestration.md`, `CONTRIBUTING.md`, the commit convention, `skills/implement/SKILL.md`, the config template and `skills/writing-style/outside-the-review.md` (`tests/text/test_the_rules_have_one_owner.py:185`, `:288-291`). Line 905 holds a row of another document, and line 2341 holds step 2 of `agents/inspector.md`. None reads the release checklist, and the operation changes none of those files. So none of the three is a pin of the checklist's wording, and none is a finding. Read.

What matched: the phase's narrow commands pass at `e5767b4cc`. They are `bin/agentic layout --check`, `bin/agentic rules --check`, `uvx ruff check` and `uvx ruff format --check` on the new module, and `bin/test` over the new case and the four text modules it meets. Each exited 0. The `gaps.md` row for the suite as a whole is labelled `unverified` with the orchestrator named, which is the honest label. Executed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a party at a live step acts as each new sentence says: a crafter meeting a commit only a rewrite repairs, an orchestrator writing a row after `gh pr view`. The case holds the words, and the round read them for one reading. No run put a party at either step | `skills/implement/SKILL.md:112-127`, `skills/implement/SKILL.md:313-341` | the orchestrator, at the next run that meets such a step, as the `gaps.md` row for S5 names |
| The broad gate: the whole suite, the repository-wide lint and the typecheck | the tree at `e5767b4cc` | the orchestrator's broad run, after its runs on the real path, then the inspector's spawn, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives |
| Design G10, Owlery's release 0.3.2 withholds that `## Removes` weighs the rule by | `frame/design.md:39` | the repository owner, as the `gaps.md` row names |

## Probes

| Command | Result |
|---|---|
| `sh test_tmp_orphan.sh probe-repo` in the round's scratch directory: a fresh repository, two commits, the second amended | `git show <old>` exit 0, `git log -1 <old>` exit 0, the old hash 0 times in `git log work`, `git merge-base --is-ancestor <old> work` exit 1, 0 branches from `git branch --contains <old>` |
| `python3 test_tmp_orchestration_mutants.py clone`: each of the four citations of `skills/implement/orchestration.md` removed alone, the case run with `--tb=line`, the file restored after each | the first run stopped on a pattern that did not match the rows paragraph's line break, with the file restored and nothing run for that mutant; the second run, with whitespace-tolerant patterns: all four mutants exit 1, each on the test and line named under `## Confirmations` |
| `git checkout b8c1c2d02 -- skills`, then `bin/test tests/behaviour/test_a_work_items_branch_is_never_rewritten.py -q -p no:xdist`, then `git checkout e5767b4cc -- skills`, in the clone | `11 failed` |
| `python3 test_tmp_rule_change.py clone frame/design.md`, the framer's probe re-run against the round's clone | one `change` operation parsed, `why: None`, the diff replacing `release-checklist.md:24-26` |
