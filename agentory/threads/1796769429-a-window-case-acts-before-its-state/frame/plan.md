# Implementation Plan: a window case acts before its state (#1862)

## Technical context

The tree as read at `cc265fe0b`.

- `agents/proofer.md` *Order of work*, whose step 1 opens `skills/code-review/SKILL.md` in every round and whose step 4 reviews the target: `frame/design.md` G3.
- `skills/code-review/file-length.md` and `skills/code-review/merge-round.md`, the files the proofer opens on a condition, and the cases of `tests/text/test_a_moved_rule_leaves_its_definition.py` that hold how each opens and where the definition names it: G4.
- `agents/inspector.md` *Order of work* step 4, its reads of a fix that no round read, and its *Never*: G5.
- `skills/implement/orchestration.md` *A small change*, whose first judged clause the inspector reads: the *Grounding* row of that clause.
- `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, which lists the files cut from the agents' texts: G7 and G10.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The three readings and their reasons stand in `skills/code-review/when-a-case-acts.md`, which the proofer and the inspector open only where the diff they read adds or changes a case that drives a window or a process it does not own (`frame/design.md` *Scope* item 1, H1) | A proofer reads such a case and does not take it for one, so it never opens the file and reads the case for what it asserts alone, as the rounds of owlery#970 did (G2) | chosen: a round pays for the file only where its diff holds such a case, and the definition's condition names the class in the issue's words, so recognising the case is a judgment of one phrase made at the step that reads the diff. The paragraph of `skills/core/SKILL.md` *The first value: efficient development through the IADD process* that opens **A document is cut by who opens it and at which step** has a party open only what its step needs, and a reading of this class is needed only at a step whose diff holds such a case |
| A2. The readings stand in `agents/proofer.md` *Rules* | Every round of every work item reads them, and most diffs of a repository with no window-driving suite hold no such case; the inspector's definition would need its own copy or a citation into the proofer's | rejected |
| A3. The readings stand in `skills/code-review/SKILL.md`, as a paragraph of stage 2 or a row of *Comparison axes* | Every round reads them through step 1 of `agents/proofer.md`, and the orchestrator reads the file too (G3). A row of the table holds no reason, which the issue's second *Done when* item asks for | rejected |
| A4. The proofer's condition stands in `agents/proofer.md` *Order of work* step 4, the step that reviews the target (`frame/design.md` *Scope* item 2) | A case that the diff leaves as it stood, in the same test file as one the diff changes, is not read by the file, so a case that already acted early before this work stays unread by it | chosen: step 4 is where the proofer reads the diff in a finding round, a verifying round and a merge round alike, so one condition reaches all three |
| A5. The proofer's condition stands in `skills/code-review/SKILL.md` | The orchestrator reads that file too, and the condition opens a file only the proofer and the inspector open | rejected |
| A6. Keep the split in which the inspector re-judges no code quality: it reads such a case only where step 4 of `agents/inspector.md` reads a fix that no round read, under the first judged clause of *A small change*, and a case found acting before its state sends the pass to a verifying round (`frame/design.md` *Scope* item 3) | Under `straight to the PR` no party reads such a case for when it acts, so a small fix of a window-driving case routed there passes on the inspector's machine as before | chosen: the premise that keeps the structure holds, checked. `docs/forms/the-inspection.md` *The inspection* bars the inspector from re-judging the code's quality, and step 4 already judges whether a case holds the changed behaviour in each fix no round read (G5). A case whose pass rests on the machine's speed holds no behaviour by that clause, so the reading adds no judgment the inspector does not make today |
| A7. Replace the split: the inspector reads every window-driving case of the diff for when it acts, under every routing answer, and withholds where one acts before its state | The inspector judges the code's quality, which `docs/forms/the-inspection.md` *The inspection* and `docs/running/the-agent-set.md` give the proofer alone, and under the review chain it re-reads what every round read. The policy change is one the issue does not ask | rejected |
| A8. Only the proofer's text names the class | A pass small by count that adds a fixed wait to such a case reaches the pull request unread for this class, since the inspector is the one reader of that pass (G5), and the issue asks the inspector's text where it reads a case | rejected |
| A9. The file names the class by its cause, and the three readings as its forms with a reason each; a form outside the three is read by the same cause (`frame/design.md` *Scope* item 1) | A proofer reads the cause too widely and writes a finding on a case that waits for its state through the harness's own wait, which costs a fix pass's `rejected` close and a verifying round | chosen: contract rule 12 has a list built from what produces the defect, and the three readings are what the cause produced in owlery's five failures (G2), not every form it can take |
| A10. The file names the three readings as a closed list | A case that, say, closes its window while the program still writes, leaving a state the next case reads, is no member and passes | rejected |
| A11. The file names the calls a harness spells a wait or a press with, such as a fixed sleep or a short timeout argument | The issue's second *Done when* item forbids it, and another harness's spelling is no member, which contract rule 12 calls a sample | rejected |
| A12. A script, in the pull request's check or in a hook, flags a changed test file whose lines hold a fixed wait | Whether a wait is too short, or whether a press waits for its element, is a meaning the script re-encodes as a grammar rule, which `skills/core/SKILL.md` *The first value: efficient development through the IADD process* bars, and it would refuse a correct case that waits on the harness's own bound | rejected |
| A13. An eval case that spawns a proofer on a diff holding such a case, to show the round finds it | Every run spawns the agent, and the issue's *Done when* items are texts, which the cases of `frame/design.md` *Scope* item 4 read in the tree | rejected |
| A14. The words of the file, of the condition's sentence in each definition and of the inspector's `withheld` reason, within what H1 and *Scope* items 1 to 3 state | Another word for the class in one of the three places reads as another class to the proofer or the inspector | left to the build: H1 fixes the class's words, and the cases of *Scope* item 4 read each place, so no reader breaks on the rest of the wording |
| A15. Where in `agents/inspector.md` step 4 the sentence stands, beside the read of a pass small by count or beside the read of a commit no finding names | None: both reads are fixes no round read, and one sentence reaches both | left to the build: the inspector reads step 4 whole, so no reader breaks on either place |
| A16. Whether the new file joins the list of `tests/behaviour/test_docs_line_wrap.py`, and whether its rules carry `check:` lines | None: the list is a coverage list that the two sibling files are not in (G8), and `agentic rules --check` reads only a target that a `check:` line names | left to the build: no other person, program or later phase breaks on either way |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The proofer and the inspector read a new or changed case that drives a window or a process it does not own for when it acts, from a file they open only where the diff holds such a case. *Scope* items 1 to 4. Delivers H1. | `bin/test tests/<file> -q` for each test file the phase's cases stand in and each that reads `agents/proofer.md` or `agents/inspector.md`; `bin/test tests/text tests/behaviour -q` for the tree-wide files; `uvx ruff check` and `uvx ruff format --check` on the files changed. The issue's first *Done when* item: the cases of *Scope* item 4, which read `agents/proofer.md`, `agents/inspector.md` and `skills/code-review/when-a-case-acts.md` in the tree for S1, S2, S3, S5 and S6. The issue's second *Done when* item: the case of S4's sentence on a pass at full speed, read in the tree; that the file is guidance with its reason and no list of spellings is the round's stage 1 read against that item, and the inspector's. The operation of `frame/design.md` `## Rule changes` stands only there: the round reads that operation before the merge, and the settle after the release that carries this work first writes it into `docs/layout/the-record-layout.md`, an act the settling session takes. | 5c5bec350 |

## Overlap with the release

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1864 | `agents/inspector.md` *Order of work* step 4, where #1864's `routing.md` places the inspector's reading of a routing (G9) and this work places its reading of a fix no round read, in another paragraph of the step | #1862 | This work's scope is one new file, a sentence in each of two definitions and the cases that pin them (`frame/design.md` *Scope*), and its central choice is made in this frame. #1864's issue leaves its own central choice open, and its frame was not committed when read on 2026-12-09 (G9), so it is the likelier to clear later. Its rounds then read step 4 as this work leaves it, inside rounds it spends anyway. |

#1902, #1905, #1906 and #1875 were read too, and none meets this work. #1902's frame, committed on its branch on 2026-12-09 (G9), changes the inspector eval cases' fixtures in `evals/scripts/rule_cases.py`, which hold no case that drives a window, so this work's sentence of `agents/inspector.md` changes nothing those cases read. By the spawn's list of 2026-12-09 and their issues, #1905 changes `skills/implement/orchestration.md`, `skills/code-review/orchestration.md`, `skills/implement/framing.md` and a hook, #1906 changes `agentic pr-wait`, and #1875 changes `agents/framer.md` and `skills/implement/framing.md`, none of which this work changes or reads.

## Operational impact

No migration, no environment variable and no dependency. This pull request does not carry the release's version move.

**Failure direction.** The proofer and the inspector find more: a round writes a finding on a new or changed case that acts before its state, and the inspector withholds on a fix no round read that adds one. A wrong finding, on a case that does wait for its state, costs a fix pass's `rejected` close and a verifying round, or a verifying round the inspector sent. A wrong pass lets the case reach a slower runner, where it fails after the merge or on another pull request; owlery#970 counts five such failures on one day (`frame/design.md` G2). The wrong finding is the cheaper mistake, since it is answered inside the run.

**Prompt budget.** The change puts no question in front of a person.

**Platform honesty.** The change is text and cases that read text. It inspects no process and runs on no platform of its own.

**What it reads.** No script reads a new form. Whether a case drives a window or a process it does not own, and whether it acts before its state, is the proofer's and the inspector's judgment of the case's text, and no line of the file is read by a check.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. The three readings of the issue's first *Done when* item, with each instance it names, stand in S3; its second item stands in S4; the inspector reads such a case where it reads a fix no round read, which is where the issue's "where it reads a case" meets `docs/forms/the-inspection.md`. | the frame at `b6a2a6075`, read against #1862's body as `gh issue view 1862` printed it on 2026-12-09 | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
