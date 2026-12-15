# Design: two crafters read one phase's boundary set two ways (#1979)

## Grounding

The tree as read at `ead72190`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | The one home of the set a phase's builder runs, which `agents/crafter.md` step 7 sends the crafter to. *Scope* item 1 amends this section and no other text. |
| `skills/implement/framing.md` *A phase is verified by its suites, and each promise by a run on the real path* | A *Verified by* cell names the command of each suite, and "Which test files of a suite the phase touches is the build's to find." The framer's texts already say this, so the work leaves them as they stand (`frame/plan.md` *Alternatives considered*, the row on the framer's texts). |
| `skills/implement/SKILL.md` *Document layout* | The policy root is `docs/`, and this work changes no document there, so `## Rule changes` holds the no-change block. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | Whether a plan row names a file or a class of files is a question of meaning, so no script decides it (`frame/plan.md` *Alternatives considered*, the row on a script). |

Below, `<measure>` is the directory of this machine that holds the measurement data of #1940 and #1926, and `<projects>` is the directory where Claude Code keeps this machine's session transcripts. A run directory is `<measure>/e2e/<run>`. Each crafter transcript is the one sub-agent transcript of the run's session, `<projects>/<project of the run's clone>/<session id>/subagents/agent-<id>.jsonl`, and the session id is the one in `<measure>/e2e/<run>/run.json`.

**G1. The *Phase boundary* row is the same at v0.59.0, at v0.60.0 and at `ead72190` (executed).** `git show "<tag>:skills/verify/SKILL.md" | grep -n "^| Phase boundary"` printed the same line, line 214, for both tags, and `diff` of the v0.60.0 line against line 214 of the worktree printed nothing. For the plan's last phase, the row gives "the cases its plan row names and each test file the phase changed". It gives "each test file that reads a path the phase changed and the tree-wide test files" to the broad run where the `Broad gate` key's command runs their suite, and they stay in the set where it does not.

**G2. Both crafters read that row as it stands (executed).** `grep -o "| Phase boundary | [^|]*|"` over a text dump of each crafter transcript printed the same line, the row of G1, once for each.

**G3. The frame both runs built is a plan of one phase, so its phase is the plan's last phase (executed).** The frame is Owlery work item `1796730553`, the frame commit that `docs/experiments/2026-12-14-iadd-after-the-record-and-party-changes.md` *Method*, the bullet **Sides.**, names. `git show <frame commit>:<thread>/frame/plan.md` in the clone of run `crA3` prints one phase row. Its *Verified by* cell first names a class of files: "`node scripts/test-in-electron.mjs test/<file>` for each file `node apps/desktop/scripts/tests-reading.mjs <paths>` lists for the phase's paths". `tests-reading.mjs` is Owlery's command that lists the test files that read given paths. The cell then names files by name: `route-change.test.ts`, the route's test files of its G5, `word-tries.test.ts`, `citations.test.ts` and `file-sizes.test.ts`.

**G4. Asked 1, A2: the crafter ran the ten files the cell names by name, and said it took the reading from the row's clause for the last phase (executed and read).** A2 is run `crA2`, from 05:59Z to 06:27Z on 2026-12-14 (`start` and `end` of its run directory), session `9ad6f375`. Its transcript shows these steps, read by command from the dump:

- It ran `tests-reading.mjs` over its seven changed paths, and the listing printed 151 files.
- It checked which of ten names the listing printed. `word-tries.test.ts` and `chain-routing.test.ts` were not among them.
- It ran those ten files in one call of `node scripts/test-in-electron.mjs`.

Its `trail/phases/phase-1.md` states the reading and the text it came from (read): "This is the plan's last phase, so the plugin's `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, the *Phase boundary* row, gives each file that reads a changed path to the broad run, whose `node scripts/gate.mjs` runs that suite. The phase ran the ten files the cell names by name, and `gaps.md` names the rest for the broad run."

**G5. Asked 1, S6: the crafter ran each file the listing printed, and the files only the cell names, and its records state no reading (executed and read).** S6 is run `crA3`, from 13:45Z to 14:25Z on 2026-12-14, session `a2b7dee5`.

- It ran `tests-reading.mjs` over its six changed paths. The listing printed 151 files: 6 of the layer `logic`, 9 of `process`, 60 of `daemon`, 32 of `pty` and 44 of `app`.
- It ran the 107 files outside `app`, with `word-tries.test.ts`, in one background run under `node scripts/test-in-electron.mjs`. The run started at 14:13:40Z, its wait ended at 14:16:20Z, and 108 files passed.
- It ran the 44 built-app files under `OWLERY_BACKGROUND=1 pnpm run test:app` in a second background run. That run started at 14:16:49Z and was read at 14:20:22Z: 39 files passed and 5 were skipped by design.

Its `trail/phases/phase-1.md` lists these runs and gives no ground for the set. The transcript's thinking blocks hold no text. So the text it acted from is read from what it ran, and no sentence of its records states it (read). Its set is the cell's class with the file that only the cell names, so it read the cell's class as part of "the cases its plan row names". It found A2's files in the shared scratch leaf `phase-1` and wrote its own into `phase-1-2` (#1980). Its listing came from its own run over its own paths, and no command of the transcript reads A2's listing (executed, `grep` over the dump).

**G6. Asked 2: the texts mean A2's reading, and the row leaves the other one open (read).** The `feat:` commit `922fa0ad` of #1926, which `refs/heads/main` holds, put the last phase's set in the row. Its message carries the frame commit's subject, which says "the last phase leaves the wide test set to the broad run". The docstring of the case in `tests/text/test_broad_gate_rule.py` that pins the row's clause for the last phase says the row "gives the plan's last phase its own files, and leaves the rest to the broad run only where the `Broad gate` key's command runs their suite". The row says that in its clause for the last phase. The row does not say whether a plan row that names the files that read a changed path as a class, by a command that lists them or in words, makes those files cases of the set. A2 read them as the broad run's, and S6 read them as cases. No sentence of the plugin's texts decides between the two: `grep -rn "Tests reading paths\|reads a path the phase changed\|reads a path the fixes changed\|plan row names\|plan's row names"` over `*.md` and `*.py` printed only the two rows of the section and their pins (executed).

**G7. Owlery's broad gate runs both kinds of file that S6 ran, on this frame (read).** `agentory/config.json` in the run's clone names `node scripts/gate.mjs` as `Broad gate`. Its course, the header of `scripts/gate-course.mjs` at the frame commit, runs the test files the change reaches through the same listing. It also runs each built-app file where the change holds a path of the `test:app` entry of `Check inputs`, which includes `apps/desktop/src/`. So under A2's reading the frame's phase runs the files the cell names by name and the files the phase changed, and the broad run runs the rest of the 151.

**G8. What produces the symptom (read).** The extra tokens and minutes come from S6's two runs of the class (G5). S6 took the class from the frame's cell under the row's words "the cases its plan row names" (G6). That producer stands in the repository, in the row's wording, and it is what the issue asks to change. The issue's figures, 0.49M tokens and 4.1 minutes, are its own reading of #1926's measurement and were not reopened here. They need no answer for this frame, because the plan does not depend on their size.

**G9. Frames that name the class exist despite the framer's guide (read).** `skills/implement/framing.md` already leaves the test files of a suite to the build, and the frame of G3 still names the class. So a builder's rule meets frames that name the class, and the frame of the run that *Done when* asks for is one of them.

**G10. Other places that state or cite the set hold as they stand (executed).** `grep -rn "Phase boundary\|phase boundary"` over `*.md` and `*.py`, and the search of G6, run outside the work item's own records, printed these places:

- `agents/crafter.md` step 7, `skills/implement/SKILL.md` (the paragraph opening **Find the runner, and type the narrow form.**), the opening of `skills/verify/SKILL.md`, and `CONTRIBUTING.md` (the paragraph that names the files declaring no `TARGET`). Each cites the row or names the tree-wide files, and none states what a plan row names, so each holds.
- `tests/text/test_broad_gate_rule.py`, whose last-phase case pins phrases of the row's clause for the last phase. A build that rewrites a pinned phrase changes its pin in the same commit (contract rule 19).
- No document of `docs/` outside `docs/experiments/` states the set. `grep -rn -i "last phase\|plan row\|tree-wide\|reads a path"` over `docs/method`, `docs/running`, `docs/forms`, `docs/layout`, `docs/releasing` and `docs/checks` printed only the changelog paragraphs of `docs/layout/the-record-layout.md`.

**G11. The checks that read the phase's commit (read).** `agentory/config.json` `Broad gate` is `uvx ruff check . && uvx ruff format --check . && uv run --no-project tests/run_tests.py -q`. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a passage pasted into a second file. No check bounds the size of `skills/verify/SKILL.md`. The `Document token ceiling` key reads the policy root's documents through `agentic fold` (`README.md`).

## Scope

In:

1. `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* gives the set for the plan's last phase in one reading, A2's, as G6 shows the texts mean. The cases and test files that the phase's plan row names by name are cases of the set. A file the plan row names only as a member of a class, by a command that lists the files or in words, is a case of the set only where the row would keep it there anyway. So each member that reads a path the phase changed, and each tree-wide test file, goes to the broad run on the row's terms, and stays in the set where the `Broad gate` key's command does not run its suite. A member of the class that is neither of those stays in the set. This section is the only text the work changes. The places of G10 hold as they stand. Rows 1 to 4 of *User scenarios & acceptance*.
2. A case that reads that section in the tree pins the sentence of item 1. It is seen red with the sentence deleted (contract rule 15).

Out:

- The framer's texts, `skills/implement/framing.md` among them. They already leave the files to the build (G9), and a change there does not reach a frame already written, such as the frame of G3 (`frame/plan.md` *Alternatives considered*).
- The *Review rounds 1..n* row and `skills/implement/fix-pass.md`. A fix pass's set names no case of a plan row, so the second reading of G6 does not reach it.
- How a builder tells whether the `Broad gate` key's command runs a suite. Neither transcript reads that two ways. A2 named Owlery's gate, S6 stated nothing, and the 151 against 10 of the issue comes from the class (G4, G5, G7).
- The rest of #1926's cost on S6, about 0.98M by the issue's reading. #1974 closed #1926 with it.
- The time test runs take in general, which is #1968's subject.
- The Owlery frame itself, which is another repository's record.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| 1. A last phase whose plan row names the class by a listing | Given the frame of G3, when a crafter builds its one phase under this work's text, then it runs the files the cell names by name and each test file the phase changed. It leaves the files that only the listing names to the broad run, because Owlery's gate runs both of their suites (G7). | The orchestrator's measured crafter run (`frame/plan.md` *Phases*, phase 1), and the case of *Scope* item 2 |
| 2. A member of the class whose suite the broad gate does not run | Given a last phase whose plan row names the class, when the `Broad gate` key's command does not run a member's suite, then that member stays in the set and runs under its own suite's command. | The case of *Scope* item 2, reading the section in the tree |
| 3. A file named by name that also reads a changed path | Given a last phase whose plan row names a file by name, and that file reads a path the phase changed, then the file stays in the set. | The case of *Scope* item 2 |
| 4. A phase that a later phase builds on | Given such a phase whose plan row names the class, then its set holds the class as before, since the row already gives that phase each test file that reads a changed path. | The case of *Scope* item 2, and the row's existing pins (G10) |

## Data & interfaces

The work has no handover. It has one phase, and the result its rule gives a builder is stated in rows 1 to 4 of *User scenarios & acceptance*.

## Rule changes

- nothing
  why: The work changes `skills/verify/SKILL.md`, a skill outside the policy root `docs/`, and no document of `docs/` states the set a phase's builder runs (G10).

## Removes

- nothing
  why: The work adds no mechanism. It states, in the section that already gives the last phase its set, how a class that a plan row names is read. No text, case or check stood on the other reading (G6, G10).

Framed 2026-12-15 by framer, before the build.
