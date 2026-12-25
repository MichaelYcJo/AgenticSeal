# Phase 4: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

## What this phase found

### The comparison of H2

The program of `frame/design.md` H2, run over `17474b956` with old and new both `skills/implement/routing-question.md` and `docs/running/the-routing-declaration.md`, printed these lines.

```
left 1: Question 1's call holds no box, and three of its four answers settle every row the boxes write: under `agentic` the orchestrator writes them, `complete` writes them, and `direct` opens nothing, so under any of them the boxes mean nothing and are not shown.
left 1: Question 3 goes in question 1's call wherever § puts it, because it means something under three of question 1's answers, where the boxes mean something under one, and a call of its own would add a wait under `agentic` and `complete`.
left 1: Three presets beside the four boxes would pass the cap on a question's options that § states in its paragraph on the ceiling, which is why the shape is two questions rather than one.
came 1: Whoever changes the question reads §.
came 1: Question 1's call holds no box.
came 1: Question 3 goes in question 1's call wherever § puts it.
came 1: ## Why the routing question has its shape
came 1: What § has the orchestrator do stands in that file.
came 1: The reasons for those acts stand here, for whoever changes the question.
came 1: The routing question is asked once.
came 1: Why question 1's call holds no box.
came 1: Three of its four answers settle every row the boxes write: under `agentic` the orchestrator writes them, `complete` writes them, and `direct` opens nothing, so under any of them the boxes mean nothing and are not shown.
came 1: Why question 3 goes in that call.
came 1: Because it means something under three of question 1's answers, where the boxes mean something under one, and a call of its own would add a wait under `agentic` and `complete`.
came 1: Why the boxes are a second question.
came 1: Three presets beside the four boxes would pass the cap on a question's options that the paragraph opening The ceiling. states, which is why the shape is two questions rather than one.
came 1: The routing question is the orchestrator's.
came 1: Why the mark is `agentic`.
came 1: The order of question 2's boxes.
```

Each line is accounted for here:

- H6, what leaves: the three `left` lines, which are the sentences on the boxes, on question 3 and on the three presets. What stays of them is the `came` lines "Question 1's call holds no box." and "Question 3 goes in question 1's call wherever § puts it.", and what moved is the `came` lines opening "Three of its four answers", "Because it means something" and "Three presets".
- H6, the opening's sentence: "Whoever changes the question reads §."
- The new section's heading and its first two sentences, which are its opening.
- The bold leads of the new section: "The routing question is asked once.", "Why question 1's call holds no box.", "Why question 3 goes in that call.", "Why the boxes are a second question.", "The routing question is the orchestrator's.", "Why the mark is `agentic`." and "The order of question 2's boxes." They are the first departure below.

### The tree where it differs from the frame

- #2154, #2157 and #2159 were merged into the base after the frame was read. The headings and leads H5 names stand as the frame names them. The sizes differ: at 5fe32d586 `skills/implement/SKILL.md` holds 58991 bytes, `skills/code-review/SKILL.md` 38627, `skills/verify/SKILL.md` 29576 and `skills/settle/SKILL.md` 32398, against the frame's 57472, 37832, 29484 and 37051. `skills/verify/SKILL.md` stands 424 bytes under the bound.

### Departures from the frame

- **The new section of the routing declaration adds a bold lead before moved text, and capitalizes the first word of two moved fragments.** H6 moves sentences whose "it", "this" and "the first box" named words that stay in `routing-question.md`. Each moved passage stands under a lead that names what those words stand for, and the words themselves are unchanged. "three of its four answers" and "because it means something" open their paragraphs with a capital.
- **One moved sentence changed words.** "that *Question 2, the boxes* states in its paragraph on the ceiling" reads "that the paragraph opening **The ceiling.** states", since that paragraph moved into the same section.
- **The heading `## Orchestrator: why the routing question is asked once, at the start` of `routing-question.md` stands.** H6 gives no change to it. The reason for asking once left the section under it, so the word "why" now covers only the paragraph on who puts the question.
- **The sentence under the table of `skills/code-review/SKILL.md` is worded apart from the one of `skills/implement/SKILL.md`**, because `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counted the same words as a copy.
- **Assertions and tables of tests changed beyond a path.** `test_the_ceiling_is_stated_beside_the_shape` in `tests/behaviour/test_waiver_decided_at_start.py` reads the declaration with its assertions unchanged. `test_a_crafter_takes_its_act_from_the_sentence_that_cites_an_orchestrators_file` finds the sentence by its new opening words. `APPLIES_THE_SHARED_GUARD` in `tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py` gains the scope of the new module that lists `skills/` from git.

### Choices taken from `left to the build`

- **The wording of the steps in the two tables, and of the sentences under them** (row "The wording of the new files' openings").
- **Where the cases of H6 and H7 stand** (row "Which test holds each re-pointed path"): in `tests/text/test_a_moved_rule_leaves_its_definition.py`.

### The run on the real path

The largest supporting file is `skills/implement/fix-pass.md`, 22677 bytes. `cat` of it in a call of its own showed the whole output, its last line reading "fragment along* owns that rule." The two runs the cell gives the orchestrator are open rows of `gaps.md`.

### Runs

The row's suites at 5fe32d586: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_session_cost.py tests/skills/test_orchestrator_window.py -q`, last line `4797 passed, 32 skipped, 1 warning`. The `Fast checks` command ran over the tree and exited 0. It names a line of `skills/agent-contract/SKILL.md` as a check line it did not read, which this work item does not change.

The two cases of the bound that read the tree were seen red over the files as `17474b956` holds them. `<m>` stands for `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`:

```
agentic red --from 17474b956 --tests "bin/test <m> -q -p no:xdist -k each_supporting_file" skills/implement/orchestration.md skills/code-review/orchestration.md skills/code-review/gate-to-pull-request.md
agentic red: red (exit 1 with the paths as 17474b956 holds them, exit 0 at HEAD 5fe32d586; 0 of 3 paths did not stand at 17474b956, and 0 files of HEAD's were taken out; 0.6s)
```

```
agentic red --from 17474b956 --tests "bin/test <m> -q -p no:xdist -k each_skill_past" skills/implement/SKILL.md skills/code-review/SKILL.md
agentic red: red (exit 1 with the paths as 17474b956 holds them, exit 0 at HEAD 5fe32d586; 0 of 2 paths did not stand at 17474b956, and 0 files of HEAD's were taken out; 0.6s)
```

The cases of H6 and H7 were seen red over the three files as `d677d5188` holds them, and the case on the ceiling over the two it reads. `<t>` stands for `tests/text/test_a_moved_rule_leaves_its_definition.py`:

```
agentic red --from d677d5188 --tests "bin/test <t> -q -p no:xdist -k 'shape_stand or posted_token'" skills/implement/routing-question.md docs/running/the-routing-declaration.md skills/verify/orchestration.md
agentic red: red (exit 1 with the paths as d677d5188 holds them, exit 0 at HEAD 173ef3858; 0 of 3 paths did not stand at d677d5188, and 0 files of HEAD's were taken out; 0.7s)
```

```
agentic red --from d677d5188 --tests "bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist -k ceiling_is_stated" docs/running/the-routing-declaration.md skills/implement/routing-question.md
agentic red: red (exit 1 with the paths as d677d5188 holds them, exit 0 at HEAD 173ef3858; 0 of 2 paths did not stand at d677d5188, and 0 files of HEAD's were taken out; 0.6s)
```

Each unit of the check was broken in one call, mutation claims for the bound's comparison, the byte count, the choice of `SKILL.md`, the table's reader and its faults, and the listing of the files. `<scratch>` is the phase's scratch directory. The first run of the choice of `SKILL.md` survived, and the case gained `skills/a/other.md`, a name as long as `SKILL.md`:

```
agentic mutate <m> --replace <14 pairs, one for each unit named above> --tests "bin/test <m> -x -q -p no:xdist" --out "<scratch>/m-check"
agentic mutate: 14 mutants, 14 red, 0 SURVIVED, 0 with no verdict (4.3s)
```

The seam between the check and each table: a row or a part name broken in each `SKILL.md`, held by `test_each_skill_past_the_bound_says_which_part_is_opened_when`:

```
agentic mutate skills/implement/SKILL.md --replace "| *3. The SDD file set* |" "| the file set |" --replace "*The builder is the party that builds a phase or makes a fix pass*, " "*The builder is another party*, " --replace "*4. The closing memo holds only what the diff cannot show* |" "the memo |" --tests "bin/test <m> -x -q -p no:xdist -k each_skill_past" --out "<scratch>/mutants-implement-skill"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.8s)
```

```
agentic mutate skills/code-review/SKILL.md --replace "| *Earlier rounds* |" "| earlier rounds |" --replace "*Comparison axes*, " "" --tests "bin/test <m> -x -q -p no:xdist -k each_skill_past" --out "<scratch>/mutants-review-skill"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
```

The opening of `routing-question.md` naming the section, and a moved reason copied back, held by the case of H6. `<newline>` is a line break inside an argument:

```
agentic mutate skills/implement/routing-question.md --replace "*Why the routing question has its<newline>shape*" "that section" --replace "call wherever *Question 3, the merge* puts it." "call wherever *Question 3, the merge* puts it, because it means something under three of question 1's answers." --tests "bin/test <t> -x -q -p no:xdist -k shape_stand" --out "<scratch>/m-question"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

### The two reads over the work item's commits

The sentences the change wrote were read in a word diff of the work item's prose outside the cut files and the tests, the cut files by the comparisons of the phase records, and `changelog.md` in the working tree. One sentence of the draft fragment was corrected before its commit, and one comment of `tests/behaviour/test_waiver_decided_at_start.py` that placed the ceiling in the routing question's file.

The facts this work item removed or changed, and the searches for them:

```
git grep -l -E 'gate-to-pull-request|preflight to the open' -- . ':!agentory/threads' ':!CHANGELOG.md'
git grep -n -E 'reads both|reads this file with' -- . ':!agentory/threads' ':!CHANGELOG.md'
git grep -n -i -E 'question 2, the boxes|The ceiling|why the routing question|routing question is asked once' -- . ':!agentory/threads' ':!CHANGELOG.md'
git grep -l -i -E 'three presets|four boxes would|ceiling\.\*\*|paragraph on the ceiling' -- . ':!agentory/threads' ':!CHANGELOG.md'
git grep -l -i -E 'token table|posted table' -- . ':!agentory/threads' ':!CHANGELOG.md'
```

The first search prints nothing. What the others print and the build leaves standing:

- `skills/verify/SKILL.md` and `skills/verify/orchestration.md`, "reads this file with" and "reads both": R6 marks them as standing.
- `docs/running/the-broad-gate.md`, `skills/implement/fix-pass.md`, `skills/verify/scripts/gate_on_base.py`, `skills/verify/scripts/pytest_record/agentic_pytest_record.py` and tests, "reads both": another subject.
- `docs/running/the-run.md` and `skills/implement/agentic-route.md`, *Question 2, the boxes*: the boxes and box 1 stay in that section.
- `docs/layout/the-pact.md`, "The routing question is asked once": it states the rule, which stands.
- `skills/settle/scripts/fold_check.py`, `templates/setup/config.md` and tests, "the ceiling": the fold's token ceiling.
- `docs/README.md`, the row of `docs/running/the-routing-declaration.md`, and that document's opening, "what each routing answer owes at the pull request", which the search does not print: each stays true, and neither names the reasons the document now also holds. No row of `## Rule changes` names the index.

The searches reach a sentence that holds one of these words, so the list is a sample.
