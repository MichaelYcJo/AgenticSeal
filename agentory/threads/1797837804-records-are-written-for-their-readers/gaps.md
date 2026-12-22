# Closing memo: 1797837804-records-are-written-for-their-readers

## Not verified

```aicd
unverified: 1
item: The broad gate (the repository-wide suite and lint) was not run in this phase; the phase ran the files it touches and their neighbours
answerer: the broad run: the orchestrator's broad run, or the check Test runner names on the pull request's head
state: closed
closure: settle, answered: the `broad gate` check of #2087 at `183089911` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

```aicd
unverified: 2
item: The settle's procedure, as step 4 and step 5 of skills/settle/SKILL.md now state them, was read by cases in the tree and not run by a settling session over a release
answerer: a later act, phase 2: the settle after the release that carries this work applies the procedure first, and the settling session takes it at the owner's command
state: closed
closure: settle, answered: the settle of 0.63.1 to 0.68.0 on branch chore/settle-0.68.0 takes steps 4 and 5 of `skills/settle/SKILL.md` as they now stand, over the 26 work items v0.68.0 released, and its pull request body names each group's decision
```

```aicd
unverified: 3
item: The issue's Done when 2, that records written under the new frame are read at lower cost, was not measured; a later act applies the promise first
answerer: a later act, phase 3: the owner's measurement of the first work items framed after the release that carries this work
state: closed
closure: settle, re-homed to #2106
```

## Not done

Nothing within reach was left untaken. `skills/settle/scripts/rule_changes.py` and the check arms of `chain_check.py`, `gate_records.py` and `rules.py` that read a design's `## Rule changes` went in phase 3, and `changelog.md` is written in that phase.
