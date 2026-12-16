# Review round 2: 1797320443-a-gaps-row-giving-a-run-to-the-pr-checks-reads-two-ways

```iadd
target: b5be9e1b, fixes 33ce4341..b5be9e1b
```

This is a verifying round over round 1's fix pass. The range holds five commits and no merge of the base. The fix diff outside the work item's records is `2d6a73d5` and `bd71a7cb`, over `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/orchestration.md` and `tests/behaviour/test_the_inspector_inspects.py`. The other three commits are records: `ec4f8be2` adds two correction rows to `frame/plan.md`, `cba7b485` rewrites `changelog.md`, and `b5be9e1b` commits round 1's record with its close blocks. In the commands below, `<clone>` stands for this round's `git clone --no-local` of the worktree at `b5be9e1b`, made inside the round's scratch directory, and `bin/test` builds its own virtual environment inside it.

The issue was read with `gh issue view 2005`, then round 1's record, then the fix diff and the code it calls, and the frame and the other records after that, as `agents/proofer.md` *Order of work* orders them. Two facts are carried from round 1 and were not opened again. `.github/workflows/test.yml` runs the Linux and Windows legs on a `pull_request` event, so the fourth kind has an answerer here. The correction row at `frame/plan.md:58` holds against the build. The fix diff touches neither of them. Every verdict below was reached at `b5be9e1b`.

The close blocks claim `fixed bd71a7c` for all three findings. `bd71a7c` changes `skills/implement/orchestration.md` alone. The fixes of findings 2 and 3 in `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md` and the case stand in `2d6a73d5`. `skills/code-review/scripts/chain_check.py` refuses the close of finding 2 at `round-1.md:102`, because `bd71a7c` touches no path its `location:` names. The check reads that field exactly, so this round opens no finding on it. The confirmations below judge the fixes as they stand at `b5be9e1b`. The fix pass owes a correction of that close's commit, and the orchestrator reads it before the preflight.

## Findings

This round opens no finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: step 2 of `skills/implement/orchestration.md:113-119` and the sentence of *The frame is read against the issue at the spawn* at `:476-485` now make only a promise's run on the real path a person's row. Each also says that a run of test cases given to the pull request's checks, which holds no promise's run, is the pull request's checks row of `agents/inspector.md` step 4 and no person's row. So the orchestrator's texts give the Linux and Windows legs one answerer, as step 4 does. The correction row at `frame/plan.md:59` asks for this, and the build follows it. The class is the set of statements that make a run on a platform the machine lacks a person's row. Round 1's search, run again at `b5be9e1b`, printed only lines that hold. `agents/crafter.md:86`, `skills/implement/SKILL.md:496`, `skills/implement/framing.md:163` and `templates/records/sdd-plan.md:19` name a run on the real path or a run a *Verified by* cell gives. `skills/code-review/orchestration.md:658-660` names a platform that a dispatched run reached none of, which the pull request's checks would not reach either. `agents/inspector.md:161` is the first kind, which accepts a person's row and does not require one. The rest are docstrings or step 4's own kinds. A wider search, `git grep -n -i -E "platform.{0,60}(a person|person's)|(a person|person's).{0,60}platform" -- . ':!agentory/threads' ':!tests'`, printed only `skills/implement/orchestration.md:114`, `:117` and a line of `README.md` on another subject (executed). Both searches are samples under contract rules 12 and 19, since a sentence that states the fact across lines or in other words escapes them. The case pins both narrowed sentences at `tests/behaviour/test_the_inspector_inspects.py:463-467` (read).

```iadd
confirms: round-1#2
```
What holds: `agents/inspector.md:214-218` now reads "A row that gives such a run to the pull request's checks where only a later pull request runs its platform, or where no workflow at HEAD runs those cases on the work item's own pull request, is not this row". "Such a run" is the run of test cases that holds no promise's run, from the fourth kind's opening at `:195-197`. A person's row of the first kind gives its run to a person and not to the pull request's checks, so the sentence no longer reaches it. A promise's run given to the checks is sent to a person's row by the next sentence at `:218-221`. H3's clause "is not this row" is back, and S2's withheld verdict stands on the same row. `git grep -n -e "later pull request runs" -- . ':!agentory/threads'` at `b5be9e1b` printed `agents/inspector.md:215` alone (executed). The case pins the repaired fact at `tests/behaviour/test_the_inspector_inspects.py:421`, as one string that ends in "is not this row" (read).

```iadd
confirms: round-1#3
```
What holds: the absolute sentence is gone from each of the three texts that held it. Step 4 at `agents/inspector.md:209-214` says that the orchestrator takes no run for the row before the preflight. It then says that a dispatched run of `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* that ran those cases closes the row before the broad run, and that the row is read as a closed row. Step 2 of `skills/implement/orchestration.md:66-71` and the gate sentence of `skills/code-review/gate-to-pull-request.md:138-143` each carry the "unless" clause. The dispatch paragraph at `skills/code-review/orchestration.md:655-658` closes "each `gaps.md` row the run answered", naming the run, and records it "as that step records each run the orchestrator takes". The inspector reads a closed row against that same step at `agents/inspector.md:151-154`, so a row that a dispatch closed meets one reading. This is the statement of the correction row at `frame/plan.md:60`, and S7's dispatch clause holds. `git grep -n -e "neither takes nor closes" -e "so does a run on a platform" -- . ':!agentory/threads'` printed `skills/implement/orchestration.md:67` alone, the clause that now carries the exception (executed). The case pins the step 4 facts at `tests/behaviour/test_the_inspector_inspects.py:422-424`, the clause of step 2 at `:453-456` and the gate sentence at `:457-460` (read). The fix did not replace a mechanism, and the defect is no race. Round 1's finding 3 holds no `recurs:` line, so the close owes no list of paths. The fix took a sentence that stated no exception and added the exception the frame gives.

What matched: the change does what the issue asks. At `b5be9e1b`, step 4 of `agents/inspector.md` gives one reading for an open row that gives a run to the pull request's checks: it is the fourth kind, or it is "not this row" and a `withheld` reason. The orchestrator's two texts no longer give the same row a person as a second answerer. `tests/behaviour/test_the_inspector_inspects.py:397-467` pins each sentence, which is the issue's *Done when* (read `gh issue view 2005`, `agents/inspector.md:149-223`, `skills/implement/orchestration.md:60-120` and `:470-485`).

What matched: what worked before still works. Outside step 4's fourth kind, the fix diff touches only the two orchestrator sentences. Each keeps the promise's run as a person's row, which is how the frame's *Grounding* row at `frame/design.md:16` read it at `f0ad3b7a`. With the break below in place, the 29 test modules that read `skills/implement/orchestration.md` ran 923 cases and all passed. The existing step 4 cases are among them (executed, row of `## Probes`).

What matched: the tests protect the change, with one gap of a case that holds no frame fact. The fix diff touches one seam that a case held: step 4's old fact "or that no workflow at HEAD runs on the work item's own pull request", which the fix narrowed. The case was rewritten in the same commit to the new fact, and the new string stands only in the repaired sentence, so it fails without that sentence (read). The fix pass claims each new assertion was seen red alone with its sentence replaced. Each asserted string is a substring of one new sentence alone, so reading supports the claim. One part of the fix holds no case. This round took out the two new sentences that name the checks row in the orchestrator's texts, `skills/implement/orchestration.md:116-119` and `:482-485`. No case failed (`## Probes`). The correction row at `frame/plan.md:59` states the narrowing to a promise's run, and the case pins that narrowing. So the two unpinned sentences state no fact of the frame, and this is no finding. They state a fact the narrowing already implies. Their gap stands at `tests/behaviour/test_the_inspector_inspects.py:463-467`.

What matched: the suite's label is honest. `gaps.md:7` keeps the broad gate open and names the orchestrator's broad run. No close block claims a run of the broad gate (read `gaps.md`, `trail/rounds/round-1.md:67-153`).

## Nits

| What differs | Location |
|---|---|
| The *Process changes* row says the two orchestrator texts "leave that row open through the inspection". Since `2d6a73d5`, they also say that a dispatched run that answered the row closes it before the broad run. The *Fixed* entry above the row says so, so a reader of the release notes still meets the exception. | `changelog.md:9` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the whole suite, the repository-wide lint and the typecheck at HEAD. This round ran the 29 modules that read `skills/implement/orchestration.md`, and only to break a seam. | `gaps.md:7` | the orchestrator, at the broad run |
| The close of round 1's finding 2 names `bd71a7c`, which touches no path its `location:` names, and `skills/code-review/scripts/chain_check.py` refuses it at `round-1.md:102`. | `trail/rounds/round-1.md:102` | the fix pass, or the orchestrator, before the preflight |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, the sentence "A run of the work's cases or of the suite on such a platform ... checks row of `agents/inspector.md` step 4." of `skills/implement/orchestration.md:116-119`, and the sentence "A run of test cases that holds no promise's run ... checks row." of `:482-485`, taken out through the `Edit` tool. Then `bin/test $(cat <scratch>/readers.txt) -q -p no:cacheprovider`, where `<scratch>/readers.txt` lists the 29 test modules that `git grep -l -E 'implement.{0,8}orchestration\.md' -- tests` printed. Then the file restored, and `git status --porcelain` printed nothing | exit 0: 923 passed, and no case failed on either sentence |
| `git grep -n -i -e "machine lacks" -e "no machine of the run" -e "merge ref among them" -- . ':!agentory/threads'` and `git grep -n -F "is a person's: the frame holds it" -- . ':!agentory/threads'` at `b5be9e1b`, round 1's finding 1 run again | the first printed the lines the confirmation of round-1#1 names, `skills/implement/orchestration.md:114` and `:479-480` among them. The second printed nothing |
| `git grep -n -e "neither takes nor closes" -e "so does a run on a platform" -e "stays open through the inspection and the pull request" -e "later pull request runs" -- . ':!agentory/threads'` at `b5be9e1b`, round 1's findings 2 and 3 run again | `agents/inspector.md:215`, `skills/code-review/gate-to-pull-request.md:140`, `skills/implement/orchestration.md:67` |
| `python3 skills/code-review/scripts/chain_check.py --baseline f0ad3b7a --root <root> --worktree`, before this record was written | exit 0. It refused the close of round 1's finding 2 at `round-1.md:102` and read a verifying round as owed |
