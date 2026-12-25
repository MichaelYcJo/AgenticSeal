# Review round 2: 1798189008-a-racing-case-is-caught-only-at-the-inspection

```aicd
target: c0a191b1e, fixes 3965b3e52..c0a191b1e
```

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `agents/inspector.md:440-446` opens both exceptions with "Any other run" and "any other run", after the two sentences that give a whole audit. So a run after a block that stands on no audit, or after a listing that exits non-zero, has one instruction in local mode and after a round record alike. `tests/behaviour/test_the_inspector_inspects.py:1124` and `:1134` hold the two phrases, and each fails when its phrase goes back to the old words. *Scope* item 7 and row A10 of `frame/design.md` now carry the same exception. The finding's search, run again, prints no other statement that gives such a run the narrow audit.

```aicd
confirms: round-1#2
```
What holds: `skills/code-review/orchestration.md:386` gives the repair to a round where the reason says that a verifying round reads the pass, and otherwise by the core's row, as `skills/code-review/gate-to-pull-request.md:393` and `docs/running/the-agent-set.md:272` do. A new assertion in `test_a_repair_of_tests_alone_is_read_with_no_round` holds the sentence and fails on a break of it. The two searches, run again, print no other sentence on that repair's reader.

What matched: the change does what the issue asks. The fixes give one reader to each repair after a withheld verdict, and one instruction to each later inspection, which the second *Done when* item asks. Read at `agents/inspector.md:434-450` and `skills/code-review/orchestration.md:384-388`.

What matched: what worked before still works. Outside the work item's records and the test module, the range changes those two sentences alone.

What matched: the tests protect the change. Each of the three breaks of the changed sentences fails a case (`## Probes`).

Both nits of round 1 are answered in `frame/design.md`: H2 now states `## Notes`, and *Scope* item 1 and *Rule changes* use the words of the three texts.

Carried from round 1 and not established again: where each of the three building texts names the class, and that the cases outside this range fail on the texts before the change.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a building session opens the class before it writes such a case, on the kept owlery#1843 run | `gaps.md` `## Not verified`, row 1 | the orchestrator, before the preflight |
| Whether the inspector leaves untouched claims alone and asks for no round, on the kept owlery#1767 run | `gaps.md` `## Not verified`, row 2 | the orchestrator, before the preflight |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate agents/inspector.md`, "Any other run after a block" turned to "A run after a block", over `bin/test tests/behaviour/test_the_inspector_inspects.py -q` | red |
| The same command, "and any other run where" turned to "and each run where" | red |
| `bin/agentic mutate skills/code-review/orchestration.md`, "A round reads that repair where the reason" turned to "A round reads that repair where no reason", over that module and `tests/text/test_a_later_round_resumes_its_agent.py` | red: `test_a_repair_of_tests_alone_is_read_with_no_round` |
| The searches of round 1's two `evidence:` lines, at c0a191b1e | the fixed sentences, their cases, the frame, the changelog, round 1's record, and `skills/implement/before-the-preflight.md:110` and `skills/implement/merge-order.md:39`, which speak of another commit's reader |
