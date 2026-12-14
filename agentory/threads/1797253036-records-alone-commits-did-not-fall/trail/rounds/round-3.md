# Review round 3: 1797253036-records-alone-commits-did-not-fall

```iadd
target: 76fe049f0, fixes 9e10231c1..76fe049f0
```

This is a verifying round over `9e10231c1..76fe049f0`. Its range holds a merge of the base, so it was read as `skills/code-review/merge-round.md` states. The branch's own commits are round 2's record `555cac7b`, the orchestrator's frame-side fixes `2397e0bfc`, the fix commits `09a2cb3dc` and `8ca8cfd35`, and round 2's closes with four `## Removes` rows `76fe049f0`. The merge `97356852e` brings in the release branch's squash of #1926 (`a0f29b16`). `git show --remerge-diff 97356852e` prints nothing, so the resolution changed no line.

The round worked in a `git clone --no-local` of the branch's worktree. The clone is written `<clone>` here, the round's scratch directory `<scratch>`, and the branch's worktree `<root>`. The round read round 2's record first, then issue #1938 with its comments and `routing.md`, then the branch's own commits and the text they send a reader to. Only after that did it read `frame/plan.md` (*Judgments of the run* first), `frame/design.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and round 1's record whole at the target. The repository declares no `agentory/parity.json`, no `Pact` key and no `File length` key. The fix diff adds no case that drives a window or a process it does not own.

Carried from rounds 1 and 2 and not re-established: what `chain_check.py#records` and `pr_body.py#read_item` read, the three breaks of phase 1's seams, and round 2's reading of `CONTRIBUTING.md` *What a change to a gate must carry*. Re-run at the target: finding 2's two searches, the old wordings of finding 3, and the narrow modules round 2 ran (`## Probes`).

The merged tree was held against this work item. #1926's merged text names a commit only where a builder commits its code before `agentic mutate` (`agents/crafter.md:74`). It orders no commit of records, and `agents/crafter.md:106-107` still gives a phase's records one commit.

Round 2's finding 3 called its class search a sample, so this round read the class beyond it. Round 2 read every line naming a commit in `agents/`, `skills/**/*.md`, `templates/` and `docs/running/`. This round read the rest of what a later reader acts on. It read every line naming a commit in `docs/` outside `docs/running/` and `docs/experiments/`, filtered to the lines that name a record. It read the lines of the two Korean editions that name a commit. It read the strings that the scripts under `lib/`, `skills/` and `.github/scripts/` print. None of them orders a commit of records at a step that is no point. Two candidates turned out to sit at a point. The first is the preflight refusal that owes a verifying round, "commit its record, and run the preflight again" (`skills/code-review/gate-to-pull-request.md:342`), whose commit is the one before the preflight. The second is the rewrite of a `pr.md` quote, "commits them before it runs `agentic pr-body` again" (`skills/code-review/orchestration.md:754-757`), whose commit can ride in the next point. The searches are a sample by wording (contract rule 12): a sentence that orders a commit without that word escapes them.

The round also read the inspector's branch of the same repair, "take the same runs, `agentic pr-body <item> --records`, the broad gate again and the spawn beside it, with no round" (`skills/code-review/gate-to-pull-request.md:300-302`). It names no commit for the records the runs write. No commit of the branch touches that sentence. The paragraph opening **The orchestrator commits its records at the points** already has the orchestrator commit what a reader of a committed tree reads, before that reader. So the round opens no finding on it.

The fix diff's new case, `test_the_policy_documents_state_the_points_this_build_writes`, was read against its group. It is the one case that holds the two documents' new sentences: `git grep` over `tests/` for their words prints no other.

The chain check printed three notices at `frame/design.md:134`, `:149` and `:154`. Each names a line of `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py` as a pin of the text the operation takes out. Each named line is an `assert ... not in`. It holds the absence of the old order, which the points paragraph forbids, and it does not hold the old wording. So the round takes no finding from them, and the three notices caught nothing here.

## Findings

### 1. Q1's options still tell the person who answers it that two policy sentences change at the settle, where this pull request writes three into `docs/`

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/questions.md:14`
evidence: read `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/questions.md:14` at 76fe049f0; executed `git log --format=%h 9e10231c1..76fe049f0 -- agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/questions.md` (no commit); executed `git show --stat --format= 2397e0bfc` (`frame/design.md` and `frame/plan.md` alone); executed `git grep -n -i -o -E ".{0,60}(at the settle|two policy sentences|two operations|both operations|both .to.|two .to.).{0,60}" -- agentory/threads/1797253036-records-alone-commits-did-not-fall/frame agentory/threads/1797253036-records-alone-commits-did-not-fall/gaps.md agentory/threads/1797253036-records-alone-commits-did-not-fall/changelog.md` at 76fe049f0
reopens: round-2#1
```

Why it matters: round 2's finding 1 named `frame/questions.md:14` among its locations, and said that the row's keeper rewords it. The close holds on the policy root. `docs/checks/the-routing-check.md:14-19` and `docs/forms/the-round-record.md:114` and `:117` hold the three `to` texts of `## Rule changes`, and the settle leaves a section that already states its `to` (`skills/implement/SKILL.md` *Document layout*, the `docs/` row). The frame side did not reach Q1. Claimed: the message of `2397e0bfc` names "a correction row for H1's Read by cell, the Overlap row for #1970 and Q1's options". Found: that commit changes `frame/design.md` and `frame/plan.md` alone. The correction row at `frame/plan.md:69` names H1 and the #1970 row, and not Q1. No commit of the range touches `frame/questions.md`.

Q1 is still open, and its reader is the owner, who can answer **Close on the cost** before the merge (`frame/plan.md:65`). `agentic pr-body` copies the rows of `frame/questions.md` into the pull request body, so the owner reads the option there. **Build the points** says "The rules change in `skills/` and `agents/`, and two policy sentences change at the settle". At the target, three policy sentences change, and they change in this pull request. So the owner weighs the option against a policy root that stays as it is until the settle, which is no longer what the option does.

The search above printed the other statements of the count and of the settle. Those at `frame/design.md:94`, `frame/plan.md:52` and `frame/plan.md:69` are nits (`## Nits`), and the correction row below covers them. The statement at `frame/design.md:12` stands in *Grounding*, dated to `8dc9c7ad8`. The rows at `frame/plan.md:66` and `:68` state their own dates. The search runs on words, so it is a sample (contract rules 12 and 19).

The row's rewrite in place, since `agentic pr-body` reads the row:

```markdown
<!-- frame/questions.md:14, the first option of the `Options & what each implies` cell; the rest of the cell stays -->
**Build the points**: the frame as written. The rules change in `skills/` and `agents/`, and three policy sentences change in `docs/` in this pull request, as `frame/design.md` `## Rule changes` states.
```

One correction row for the nits, appended to `frame/plan.md` *Judgments of the run*:

```markdown
| 2026-12-15 | Which frame statement this corrects: `frame/design.md` *Scope* item 6, "the two policy sentences"; `frame/plan.md` *Overlap with the release*, the #1970 row's "holds two operations"; and the correction row of 2026-12-15 on H1, its quote of H1's `Read by` cell and its "both `to` texts". What holds in their place: `## Rule changes` holds three operations, one in `docs/checks/the-routing-check.md` and two in `docs/forms/the-round-record.md`, and this work item's build writes all three into `docs/` in its own pull request. H1's `Read by` cell reads "the settling session, which writes the `to` of both operations of `## Rule changes` citing those words". | `trail/rounds/round-3.md` finding 1 and its nits, at target `76fe049f0` | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
```

```iadd
verdict: fixed 36c36b2d5
answer: Met by the orchestrator's commit `36c36b2d5`, which rewrote Q1's option in `frame/questions.md` in place so it says three policy sentences change in this pull request and no longer says two change at the settle, and added a correction row for round 3's nits in `frame/plan.md`. This pass built nothing.
location: `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/questions.md`
```

## Confirmations

```iadd
confirms: round-2#2
```
What holds: `skills/code-review/gate-to-pull-request.md:292-300` takes the runs on the real path once the round leaves no finding open. Then it runs `agentic pr-body --records`, makes one commit that holds the round's record, and runs the preflight at that commit. `test_the_records_check_runs_on_the_working_tree_before_the_one_commit` holds the new sentence and the old one's absence, and `tests/text/test_the_rules_have_one_owner.py:1308` anchors on the new words, read. Both modules passed, executed (`## Probes`). The `## Removes` row at `frame/design.md:170` names the sentence taken out, read.

```iadd
confirms: round-2#3
```
What holds: the four sentences now place their records at the next point. They are `skills/implement/orchestration.md:1278-1285`, `skills/code-review/orchestration.md:297-304` and `:444`, and `docs/forms/the-round-record.md:117`, which the third operation of `## Rule changes` writes, read. A search for the four old wordings over `agents`, `skills`, `templates` and `docs` prints nothing, executed. Putting back the stop's old order and the form's old sentences turned the points case red each time, executed (`## Probes`). The prose above reads the class beyond round 2's sample.

```iadd
confirms: round-2#4
```
What holds: `frame/design.md:167-169` hold the three rows round 2's finding 4 named, each with what the removed order caught against what it cost. `frame/design.md:170-173` hold the four rows for the sentences round 2's fix pass took out, read against `git show 09a2cb3dc -- skills`.

What matched: whether the fix diff does what the issue asks, which is that records ride with the work and no records commit stands at a step of its own. The three `to` texts stand in `docs/`, so the policy root states the points from this merge on. The four rewritten skill sentences place each record at a point, read.

What matched: whether what worked before still works. The merge `97356852e` changed no line of its own (`git show --remerge-diff`), the narrow modules of the fix diff passed, and `agentic rules --check` exited 0, executed (`## Probes`).

What matched: whether the tests protect the fix. The seams the fix diff touches are the rewritten sentences and the cases that read them. This round broke the round record form's two rewritten sentences and the stop's sentence in `<clone>`, and each break turned a case red, executed. The other breaks are the fix pass's claims in its closes. Each case those claims name holds its sentence by a substring assertion, so a revert fails it, read.

## Nits

| What differs | Location |
|---|---|
| *Scope* item 6 says `## Rule changes` changes "the two policy sentences"; it holds three operations, and the build writes them into `docs/` in this pull request | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:94` |
| The #1970 row of *Overlap with the release* says "This work's `## Rule changes` holds two operations"; it holds three. The correction row of 2026-12-15 corrects the row's other two cells and not this one | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/plan.md:52` |
| The correction row of 2026-12-15 on H1 quotes H1's `Read by` cell as "the settling session, which writes the `to` of each operation of `## Rule changes`", where the cell reads "the `to` of both operations of `## Rule changes` citing those words" (`frame/design.md:127`). It also says the build writes "both `to` texts", where it wrote three | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/plan.md:69` |
| Carried from round 2 and still uncorrected: G10 says the sentence on a person's correction row "holds", since the next spawn or resume and the inspector's spawn are points of H1. Round 1's fix rewrote that sentence to the next point | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/design.md:74` |
| The #1926 row of *Overlap with the release* names this work as the one that merges first; the release branch merged #1926 first, and `97356852e` brings it into this branch | `agentory/threads/1797253036-records-alone-commits-did-not-fall/frame/plan.md:50` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the commits of records alone fall on a real run under these rules (row A1) | `agentory/threads/1797253036-records-alone-commits-did-not-fall/gaps.md` `## Not verified` | the session that runs #1940's three issues again on the release that carries this work |
| The suite over `tests/text` and `tests/behaviour` whole, the repository-wide lint and the typecheck. This round ran narrow modules only, and the suite stays `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, in the broad run |
| `docs/running/the-broad-gate.md:16` still says the orchestrator "commits the record, and then spawns the inspector". Round 2 left this to the unsettled design of `agentory/threads/1796916375-the-inspector-withholds-on-record-sentences/`, whose *Grounding* names that section for its own `## Rule changes`. This round did not read whether that design's operation still stands unwritten under #1970's rule | `docs/running/the-broad-gate.md:16` | the orchestrator, for that work item's design |

## Probes

| Command | Result |
|---|---|
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` at 76fe049f0, before this record | exit 0; it named round 2's findings 1 to 3 as owing a verifying round, `trail/gate.md` and `inspection.md` as not yet written, and three notices on `frame/design.md` (the prose above weighs them) |
| `bin/test tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py tests/text/test_the_rules_have_one_owner.py tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_review_axes.py -q` in `<clone>` | 268 passed |
| `bin/agentic rules --check` in `<clone>` | exit 0; 211 check lines in 74 rule files hold |
| Break: `bin/agentic mutate docs/forms/the-round-record.md` with the form's two rewritten sentences put back, one mutant each, `--tests` over the points case file, `--out <scratch>/mut-docs` | 2 mutants, 2 red |
| Break: `bin/agentic mutate skills/code-review/orchestration.md` with "commits the close blocks of that step together" put back into the stop, `--tests` over the points case file, `--out <scratch>/mut-stop` | red: `test_the_orchestrators_own_closes_wait_for_the_next_point` failed at line 303 |
| `git grep -n -i -E "in a new commit\|commits the close blocks\|commits every such block\|writes and commits the close block\|writes and commits .routing.md.\|before it reads whether a round follows" -- agents skills templates docs ':!*.ko.md'` at 76fe049f0 | nothing printed (exit 1) |
| `git grep -n -F "round's record is committed" -- .` and round 1's pattern over `agents`, `skills/**/*.md`, `templates` and `docs/running` at 76fe049f0 | the first prints only this work item's records and the case's absence assertion; the second prints 146 lines, and each that names a commit of records names a point |
| `git grep -n -i commit -- docs ':!docs/running' ':!*.ko.md' ':!docs/experiments'`, filtered to lines naming a record; `grep -n 커밋` over the two Korean editions; a search of the strings the scripts under `lib/`, `skills/` and `.github/scripts/` print | 299 lines in `docs/`, and no member of round 2's finding 3 class among them or among the scripts' strings |
