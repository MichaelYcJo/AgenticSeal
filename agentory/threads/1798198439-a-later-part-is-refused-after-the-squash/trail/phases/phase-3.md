# Phase 3: 1798198439-a-later-part-is-refused-after-the-squash

## What this phase found

**The frame holds.** Each of H4's statements agrees with `skills/code-review/scripts/chain_check.py#records`, `lib/earlier_part.py` and `skills/verify/scripts/gate_records.py`, once two of them are bounded as below.

**Gap: H4 item 4 does not name the merge of the base.** `chain_check.py#merge_owing` owes a round for a merge of the base that changed a path outside the records, or that cannot be read, whatever the count, and a later part cut before the earlier merge holds such a merge by item 1. `skills/implement/merged-in-parts.md` states it in item 4. The orchestrator of a later part reads it, and the next round reads the sentence.

**Gap: H4 says nothing of an earlier part that merged by a merge commit.** The later branch then descends from the earlier commits and no record is held. The method file says which of its items apply then: 1, 4 and 6.

**Choices taken from `left to the build` rows.** The words of the method file, its name for a held close ("a close that stands by the base's record"), and the `check:` line at its end, which names `tests/text/test_a_work_item_merged_in_parts_has_a_method.py`. A comment of phase 1 in `tests/skills/test_chain_check.py` stated a count of cases and was rewritten.

Each case was seen red with its sentence taken out: one mutant for each statement of the method file, and one for the sentence of `skills/implement/orchestration.md`.

```
bin/agentic mutate skills/implement/merged-in-parts.md --replace 'Cut the later branch from the base after the earlier part merged.' '' --replace "The earlier rounds' closes stand by the record the base holds" '' --replace 'Leave each round record and each closed row of `gaps.md` that the base holds as' '' --replace 'The later part owes what commits after a last round owe on one branch' '' --replace 'hold no commit an earlier close names, so such a fix is read in the tree at HEAD.' '' --replace 'The later part takes a gate run, or the check `Test runner` names, and an' '' --replace 'Until the later part has its own inspection, `agentic path` draws no step to' '' --tests "bin/test tests/text/test_a_work_item_merged_in_parts_has_a_method.py -x -q -p no:xdist"
agentic mutate: 7 mutants, 7 red, 0 SURVIVED, 0 with no verdict (1.4s)
```

```
bin/agentic mutate skills/implement/orchestration.md --replace '`skills/implement/merged-in-parts.md` before the first commit of the later' '' --tests "bin/test tests/text/test_a_work_item_merged_in_parts_has_a_method.py -x -q -p no:xdist"
1 failed, 7 passed in 0.03s
```

The phase's set, at the last commit of code and tests.

```
bin/test tests/text tests/behaviour -q
2481 passed, 31 skipped, 1 warning in 10.20s
bin/test tests/skills/test_chain_check.py -q
343 passed in 14.16s
```

`uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check` exited 0 at the same commit.

**The account of the search**, over the work item's commits. The facts: a `fixed` commit and the last `target:` had to be on the branch (R1), so did a closed row's run (R2), the lists of files cut for the step that opens them, and how a work item merged in parts goes on.

```
git grep -n -e 'descends from' -e 'does not descend' -e 'only while the branch' -e 'only as HEAD or an ancestor' -e 'fixed. commit is on the branch' -- skills docs agents templates lib tests CONTRIBUTING.md ':!docs/experiments'
git grep -n -e 'descends from' -e 'does not descend' -e 'lib/closed_row.py' -- docs/running skills/implement/SKILL.md skills/verify templates tests/skills/test_gate_records.py
git grep -l -e 'multi-repository\.md' -e 'merged-in-parts'
git grep -n -i -e 'merged in parts' -e 'later part' -e 'earlier part' -e 'two pull requests' -e 'second pull request' -- skills docs agents templates README.md CONTRIBUTING.md ':!docs/experiments'
```

- `skills/code-review/scripts/chain_check.py`, the sentence of `follows_reason` for an `off` answer: it is said where no shared commit's record holds the commit.
- `lib/earlier_part.py` and `skills/implement/merged-in-parts.md`: they state the new fact.
- `docs/layout/the-pact.md` and `tests/behaviour/test_a_signer_declares_its_pact.py`: they name `multi-repository.md` for the pact, and neither is a list of cut files.
- `skills/code-review/gate-to-pull-request.md` and `skills/verify/scripts/broad_gate.py`, "no later party's commit": another subject.
