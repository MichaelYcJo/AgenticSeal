# Review round 4: 1796339292-the-routing-paragraph-names-who-decides-the-base

```iadd
target: bf796912d, fixes dd1931a9c..bf796912d
```

This is a verifying round. It answers findings 1 and 2 of round 3, closed `fixed 5bb7cd91c` and `fixed f846866cb`. The fix range `dd1931a9c..bf796912d` holds the round 3 record `3dfa4a935`, the fold `f846866cb` of `frame/design.md` and `frame/plan.md`, the fix `5bb7cd91c` of `skills/implement/orchestration.md` and `changelog.md`, and the close `bf796912d`. The range holds no merge of the base. The round worked in a `git clone --no-local` of the worktree checked out at `bf796912d`. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, `trail/phases/phase-1.md` and `trail/rounds/round-3.md` whole at the target, and the diff of the range. It read issue #1685 with `gh issue view 1685`. No `agentory/parity.json` is declared. `inspection.md` at the target is the `withheld` verdict of `7904491da`, which the inspector replaces, and this round does not judge it.

Carried from rounds 1 to 3, not re-established: the base `origin/release/next`, where the paragraph and its citation stand in `skills/implement/orchestration.md`, and the list of test modules that read that file (`git grep -l -F 'implement/orchestration.md' -- tests`). Every verdict below is this round's own.

Claimed in the close of round-3#1: `5bb7cd91c` applies the snippet to `skills/implement/orchestration.md:592-597` and adds the same case to `changelog.md:3`, and a search for `keeps no release branch` prints the sentence, *Scope* item 1 and the two `frame/plan.md` rows, each naming the cases that take `main` or quoting the fold. Found: the diff of `5bb7cd91c` is the snippet as round 3 gave it, and the search at the target prints those four places and `changelog.md:3`, each with the `main` case. Claimed in the close of round-3#2: `f846866cb` replaces `frame/plan.md:13` and `:38` with the record's two rows as given. Found: both rows at the target match round 3's fenced blocks word for word.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-3#1
```
What holds: the opening sentence at `skills/implement/orchestration.md:592-595` now reads "The orchestrator decides which branch the pull request lands on, from the release branch the work item stands in, or from the default branch where the repository keeps no release branch or a case below takes `main`, and puts no question about it to the person." The `main` case at lines 614 to 618 applies where the repository keeps a release branch, and the first sentence now names it as a condition on the default branch. A session that reads the first sentence alone, as scenario S1 of `frame/design.md` has it, learns that some cases take `main` and that the paragraph states them, so it no longer bases a fix to a hook firing where it should not on the release branch without reading on. `changelog.md:3` and *Scope* item 1 at `frame/design.md:20` state the same condition. The fix replaces no mechanism, fixes no race, reports no mutation run, and the finding's block holds no `recurs:` line, so the close owes none of the lists `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names. The reflow keeps every line of the paragraph at 75 columns or fewer, and the 22 modules that read the file pass, `tests/behaviour/test_docs_line_wrap.py` among them. Executed.

```iadd
confirms: round-3#2
```
What holds: the `chosen` row at `frame/plan.md:13` now names the release branch and the default branch with both conditions, as the sentence does, and its failure cell takes the restatement of the default as the issue's ask, so a round or an inspector that holds the build to the row finds the build matching it. The row's "a case below takes `main`" repeats the sentence's own words, where "below" means the paragraph's later sentences. The judgment row at `frame/plan.md:38` now says the fold answers round-1#1's first ground and that the `chosen` row takes the restatement, which is what round-1#1's second ground asked. A record row replaces no mechanism, so the close owes none of the lists of *A fix covers the class, not the coordinate*. Read.

What matched: issue #1685's *Done when*, judged again at the target. The item asks that "The paragraph's first sentence names the orchestrator as the party that decides the base, from the release branch the work item stands in, so no session reads it as a question for the person." The sentence at `skills/implement/orchestration.md:592-595` names the orchestrator, keeps the words "from the release branch the work item stands in", and ends "puts no question about it to the person". The two conditions it adds on the default branch narrow the issue's words and contradict none of them. Read.

What matched: S2 and *Scope* item 2. `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at the target printed line 23, the citation in step 1 of *Orchestrator: the order inside a ticket*, and line 592, the paragraph's opening. The cited words are still the paragraph's opening words. Executed.

What matched: `pr.md` quotes only the `fix:` judgment row and its grounds, which the range left unchanged. `gaps.md` did not change in the range, and its one `## Not verified` row names the orchestrator as the answerer of the broad gate. The broad run that `trail/gate.md` records predates `dd1931a9c` and `5bb7cd91c`, so the label stays honest only as a run still owed at the new HEAD. Read.

The failure cell of the `chosen` row says the sentence names the sources "the paragraph's later sentences give, in their conditions". The condition "where the repository keeps no release branch" is the sentence's own and no later sentence states it. The cell's conclusion, that the two do not disagree, holds at the target, so no reader of the row acts otherwise, and the round opens no finding for it.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check. The run in `trail/gate.md` predates `dd1931a9c` and `5bb7cd91c`, both of which changed `skills/implement/orchestration.md`. This round ran only the modules that read that file | the tree at `bf796912d` | the orchestrator, before the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test $(cat modules.txt) -q` at `bf796912d`, the list being `git grep -l -F 'implement/orchestration.md' -- tests` (22 modules, `tests/behaviour/test_docs_line_wrap.py` among them) | exit 0; 629 passed |
| `awk 'NR>=586&&NR<=620{print NR": "length($0)}' skills/implement/orchestration.md` at `bf796912d` | no line above 75 columns |
| `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `bf796912d` | lines 23 and 592 |
| `git grep -n -e 'keeps no release branch' -e 'where the repository keeps none' -e 'a case below takes' -e 'a case the paragraph states' bf796912d -- . ':!agentory/threads/*/trail/rounds/*'` | `skills/implement/orchestration.md:594`, `frame/design.md:20`, `frame/plan.md:13`, `frame/plan.md:38`, `changelog.md:3` |
