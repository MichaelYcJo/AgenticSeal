# Review round 3: 1796339292-the-routing-paragraph-names-who-decides-the-base

```iadd
target: dd1931a9c, fixes 67087290b..dd1931a9c
```

This is a verifying round. It answers finding 1 of round 2, closed `fixed acdccc3c9`, and it reads the repair that the inspection's `withheld` verdict at `7c174b137` asked for. The fix range `67087290b..dd1931a9c` holds the round 2 record `3cc5aeceb`, the fix `acdccc3c9`, the close `57bbe7fef`, `pr.md` in `89bcaff00`, `trail/gate.md` in `7c174b137`, `inspection.md` in `7904491da`, the fold `aff7ac023` of `frame/design.md` and `frame/plan.md`, and the repair `dd1931a9c` of `skills/implement/orchestration.md`, `changelog.md` and `gaps.md`. The range holds no merge of the base. The round worked in a `git clone --no-local` of the worktree checked out at `dd1931a9c`. It read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, `inspection.md`, `trail/gate.md`, `trail/phases/phase-1.md`, `trail/rounds/round-1.md` and `trail/rounds/round-2.md` whole at the target. It read issue #1685 with `gh issue view 1685`. No `agentory/parity.json` is declared.

Carried from rounds 1 and 2, not re-established: the base `origin/release/next`, the merge base `f8d890656`, and where the paragraph and its citation stand. Every verdict below is this round's own.

Claimed in the orchestrator's prompt and in the new row of `frame/plan.md` *Judgments of the run* (line 38): the new sentence names the release branch the work item stands in, or the default branch where the repository keeps no release branch, and this "answers round-1#1's ground too". Found: `skills/implement/orchestration.md:592-595` names both sources and keeps the issue's words, which meets the *Done when* item and the first ground of round-1#1. The second ground of round-1#1, the `chosen` row, is not answered (finding 2). The new condition on the default branch also disagrees with the paragraph's own `main` case (finding 1).

## Findings

### 1. The opening sentence now takes the default branch only where the repository keeps no release branch, and the same paragraph takes `main` in a repository that keeps one

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:592-595`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/frame/design.md:20`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/changelog.md:3`
evidence: read `skills/implement/orchestration.md:592-595`, `skills/implement/orchestration.md:612-617`; executed `git grep -n -e 'keeps no release branch' -e 'where the repository keeps none' dd1931a9c -- . ':!agentory/threads/*/trail/rounds/*'`, which printed `skills/implement/orchestration.md:594`, `frame/design.md:20`, `frame/plan.md:38` and `changelog.md:3`
regression: round-2
```

Why it matters: the unit is the paragraph's opening sentence at `skills/implement/orchestration.md:592-595`, which the repair `dd1931a9c` rewrote. It runs after round 2 and answers the inspection, so no finding named it, and the line above names it as the pass that followed round 2. The sentence reads: "The orchestrator decides which branch the pull request lands on, from the release branch the work item stands in, or from the default branch where the repository keeps no release branch, and puts no question about it to the person." It names two sources and puts a condition on the second. The same paragraph, at lines 613 to 617, gives a third case: "Where the repository's convention lets a pull request other than the release reach `main`, the orchestrator takes `main` when the accumulated entries read as one release, or when the change is a gate or a hook firing where it should not". That case applies in a repository that keeps a release branch, where the opening sentence says the base comes from the release branch the work item stands in. Scenario S1 of `frame/design.md` is a session that reads the first sentence alone. Given a fix to a hook firing where it should not, that session bases on the release branch, and the paragraph says it takes `main`. The sentence before the repair named no source, so it could not disagree with the later case. The disagreement is new with the repair.

The frame beside the fix: *Scope* item 1 of `frame/design.md`, as folded in `aff7ac023`, asks the sentence to name "the default branch where the repository keeps no release branch", and the `chosen` row of `frame/plan.md` *Alternatives considered* says the later sentences "state the default and when `main` is taken". The repair wrote *Scope* item 1's words, so the defect came from the fold, which put on the default branch a condition narrower than the one the paragraph keeps.

The issue's *Done when* asks the first sentence for "from the release branch the work item stands in", and the snippet keeps those words. It adds the paragraph's `main` case to the condition on the default branch, so the first sentence and lines 613 to 617 name the same cases. The search above prints four statements of the condition. It is a sample under contract rules 12 and 19, since a statement in other words escapes it. The snippet covers `skills/implement/orchestration.md:592-595`. The fix pass owes the same condition at `changelog.md:3`. *Scope* item 1 at `frame/design.md:20` is the session's to fold, since the session framed. The row at `frame/plan.md:38` is finding 2's.

```markdown
**The orchestrator decides which branch the pull request lands on, from
the release branch the work item stands in, or from the default branch
where the repository keeps no release branch or a case below takes
`main`, and puts no question about it to the person.** A pull request
into the release branch is not a release: its entry accumulates
unreleased. Whether it moves the version is the
```

```iadd
verdict: fixed 5bb7cd91c
answer: The session, which drew this frame, folded *Scope* item 1 of `frame/design.md` in f846866cb, and 5bb7cd91c applies the snippet to `skills/implement/orchestration.md:592-597`, keeping the issue's words, and adds the same case to `changelog.md:3`. `git grep -n -F 'keeps no release branch'` outside the round records and `inspection.md`, run at 5bb7cd91c, prints the sentence, *Scope* item 1 and the two `frame/plan.md` rows of finding 2, each now naming the cases that take `main` or quoting the fold, and no other place.
```

The snippet replaces lines 592 to 596. Line 597, "repository's convention. Where the repository names the version when it", follows it unchanged. Each line of the snippet is 72 columns or fewer.

### 2. The `chosen` row still says the opening sentence states nothing the paragraph states again, and the new judgment row says the fold answers round-1#1's ground

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/frame/plan.md:13`, `agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base/frame/plan.md:38`
evidence: read `frame/plan.md:13`, `frame/plan.md:38`, `frame/design.md:20`, `skills/implement/orchestration.md:592-595`, `skills/implement/orchestration.md:612-613`, `trail/rounds/round-1.md:24`; executed `git grep -n -e 'nothing the paragraph states again' -e 'answers round-1#1' dd1931a9c -- . ':!agentory/threads/*/trail/rounds/*'`, which printed `frame/plan.md:13` and `frame/plan.md:38`
```

Why it matters: the `chosen` row of `frame/plan.md` *Alternatives considered* (line 13) is a fixed decision that a round holds the build to word for word. Its failure cell reads "the later sentences already state the default and when `main` is taken, so the sentence adds the actor and nothing the paragraph states again". At the target the opening sentence names the release branch as a source of the base. "The release branch is the default." at lines 612 and 613 states that again. Round 1's finding 1 named this same contradiction (`trail/rounds/round-1.md:24`), and the fix then dropped the phrase. The fold `aff7ac023` brought a source back into *Scope* item 1, as the issue's *Done when* asks, and left the row as it stood. The next round or the inspector that holds the build to the row finds the build departing from it. An inspector that reads `frame/design.md` against `frame/plan.md` finds the two disagreeing.

The judgment row the fold added (line 38) says the fold names the source "and adds the default branch for a repository that keeps no release branch, which answers round-1#1's ground too". Round-1#1 had two grounds. The fold answers the first, a repository that keeps no release branch. It does not answer the second, the `chosen` row above. A reader of the row, the inspector or the pull request's reader where the row is quoted, takes round-1#1 as answered in full.

Both rows are the session's to fold, since the session framed. The issue's *Done when* makes the restatement the work's own choice, so the row says so rather than the sentence dropping it again. The search above is a sample under contract rules 12 and 19.

```markdown
| The opening sentence names the orchestrator, the release branch the work item stands in as the issue's *Done when* asks, and the default branch where the repository keeps no release branch or a case below takes `main`, and says the person is not asked the base | none found: the sentence names the sources the paragraph's later sentences give, in their conditions, so the two do not disagree; the restatement of the default is the issue's ask | chosen |
```

```markdown
| 2026-12-04 | Whether the frame reached the build departing from the issue: yes, named by the inspection at `7c174b137`. | `frame/design.md` *Scope* item 1, as folded in `95a535ee0` for round-1#1, dropped the source of the base that the issue's *Done when* asks the first sentence to name, "from the release branch the work item stands in"; the fold now names it and adds the default branch for a repository that keeps no release branch, which answers round-1#1's first ground, and restates the default, which the `chosen` row now takes as the issue's ask. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
```

```iadd
verdict: fixed f846866cb
answer: f846866cb replaces `frame/plan.md:13` and `:38` with the record's two rows as given. Closing read of this pass and of the repair before round 3, which wrote none: `bin/agentic range --from dd1931a9c --fix-pass --out <scratchpad>/1796339292-the-routing-paragraph-names-who-decides-the-base/fix-3.txt agentory/threads/1796339292-the-routing-paragraph-names-who-decides-the-base` wrote 196 lines, the hunks of the frame files, `changelog.md`, `trail/rounds/round-3.md` and `skills/implement/orchestration.md`, then `gaps.md` and `changelog.md` whole; read whole, HEAD contradicts none of them. The repair at dd1931a9c was read the same way before its commit by the session that made it, which recorded no account; its range is inside this one. Narrow set at 5bb7cd91c: `uv run --no-project tests/run_tests.py tests/text tests/behaviour -q` 1081 passed, 19 skipped.
```

## Confirmations

```iadd
confirms: round-2#1
```
What holds: no line of the paragraph passes the 88-column wrap. `acdccc3c9` put back the break that made line 593 103 columns, and `dd1931a9c` reflowed the same lines again. At the target, `awk` over lines 586 to 600 of `skills/implement/orchestration.md` prints no width above 75. `bin/test $(cat modules.txt) -q` at `dd1931a9c`, the list being `git grep -l -F 'implement/orchestration.md' -- tests`, which holds `tests/behaviour/test_docs_line_wrap.py`, passed 629. That is the case round 2 saw fail. The fix replaces no mechanism, fixes no race, reports no mutation run, and the finding's block holds no `recurs:` line, so the close owes none of the lists `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate* names. Executed.

What matched: issue #1685's *Done when*. The first sentence at `skills/implement/orchestration.md:592-595` names the orchestrator as the party that decides the base, "from the release branch the work item stands in" in the issue's words, and says it puts no question about the base to the person. The inspection's withheld reason, that the sentence names no source of the base, no longer holds at the target. Finding 1 is about the condition the repair added beside those words. Read.

What matched: the first ground of round-1#1. Round 1 found that a sentence naming only a release branch gave a repository that keeps none no base. The sentence now names the default branch for that repository. The `## Not done` bullet that `88ac87075` wrote for the same gap left `gaps.md` in `dd1931a9c`, and the item it named is now in the sentence, so its leaving is the gap closed. Round 2's *Not judged* row on the same question is answered by the sentence. Read.

What matched: S2 and *Scope* item 2. `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `dd1931a9c` printed line 23, the citation in step 1, and line 592, the paragraph's opening. The cited words "**The orchestrator decides which branch the pull request lands on**" are the paragraph's opening words. Executed.

What matched: `gaps.md` `## Not verified`. Its one row, the broad gate with the orchestrator as answerer, did not change in the range. The broad run `trail/gate.md` records stands at `89bcaff00`, before the repair, so the label stays honest only as the orchestrator's run still owed at the new HEAD. Read.

The repair appended no close block, and `gaps.md` `## Not done` reads `nothing` at the target. `skills/implement/fix-pass.md` *The narrow set, then the read of the range* puts the account of such a pass's read of its range in `## Not done`, so that account stands nowhere, and the commit messages of `aff7ac023` and `dd1931a9c` hold none either. `## Not done` is not among the records a later step acts on, so the round opens no finding and names it here.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check. The run in `trail/gate.md` is at `89bcaff00`, and `dd1931a9c` changed `skills/implement/orchestration.md` after it. This round ran only the modules that read that file | the tree at `dd1931a9c` | the orchestrator, before the inspector |

## Probes

| Command | Result |
|---|---|
| `bin/test $(cat modules.txt) -q` at `dd1931a9c`, the list being `git grep -l -F 'implement/orchestration.md' -- tests` (22 modules, `tests/behaviour/test_docs_line_wrap.py` among them) | exit 0; 629 passed |
| `awk 'NR>=586&&NR<=600{print NR": "length($0)}' skills/implement/orchestration.md` at `dd1931a9c` | no line above 75 columns |
| `git grep -n -F 'The orchestrator decides' skills/implement/orchestration.md` at `dd1931a9c` | lines 23 and 592 |
| `git grep -n -e 'keeps no release branch' -e 'where the repository keeps none' dd1931a9c -- . ':!agentory/threads/*/trail/rounds/*'` | `skills/implement/orchestration.md:594`, `frame/design.md:20`, `frame/plan.md:38`, `changelog.md:3` |
| `git grep -n -e 'nothing the paragraph states again' -e 'answers round-1#1' dd1931a9c -- . ':!agentory/threads/*/trail/rounds/*'` | `frame/plan.md:13`, `frame/plan.md:38` |
