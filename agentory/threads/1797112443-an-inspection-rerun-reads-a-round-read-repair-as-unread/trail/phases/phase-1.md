# Phase 1: 1797112443-an-inspection-rerun-reads-a-round-read-repair-as-unread

## What this phase found

The frame held as written, and no correction row stands. No departure from it, no gap of it filled, and no `chosen` row or handover kept differently.

The two `left to the build` rows of `frame/plan.md` *Alternatives considered*. The words of H1's sentences: the rule's closing paragraph gains the sentence opening "So does the run after a block where a commit the first command lists touches a path under", and the list's opening sentence gains "except where the closing paragraph below has the run audit as a first run does". The case pins both. Grounds: no other person, program or phase reads either wording (`frame/plan.md` row). Further places that state or cite the rule beyond G6's: a search of `agents/`, `skills/` and `docs/` for "re-run audits what came after" found no place beyond those G6 names. The search is a sample (contract rule 12).

The case is `tests/behaviour/test_the_inspector_inspects.py` *TestDefinition* `test_a_run_after_a_round_read_repair_audits_as_a_first_run_does`, added after the case of #1925's reading of a run after a verdict, its group. It pins condition, consequence and the failure case of the listing, so A1, A2 and A4. It pins no row of A3: the cases that pin the rule today stand unchanged and pass.

Seen red against `agents/inspector.md` at `5f6a980a7`:

```
agentic red --from 5f6a980a7 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k a_run_after_a_round_read_repair" agents/inspector.md
agentic red: red (exit 1 with the paths as 5f6a980a7 holds them, exit 0 at HEAD 71ad4a05a; 0 of 1 paths did not stand at 5f6a980a7, and 0 files of HEAD's were taken out; 0.6s)
```

The failing line read the first fact, the condition, as missing from the old rule, which is the guard the case names.

No unit adds behaviour that a program runs: the change is text of a definition and its case, so `agentic mutate` has no unit to break. The case's red is the `agentic red` run above.

Commit `71ad4a05a` carries the message `wip` and no trailers: the builder committed before the message was written. The branch is never rewritten, so the commit stands and is named in the hand-back.

The first wording of the rule named `chain_check.py --inspecting` and failed `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`, which refuses the script named without its path, and a line over 88 columns failed `tests/behaviour/test_docs_line_wrap.py`. The rule now says "the check step 4 runs", and the case pins that wording.

Suite commands, run at the phase's close: `bin/test tests/behaviour/test_the_inspector_inspects.py -q` passed, and `bin/test tests/text tests/behaviour -q` ended `1228 passed, 23 skipped`. The `agentic red` run above was run again after the rewording, on the committed change.
