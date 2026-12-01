# Review round 2: 1796092202-a-fix-pass-covers-the-class

```iadd
target: 17734cb8, fixes 0338f818..17734cb8
```

This is a verifying round. Its target is the range after round 1's target. That range holds the commit of round 1's record (`9a44c104`), the framer's fold of both findings (`3e1ecb35`), the fix pass (`b72bcec5`) and the close blocks (`17734cb8`). The code this round reviewed is the diff of `3e1ecb35` and `b72bcec5`: `frame/design.md`, `frame/plan.md`, `changelog.md`, `skills/implement/fix-pass.md` and `tests/text/test_review_axes.py`. It also checked that `17734cb8` appended only the two close blocks to `round-1.md` (`git diff 9a44c104 17734cb8 -- trail/rounds/` adds 12 lines and removes none, executed). The work item's records were read whole at `17734cb8`: `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `pr.md`, both phase records and `round-1.md`.

Carried from round 1, not re-established: where the reader, the check and the four texts stand, and the coordinates its two findings name. Every verdict below was reached in this round.

## Findings

No finding.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `frame/design.md:105-109` adds the `change` round 1 asked for, as the third `change` of `## Rule changes`. Its `from` is word for word the sentence at `docs/forms/the-round-record.md:67-71` once the line breaks are folded, and its `to` scopes the three relations to an earlier finding's close (read). Once settled, the section's first `add` gives a `recurs:` line that names an earlier finding and answers no close, which no longer contradicts the sentence. G12 (`frame/design.md:34`) says where the third `from` stands. `git grep -n -F 'three relations' 17734cb8 -- docs/forms/the-round-record.md` prints `docs/forms/the-round-record.md:68`, as the close's `answer:` says (executed). The close's `location:` names `frame/design.md`, which `3e1ecb35` touches. The fix replaced no mechanism, is of no race, ran no mutation, and its finding holds no `recurs:` line, so it owed none of the lists *A fix covers the class, not the coordinate* asks of an `answer:`. `chain_check.py --worktree` printed no notice on the frame after the fold (executed, see `## Probes`).

```iadd
confirms: round-1#2
```
What holds: the third paragraph of `skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*, at `skills/implement/fix-pass.md:133-150`, now gives the case round 1 found without a route. Where the fix pass can neither turn a mutant red nor show it equivalent, it writes no close block, the finding stays open, and the hand-back and a row of `gaps.md` `## Not done` name the mutant, the cases tried and why none turns it red (read). That agrees with `skills/implement/fix-pass.md:220-221`, the sentence round 1 cited at lines 213-214 before the paragraph grew, which sends unfinished work to `## Not done`, and with contract rule 12's "not done". The ban now reaches handing a mutant on as a follow-up, and no longer reaches disclosing it.

*Scope* item 5 (`frame/design.md:44`) and D17 (`frame/plan.md:45-46`) state the same rule, and the fix pass built that text. `changelog.md:3` was corrected from "is never handed on" to the folded rule. The `### Process changes` row keeps the lead's words, which still hold. `skills/code-review/SKILL.md:258`, "a surviving mutant handed on", still reads as a deferral, as the `answer:` says.

The re-pinned case `test_the_fix_pass_owes_the_class_in_one_section_of_four_rules` passed. `agentic mutate` with each of its three new pins removed from the paragraph turned all three mutants red (executed). The multi-mutant call prints no failing line. But each mutant changes only the words of one pin, and no other assertion of the case reads those words, so each red is that pin's (read). The close's `location:` names `skills/implement/fix-pass.md`, which `b72bcec5` touches. The fix replaced no mechanism, is of no race, and changed no unit that adds behaviour, and its finding holds no `recurs:` line, so it owed none of the lists either.

What matched: the paragraph's lead, **A mutant that survives in a fix pass is closed before the hand-back.**, still states the duty, and the new sentences give the route where the duty cannot be met. That is the shape *A fix that needs a unit the frame does not name waits for the fold* already has (`skills/implement/fix-pass.md:52-91`), so the lead and the body do not contradict (read).

What matched: the paragraph bans handing a mutant on "as a follow-up for a later pass", and then has the orchestrator send the open finding "to another fix pass". These are two different acts. The first is the fix pass deferring a mutant while it closes the finding, which D17's rejected row names. The second is the orchestrator's act on an open finding. The paragraph calls the disclosure "work not done ... and no follow-up", so a pass that follows it does what *Scope* item 5 says. The wording of that ban is round 1's own paste-ready text, and it is no finding, since an agent following it acts rightly (read).

What matched: the sentence on what the orchestrator does next stands in a file the orchestrator opens only for its own pass. Its own file (`skills/code-review/orchestration.md`) already reads an open finding through *The run*'s homes and refuses to end a run on a record that holds one, so nothing the orchestrator does depends on this sentence (read). `docs/running/the-run.md:24` holds the homes the citation names, and the citation resolves in `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, which passed (executed).

What matched: the judgment row the orchestrator added at `frame/plan.md:97` cites `skills/code-review/orchestration.md` *A round's findings go where their `kind:` line sends them, before the fix pass*, whose lead stands at `skills/code-review/orchestration.md:68` (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| S11, the proofer's half of #1724's first *Done when* item, including whether any case of the eval suite holds a finding in a function an earlier round named (round 1's `## Not judged` row) | `gaps.md:9`, `frame/design.md:80` | the orchestrator, by the eval run it has started |
| The broad gate, the `tests/text tests/behaviour` run and the narrow set the close of `round-1#2` reports, which this round read and did not run (contract rule 2) | `gaps.md:7` | the orchestrator, once the rounds settle |
| The Linux and Windows legs | `gaps.md:8` | the orchestrator, by the `tests` workflow on the pull request |

This round leaves nothing open. What comes due is the orchestrator's runs on the real path, S11's eval run among them, and then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives them, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_review_axes.py tests/behaviour/test_a_cited_section_stands_in_its_file.py -q`, in a `git clone --no-local` of the worktree at `17734cb8` | 81 passed, 1 warning |
| `bin/agentic mutate skills/implement/fix-pass.md` with three `--replace` pairs, each taking one new pin's words out of the mutant paragraph, `--tests "bin/test tests/text/test_review_axes.py -q -p no:xdist -x -k test_the_fix_pass_owes_the_class_in_one_section_of_four_rules"`, in the clone | baseline passed; 3 mutants, 3 red, 0 SURVIVED |
| `git grep -n -F 'three relations' 17734cb8 -- docs/forms/the-round-record.md` | `docs/forms/the-round-record.md:68` |
| `python3 skills/code-review/scripts/chain_check.py --baseline 2c37fcda --root <the branch worktree> --worktree`, after this record | exit 0; no notice and no refusal of a round record; it named only the gate record and the inspection, which come later |
