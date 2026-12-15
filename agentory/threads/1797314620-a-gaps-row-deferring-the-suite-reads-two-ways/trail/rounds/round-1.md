# Review round 1: 1797314620-a-gaps-row-deferring-the-suite-reads-two-ways

```iadd
target: b8ede373 against release/next
```

This is the first round, so no fact is carried from an earlier round: every verdict below was reached at `b8ede373`. The base is `release/next` at `16eade50`. In the commands below, `<clone>` stands for this round's `git clone --no-local` of the branch at `b8ede373`, made inside the round's scratch directory, with the worktree's `.venv` copied into it as contract rule 22 states.

Stage 1 read issue #2000, the diff of `agents/inspector.md`, `skills/code-review/gate-to-pull-request.md`, `skills/implement/orchestration.md` and `tests/behaviour/test_the_inspector_inspects.py`, step 3 and step 5 of `agents/inspector.md`, contract rule 2, `agents/crafter.md` step 7, `skills/implement/fix-pass.md` and the `## Not verified` rows of the release's other work items. The issue asks for one reading of an open row that gives the suite to the broad run, in words that admit one reading. The reading the change chose, no `withheld` reason with step 5's reading of `trail/gate.md` as the answer, is stated. The two findings below are the places where the words still admit a second reading.

## Findings

### 1. Step 4 does not say that a `Who must answer` cell naming the orchestrator alone gives the suite to the broad run, so the spelling contract rule 2 prescribes still reads two ways

```iadd
severity: must
kind: handover mismatch
location: `agents/inspector.md:172`, `tests/behaviour/test_the_inspector_inspects.py:361`
evidence: executed `git grep -n -F -e "named alone" -e "the orchestrator alone" -- agents/inspector.md` (exit 1, nothing printed) and `git grep -n -F "| the orchestrator |" -- 'agentory/threads/*/gaps.md'`; read `agents/inspector.md:166`, `agents/inspector.md:172`, `skills/agent-contract/SKILL.md:30`, `agentory/threads/1797314620-a-gaps-row-deferring-the-suite-reads-two-ways/frame/design.md:73`
```

Why it matters: H1 of `frame/design.md` defines the row's second condition as "Its `Who must answer` cell gives it to the orchestrator's broad run, in any words, the orchestrator named alone among them." The build wrote "its `Who must answer` cell gives it to the orchestrator's broad run, in any words" (`agents/inspector.md:172`) and dropped the last clause. The `git grep` above prints no line of `agents/inspector.md` that holds it.

The dropped clause is the one that decides the most common spelling. Contract rule 2 has the builder "Hand over with the suite labelled `unverified` and the orchestrator named as its answerer" (`skills/agent-contract/SKILL.md:30`). The release's row `agentory/threads/1797303091-a-proofer-waits-on-a-prompt-nobody-sees/gaps.md:8` reads `| The broad gate, the full suite, repository-wide lint and typecheck (contract rule 2) | the orchestrator |`. A cell that names the orchestrator and no broad run now admits two readings. In one reading, the orchestrator's only act on the suite is the broad run, so the row is the third kind. In the other, the cell names the orchestrator and not "the orchestrator's broad run". Just before the third kind, the second kind's sentence says "A row whose cell gives the promise's run to the build or the orchestrator ... is a `withheld` reason naming the row" (`agents/inspector.md:166`). That sentence makes the second reading easy to take. This is the split #2000 reports, moved to one spelling. S6 of `frame/design.md` promises that a row in any spelling G2 lists, "the orchestrator" alone among them, reads as H1. The case at `tests/behaviour/test_the_inspector_inspects.py:361` pins "to the orchestrator's broad run" and no wording that covers a bare "the orchestrator".

The statements of the fact are step 4's sentence and the case's fact list. `changelog.md` line 3 says "gives the suite, the lint or the typecheck to the orchestrator's broad run" and stays true after the fix. That list comes from the `git grep` above and a read of the case, so it is a sample under contract rules 12 and 19.

```text
agents/inspector.md, step 4, lines 172-173, the clause becomes:
   and its `Who must answer` cell gives it to the orchestrator's broad
   run, in any words, the orchestrator named alone among them, as
   contract rule 2 has the builder name it. Step 5's reading of
   `trail/gate.md` answers it, and

tests/behaviour/test_the_inspector_inspects.py, in the fact list of
test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading,
after "to the orchestrator's broad run":
            # A cell naming the orchestrator alone, as contract rule 2 has
            # the builder name it, gives the row to the broad run.
            "the orchestrator named alone among them",
```

The new fact is seen red by contract rule 15, with the clause deleted from step 4.

```iadd
verdict: fixed 1ea3e860
answer: Step 4's third kind now reads "in any words, the orchestrator named alone among them, as contract rule 2 has the builder name it", so a cell reading `the orchestrator` alone is the broad run's row and not the second kind's promise row. The case pins "the orchestrator named alone among them" and was seen red with `agentic red --from b8ede373` over `agents/inspector.md`, failing at that fact. The evidence command `git grep -n -F -e "named alone" -e "the orchestrator alone" -- agents/inspector.md` run again after the last fix commit prints `agents/inspector.md:173:   run, in any words, the orchestrator named alone among them, as`, the clause just added, and no other place. `changelog.md` line 3 states "to the orchestrator's broad run", which stays true.
```

### 2. Step 4's sentence on a joined row makes the whole row "a row of its own", where H1 reads only the other content so, and it leaves a builder's account of what it ran open to being read as that other content

```iadd
severity: should
kind: handover mismatch
location: `agents/inspector.md:180`, `tests/behaviour/test_the_inspector_inspects.py:366`
evidence: read `agents/inspector.md:178`, `agents/inspector.md:180`, `agentory/threads/1797314620-a-gaps-row-deferring-the-suite-reads-two-ways/frame/design.md:65`, `agentory/threads/1797314620-a-gaps-row-deferring-the-suite-reads-two-ways/frame/design.md:73`, `agentory/threads/1797314620-a-gaps-row-deferring-the-suite-reads-two-ways/gaps.md:7`, `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md:7`, `agentory/threads/1797303096-a-closed-colon-row-counts-open-silently/gaps.md:7`
```

Why it matters: H1 says "Where a row joins H1's content with any other content, the other content is read as a row of its own would be", and S4 has "the content beyond H1" read under the step's other sentences. The build wrote "the content of a row that joins it with other content beyond it is read as a row of its own" (`agents/inspector.md:180`). The subject of that sentence is "the content of a row that joins it with other content". So the plain grammar reads the whole joined row as a row of its own. A row of its own is not the third kind, so it is a `withheld` reason, H1's part included. H1 keeps the third kind's answer for H1's part and reads only the rest apart. The two readings give different verdicts where the other content is a kind that clears, such as a person's row or a later act's row.

The second difference is what counts as "other content". Most of the release's rows join the gate with a sentence that says what the build did run. This work item's own row says "the crafter ran `bin/test tests/text tests/behaviour -q` and the `Fast checks` key's command only" (`gaps.md:7`). The rows at `agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/gaps.md:7` and `agentory/threads/1797303096-a-closed-colon-row-counts-open-silently/gaps.md:7` carry such a sentence too. H1's "whole or in any of its parts" makes that sentence part of the row: it names which part of the gate stands unverified. "Other content beyond it" does not say so. An inspector that reads the sentence as other content, under the build's subject, withholds on this work item's own row. The case pins none of the boundary sentence (`tests/behaviour/test_the_inspector_inspects.py:366` is its last fact). S4 gives the reading to the proofer and no case. That held only while the sentence read one way, and the fix below changes the words an inspector acts on, which contract rule 14 has a case pin.

```text
agents/inspector.md, step 4, lines 178-181 become:
   mean, never their spelling. A platform the broad run's machine lacks and
   the files of a suite the `Broad gate` key's command does not run are not
   this row. Where a row joins this row's content with another item not
   verified, such as one of those two, that item is read as a row of its
   own would be, and the rest of the row gives no reason. What the row
   says of the part of the broad gate the build ran is this row's content.

tests/behaviour/test_the_inspector_inspects.py, in the same fact list,
after the `no broad run at HEAD` fact:
            # What is not the row, and a row that joins it with another item.
            "does not run are not this row",
            "that item is read as a row of its own would be",
            "the part of the broad gate the build ran is this row's content",
```

`changelog.md` line 3 says "any other content joined to the row are read as a row of their own". The fix pass owes that sentence the same subject: the other item, not the row.

```iadd
verdict: fixed 7afea14d
answer: Step 4 now reads "Where a row joins this row's content with another item not verified, such as one of those two, that item is read as a row of its own would be, and the rest of the row gives no reason. What the row says of the part of the broad gate the build ran is this row's content." The case pins "does not run are not this row", "joins this row's content with another item not verified", "that item is read as a row of its own would be" and "the part of the broad gate the build ran is this row's content". Each was broken alone with `agentic mutate agents/inspector.md` and went red, except the first run of the "another item not verified" wording, which survived until the fact was added in 7afea14d and then went red; no mutant survives. `changelog.md` line 3 gives the other item, not the row, as the part read as its own row.
```

## Confirmations

What matched: whether what worked before still works. The first two kinds of open row and the sentence that makes every other open row a `withheld` reason read as at `16eade50`. The diff adds the third kind after the second kind's closing sentence and changes only the count. Step 3, step 5, `agents/crafter.md` step 7 and `skills/implement/fix-pass.md` are unchanged, and the two orchestrator texts now exempt only the broad gate's row. So S3's promise row is still a `withheld` reason. Read in `git diff 16eade50 b8ede373 -- agents skills tests` and at `agents/inspector.md:155`, `skills/code-review/gate-to-pull-request.md:132`, `skills/implement/orchestration.md:64`.

What matched: whether the tests protect the change. Each of the three texts the case reads was broken in `<clone>` one at a time, and the case failed on each break, at the step 4 guard, the order's guard and the preflight paragraph's guard (rows of `## Probes`). The build's `seen red` read only the first guard, and these breaks cover the other two.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an inspector spawned on the changed step 4 takes one reading on the release's rows. This round read the words, and `frame/plan.md` *Alternatives considered* rejects a spawn on the real path for this work | `agents/inspector.md:169` | the orchestrator, at the inspection of this work item, whose own `gaps.md` holds such a row |

## Probes

| Command | Result |
|---|---|
| In `<clone>`, step 4's "It gives no `withheld` reason here" edited to "It is a `withheld` reason here", then `bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k broad_gate_to_the_broad_run`, then restored | exit 1: `test_an_open_row_giving_the_broad_gate_to_the_broad_run_has_one_reading` failed at line 368, the step 4 fact list |
| In `<clone>`, the clause "the broad gate of contract rule 2 excepted: its row stays open through the inspection (...)" removed from `skills/implement/orchestration.md` step 2, then `bin/test tests/behaviour/test_the_inspector_inspects.py tests/text/test_the_rules_have_one_owner.py -q -p no:xdist`, then restored | exit 1: 1 failed, 129 passed; the new case failed at line 385, the order's clause |
| In `<clone>`, the "except the broad run's row ..." clause removed from `skills/code-review/gate-to-pull-request.md`, then `bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist`, then restored | exit 1: 1 failed, 38 passed; the new case failed at line 376, the preflight paragraph's sentence. `git -C <clone> status --porcelain` printed nothing after the restores |
