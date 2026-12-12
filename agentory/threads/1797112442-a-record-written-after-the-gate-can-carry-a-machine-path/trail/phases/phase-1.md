# Phase 1: 1797112442-a-record-written-after-the-gate-can-carry-a-machine-path

## What this phase found

**The frame held.** Each coordinate of `frame/design.md` G4, G5, G9 and G10 was true of HEAD, and no `chosen` row or handover needed changing. H1, H2 and H3 are built as stated.

**Choices taken from `left to the build` rows of `frame/plan.md` *Alternatives considered*.** Each is judged against `frame/design.md` H2 and H3.

- The text of a refusal's `<why>`: `names {this machine's home directory | the path of a worktree of this repository | both, joined by "and"}; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root`. The orchestrator reads it, and `tests/skills/test_pr_body.py` `Test__leaks` pins its opening.
- The text of each note: `lib/machine_paths.py#HOME_UNREAD` and `#TREES_UNREAD`, joined to the line opening `agentic pr-body:` after the screenshots' and inspection mark's sentences, by `; `.
- A file that is not UTF-8 text is not read and is not named: `screenshots/` holds images, and a note for each would drown the line. No exit code turns on it.
- The worktrees are listed by `lib/machine_paths.py#worktrees`, its own call of `git worktree list --porcelain`, and not through `lib/worktree_runs.py#worktrees`, which leaves out a worktree that holds no branch. A detached worktree's path is a path of this machine, so it is read.
- One `refused:` line for each line of a file that names a path, whatever the number of paths it names.

**A gap of the frame, filled.** The frame says every file under the work item's directory is read and names no file kind to leave out. A link there is not read, and a file git does not track is, so a symbolic link cannot send the reading outside the directory. Who reads the result: the proofer, in `Test__leaks.test_reads_only_the_text_it_can_read`.

**The cases' class is `Test__leaks`.** `CONTRIBUTING.md` *The test layout* has a class be named for the code's own spelling of the function, `_leaks`, and `bin/agentic layout --check` refused `Test_leaks`. The cases of the command stand in that class and run through `PR.main`.

**Places that state what `--records` reads, found by `grep` for `--records` outside the work items' directories and `tests/`.** `docs/running/what-a-script-gates.md` is the policy root's, held by `## Rule changes`. `skills/code-review/gate-to-pull-request.md` and the module docstring of `skills/code-review/scripts/pr_body.py` are rewritten in place (*Scope* item 4). `docs/forms/the-inspection.md`, `skills/implement/orchestration.md`, `skills/code-review/orchestration.md` and `lib/body_quotes.py` say that the command composes the part below the line and writes nothing, which holds, and none says what it reads of `pr.md`. No further place was rewritten.

**A departure.** `agentic pr-body --records` and the write form print the home-directory and worktree sentences only on a run that is not refused, as they print every other note, so a refused run shows its `refused:` lines alone.

**The phase boundary set.** The commands of the plan row's *Verified by* cell, each run to its exit code, at the phase's last code commit:

```
bin/test tests/lib/test_machine_paths.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/skills/test_run_path.py tests/skills/test_agentic.py tests/hooks/test_ask_under_automation.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py tests/behaviour/test_release_hygiene.py tests/behaviour/test_docs_line_wrap.py tests/text/test_the_rules_have_one_owner.py tests/github/test_publish_release_note.py -q
1605 passed in 64.18s (0:01:04)
```

That run was before the test names changed for `bin/agentic layout --check`. `bin/agentic layout --check` then printed `agentic layout: 193 files read, 0 refused, 77 declare no TARGET`, and `uvx ruff check .` and `uvx ruff format --check .` each exited 0. The files the rename changed, `tests/lib/test_machine_paths.py` and `tests/skills/test_pr_body.py`, ran again under `bin/test` and passed. The whole set was not run again after the rename. The suite over the whole tree is the broad gate's, and no census of `tests/censuses.py` other than the one each module file ends with ran over the tree.

**Seen red.** The cases of `Test__leaks` against `skills/code-review/scripts/pr_body.py` and `lib/machine_paths.py` as `5f6a980a7` holds them, the second not standing there: 21 of 22 failed: on an exit code of 0 where 1 is asserted, which is a run over a record that names the home directory ending in 0, on a missing `PR.MACHINE` or `PR._leaks`, and on one `refused:` line where two stand. The one that passed is `test_accepts_another_machines_path_and_a_neighbour`, which asserts that nothing is refused, so it takes its red from the mutant below.

```
bin/agentic red --from 5f6a980a7 --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k Test__leaks" skills/code-review/scripts/pr_body.py lib/machine_paths.py
agentic red: red (exit 1 with the paths as 5f6a980a7 holds them, exit 0 at HEAD 93776c7ed; 1 of 2 paths did not stand at 5f6a980a7, and 1 files of HEAD's were taken out; 6.2s): a file HEAD holds under the paths did not stand at 5f6a980a7, so a case that loads one fails at its import whatever the change did; read the failing line above
```

**Mutation of `lib/machine_paths.py`.** Eight mutants in one call: the boundary test removed, `-` and `_` not word characters, the root not refused, a relative path read, no `/` spelling, a kind named twice, no note for an unlisted worktree, and a trailing separator kept. The ninth is the pattern reading, a home directory of `/Users`, `/home` and `/tmp`, which the case that nothing of another machine is refused must catch, here run over the command's case.

```
bin/agentic mutate lib/machine_paths.py --replace 'if end == len(line) or not _word(line[end]):' 'if True:' --replace 'return char.isalnum() or char in "_-"' 'return char.isalnum()' --replace 'if path.dirname(normal) == normal:' 'if False:' --replace 'if not raw or not path.isabs(raw):' 'if not raw:' --replace 'for one in (spelling, spelling.replace("\\", "/")):' 'for one in (spelling,):' --replace 'if kind not in kinds and any(' 'if any(' --replace '    if not trees:\n        notes.append(TREES_UNREAD)' '    if False:\n        notes.append(TREES_UNREAD)' --replace 'for spelling in (raw.rstrip(separators), normal):' 'for spelling in (raw, normal):' --tests "bin/test tests/lib/test_machine_paths.py -q -p no:xdist -x"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (2.5s)
```

```
bin/agentic mutate lib/machine_paths.py --replace '    return _spellings(expanded, path)' '    return ["/Users", "/home", "/tmp"]' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -x -k accepts_another_machines"
1 failed, 241 deselected in 0.31s
```

**Mutation of `skills/code-review/scripts/pr_body.py`.** Eight mutants in one call: a link read, a non-UTF-8 file not skipped, the kinds of a line cut to one, the write form's refusal removed, the `--records` refusal removed, the write form's refusal dropped beside another, and each note dropped.

```
bin/agentic mutate skills/code-review/scripts/pr_body.py --replace 'if os.path.isfile(path) and not os.path.islink(path):' 'if os.path.isfile(path):' --replace '        except (OSError, UnicodeDecodeError):\n            continue\n        for number, kinds' '        except OSError:\n            continue\n        for number, kinds' --replace 'what = " and ".join(MACHINE.NAMES[kind] for kind in kinds)' 'what = MACHINE.NAMES[kinds[0]]' --replace '        if leaks:\n            raise Refused(leaks)' '        if False:\n            raise Refused(leaks)' --replace '    causes += [cause for cause in leaks if cause not in causes]' '    causes += []' --replace 'causes = refused.causes + [c for c in leaks if c not in refused.causes]' 'causes = refused.causes' --replace '    why = "; ".join(said for said in (why, unread) if said) or None' '    why = why' --replace '    note = "; ".join(said for said in (note, unread) if said) or None' '    note = note' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -x -k Test__leaks"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (27.3s)
```

**The run on the real path, taken at the phase's last code commit** for the two *Done when* items. `<clone>` is a `git clone --no-local` of the worktree, made in the crafter's scratch directory, and each command ran from `<clone>`'s root, `<scratch>` the crafter's scratch directory. Run 1 and run 2 follow the appending of one line naming the crafter's home directory, `git -C <home>/some/repo status`, as line 44 of `agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to/inspection.md`, and of one line `cd <clone> && ls` as line 15 of that item's `trail/phases/phase-1.md`. Run 3 and run 4 follow `git checkout` of the second file in `<clone>`. Each run exited 1, the body file `<scratch>/real-body.md` did not exist after the write form, and `grep -c -F` for the home directory over each run's output printed `0`.

Run 1, the line of the worktree's path:

```
bin/agentic pr-body agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to --records
refused: agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to/trail/phases/phase-1.md:15: names the path of a worktree of this repository; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root
```

Run 2:

```
bin/agentic pr-body agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to --body <scratch>/real-body.md
refused: agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to/trail/phases/phase-1.md:15: names the path of a worktree of this repository; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root
```

Run 3, the line of the home directory:

```
bin/agentic pr-body agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to --records
refused: agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to/inspection.md:44: names this machine's home directory; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root
```

Run 4:

```
bin/agentic pr-body agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to --body <scratch>/real-body.md
refused: agentory/threads/1797028410-agentic-red-gives-a-reason-its-refusal-does-not-hold-to/inspection.md:44: names this machine's home directory; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root
```
