# Review round 2: 1798422271-an-inspection-starts-while-only-the-owner-can-answer

```aicd
target: 1c99f40c1f202853aeaccb8f01b68ab47c4358e1, fixes 66676aca5..1c99f40c1
```

## Findings

### 1. No case fails when the broad gate after an answer starts under the wrong condition

```aicd
severity: should
kind: promise not shown
location: `tests/behaviour/test_the_inspector_inspects.py`
evidence: executed the two `agentic mutate` calls on the condition of the broad gate in `## Probes`; read `skills/code-review/after-the-inspection.md:138`, `tests/behaviour/test_the_inspector_inspects.py`
regression: round-1#1
```

Why it matters: the unit is the sentence of `skills/code-review/after-the-inspection.md` that starts the held broad gate after the owner's answer, which the fix of round-1#1 added. `frame/design.md` H3 gives the start two conditions: `Test runner` reads `local` or is absent, and a commit since the newest broad run changed a path outside the work item's records. The fix wrote both conditions into the sentence as the frame has them, and its case pins only the words after them. So the text is right, and the gap came from the fix's case and not from the frame.

Two breaks survived, over each test file that names `skills/code-review/after-the-inspection.md` or its constant in the tests. With the first condition gone, a repository whose CI check is the broad gate is told to run the whole suite on the machine too. With "outside the work item's records" turned into "of the work item's records", a code repair starts no gate, and the inspection after the answer comes back `no broad run at HEAD`. That is the defect of round-1#1 again, with every case green.

```python
# tests/behaviour/test_the_inspector_inspects.py, in
# test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection,
# in place of the fact opening "the broad gate starts on that exit 0 too"
            "Where `Test runner` reads `local` or is absent and a commit since the "
            "newest broad run changed a path outside the work item's records, as a "
            "repair made before the answer did, the broad gate starts on that exit "
            "0 too and the inspector is started beside it",
```

```aicd
verdict: fixed b15ef0d8f
answer: the fact of `test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection` that began at `the broad gate starts` now holds the whole sentence with both conditions, in the paste-ready words, which match the shipped sentence; no shipped text changed. The two recorded breaks, `Where Test runner reads local or is absent and a commit` to `Where a commit` and `outside the work item's records` to `of the work item's records`, each turned that case red under `agentic mutate` (2 red, 0 survived). Cases that drive another program: none in `tests/behaviour/test_the_inspector_inspects.py`, whose changed case reads files of the tree.
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/after-the-inspection.md:138` starts the held broad gate on the preflight's exit 0 with the inspector beside it, and `skills/code-review/broad-run.md:40` names an `Answered` line only where no broad run is owed. The two agree with the first paragraph of the section and with `frame/plan.md` D4. Breaks of both new texts turned a case red. The condition no case holds is finding 1.

```aicd
confirms: round-1#2
```
What holds: `skills/code-review/after-the-inspection.md:103` and the lead of the paragraph at `docs/running/the-run.md:79` hold a later inspection for an open question found before the verdict or since, also where its default is that the work item waits. The search of round 1 prints no shipped text that still says "found since", and H1 (d), S10 and the first row of `## Rule changes` say the same.

```aicd
confirms: round-1#3
```
What holds: `agents/inspector.md:35` separates what an answer leaves out or accepts from a change it asks for, which is read as an item of the issue is. `changelog.md`, S4 and S5 say the same, and the break that drops the second half turned the case red.

```aicd
confirms: round-1#4
```
What holds: the eleven breaks round 1 recorded, written on the target's words, each turned a case red, and the `check:` lines of `docs/running/the-run.md` and `docs/forms/the-inspection.md` now name a case that reads their sentences.

What matched: whether the change does what the issue asks. The three *Done when* items hold by reading in the cases round 1 found short: a code repair committed before the answer, a question that stood before the first inspection, and an answer that asks for a change.

What matched: whether what worked before still works. The rest of the paragraph the fix wrapped again keeps its words, and a spawn after an answer alone still names no PID and runs beside no gate.

Cases that drive another program: none in `tests/behaviour/test_the_inspector_inspects.py`, whose added and changed cases read files of the tree.

## Nits

| What differs | Location |
|---|---|
| S5 now promises what the inspector reads of a change the answer asks for, and its *Verifiable how* cell names only the case of S1. The case of S4 is the one that holds the sentence of `agents/inspector.md` | `frame/design.md` *User scenarios & acceptance* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether an orchestrator and an inspector that read these texts act as they say: Run A and Run B | `frame/plan.md` *Phases* | the orchestrator, before the preflight |
| The full suite, the repository-wide lint and the typecheck, `unverified` | `gaps.md` `## Not verified` | the orchestrator, by the dispatched run of the CI |

## Probes

Each run was taken in this round's clone at the target. The calls ran `bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -p no:xdist`, except the two on the condition, which ran each test file that `git grep -l -E 'after-the-inspection|AFTER_FILE' -- tests` prints, with `-x -q`.

| Command | Result |
|---|---|
| `agentic mutate skills/code-review/after-the-inspection.md`, the seven breaks of round 1 on this file | 7 red: `test_the_orchestrator_sorts_each_reason_and_holds_the_next_inspection` |
| the same file, four breaks of the new words: the broad gate's start; ", whether it was found before the verdict or since"; ", or is that the work item waits for the answer"; "An answer alone owes no broad run." | 4 red: the same case |
| the same file, "Where `Test runner` reads `local` or is absent and a commit" to "Where a commit" | SURVIVED, no case failed |
| the same file, "changed a path outside the work item's records," to "changed a path of the work item's records," | SURVIVED, no case failed |
| `agentic mutate docs/running/the-run.md`, two breaks: "no inspection starts" to "an inspection starts at once" in the lead; the clause on an open question deleted | 2 red: `test_the_policy_documents_state_the_hold_and_the_answer` |
| `agentic mutate docs/forms/the-inspection.md`, the two breaks of round 1 | 2 red: the same case |
| `agentic mutate agents/inspector.md`, the clause on a change the answer asks for deleted | red: `test_the_owners_answer_is_part_of_the_inspectors_reference` |
| `agentic mutate skills/code-review/broad-run.md`, "where no broad run is owed" deleted | red: `test_the_gate_and_the_inspector_start_together` |
