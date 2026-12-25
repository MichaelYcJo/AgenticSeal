# Phase 3: 1798208122-every-agent-carries-text-one-step-uses

## What this phase found

No statement of the frame was found false and no departure was taken. The code is in `385d37035`.

### Gaps of the frame, filled

Each is read by the round.

- **The sentence on where every `Verdict:` stands.** It read "Every `Verdict:` this file names, *Job*'s and the gate reading's among them", and the gate reading's verdict is now named in `skills/code-review/gate-record.md`. H4 gives no change there. It now reads "this file and `skills/code-review/gate-record.md` name".
- **The definition cites contract rule 2 nowhere.** Its one citation stood in a bullet that H4 moves. `test_the_inspector_cites_contract_rule_2` now reads it in `skills/code-review/gate-record.md`, with its assertion unchanged, and no citation was added to `agents/inspector.md`. The contract itself still reaches the inspector through `skills:`. R3 does not list that case, since its search does not print it. An inspector of a repository whose `Test runner` names a check therefore reads rule 2 in the contract alone.

### Choices the frame left to the build

- **The openings of the two new files** differ in their second sentence, since `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses one sentence standing in both (row "The wording of the new files' openings").
- **Step 5's new sentence** joins the condition that opens `gate-record.md` to the sentence on a key that will not read, which keeps its words (same row).
- **The `Held by` cell** of *No merge without the broad gate* reads "`agents/inspector.md` step 5, which reads by `skills/code-review/gate-record.md`" (same row).
- **`skills/code-review/dispatch-and-opening.md`** still names step 5 by its lead, and says that the step opens `gate-record.md`.
- **Where the cases stand** (row "Which case holds each re-pointed path"): the entries for both new files are in `tests/text/test_a_moved_rule_leaves_its_definition.py`, and each case that read a moved sentence reads it in its new file.
- **The first paragraph of `gate-record.md` is wrapped anew**, since it began in the middle of a line of step 5. No word changed there.

### The comparison of A10

The program of `agentory/threads/1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads/frame/design.md` *H2, the placement*, with `fbbe725fc`, old `agents/inspector.md` and new `agents/inspector.md,skills/code-review/later-inspection.md,skills/code-review/gate-record.md`, run at `385d37035`, printed:

```
left 1: Where § holds a verdict block when you start, read what the rule § gives in place of this step and steps 3 and 4, and go on at step 5.
left 1: Otherwise read the issue body (`gh issue view <N>`, or the file the prompt names under §), the diff (`git diff --ignore-submodules=none <base>...HEAD`, whose flag keeps a moved submodule pointer in it as step 5's listing does), §, the rows of §, and § where it stands.
left 1: The value `local` and an absent key read as the rest of this step does, and a key that will not read is refused before the preflight's commit, by the orchestrator's run over the records, and not by the preflight.
left 1: The rows of the audit stand in § all the same, and nothing broad is run in its place (rule 2).
left 1: Write §, except where the first of the two bullets above has you hand back, from §.
left 1: Every `Verdict:` this file names, §'s and the gate reading's among them, stands in that block.
left 1: It is written only after the gate's record was read against the audited commit, by the step whose lead is Read the gate's record., and the sample was re-run and the change was read against the issue and the release note against HEAD, each with its row in §; where `Test runner` names a check, that step reads no record and the rest holds; on a run after an earlier verdict, after the reading the rule below gives, each read with its row.
came 1: Where § holds a verdict block when you start, in a run you are resumed for too, open § before you read anything else, and read what its rule, §, gives in place of this step and steps 3 and 4, and go on at step 5.
came 1: Otherwise read the issue body (`gh issue view <N>`, or the file the prompt names under §), the diff (`git diff --ignore-submodules=none <base>...HEAD`, whose flag keeps a moved submodule pointer in it as the listing of § does), §, the rows of §, and § where it stands.
came 1: Before the first run in a clone of yours, a `seen red` re-run's or a mutation claim's, open §.
came 1: Where the key reads `local` or is absent, open § and read the gate's record as it states, whether or not your prompt names a PID; and a key that will not read is refused before the preflight's commit, by the orchestrator's run over the records, and not by the preflight.
came 1: Write §, except where § has you hand back with nothing written, from §.
came 1: Every `Verdict:` this file and § name, §'s and the gate reading's among them, stands in that block.
came 1: It is written only after the gate's record was read against the audited commit, by the step whose lead is Read the gate's record., and the sample was re-run and the change was read against the issue and the release note against HEAD, each with its row in §; where `Test runner` names a check, that step reads no record and the rest holds; on a run after an earlier verdict, after the reading the rule § gives, each read with its row.
came 1: # code-review, an inspection after an earlier verdict
came 1: The inspector opens this file at step 2 of §, where § holds a verdict block when the run starts, for a run it is resumed for too, and not otherwise.
came 1: The steps, §, `<root>`, `<base>` and `<item>` here are those of §.
came 1: # code-review, the record of the gate's run
came 1: The inspector opens this file at step 5 of §, where `Test runner` at the audited commit reads `local` or is absent, and not otherwise.
came 1: Each step this file names is a step of §, and §, `<root>`, `<base>` and `<item>` are read as that definition gives them.
came 1: The rows of the audit stand in § all the same, and nothing broad is run in its place (contract rule 2).
```

Each line is accounted for:

- Step 2, the sentence on a verdict block and the sentence on the diff's flag: H3, and H4's words on the listing.
- "Before the first run in a clone of yours": the sentence phase 2 added to step 3.
- "The value `local` and an absent key" left and "Where the key reads `local` or is absent" came: H4.
- "Write `inspection.md`": H4's exception.
- "Every `Verdict:`": the first gap above.
- "It is written only after the gate's record": H3's citation by path in **`cleared` is earned by the audit**.
- "The rows of the audit stand", left and came: "rule 2" became "contract rule 2".
- The two titles and the four sentences of the openings: the new files.

Step 4's citation of the moved rule prints no line, since the program leaves citations out.

### Sizes

| File | At `fbbe725fc` | At `385d37035` |
|---|---|---|
| `agents/inspector.md` | 29,899 bytes | 22,071 bytes |
| `skills/agent-contract/SKILL.md` | 26,019 bytes | 21,420 bytes |

The core did not change in this phase. `core.whole` of the tree's core at a plugin root of `lib/core.py#ROOT_ROOM` characters is 8,962 characters, 1,038 under `lib/core.py#CAP`. One run of `hooks/core-start.py` on the worktree printed 8,810 characters.

### Seen red

`<moved>` is `tests/text/test_a_moved_rule_leaves_its_definition.py`, `<failed>` is `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`, and `<out>` is a new directory of this phase's scratch directory for each call. `<cases>` is `<moved> tests/behaviour/test_the_inspector_inspects.py tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py tests/text/test_a_later_round_resumes_its_agent.py tests/behaviour/test_the_inspection_is_made_once_by_the_inspector.py`, and `<paths>` is `agents/inspector.md skills/code-review/later-inspection.md skills/code-review/gate-record.md skills/code-review/broad-run.md docs/running/what-a-script-gates.md docs/forms/the-inspection.md skills/verify/failing-on-base.md skills/code-review/dispatch-and-opening.md`. The new and rewritten cases, seen red against the code before the phase:

```
agentic red --from d6ae6c804 --tests "bin/test <cases> -q -p no:xdist" <paths>
agentic red: red (exit 1 with the paths as d6ae6c804 holds them, exit 0 at HEAD 385d37035; 2 of 8 paths did not stand at d6ae6c804, and 2 files of HEAD's were taken out; 1.3s): a file HEAD holds under the paths did not stand at d6ae6c804, so a case that loads one fails at its import whatever the change did; read the failing line above
```

The new files did not stand before, so each case of them is also seen red by a break. The definition's two names of the files taken out and the moved lead copied back:

```
agentic mutate agents/inspector.md --replace 'open `skills/code-review/later-inspection.md`' 'open that file' --replace '`skills/code-review/gate-record.md` and read' 'that file and read' --replace 'verdict, after the reading the rule' '**The inspection covers HEAD, and a re-run audits what came after.** verdict, after the reading the rule' --tests "bin/test <moved> -q -p no:xdist -x -k 'inspectors_step_names or moved_text_stands'" --out <out>
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

Each new file's opening condition changed and a moved sentence reworded, seen red:

```
agentic mutate skills/code-review/later-inspection.md --replace 'and not otherwise.' 'and also otherwise.' --replace 'An inspector resumed for a re-run reads' 'A resumed inspector reads' --tests "bin/test <moved> -q -p no:xdist -x -k 'moved_text_stands and later'" --out <out>
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
agentic mutate skills/code-review/gate-record.md --replace 'and not otherwise.' 'and also otherwise.' --replace '**The same, where your prompt named no PID**' '**Otherwise**' --tests "bin/test <moved> -q -p no:xdist -x -k 'moved_text_stands and gate'" --out <out>
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

`<failed>` could not load before `gate-record.md` stood, so it is shown by breaks: step 5's name of the file, the bullet's bound on the file it opens, and the `Held by` cell's path, each seen red:

```
agentic mutate agents/inspector.md --replace '`skills/code-review/gate-record.md` and read' 'that file and read' --tests "bin/test <failed> -q -p no:xdist -x -k supporting_file" --out <out>
1 failed, 10 deselected in 0.02s
agentic mutate skills/code-review/gate-record.md --replace 'and open it for no other record' 'and open it' --tests "bin/test <failed> -q -p no:xdist -x -k supporting_file" --out <out>
1 failed, 10 deselected in 0.02s
agentic mutate docs/running/what-a-script-gates.md --replace 'which reads by `skills/code-review/gate-record.md`, ' '' --tests "bin/test <failed> tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -x -k 'core_row_asks or gate_reading_by_its_lead'" --out <out>
1 failed, 63 deselected in 0.03s
```

No case holds the two files' entries in `docs/layout/the-record-layout.md`.

### The reads of the plan's last phase

The sentences the work item added outside its directory, and `changelog.md`, were read against the code at HEAD, and none was found contradicted. Each fact was searched with the frame's commands for R1 to R4, over the tree at `385d37035`. A place that `frame/design.md`'s tables mark `stands` and the build left is not named.

```
git grep -n -E 'rule 22([^0-9]|$)' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -E 'git clone --no-local|bodies\(read|FACTS\[' -- agents skills docs tests/text tests/behaviour ':!docs/experiments'
```

- `skills/agent-contract/another-commits-code.md`: the moved forms' own file.
- `tests/text/test_a_language_section_of_writing_style_opens_alone.py`: the printed words are that module's own, on another fact.

```
git grep -n -E 'The inspection covers HEAD|the rule below gives|An inspector resumed for a re-run' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
git grep -n -E "[Rr]ead the gate's record|step 5 (names|reads|compares)|step 5's listing|inspector\.md. step 5|its step 5|whose step 5|no broad run at HEAD" -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

- `skills/code-review/later-inspection.md` and `skills/code-review/gate-record.md`: the moved texts' own files.

```
git grep -n -E 'Held by|held_by = row|protects, held_by|No fix that no round reads\* of|licence to skip a|mechanism holds' -- . ':!agentory/threads' ':!CHANGELOG.md' ':!docs/experiments'
```

- `tests/test_run_tests.py`: "Held by" there speaks of a lock in a test runner.

### Runs

The cell's suite command, `bin/test tests/text tests/behaviour tests/lib tests/evals tests/skills/test_payload_meter.py tests/skills/test_passages.py tests/skills/test_chain_check.py -q`, ran at `385d37035` and ended `5126 passed, 32 skipped, 1 warning`. `tests/skills/test_open_row.py`, `tests/skills/test_rules.py` and `tests/github`, which read a changed document and stand outside it, ran under the same runner and ended `726 passed`. The `Fast checks` command exited 0. The orchestrator's two runs on the real path are rows 3 and 4 of `gaps.md`.
