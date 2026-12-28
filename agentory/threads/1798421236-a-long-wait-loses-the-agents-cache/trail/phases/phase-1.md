# Phase 1: 1798421236-a-long-wait-loses-the-agents-cache

## What this phase found

The frame held where the build read it, with one statement that HEAD does not bear out as worded. `frame/design.md` *Rule changes*, first row, says a changed lifetime changes the number in contract rule 25 and nothing else. The rule holds more than one figure (the five minutes, the bound, the `timeout` and the factor of 25), so the grounds say a changed lifetime changes contract rule 25 and no other rule. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

Gaps filled:

- The grounds name Claude Code's build 2.1.358, which `tests/behaviour/test_release_hygiene.py` refuses as a version at or above the running one. The build added its row to `VERSIONS_OF_ANOTHER_PRODUCT`. The inspector and the proofer read it.
- Rule 25 (d) cites the waiting paragraph with "that opens" and not "opening", since `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused the run it shared with `skills/code-review/gate-record.md`. The same readers read it.

Choices from the `left to the build` rows of `frame/plan.md`:

- The wording of H1, H2 and *Scope* items 1, 3 and 4 is as the diff holds it.
- What rule 25 says of a command Claude Code moved to the background at its timeout: nothing beyond the bound, which holds for any wait. The proofer reads it.
- A further statement of R1, R2 or R3 that the frame's searches did not print: the searches below found none that states the old fact.

`seen red`: the new cases failed with the contract, the verify skill and the orchestration file as the frame's commit holds them.

```
agentic red --from ad544bae6 --tests "bin/test tests/text/test_an_agents_wait_is_bounded.py -q" skills/agent-contract/SKILL.md skills/verify/SKILL.md skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as ad544bae6 holds them, exit 0 at HEAD 1ace48fe1; 0 of 3 paths did not stand at ad544bae6, and 0 files of HEAD's were taken out; 4.0s)
```

The seam the change touches is the gate record's citation of rule 25, which `tests/behaviour/test_the_inspector_inspects.py` (`test_step_5_reads_the_gate_record_and_runs_nothing`) holds after its pinned words changed. The break was caught (`red: the cases failed against the mutation (exit 2)`).

```
agentic mutate skills/code-review/gate-record.md --replace "contract rule 25's bound" "a bound of its own" --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q"
1 failed, 52 passed in 0.85s
```

Phase set: `bin/test tests/text tests/behaviour -q` and the `Fast checks` command, both under the plan row's *Verified by* cell.

Account of the search for each fact the build changed.

```
git grep -n -P '600,?000(?! documents)|(?<![\d,:|])540(?![\d|,:])|harness lets one call run|gives the bound and' -- agents skills docs/running hooks tests/text tests/behaviour tests/hooks
git grep -n -E '(in|is|as) one message' -- agents skills docs/running tests
git grep -n -E 'The (crafter|proofer|framer|inspector) (opens two sections|is sent)|crafter and the inspector do not open' -- . ':!agentory/threads'
git grep -n -E 'opens the sections this file names' -- agents skills
git grep -n -E 'resume[sd]?[^.]*cache|cache[^.]*resume[sd]?' -- agents skills docs/running tests/text
git grep -n -E '(contract )?rules? (1 to|up to) [0-9]+' -- agents skills docs templates tests
git grep -n -E 'rules 1 (to|through) 2[0-9]|highest.*2[0-9]|ten minutes|10 minutes|600 ?000 ms' -- agents skills docs/running hooks templates README.md README.ko.md CONTRIBUTING.md tests/text
```

- `docs/running/the-run.md` *The handoff*, "ten minutes": it states how long print mode waits after a turn ends, and the session's wait.
- `tests/text/test_the_rules_have_one_owner.py`, the comment on the context a resume carries: it states the grounds of another rule and no cache lifetime.

Cases that drive another program: none in `tests/text/test_an_agents_wait_is_bounded.py`, `tests/text/test_broad_gate_rule.py`, `tests/behaviour/test_the_inspector_inspects.py` and `tests/behaviour/test_release_hygiene.py`, which read text of the tree.
