# Implementation Plan: the inspector's definition names as reads the four kinds of defect only it caught, and drops what the gate and the preflight now answer (#2043)

## Technical context

The tree as read at `bda8bc688`.

The work builds on these files, and each assumption about one is a row of
`frame/design.md` *Grounding*:

- `agents/inspector.md` *Order of work* and *Rules*, whose steps other
  files cite by number (G3, G9).
- `skills/code-review/when-a-case-acts.md`, which names the step of each
  party that opens it (G10).
- `skills/verify/scripts/gate_records.py`, which runs alone with a base and
  a root, writes nothing, and names each work item it read (G5, G8).
- `skills/implement/orchestration.md` *A small change*, whose first judged
  clause is the read of A2 (G2).
- `docs/running/the-broad-gate.md` *What the gate runs* and
  `docs/running/what-a-script-gates.md` *The checks*, which state who runs
  the arm (G10).
- `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/`,
  whose `kinds.tsv` names the nine grounds (G2).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| **P1. Each read is written where the inspector already reads its claim or its record: inside a step, inside a rule, or as a new paragraph of *Rules*. The steps keep their numbers and leads (`frame/design.md` H2)** | The definition grows by the sentences of A1, A4, A6 to A12, and each spawn of the inspector pays for them | chosen. A2, A3 and A5 stand at the commit read, and the issue's first *Asked* item leaves a read a step already asks for. The files G9 lists cite the steps by number. H1 and H3 fix the step of A4 and of A9, which other files name |
| P2. A new section lists the four kinds once, and the steps cite it | The section states A2, A3 and A5 a second time, or their sentences move into it and the citations G9 lists point at steps that no longer hold them | rejected |
| P3. The definition is cut by step: step 4's reads of the rows of `gaps.md` move to a supporting file the step opens. This replaces the one file that holds the order of work | The inspector opens the supporting file in each audit, so no spawn reads less, and one more file is cited | rejected. The premise that keeps the one file is checked: `skills/implement/SKILL.md` *3. The SDD file set* has `gaps.md` written when the first phase closes, so an audit of a built work item reads those rows. The issue asks for the reads and the dead text, not for a cut |
| **P4. The inspector runs the records arm itself, once in each run that writes a verdict block, and compares by reading no fact the arm read (H1, A9 to A11)** | A wrong refusal of the arm withholds an inspection where before it refused a preflight. The definition gains a command | chosen. A script reads these facts exactly (G5), the run takes under a second (G8), and it holds them at the audited commit whatever ran before the spawn (G7) |
| P5. The definition says the gate's arm read these facts, and the inspector runs nothing | A repair of the records after the gate's run reaches the inspector with no run of the arm before it (G7), so a `to` rewritten in place that the document does not hold is read by no party before the merge | rejected |
| P6. The orchestrator runs the preflight before each spawn of the inspector, and the definition says so | The preflight writes nothing, so the inspector cannot read that it ran, and a fact it is told in prose is no evidence (contract rule 5) | rejected for this work. `frame/design.md` *Scope*, *Out* item 4 leaves it to another issue: it would refuse such a fault before an inspection is spent, beside P4 and not in its place |
| P7. The inspector runs the arm only where step 5 finds paths of the work item following the gate's commit | The condition is reasoned from the gate's record, and a run block a gate of an earlier release wrote says nothing of an arm that gate did not have | rejected. It saves the run of G8 and adds a condition to misjudge |
| P8. Nothing is said of the arm: the gate refuses the faults, so none reaches a first audit | The inspector still derives by reading what a script answers, on each audit, and the issue's second *Asked* item is unmet for the facts no sentence states (G5) | rejected |
| **P9. A4 reads a case for when it acts only where the audit runs it for a claim of step 3's sample and the diff adds or changes it** | A racing case the audit does not run is not read by the inspector, and is the round's at step 4 of `agents/proofer.md` *Order of work* and the broad run's | chosen. The reading's ground was a phase's case the sample held (G2), and the inspector has the case open when it runs it |
| P10. A4 reads each case the diff adds or changes | It repeats, on each audit, the reading each round makes of the same diff. In a repository whose cases drive a built application that is most of the diff's cases | rejected |
| P11. The inspector runs each such case twice, as it did for the ground of G2 | A pass at full speed shows nothing of this class, as `skills/code-review/when-a-case-acts.md` states, and each run is paid twice | rejected |
| **P12. A6 reads `git status --porcelain` in the inspector's own clones, and a path git ignores is not read** | A case that writes into an ignored directory of the tree is not seen | chosen. The clone holds the audit's writes alone (G14). A repository ignores what its tools write on each run, and the reading's ground was an untracked path |
| P13. A6 lists ignored paths too, or reads the tree under audit | With `--ignored` each runner's cache is a line to judge on each audit. In the tree under audit the gate beside the spawn writes while the inspector reads (G14) | rejected |
| **P14. The read of shipped text is A7 and A8: a sentence that still states what a `## Removes` row or a removal of the changelog removes, and a `to` of `## Rule changes` against the code** | A sentence the diff adds to a shipped document outside `## Rule changes` and `changelog.md`, and that the code contradicts, is the round's alone | chosen. Both grounds of the reading came from these two reads (G2). A read of each sentence the diff adds repeats the round's target, with no ground behind it |
| **P15. A1 states the re-run of a mutation claim by what it does, and names no command for the break** | An inspector that breaks by hand may leave its clone edited; A6's listing is taken after it restores | chosen. Naming `agentic mutate` adds a runner to its row of `docs/running/what-a-script-gates.md` *The checks*, and an edit in the inspector's own clone reaches no other party |
| **P16. The sentence of G5 keeps the part the arm decides nothing on (A12)** | The definition keeps a sentence for a fault the reading holds one ground of | chosen. That ground is the record the arm passes (G6), and what a cell in a spelling no form gives meant is the reading agent's judgment, by `skills/core/SKILL.md` *The rule a mechanism is kept against* |
| P17. The sentence goes whole, as *Scope*, *Out* item 1 of `agentory/threads/1797694830-preflight-refuses-record-faults/frame/design.md` names it | A `crafter` route's phase with a Status cell of another shape and no phase record clears. That design's later correction row found the arm passes the record | rejected |
| P18. The sentence stays as it reads | It states as the inspector's read a fact the arm refuses, which the issue's second *Asked* item removes | rejected |
| **P19. No sentence on the gate is removed** | The pull request removes less than the issue's title suggests | chosen. `frame/design.md` G4 names the input that reaches each. Cutting step 4's sentence on the broad run's row to a citation of step 5 would narrow a case of `tests/behaviour/test_the_inspector_inspects.py` for a clause round 1 of #2041 wrote |
| **P20. The definition's size before and after stands in `changelog.md`, taken by the builder when it writes the fragment (H5)** | A fix pass that changes the definition leaves the count stale unless it takes it again | chosen. `agentic pr-body` copies the fragment whole above the fold, and the inspector reads `changelog.md` against HEAD, so a stale count is a claim a command answers. *Operational impact* cannot hold it: the frame is written before the count after exists. `pr.md` alone cannot: it quotes records, and no party reads it |
| **P21. One phase** | One commit range holds the reads and the arm's run | chosen. Both parts rewrite steps 3 and 4 of one file, so a second phase would stand on the first's sentences by spelling |
| P22. A behaviour case under `evals/behaviour/inspector/` for a case that writes into the tree | Each run of the eval set pays for it, and no reading yet says the text alone fails to produce the read | rejected |
| The wording of each sentence the work writes; whether the sentences of A1 and A6 stand inside step 3 or as a paragraph of *Rules*, within H2; the names of the cases of *Scope* item 6 | The cases pin the sentences the build writes, and the inspector reads its own definition | left to the build: no other person, program or later phase reads the wording or the place beyond what H1 to H5 and `## Rule changes` fix |
| Which table of `inspection.md` holds the row of each new read | `docs/forms/the-inspection.md` *The inspection* gives each act a row of one of the two tables, and people read the tables | left to the build: no script reads a row of those tables, so no reader breaks on either table |
| Each further place outside the policy root that states, cites or pins what the work changes, beyond those `frame/design.md` G9, G10 and *Scope* items 3, 5 and 6 name | The searches of G9 and G10 are samples, so a place in other words can stand | left to the build: the proofer reads what the build changed in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The inspector's definition states each of the four kinds of defect only the inspector caught as a read with its result, has the inspector take from the records arm's exit code the facts that script reads, and keeps the read of a Status cell the arm decides nothing on. *Scope* items 1 to 7; both operations of `## Rule changes`; H1 to H5 | `bin/test tests/text tests/behaviour -q`; `bin/test tests/skills/test_gate_records.py -q`; the `Fast checks` key's command. For the issue's first *Done when* item, the cases of *Scope* item 6 that read `agents/inspector.md` in the tree, one for each of the four kinds. For H1, the command typed as the definition gives it, in the branch's tree, read for its exit code and for the line naming this work item's directory. For the issue's second *Done when* item, before the preflight, on a copy of the work item's directory under `<scratchpad>/<work-item-id>/` that holds a row for the title's prefix and a placeholder `pr.md` (`frame/design.md` G15): `agentic pr-body <copy> --body <scratchpad>/<work-item-id>/pr-body.md --base <base>` exits 0, and the body it writes holds the sentence of H5 above the first `<details>` | 880d6fca8 |

## Overlap with the release

Read on 2026-12-20: issues #2041 and #2042 with `gh issue view`, and their
pull requests #2045 and #2046 with `gh pr view`, each merged into the
release branch before this branch was cut from it (`frame/design.md` G13).
Neither is an open work item, so none meets this work.

## Operational impact

No migration, no new environment variable and no new dependency. This pull
request does not carry the release's version move.

**The definition's size.** Each spawn of the inspector preloads
`agents/inspector.md`. The work adds reads and removes one clause, so the
file may grow, and `changelog.md` gives its words and bytes before and
after. `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps a
change that grows where what it adds serves a reader.

**The failure direction.** The change makes the inspector withhold more, in
five places: a mutation claim whose cases pass under the break, a phase's
case that acts before its state, a path a case left in the inspector's
clone, a sentence that still states a removed rule, and a line the records
arm refuses. A wrong withhold costs one repair and one more inspection. So
the reads of a case are bound to the cases the diff adds or changes, the
listing is read in the inspector's own clones alone, and the arm's silence
on a work item gives no reason. The change allows more in one place: a
fact the arm passes is compared by no reading, and the arm compares an
operation with its document as the settle's dry run does, which is the
reader that acts on it.

**A work item in flight.** A work item whose gate ran under an earlier
release meets the arm at this inspector's run. A design whose build wrote
none of its `## Rule changes` operations into the policy root is withheld
until the build writes them, which is the rule of
`skills/implement/SKILL.md` *Document layout*.

**The prompt budget.** The change puts no question in front of a person. A
`withheld` verdict goes to the orchestrator, as before.

**Platforms.** The arm reads files and git's output, and the listing is a
git command; neither inspects a process. The build runs both on the
builder's machine, and the pull request's checks run the cases on Linux and
Windows. No inspector is run on Windows for this work.

**What is read.** The arm reads the forms its row of
`docs/running/what-a-script-gates.md` *The checks* names, and decides
nothing on a Status cell that is neither empty, seven to forty lowercase
hexadecimal characters and nothing else, nor `deferred #N`: the inspector
judges that cell at
`agents/inspector.md` *Order of work* step 4. `git status --porcelain`
prints one line a path, and whose path a line is stays the inspector's
judgment.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-20 | What did the reading of the frame against the issue propose? 0 proposals: 0 agreed, 0 agreed with a change, 0 rejected. | The frame read is the framer's hand-back over `bda8bc688`. Its run of the records arm by the inspector (P4) goes past the issue's words; the orchestrator weighed it against its own step for a repair of the records after a withheld verdict, `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, which runs `agentic pr-body --records` and no preflight before the next spawn, and against `.github/workflows/`, where no check runs `gate_records.py`, and found G7 holds: without P4 no party reads the arm's facts on such a repair before the merge. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Data & interfaces*, H1, and A9, which give the inspector's run of the records arm to each run that writes a verdict block while the definition stood it in step 4 alone. A run after an earlier verdict block reads the rule *The inspection covers HEAD, and a re-run audits what came after* in place of steps 3 and 4, so that rule's list now runs the arm once at HEAD as step 4 does. | Round 1, finding 1: a repair of the records alone after a withheld verdict reaches the inspector with no preflight, the case G7 grounds P4 on, and the re-run rule named no run of the arm. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *Data & interfaces*, H1, and A10, that any exit other than 0 makes each printed line a `withheld` reason. The arm prints a line naming each work item it read without refusal beside the lines of another work item's refusal, so a line that names a work item's directory as read is no reason, and the definition states the exception. | Round 1, finding 3, read in `skills/verify/scripts/gate_records.py` `main`, which prints `READ` for each work item it read clean before it prints the refusals. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which frame statement this corrects: `frame/design.md` *User scenarios & acceptance*, A12, and `frame/plan.md` *Operational impact*, **What is read.**, which gave the arm a Status cell that is "a commit alone". The arm reads one shape as a commit, seven to forty lowercase hexadecimal characters and nothing else (`skills/code-review/scripts/run_path.py#COMMIT_CELL`); a commit in backticks or in upper case is no commit there, so the inspector keeps the read of every other shape, and *Operational impact* states it in place. | Round 1, finding 2, whose probe ran the arm over cells `` `abc1234d` `` and `ABC1234D` and saw nothing refused; six Status cells in backticks stand in this repository's plan history. | `skills/implement/decisions-after-the-frame.md` *Orchestrator: a decision made after the frame is committed* |
| 2026-12-20 | Which prefix the pull request's title takes: `feat:`. | The inspector meets new reads with results of their own, a mutation claim re-run, a case read for when it acts, its clone's listing, a removal read as gone only where no shipped sentence states it, a rule change read against the code, and a run of the records arm; a new behaviour of an agent is something new to meet, whatever the issue's `perf:` title. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
