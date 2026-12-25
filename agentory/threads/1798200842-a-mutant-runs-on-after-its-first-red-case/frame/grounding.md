# Grounding: a mutant stops at its first red case

## Policy clauses

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, "A document is cut by who opens it and at which step" | what H1 keeps and what goes to a docstring |
| `skills/agent-contract/SKILL.md` *15 A new case is not planted until it has been seen red* | A3: a stopped run shows nothing of a case after the first red one |
| the owner's limit in the spawn: no agent is told to read or check less to save tokens, and text that leaves the file stands where a party that needs it is sent | H1 (e), (g) and (j) stay in the file, because a party acts on them; `## Removes` holds only what no step acts on |

## Facts

- **What produces the symptom.** The command does not stop the cases itself. The example in `skills/verify/agentic-mutate.md` has no `-x`, and the sentence that asks for it stands far below the example, in the paragraph on several mutants. `agents/inspector.md` and `skills/code-review/SKILL.md` name neither the flag nor the batch. `skills/implement/SKILL.md` names `-x` alone, which is pytest's.
- **The verdict is the same with the flag, and the time is not.** executed, with `agentic mutate unit.py`, two `--replace` pairs and `--tests "uv run --no-project --with pytest python -m pytest test_tmp_unit.py -q -p no:cacheprovider"`, on a scratch module whose first case fails at once and whose two others sleep 3 s. Without `-x`: both red, 6.3 s each. With `-x`: both red, 0.2 s and 0.3 s. The kept output without the flag names three failed cases, and with it one, which is the ground of A3 and of the second row of *Cases left out*.
- **One pair that does not land refuses the whole batch and names itself.** executed: `refused: pair 2: OLD occurs 0 times in unit.py`, exit 2. This is the ground of A6.
- **Flags of other runners.** executed: `go help testflag` prints "-failfast Do not start new tests after the first test failure", and the help of the Vitest that Owlery installs prints "--bail <number> Stop test execution when given number of tests have failed". Node's own `node --help` prints no such flag for its test runner.
- **The docstrings already hold what leaves the file**, except H5's fact: read in `skills/verify/scripts/mutation_check.py`, `skills/verify/scripts/mutation_copy.py` and `skills/verify/scripts/mutation_output.py`.
- **A `refused:` line on a left copy names the copy.** Most of these lines also say where the original's bytes stand. The line of a copy that another run holds does not, so A7 stays in the file.
- **Checks of the tree a text of this work meets.** `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses 15 consecutive words shared by two rule documents, fenced blocks and headings left out, so H3 and H4 cite the command's file and do not repeat it. `tests/behaviour/test_docs_line_wrap.py` holds the line width.

## Alternatives dropped

| Approach | Failure scenario | Why dropped |
|---|---|---|
| `agentic mutate` adds the stop flag to `--tests`, or ends the cases at the first failure itself | the runner stands behind a wrapper such as `bin/test` or `node scripts/<runner>.mjs`, so the script guesses the runner from words and passes a flag it may refuse; each mutant then reads `no baseline` | a script does not guess from words (`skills/core/SKILL.md` *The rule a mechanism is kept against*) |
| the script prints a hint where a red run held no stop flag | it needs the same guess, and prints on every run of a runner that has none | the same clause |
| the one-mutant example keeps its place and gains `-x` | an agent copies the first example it meets and makes one call for each mutant, as the inspector the issue names did | a batch with one pair is the single run, so one example serves both |
| the flag and the batch stated in full in `agents/proofer.md` and `agents/inspector.md` | one fact in three places, and the runner's flags go stale in two | each cites the command's file, which the party opens before its run |
| the statement on `refused:` and `not restored` lines moves to the docstring too | a party meets such a line, the file it was sent to says nothing, and the mutant stays in the tree | the owner's limit |
