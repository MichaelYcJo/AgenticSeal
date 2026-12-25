# Phase 2: 1798208122-every-agent-carries-text-one-step-uses

## What this phase found

No statement of the frame was found false and no departure was taken. The code is in `e2c945bec`.

### Choices the frame left to the build

- **The order of rule 22's first paragraph.** H2 names the two ways, then the sentence that opens the file, and keeps the sentence on `agentic red`. The sentence on `agentic red` stands between them, so its "which keeps it too" still follows what it speaks of (row "The wording of the new files' openings").
- **The prohibition on a link** reads "Never a link to a dependency directory of the worktree in place of a copy of it", followed by the item's reason word for word (same row).
- **One line of the new file is wrapped differently.** A line opening `check:`, as the list item on the install had it in the contract, is one `agentic rules --check` names as not read in the new file. The break moved before "The check:", and no word changed.
- **Where the cases stand** (row "Which case holds each re-pointed path"): the entries of A5 and the cases on rule 22's body and the moved paragraphs are in `tests/text/test_a_moved_rule_leaves_its_definition.py`. The command forms are pinned over the new file in `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, and rule 22 pins the path of the file with `git stash` and `git worktree add`.

### What phase 3 needs

`agents/inspector.md` *Order of work* step 3 now holds the sentence "Before the first run in a clone of yours, a `seen red` re-run's or a mutation claim's, open `skills/agent-contract/another-commits-code.md`." It is a line of phase 3's comparison, and the entry `inspector-5` of `NAMES_THE_FORMS` reads it in step 3.

### The comparison of A10

The program of `agentory/threads/1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads/frame/design.md` *H2, the placement*, with `fbbe725fc`, old `skills/agent-contract/SKILL.md` and new `skills/agent-contract/SKILL.md,skills/agent-contract/another-commits-code.md`, printed:

```
left 1: Two ways keep that.
left 1: `<worktree>` is the worktree's absolute path, `<scratch>` your scratch directory of rule 17, `<commit>` the commit whose code runs, and `<paths>` the code the run needs at that commit, so a new case's file stays at HEAD, or `:/` for the whole tree at the commit.
left 1: Where the runner goes through such a file, install in the clone, as the item before says. - A run in the clone that fails after a copy for a reason that is not the code's, such as a module it cannot find, is run again after an install in the clone, and its failure is not read as the code's result. - A link is never made: a run through a symbolic link writes into the worktree's directory where its runner installs a missing package, a relative link inside the directory resolves to the worktree's files, and the clone's `git status` lists the link.
came 1: Two ways keep that: the worktree you work in, while no other party works in it, and a clone of your own.
came 1: Open § before the first run of another commit's code, and before the first run of the repository's code in a clone, whoever made the clone.
came 1: Never a link to a dependency directory of the worktree in place of a copy of it: a run through a symbolic link writes into the worktree's directory where its runner installs a missing package, a relative link inside the directory resolves to the worktree's files, and the clone's `git status` lists the link.
came 1: # Running another commit's code
came 1: An agent, or the orchestrator, opens this file before its first run of another commit's code, and before its first run of the repository's code in a clone, whoever made the clone.
came 1: Contract rule 22 holds what such a run never writes and never uses.
came 1: `<worktree>` is the worktree's absolute path, `<scratch>` your scratch directory of contract rule 17, `<commit>` the commit whose code runs, and `<paths>` the code the run needs at that commit, so a new case's file stays at HEAD, or `:/` for the whole tree at the commit.
came 1: Where the runner goes through such a file, install in the clone, as the item before says. - A run in the clone that fails after a copy for a reason that is not the code's, such as a module it cannot find, is run again after an install in the clone, and its failure is not read as the code's result.
```

Each line is accounted for:

- "Two ways keep that." left, and the sentence naming the two ways and the sentence that opens the file came: H2's change to the first paragraph.
- The sentence of placeholders: "rule 17" became "contract rule 17".
- The long unit of the list, in `left` and in `came`: the program joins the list into one unit, and the only difference is the item on the link, which left it. It came back as the prohibition "Never a link".
- The title, the two sentences of the opening: the new file.

### R1

The statements the table marks `rewritten` are rewritten. Each of them that H2's table lists names the new file at its step, and each keeps the words a case quotes from it. The `stands` statements were read against the phase: they quote the words as an example of a cell, name the case that still runs the forms, or speak of the clone's shape, which stays. The paragraph of `docs/running/the-agent-set.md` now also names the link among what the rule bars.

### Seen red

The new and rewritten cases against the code before the phase. `<cases>` is `tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_agent_contract_holds_the_universal_rules.py tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, `<keys>` is `'forms or rule_22 or wrapped or each_section or pinned or venv_only or worktree_and_the_clone or scratch_index or restore_from_the_commit or one_line'`, and `<paths>` is `skills/agent-contract/SKILL.md skills/agent-contract/another-commits-code.md agents/crafter.md agents/proofer.md agents/framer.md agents/inspector.md skills/verify/failing-on-base.md skills/code-review/broad-run.md`:

```
agentic red --from 8d9e816c1 --tests "bin/test <cases> -q -p no:xdist -k <keys>" <paths>
agentic red: red (exit 1 with the paths as 8d9e816c1 holds them, exit 0 at HEAD e2c945bec; 1 of 8 paths did not stand at 8d9e816c1, and 1 files of HEAD's were taken out; 5.7s): a file HEAD holds under the paths did not stand at 8d9e816c1, so a case that loads one fails at its import whatever the change did; read the failing line above
```

The cases over the new file cannot load before it exists, so they are also shown red by a break. `<pin>` is `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, `<moved>` is `tests/text/test_a_moved_rule_leaves_its_definition.py`, and `<out>` is a new directory of this phase's scratch directory for each call. One form taken out of the file, seen red on the case that holds each form and on the case that deletes one:

```
agentic mutate skills/agent-contract/another-commits-code.md --replace '`<interpreter> -m pip install`' 'pip' --tests "bin/test <pin> -q -p no:xdist -x -k holds_each_form" --out <out>
1 failed, 42 deselected in 0.02s
agentic mutate skills/agent-contract/another-commits-code.md --replace '`<interpreter> -m pip install`' 'pip' --tests "bin/test <pin> -q -p no:xdist -x -k deleting_a_form_from" --out <out>
1 failed, 9 passed, 33 deselected in 0.02s
```

The file's path taken out of one named place at a time, `<lines>` being the lines up to the citation and `<without>` the same lines with "that file" for it, `<path>` each file of `NAMES_THE_FORMS` and `<key>` its entry's id (`agent-0`, `crafter-1`, `proofer-2`, `proofer-3`, `framer-4`, `inspector-5`, `inspector-6`, `inspector-7`, `orchestrator-8`, `orchestrator-9`, the first typed as `'each_step and agent-0'`). Each call printed `1 failed, 63 deselected` with the failing line naming the party and `<path>`:

```
agentic mutate <path> --replace '<lines>' '<without>' --tests "bin/test <moved> -q -p no:xdist -x -k '<key>'" --out <out>
1 failed, 63 deselected in 0.03s
```

A moved paragraph copied back into the contract, a prohibition reworded and the new file's opening cut, each seen red:

```
agentic mutate skills/agent-contract/SKILL.md --replace '## 23 ' '**In a clone of your own.** Make it.<newline><newline>## 23 ' --tests "bin/test <moved> -q -p no:xdist -x -k forms_stand" --out <out>
1 failed, 63 deselected in 0.03s
agentic mutate skills/agent-contract/SKILL.md --replace 'Never a link to a' 'Avoid a link to a' --tests "bin/test <moved> -q -p no:xdist -x -k rule_22_keeps" --out <out>
1 failed, 63 deselected in 0.03s
agentic mutate skills/agent-contract/another-commits-code.md --replace 'An agent, or the orchestrator, opens this file' 'Open this file' --tests "bin/test <moved> -q -p no:xdist -x -k forms_stand" --out <out>
1 failed, 63 deselected in 0.03s
```

### Runs

The cell's suite command, `bin/test tests/text tests/behaviour tests/lib tests/skills/test_payload_meter.py tests/skills/test_passages.py -q`, ran at `e2c945bec` and ended `4564 passed, 32 skipped, 1 warning`. The `Fast checks` command exited 0. The orchestrator's run on the real path is row 2 of `gaps.md`.
