# Phase 3: 1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame

## What this phase found

**The frame holds for this phase, as its correction rows correct it.** It was judged against the tree at `2e51ead14` by `skills/implement/SKILL.md` *The frame is judged before it is built to*. The first correction row of `frame/plan.md` *Judgments of the run* replaces the clause of design *Scope* item 3 that gives every file outside the phase's own to the broad run. The phase built the *Phase boundary* row to the `chosen` row that stands in its place, opening "The plan's last phase leaves to the broad run only the test files of a suite that the `Broad gate` key's command runs". `agents/inspector.md` is left as #1944 merged it, by the `chosen` row on the inspector's rule.

**A gap of the frame, filled.** Design *Scope* item 5 and row A12 have `agents/crafter.md` say that a build opens two sections of `skills/verify/SKILL.md` and no other part of it. `agents/crafter.md` *Job* also sends the crafter to a third section of that file, *An absence claim is only as good as the search behind it*, for the lines of a keep file. A sentence naming two sections alone would forbid the read *Job* asks for. Step 5 names the two sections, names the third where *Job* sends the crafter for a keep file, and says a build opens no other part. The opening of `skills/verify/SKILL.md` names the same sections. The `chosen` row of *Alternatives considered* on this item says "The steps that send the crafter to the file name these two and no other", and that still holds of the steps. The reader is the round. Judged against `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**The rewritten fix pass paragraph.** The `chosen` row on the suites the `Broad gate` command runs has the build rewrite the paragraph opening **A fix pass runs the files its fixes changed** where the last phase's set changes it. The paragraph now opens **The plan's last phase and a fix pass run the files they changed**. It states the condition once for both, and adds why a phase a later phase builds on keeps the wide set. The existing case `tests/text/test_broad_gate_rule.py::test_a_fix_pass_runs_its_own_files_and_leaves_the_rest_to_the_broad_run` now finds the paragraph by the new lead, through the module's `NARROWING` constant, and asserts the same facts.

**The row on further places outside the policy root.** That `left to the build` row names the round as its reader. The search ran at `2e51ead14`:

```
git grep -n -e 'Phase boundary' -e 'phase boundary' -- ':!agentory' ':!docs/experiments' ':!CHANGELOG.md'
git grep -n -i -e 'tree-wide' -e 'in the background' -e 'poll' -- ':!agentory' ':!docs/experiments' ':!CHANGELOG.md' ':!evals'
git grep -n -e 'What this phase found' -e 'The narrow command still has to be able to fail' -e 'seen red' -- tests
git grep -n -e 'phases/phase-N.md' -e 'phase record' -- docs agents skills templates README.md README.ko.md CONTRIBUTING.md
```

The phase changed these places beyond those the design names:

- The opening paragraph of `skills/verify/SKILL.md`, which named the *Phase boundary* row alone of *Scope*. The crafter now reads the paragraphs under the table too.
- `CONTRIBUTING.md` *The test layout*, which said the tree-wide files run at every phase boundary.
- The docstring of `tests/behaviour/test_chain_hooks_hardening.py`'s case on the closing memo, which said the case runs at every phase boundary.
- `templates/records/sdd-phase.md`, whose placeholder listed what the record held before this phase.

The search left these places standing:

- The `trail/phases/phase-N.md` row of the table in `skills/implement/SKILL.md` *3. The SDD file set*. It names the record's subject and what it never holds. The paragraph under the table lists what it holds.
- `docs/layout/the-record-layout.md` line 123 and `docs/running/the-agent-set.md`. They are in the policy root, and each says the record holds what a phase found and its departures. That still holds.
- `skills/implement/orchestration.md` line 866. It says a rename's leftovers are found at the phase boundary by the keep file's search, which is no test file of the set.

This list is a sample. It does not reach a sentence that states the set or the record in other words.

**The eval suite.** The scaffolds under `evals/behaviour/crafter/` write `CONTRIBUTING.md` into a fixture repository and read no path the phase changed, so no eval file is in the last phase's set. Design *Scope* *Out* leaves the eval cases.

**Each new case shown red, as the command typed and the last line it printed**, against the texts at `2e51ead14`, in this worktree:

```
bin/agentic red --from 2e51ead14 --tests "bin/test tests/text/test_broad_gate_rule.py::test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once -q -p no:xdist" skills/verify/SKILL.md
agentic red: red (exit 1 with the paths as 2e51ead14 holds them, exit 0 at HEAD 51a5f8f30; 0 of 1 paths did not stand at 2e51ead14, and 0 files of HEAD's were taken out; 0.8s)
```

Its failing line is `ValueError: not enough values to unpack`: the *Phase boundary* row held no set for the plan's last phase.

```
bin/agentic red --from 2e51ead14 --tests "bin/test tests/text/test_broad_gate_rule.py::test_the_crafter_opens_the_sections_of_the_verify_skill_it_names -q -p no:xdist" agents/crafter.md
agentic red: red (exit 1 with the paths as 2e51ead14 holds them, exit 0 at HEAD 51a5f8f30; 0 of 1 paths did not stand at 2e51ead14, and 0 files of HEAD's were taken out; 0.8s)
```

Its failing line is `the crafter's definition lost 'and no other part of it'`.

```
bin/agentic red --from 2e51ead14 --tests "bin/test tests/behaviour/test_a_phase_hands_the_next_one_a_record.py::test_the_record_holds_what_another_context_acts_on_and_quotes_a_commands_line -q -p no:xdist" skills/implement/SKILL.md
agentic red: red (exit 1 with the paths as 2e51ead14 holds them, exit 0 at HEAD 51a5f8f30; 0 of 1 paths did not stand at 2e51ead14, and 0 files of HEAD's were taken out; 0.8s)
```

Its failing line is `the paragraph on the phase record lost 'what a reader in another context acts on'`.

The other assertions of each case were shown red by mutants of the new text, at `51a5f8f30`. The case of rows A9 and A10 took six: the tree-wide sentence put back to every phase boundary, which is the case's absence guard; the clause that keeps a suite the command does not run; the sentence on a phase a later phase builds on; the sentence that no call polls; the start in the background; and the words "its only phase among them".

```
bin/agentic mutate skills/verify/SKILL.md --replace '...is held to runs in ... row gives them to,' '...is held to runs at every phase boundary and in the broad run,' --replace "...broad run's, in the last row, where the \`Broad gate\` key's command runs their suite, and stay in this set where it does not; for either" "...broad run's, in the last row; for either" --replace 'A phase a later phase builds on keeps the wide set' 'A phase keeps the set' --replace 'No call polls a run' 'A call may poll a run' --replace 'starts in the background' 'starts at once' --replace 'its only phase among them: ' '' --tests "bin/test tests/text/test_broad_gate_rule.py -q -x -p no:xdist -k test_the_last_phase_runs_its_own_files_and_a_suite_is_waited_on_once"
agentic mutate: 6 mutants, 6 red, 0 SURVIVED, 0 with no verdict (1.9s)
```

The case of row A12 took three: a named section that is no heading of the verify skill, the sentence for a heading not found, and "and no other part of it" cut to "and no other part".

```
bin/agentic mutate agents/crafter.md --replace '*The narrow command still has to be able to fail*. Of that file' '*The narrow command still has to be able to fail*, and `skills/verify/SKILL.md` *The whole file*. Of that file' --replace 'Where a heading is not found, read the file whole. Build the' 'Build the' --replace 'part of it. Where' 'part. Where' --tests "bin/test tests/text/test_broad_gate_rule.py -q -x -p no:xdist -k test_the_crafter_opens_the_sections_of_the_verify_skill_it_names"
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

The case of row A11 took five: an account of the diff, a phase that found nothing writing nothing, the resuming builder taken out, the sentence on the words `seen red` taken out, and the two lines replaced by a sentence on what the run showed.

```
bin/agentic mutate skills/implement/SKILL.md --replace 'The record holds no account of what the diff shows' 'The record holds an account of what the diff shows' --replace 'writes one sentence that says so' 'writes nothing' --replace ' and for a builder that resumes the work after a usage limit or a crash' '' --replace ' The words `seen red` stay in the sentence that introduces the block.' '' --replace 'the command as typed, then the last line it printed' 'a sentence on what it showed' --tests "bin/test tests/behaviour/test_a_phase_hands_the_next_one_a_record.py -q -x -p no:xdist -k test_the_record_holds_what_another_context_acts_on_and_quotes_a_commands_line"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (1.5s)
```

Each `--replace` string above that holds a line break in the file was typed with it. A `...` above stands for the start of a string that was typed in full.

**The phase boundary set**, as the *Phase boundary* row now gives it to the plan's last phase. The phase changed no Python module outside `tests/`. Each test file it changed stands in `tests/text` or `tests/behaviour`, and the *Verified by* cell names that command:

```
bin/test tests/text tests/behaviour -q
1227 passed, 23 skipped, 1 warning in 18.49s
```

That run was on the tree committed as `51a5f8f30`, before the commit. The command ran again after this record and `changelog.md` were written, over the records commit's tree. `uvx ruff check` and `uvx ruff format --check` passed on the three test files the phase changed. The test files of `tests/skills`, `tests/lib` and the other directories that read a path the phase changed are the broad run's, since the `Broad gate` key's command, `tests/run_tests.py`, runs their suite.

**The real path of the *Verified by* cell.** The second *Done when* item of #1926, that the crafter's texts change, is held by the cases of design rows A7 and A9 to A12, each reading its file in the tree. Row A7's case is phase 2's, and passed in the run above. The first and third items are not this phase's to take, and `gaps.md` `## Not verified` holds a row for each.
