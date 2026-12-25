# Inspection: 1798189008-a-racing-case-is-caught-only-at-the-inspection

## Claims re-run

`<cases>` is `bin/test tests/text/test_a_moved_rule_leaves_its_definition.py tests/behaviour/test_the_inspector_inspects.py -q`. Each run was in a clone at the audited commit, whose `git status --porcelain` was empty before the first run and after the last.

| Claim | Source | Command | Result |
|---|---|---|---|
| The new and changed cases fail on the texts before the change | `trail/phases/phase-1.md` `## What this phase found` | `bin/agentic red --from 6b2388334 --tests "<cases>"` over the nine changed files of `agents/`, `docs/` and `skills/` | holds: 11 failed and 87 passed with the old texts, exit 0 at HEAD; the 11 are the new and changed cases |
| The cases of both fixes of round 1 fail on the texts before the fixes | `trail/rounds/round-1.md`, the `answer:` of findings 1 and 2 | `bin/agentic red --from 49b6bb348 --tests "<cases>" agents/inspector.md skills/code-review/orchestration.md` | holds: `test_a_run_after_a_round_read_repair_reruns_the_touched_claims_alone` and `test_a_repair_of_tests_alone_is_read_with_no_round` failed, exit 0 at HEAD |
| "Any other run after a block" turned to "A run after a block" is caught | `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate` on `agents/inspector.md` with `<cases>` | holds: red |
| "and any other run where" turned to "and each run where" is caught | `trail/rounds/round-2.md` `## Probes` | the same command | holds: red |
| "takes steps 2 and 4 whole" turned to "takes step 4 whole" is caught | `trail/rounds/round-1.md` `## Probes` | the same command | holds: red |
| The sentence on a repair's reader in `skills/code-review/orchestration.md`, broken, is caught | `trail/rounds/round-2.md` `## Probes` | `bin/agentic mutate` on `skills/code-review/orchestration.md` with `<cases>` | holds: red, in `test_a_repair_of_tests_alone_is_read_with_no_round` |
| "not counted, so a" turned to "counted, so a" is caught, and "or the reason does" taken out survives | `trail/rounds/round-1.md` `## Probes` | `bin/agentic mutate` on `skills/code-review/gate-to-pull-request.md` with `<cases>` | holds: the first red, the second survived; the sentence before the second states the same rule and is held by a case |
| The building session's archive case waits for the pane's output before it archives | `gaps.md` `## Not verified`, row 1 | `git diff bb77e46d HEAD -- apps/desktop/test/daemon-work-items-archive-panes.test.ts` in the repository that run left | holds: the case attaches and waits for the printed line before it archives. The session was not run again, and the order of its reads, the 21 seconds, was not checked in its transcript |
| The later inspection on the kept owlery#1767 run confirmed both closes and withheld for `no broad run at HEAD` alone | `gaps.md` `## Not verified`, row 2 | read the `result` that run's session returned | holds for the verdict, its one reason and both closes. The session was not run again, and the number of mutation claims it took was not checked in its transcript |
| Each row of `## Removes` is gone | `frame/design.md` `## Removes` | `git grep -n -E 'says a verifying round\|It runs steps 2 to 4 whole\|whose coordinates those commits' -- ':!agentory/threads'` and `git grep -n -E 'reads the pass\|reads that repair\|audits? as a first run' -- ':!agentory/threads' ':!tests'` | holds: what they print of a verifying round after a verdict speaks of a failed second judged clause or a reason that asks for a round, and the rest speaks of a whole audit after no audit, of a round the check on the records owes, or of a run with no verdict block. No sentence states a removed rule. Both are samples |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Done when* 1: the building party reads the class before it writes such a case | `skills/implement/SKILL.md:298`, `agents/crafter.md:109`, `skills/implement/fix-pass.md:142`, `skills/code-review/when-a-case-acts.md:8` | holds: each of the three building texts sends the builder there before it writes or changes such a case, and the session that builds is named |
| *Done when* 2, first half: a repair of tests alone no longer re-runs claims that nothing touched | `agents/inspector.md` *The inspection covers HEAD, and a re-run audits what came after* | holds: a later run takes the touched claims in place of step 3's sample, also after a round record and in local mode. A run after a block that stands on no audit still audits whole |
| *Done when* 2, second half: the rule says which party reads the repair | `skills/code-review/gate-to-pull-request.md:390`, `skills/code-review/orchestration.md:386`, `docs/running/the-agent-set.md:272`, `agents/inspector.md:209` | holds: the inspector's next run reads it, and a round only where the reason asks for one, which a failed first judged clause alone no longer does |
| Direction 1: one sentence in each of the three building texts | the same coordinates as *Done when* 1 | holds |
| Direction 2: the inspector reads such a repair with no round, or the run after a round takes only touched claims | the same coordinates as *Done when* 2 | holds: the change does both |
| The release note against HEAD and the issue | `changelog.md` | holds: each bullet and each process row matches the rule texts and the issue |

## Notes

No note.

```aicd
target: 47e8f62a70e37e5f27f7ac7328d3e54b7cbdc8a9 against 6b23883346cafd12c7cfebb07018bb91f24bb7ae
Verdict: cleared
```
