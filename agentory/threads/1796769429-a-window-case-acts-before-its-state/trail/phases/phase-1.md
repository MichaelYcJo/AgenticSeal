# Phase 1: 1796769429-a-window-case-acts-before-its-state

## What this phase found

**The frame held against the tree.** The paths and the two definitions it names stood as G3, G4 and G5 state: step 4 of `agents/proofer.md` *Order of work* reviews the target, and step 4 of `agents/inspector.md` *Order of work* reads a fix no round read in the two places G5 names. No `chosen` row and no handover was left unbuilt.

**A gap of the frame, filled: H1 asks the definitions and the file's opening to name the class "in those words", and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses two files that share a run of 15 words.** The first build copied the condition's sentence, `adds or changes a case that drives a window or a process it does not own,`, 16 words, into the file's opening, and that case failed for `agents/proofer.md` and for `agents/inspector.md`. What I took: the definitions keep the issue's phrase after `adds or changes`, and the file's opening says `holds a case, new or changed, that drives a window or a process it does not own`, whose longest run shared with a definition is 11 words. The class's words are the same in the three places, and no run of 15 is. The proofer reads the result against H1 and the settling session reads the file; the one case that holds the file's opening is `test_the_file_of_a_window_case_names_its_readers_and_when`.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- A14, the wording: the file, the condition's sentence in each definition and the inspector's `withheld` reason are written as H1 and *Scope* items 1 to 3 state, and the words around the class are mine. The cases of *Scope* item 4 read each place.
- A15, where the inspector's sentence stands: after the sentence on a commit no finding names, the last sentence of step 4, and it says `a fix of either kind`, so it reaches the pass small by count and the commit no finding names alike.
- A16: `skills/code-review/when-a-case-acts.md` is not added to the list of `tests/behaviour/test_docs_line_wrap.py`, and no rule of the file carries a `check:` line. The cases that read it stand in `tests/text/test_a_moved_rule_leaves_its_definition.py`, the group of the cases that read the proofer's other opened files, so no new test file was made.

**Cases, and how each was shown red (contract rule 15).** Four cases of `tests/text/test_a_moved_rule_leaves_its_definition.py`: `test_each_reader_of_a_window_case_names_the_file_and_the_condition` (S1 and S5), `test_the_file_of_a_window_case_names_its_readers_and_when` (S2), `test_the_file_of_a_window_case_names_the_three_readings_and_the_cause` (S3 and S4) and `test_the_three_readings_of_a_window_case_have_one_home` (S6). Each asserts that something is named or stated, so each passes against the tree before the work only by a missing file, and each was shown red with only the sentence it pins deleted, by `agentic mutate` run after the commit `f84fd7f3a` with `--tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -x -q -p no:xdist -k window_case"`:

| File | Sentence deleted | Case that went red |
|---|---|---|
| `skills/code-review/when-a-case-acts.md` | `therefore no ground to clear it` | S4's sentence on a pass at full speed |
| the same | `An act sent before the state it assumes is reached` | S3, the first reading |
| the same | `shorter than the harness's own bound` | S3, the second reading |
| the same | `A state outside the program read` | S3, the third reading |
| the same | `and the case goes on without` | S4, the cause |
| the same | `The proofer opens this file at step 4` | S2 |
| the same, after `5c5bec350` | `new or changed, that drives a` | S2, the condition |
| `agents/proofer.md` | `when-a-case-acts.md` and `changes a case that drives` | S1, the file and the condition |
| `agents/inspector.md` | `when-a-case-acts.md`, `says a verifying round reads the pass`, `under the first judged clause` and `adds or changes a case that drives` | S5, each |
| `agents/proofer.md`, a sentence added | `before the state it assumes is reached` written into step 4 | S6 |

Each run printed `baseline: the cases pass against the file as it is` and then `red (exit 1)` for each mutant, with 0 SURVIVED. The last row's mutant is a sentence added and not deleted, since S6 asserts that a definition does not state a reading; its failing case, read in the run's output, is `test_the_three_readings_of_a_window_case_have_one_home`. The runs selected the four cases by `-k window_case`, and the failing case was read by name only in the last row's run.

**The unit that adds behaviour is text.** `skills/code-review/when-a-case-acts.md` and the sentence of each definition are read by a model, so no program reads them and no case holds their meaning. The cases hold that each is named and where. Whether the file reads as guidance with its reason, and names no list of the calls a harness spells a wait or a press with, is the round's stage 1 read against the issue's second *Done when* item, and the inspector's (`frame/plan.md` *Phases*).

**What the phase did not touch.** `docs/layout/the-record-layout.md` is the operation of `frame/design.md` `## Rule changes`, which the settle writes. `.claude-plugin/plugin.json` is the release's own pull request's.
