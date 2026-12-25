# Review round 1: 1798189008-a-racing-case-is-caught-only-at-the-inspection

```aicd
target: 3965b3e52 against 6b2388334
```

## Findings

### 1. In local mode, and after a round record, an inspection that follows a block with no audit is told both to audit whole and to skip the sample

```aicd
severity: must
kind: promise not shown
location: `agents/inspector.md:440`, `agents/inspector.md:443`, `tests/behaviour/test_the_inspector_inspects.py:1119`
evidence: executed `git grep -n -E 'records root stands|local mode' -- agents/inspector.md docs/forms/the-inspection.md tests/behaviour/test_the_inspector_inspects.py agentory/threads/1798189008-a-racing-case-is-caught-only-at-the-inspection`; read `agents/inspector.md:434-450`
```

Why it matters: `agents/inspector.md:434-440` says that the run after a block that stands on no audit, and the run after a listing that exits non-zero, audits as a first run does, every step whole. The next sentence gives another result to "a run after a block where a commit the first command lists touches a path under" the rounds directory, and to "each run where the records root stands under the common git directory". Those runs take, in place of step 3's sample, the touched claims alone.

The two sets overlap, and no words say which sentence wins. In local mode every later run falls under the second sentence, so a block that reads `the base <name> resolves to no commit here`, written before any audit, is followed by a run with two instructions. The same holds in shared mode where a round record was written after such a block, or after a block whose commit HEAD does not descend from. An inspector that follows the second sentence re-runs only claims the commits since the block touched. No earlier run took a sample, so it can write `cleared` with step 3 never taken.

At the base the overlap was harmless, because both sentences gave a whole audit. The change made the results differ. *Scope* item 8 and row A11 of `frame/design.md` promise the whole audit for these blocks, with no exception for local mode. The case at `tests/behaviour/test_the_inspector_inspects.py:1119` asserts the words "each run where the records root stands", so it holds the contradiction in place.

The search prints these other statements. *Scope* item 7 and row A10 of `frame/design.md` word the local-mode run with the same missing exception; the snippet does not cover them, and the orchestrator owes their rewrite in place. The changelog's process row and the `## Removes` row stay true with the fix, and so does `docs/forms/the-inspection.md`, which already says "unless it audits as a first run does". The search is a sample.

In `agents/inspector.md`, the sentence that opens "A run after a block" becomes:

```text
Any other run after a block
where a commit the first command lists touches a path under
`agentory/threads/<item>/trail/rounds/`, since a round record was written or
changed after the block, and any other run where the records root stands under
the common git directory, as in local mode, since no commit holds a round record
there and the listing cannot show one, gives all that the list above gives and
takes steps 2 and 4 whole, the check step 4 runs among them.
```

In `tests/behaviour/test_the_inspector_inspects.py`, `test_a_run_after_a_round_read_repair_reruns_the_touched_claims_alone` asserts both exceptions:

```python
            "Any other run after a block where a commit the first command lists",
            "any other run where the records root stands under the common git "
            "directory, as in local mode",
```

```aicd
verdict: fixed f7465a547
answer: the round's paste-ready text is in step with rows A10 and A11 and is applied: both exceptions in `agents/inspector.md` now open with "Any other run", so no run that audits as a first run does is also told to skip the sample, and the case asserts both exceptions, seen red against 49b6bb348; f307e62e9 says the same in that case's docstring. The paths of a later run are each held by a case in `tests/behaviour/test_the_inspector_inspects.py`: a block with no audit by `test_a_run_after_a_verdict_names_its_confirms_and_audits_after_none`; a failed listing, a round record since and local mode by `test_a_run_after_a_round_read_repair_reruns_the_touched_claims_alone`; and no record since by `test_a_run_after_a_verdict_reads_its_reasons_and_the_diff_since`. The evidence command, run again at f307e62e9, prints `agents/inspector.md:443` and `:444`, the fixed sentence; `tests/behaviour/test_the_inspector_inspects.py:1111`, `:1112`, `:1134` and `:1135`, its docstring and assertion; `changelog.md` process row, which stands as the finding says, since the fragment's bullet states the whole audit; `frame/design.md` *Scope* item 7, row A10 and the `## Removes` row, the first two rewritten in 49b6bb348 and the third true of the fix; and `frame/grounding.md`, which states why an approach was dropped and no behaviour.
```

### 2. `skills/code-review/orchestration.md` still sends a small repair to the inspector where the verdict's reason asks for a round

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/orchestration.md:386`, `skills/code-review/gate-to-pull-request.md:393`, `docs/running/the-agent-set.md:272`
evidence: executed `git grep -n -F 'reads that repair'` and `git grep -n -F 'gives it to the inspector' -- . ':!agentory'`; read `skills/code-review/gate-to-pull-request.md:380-398`, `skills/core/SKILL.md:106`
```

Why it matters: the change writes in `skills/code-review/gate-to-pull-request.md` that "Where the reason says that a verifying round reads the pass, a round reads the repair whatever the count gives", and `docs/running/the-agent-set.md` says the same. `skills/code-review/orchestration.md:386` says of the same repair: "A round reads that repair unless the core's row gives it to the inspector." The core's row gives a repair small by count to the inspector.

So for a repair small by count after a failed second judged clause, one text the orchestrator follows orders a round and the other orders none. An orchestrator that follows the second text sends a changed format back to the inspector with no round, which is the case row A6 of `frame/design.md` keeps a round for. The issue's second *Done when* item asks that the rule say which party reads the repair.

The first search prints this one sentence. The second also prints `skills/implement/before-the-preflight.md:110` and `skills/implement/merge-order.md:39`, which speak of a leftover's row and of a merge, and not of a withheld verdict's repair, so they stand. Both searches are samples.

```text
A round reads that repair where the reason says that a verifying round reads
the pass, and otherwise unless the core's row gives it to the inspector.
```

The sentence deserves an assertion beside those of `test_a_repair_of_tests_alone_is_read_with_no_round` in `tests/behaviour/test_the_inspector_inspects.py`, since no case reads it now.

```aicd
verdict: fixed f7465a547
answer: the round's paste-ready sentence is applied, and `test_a_repair_of_tests_alone_is_read_with_no_round` reads it, seen red against 49b6bb348. The evidence commands, run again at f307e62e9: `reads that repair` prints the fixed sentence, the case's assertion and `frame/design.md` *Scope* item 5, which names that sentence; `gives it to the inspector` outside `agentory/` prints the fixed sentence, the case's assertion, and `skills/implement/before-the-preflight.md:110` and `skills/implement/merge-order.md:39`, which speak of a leftover's row and of a merge and not of a withheld verdict's repair.
location: `skills/code-review/orchestration.md:386`, `tests/behaviour/test_the_inspector_inspects.py`
```

## Confirmations

What matched: the change does what the issue asks, findings 1 and 2 excepted. The three building texts send the builder to the class before it writes such a case (`skills/implement/SKILL.md:298`, `agents/crafter.md:109`, `skills/implement/fix-pass.md:142`), a failed first judged clause alone asks for no round (`agents/inspector.md:209`), and a later run re-runs touched claims (`agents/inspector.md:411`).

What matched: what worked before still works, finding 1 excepted. A pass whose second judged clause fails keeps its round in `agents/inspector.md` step 4, and a run after a round record still takes steps 2 and 4 whole. Read at `agents/inspector.md:196-222` and `agents/inspector.md:434-450`.

What matched: the tests protect the change, finding 1's assertion and finding 2's missing one excepted. Each new or changed case fails on the texts before the change, and three of the five breaks fail a case (`## Probes`).

The two breaks that survived open no finding. One takes "or the reason does" out of `skills/code-review/gate-to-pull-request.md:395`, and the sentence before it, which a case holds, states the same rule. The other adds words that make finding 1's overlap explicit, and its survival is part of that finding.

The two departures the crafter reports were weighed. Step 5's sentence on `## Notes` keeps what the text before the change gave, so no reader breaks on it. "Not the case's own" names the same class as "it does not own", and each of the three texts names the file that defines the class. Both are nits at the frame's sentences.

## Nits

| What differs | Location |
|---|---|
| H2 states two tables of a later run and leaves out `## Notes`, which step 5 of `agents/inspector.md` says holds this run's notes | `agentory/threads/1798189008-a-racing-case-is-caught-only-at-the-inspection/frame/design.md` *Data & interfaces* |
| *Scope* item 1 words the condition as "a window or a process it does not own", where `skills/implement/SKILL.md`, `skills/implement/fix-pass.md` and `docs/running/the-agent-set.md` say "a window or a process that is not the case's own"; the first row of *Rule changes* has the same difference | `agentory/threads/1798189008-a-racing-case-is-caught-only-at-the-inspection/frame/design.md` *Scope* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a building session opens the class before it writes such a case, on the kept owlery#1843 run | `gaps.md` `## Not verified`, row 1 | the orchestrator, before the preflight |
| Whether the inspector leaves untouched claims alone and asks for no round, on the kept owlery#1767 run | `gaps.md` `## Not verified`, row 2 | the orchestrator, before the preflight |

## Probes

| Command | Result |
|---|---|
| In the clone, `agents`, `docs` and `skills` as `31b482710` holds them: `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_the_inspector_inspects.py -q` | exit 1, 11 failed and 87 passed; the failures are the new and changed cases of the diff |
| `bin/agentic mutate skills/code-review/gate-to-pull-request.md`, "or the reason does" taken out, over the same two modules | survived, no case failed |
| The same command, "not counted, so a" turned to "counted, so a" | red |
| `bin/agentic mutate agents/inspector.md`, "each run where the records root stands" turned to "any other run where the records root stands", over the same two modules | red: a case asserts the words finding 1 is about |
| The same command, "one that stands on no audit among them" added after "A run after a block" | survived, no case failed |
| The same command, "takes steps 2 and 4 whole" turned to "takes step 4 whole" | red |
