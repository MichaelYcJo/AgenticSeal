# Inspection: 1798189007-a-frames-gap-passes-every-later-step

The tables are those of the audit at 926ff4938, the newest block's. `<module>` is `tests/text/test_a_case_the_frame_leaves_out_is_run.py`. Each command ran in a clone of the audited commit.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| Each new case was seen red against the texts before the change | `trail/phases/phase-1.md` *What this phase found* | `bin/agentic red --from 07031ecea --tests "bin/test <module> -q -p no:xdist" templates/records/sdd-design.md skills/implement/framing.md skills/implement/frame-reading.md skills/code-review/SKILL.md agents/proofer.md docs/running/the-agent-set.md` | holds: 7 failed with the old texts, exit 0 at HEAD |
| Three breaks of the template are red | the same section | the record's `bin/agentic mutate templates/records/sdd-design.md` command | holds: 3 mutants, 3 red |
| Three breaks of the review skill are red | the same section | the record's `bin/agentic mutate skills/code-review/SKILL.md` command | holds: 3 mutants, 3 red |
| The `Fast checks` command exited 0; its ruff half is the broad gate's | the same section | `bin/agentic layout --check tests`, then `bin/agentic rules --check` | holds: exit 0 each |
| The reason of the first verdict block below: no case fails with the change of round-1#1 taken out | the first verdict block, repaired by e3a56f9c5 | `bin/agentic red --from 243b6a9b4 --tests "bin/test <module> -q -p no:xdist" skills/code-review/SKILL.md` | settled: red, 1 failed and 6 passed with the old sentence, exit 0 at HEAD. The failing line names the string e3a56f9c5 pins |
| Both breaks of round-1#2 are red after the fix | `trail/rounds/round-1.md` finding 2, `trail/rounds/round-2.md` *Confirmations* | `bin/agentic mutate skills/code-review/SKILL.md` with the finding's two replacements, `--tests "bin/test <module> -q -p no:xdist -x"` | holds: 2 mutants, 2 red |
| The measurement: M1 to M5 raised at the first try, and M4 and M5 again on a frame with a table | `gaps.md` *Not verified*, first block, and the two comments of #2146 | the findings of the six kept round records read, no session run again | holds: each gap is a finding of its record |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Direction* 1: the frame lists each place it is narrower than the issue and each case it left out, with the issue's words, the input and what the tree does | `templates/records/sdd-design.md` *Cases left out*, `skills/implement/framing.md`, the rule opening **A case the issue's words cover is handled or listed as left out** | holds |
| *Direction* 2: the first round runs each listed input, and one that shows the harm is a finding whatever *Scope* says | `skills/code-review/SKILL.md`, the paragraph opening **A case the frame leaves out is run**, and `agents/proofer.md`, the paragraph opening **The implementer's account is a claim** | holds |
| *Done when* 1: such a case is visible without rereading the frame, and the round's text says what makes it a finding | `bin/agentic section templates/records/sdd-design.md '### Cases left out'`, which prints the table alone, and the same paragraph of `skills/code-review/SKILL.md` | holds |
| *Done when* 2: the changed proofer, spawned alone on the four kept builds and on owlery#1843, is read for the gaps it raises and for false ones | the two comments of #2146 and the kept records | holds: five of five gaps, and the one finding on owlery#1843 was reproduced by a run |

## Notes

No note.

```aicd
target: 552499b10d0b5fe33d1ef9c8e5d1c86ec12a5cac against release/next
confirms: round-1#2
Verdict: withheld reason: round-1#1, closed `fixed e25655489` by the fix pass, fails the first judged clause of `skills/implement/orchestration.md` *A small change*, since no case fails with its change to `skills/code-review/SKILL.md:131` taken out: with the sentence of 243b6a9b4 back, which reads *Scope* and the acceptance rows only where the frame has no table, `tests/text/test_a_case_the_frame_leaves_out_is_run.py` passes, because the strings it pins at lines 168 to 171 stand in both sentences; a verifying round reads the pass
```

```aicd
target: 926ff4938f8bdcc4fe0b01ad1087eb7a06788bea against release/next
Verdict: cleared
```
