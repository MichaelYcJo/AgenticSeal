# Phase 1: 1797469223-the-readers-take-the-aicd-spellings

## What this phase found

**The frame holds, as its correction rows correct it.** The tree at `76b971d2` matched `frame/design.md` G1, G3 and G6: the block readers reach the blocks through `lib/fields.py`, `checks_release.py` compares with `lib/fields.py`'s opener, and `git grep -n -i aicd` printed nothing before the build. The judged document is `skills/implement/SKILL.md` *The frame is judged before it is built to*.

**One departure: the core's new wording is shorter than the frame's.** *Scope* item 3 gives the three sentences as the build writes them. Written as given, `skills/core/SKILL.md` grew by 147 bytes and `tests/lib/test_core.py`'s case `test_the_trees_core_stays_under_the_harness_cap` failed: the session-start hook's output reached 10,144 characters against the cap of 10,000 in `lib/core.py#CAP`. The core had 9,744 bytes at the base, so the new wording may grow it by 2 bytes at most. The build kept each decision the frame's wording states and cut its words: a spelling is the form's, a second spelling stands only across a rename of the line, and no script reads a label in a spelling no form gives. It dropped the clause "so that a record or a commit is read alike whichever spelling its writer used" from the core. `docs/running/what-a-script-gates.md` *Which gate a script holds* keeps that clause through its second operation, written as `frame/design.md` `## Rule changes` gives it. The core as written:

> A script holds a gate only on a fact it reads exactly: an exit code, a parser's result, or a line of the plugin's own forms in a spelling its form gives, a second only across a rename. It names as not read a line or a file that looks like one of its form's and is not one, and decides nothing on it. No script reads a label in a spelling no form gives: what such a line meant is the judgment of the agent that reads the text.

The reader is the proofer, who holds this wording against the frame's and against Q1's answer, and the owner, who answered Q1 **Rewrite**. The frame line this contradicts is `frame/design.md` *Scope* item 3, whose wording of the core does not fit under the cap. No statement of the frame outside that item is touched, so the orchestrator's correction row, if one is written, names that item.

**Gaps of the frame filled.**

- The opener's spelling in `lib/fields.py`: `INFO` and `OPENER` stay the one pair a command writes, and `INFOS` and `OPENERS` are the pair the reader takes. This is H2 as stated, and it is a choice the frame left to the build since the names are no one else's to read. `checks_release.py` compares with `OPENERS`.
- Two statements of the old fact stood outside the files the frame names: the docstring of `skills/implement/scripts/close_blocks.py` ("A fence whose info string is `iadd` and whose line is not the opener") and `lib/blocks.py`'s "a `iadd` block" (an article only). The first states what a reader takes, so it now names both openers. Reader: the proofer.
- `skills/code-review/scripts/chain_check.py` and the messages of `checks_release.py` (`NO_BLOCK`, `NOT_RUN`) name the form as "an `iadd` block", and no sentence in them states what a reader takes, so none changed, as H4 says.

**What the build found about each case.** The existing case `Test_assemble::test_accepts_pairs_and_writes_the_block_the_reader_reads` already pinned the opener `assemble` writes, and the build added assertions on `OPENER` and `OPENERS` to it. Each new case reads the opener as a pair of texts that differ only in the opener, so a case of reading is red against the old reader through its refusal or its missing block and not through an import.

**Seen red.** Each new case of reading, run against the paths as `76b971d2` holds them:

```
bin/agentic red --from 76b971d2 --tests "bin/test tests/lib/test_fields.py tests/skills/test_checks_release.py tests/skills/test_chain_check.py tests/skills/test_close_blocks.py -p no:xdist -q -k 'aicd or both_openers or names_both or Aicd or AICD or aicd'" lib/fields.py lib/blocks.py skills/code-review/scripts/checks_release.py skills/implement/scripts/close_blocks.py
agentic red: red (exit 1 with the paths as 76b971d2 holds them, exit 0 at HEAD d4d3f40a; 0 of 4 paths did not stand at 76b971d2, and 0 files of HEAD's were taken out; 1.7s)
```

The run listed 15 failures at the base and 1 pass, the parameter `aicds`, which is no near fence and passes at both commits by design.

**Mutation claims.** The unit this phase adds is `lib/fields.py`'s `OPENERS` and `INFOS`, with the opener `assemble` writes (H2). `agentic mutate` broke, in one call, the written opener (to `aicd`), the reader's opener test (back to the one opener), the near-fence test (back to the one info string), the info strings the reader takes (to `iadd` alone) and the sentence of the notice that names both openers. Each is red under the cases of `tests/lib/test_fields.py`, `tests/skills/test_chain_check.py`, `tests/skills/test_close_blocks.py` and `tests/skills/test_gate_file.py`:

```
bin/agentic mutate lib/fields.py --replace 'OPENER = FENCE + INFO' 'OPENER = FENCE + "aicd"' --replace 'if lines[first] in OPENERS:' 'if lines[first] == OPENER:' --replace 'words[0].casefold() in INFOS' 'words[0].casefold() == INFO' --replace 'INFOS = (INFO, "aicd")' 'INFOS = (INFO,)' --replace '`iadd` or `aicd` alone on the line' '`iadd` alone on the line' --tests "bin/test tests/lib/test_fields.py tests/skills/test_chain_check.py tests/skills/test_close_blocks.py tests/skills/test_gate_file.py -p no:xdist -x -q" --out "<scratch>/mut-fields"
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (71.0s)
```

The seam of `checks_release.py` with `lib/fields.py`, which the file loads through `lib/sibling.py`, was broken with the one comparison it makes. Its two new cases fail on it, `Test__plugin_line::test_accepts_the_release_of_a_last_block_opened_with_aicd` the first:

```
bin/agentic mutate skills/code-review/scripts/checks_release.py --replace 'if lines[i] in FIELDS.OPENERS]' 'if lines[i] == FIELDS.OPENER]' --tests "bin/test tests/skills/test_checks_release.py -p no:xdist -x -q" --out "<scratch>/mut-cr"
red: the cases failed against the mutation (exit 1) (13.2s)
```

The run's `-x` stopped at the first failing case, `Test__plugin_line::test_accepts_the_release_of_a_last_block_opened_with_aicd`, which the mutant's output file names.

**Suites.** The commands of the plan's *Verified by* cell, over the five named test files and each further test file that `git grep -l -F -e <path> -- tests` lists for a file the phase changes (`lib/fields.py`, `lib/blocks.py`, `skills/code-review/scripts/checks_release.py`, `skills/implement/scripts/close_blocks.py`, `skills/core/SKILL.md`, and the three documents of `## Rule changes`): `bin/test <the files> -q` ran 3,481 cases in the run after the core's wording first grew and failed twice. One failure was `tests/lib/test_core.py` (the departure above). The other, `tests/behaviour/test_chain_hooks_hardening.py::test_every_spec_directory_that_reached_the_ladder_has_an_overview`, asked for the `gaps.md` this commit writes. Each passed in the run after it: `bin/test tests/lib/test_core.py -q` passed 24 cases after the cut, and the `gaps.md` check passes with the file in place. The `Fast checks` command ran once over the tree: ruff check, ruff format check, `bin/agentic layout --check tests` and `bin/agentic rules --check` each exited 0. The broad gate is the orchestrator's.

**The run on the real path (S1, S4).** In a clone of the branch under the scratch directory, with HEAD checked out as the work item's branch `fix/1691-...` of an item already in the tree, the opener of each `iadd` block of that item's two round records, `inspection.md` and `trail/gate.md` (9 blocks) was rewritten to `aicd` in the working tree. `python3 skills/code-review/scripts/chain_check.py --baseline 76b971d2 --worktree` printed the same 10 lines and exited 0 before and after the rewrite. `GITHUB_ENV=<file> python3 skills/code-review/scripts/checks_release.py --into <dir>` printed the same line and exited 0 before and after: `the checks run from the pin, release <the clone's own>: the last run block of ... holds no `plugin:` line`. A reader that did not take `aicd` would have printed "holds no `iadd` block", as the red run shows. The item's round records name commits the clone cannot resolve, so the lines of the check are about those commits and not about the opener; the comparison is of the output before and after, which is what S1 and S4 ask.
