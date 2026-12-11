# Implementation Plan: agentic red misreads a case-only directory and a silent git (#1948)

## Technical context

The tree as read at `54f7bf1b5`.

- `skills/verify/scripts/revert_check.py`, the module of `agentic red`: its docstring, which states the refusals and the three exits; *planned*, which judges the names before anything is written (`frame/design.md` G2); *main*, *red_run* and *_verdict_line*, which ask git after the first write (G6); and *main*'s split of `--tests` before its `try` (G7).
- `lib/gitcmd.py` *Failed*, a `SystemExit` at exit 1, which this work leaves as it is (`frame/design.md` *Scope* item 6).
- `tests/skills/test_revert_check.py`, the module's cases, and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, which classifies what `agentic red` reads (G12).
- `agentory/threads/1796913160-a-crafter-costs-twice-a-plain-session-for-the-same-frame/frame/design.md` *Rule changes*, the pending `add` of the `agentic red` row (G10).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Judge each name a file of the commit takes by what answers to it on disk, compared with HEAD's entries by the device and inode `os.lstat` reports (`frame/design.md` *Scope* item 1) | An untracked hard link to a file HEAD tracks reads as HEAD's, so its refusal says nothing needs to move where an untracked name does; the run is still refused at exit 2. On Windows the reading stands on `os.lstat`'s device and inode for NTFS entries, which no machine of this run measured (`frame/questions.md` Q1) | chosen: the file system is the one reader that knows which names it reads as one, so the rule names no fold. G1 and G3 show two folds, case and Unicode normalization, that one reading answers. G4 shows that where the file system tells two spellings apart, a run over them measures, so a refusal there costs a run and saves nothing |
| Keep the comparison by spelling and fold a directory's prefix too, round 3's paste-ready fix for finding 1 of #1926 | G3's worlds N1 and N2 are still told to move HEAD's entry out of the work tree, and each further fold a file system applies is the next finding of the chain | rejected: it answers one more shape, which `skills/code-review/orchestration.md` *A chain of findings that reaches its third finding stops the fixes* names as the signal to decide what the mechanism reads |
| A wider spelling key, Unicode normalization then `str.casefold`, compared on every file system with HEAD's files and directories | A fold the key does not name is the next edge, and round 3 called its own list of folds a sample. On a file system that tells the spellings apart, the key refuses runs that measure (G4) | rejected: it keeps a list of folds in code, which grows by one per finding |
| Both readings: the identity of *Scope* item 1, and the spelling key on every file system | Two readings of one question disagree wherever the file system tells two spellings apart, and the spelling half keeps the edges of the row above | rejected: the spelling half adds refusals G4 shows are not needed, and keeps a list of folds |
| Read git's `core.ignorecase` and `core.precomposeunicode` to learn whether the file system folds | git writes both once, at `git init` or a clone, for the file system it found then. A work tree moved to another volume or an edited config makes them wrong, and they name two folds only | rejected: they report a setting, and the question is what the file system does now |
| One exit for every ending of `main` but `red` and `not red`, and no git command after the first write but the write, the put-back and the reads that judge whether the paths are back (`frame/design.md` *Scope* item 2, H1, H3) | An error raised while the `could not run` line itself is said can leave nothing printed; the exit is still 2 | chosen: G5, G6 and G7 show three producers of exit 1 in one function. A rule on the function's exit closes the class, an error raised inside an arm among it, and reading the line's values before the first write keeps git's own failure out of the line that reports it |
| Round 3's paste-ready fix for finding 2 of #1926 alone: the error arm reads the marker's path that the run read before writing | G7's unclosed quote still ends at exit 1, and so does a git that stops answering after the put-back, at the verdict line's short hashes (G6) | rejected: it closes one producer of three |
| Catch `gitcmd.Failed` around each git command that runs after the first write | An error of another type raised in an arm, G7's `ValueError` among them, still leaves `main` at exit 1, and each new call site is one more place to guard | rejected: one guard per call site, where the class is the function's exit |
| A refusal of its own for an unclosed quote in `--tests` | It ends the one shape G7 measured, and the next error before the `try` is the next case | rejected: the rule of the chosen row above already ends it at exit 2 under a line opening `agentic red: ` |
| The marker keeps its path, its format and its fields (`frame/design.md` *Scope* item 9) | None found: no value the change reads before the first write has to survive the process | chosen: a marker an older build left is read as before (S10), and no reader of the marker changes |
| Where the reading of *Scope* item 1 gets no answer from the file system for a name, for a reason other than that no entry stands there | Treated as a free name, the run writes where it could not read; treated as refused, a person is stopped where the write might have worked | chosen: refused at exit 2 naming the file and the error, since the module docstring has the command refuse wherever it did not run both runs, and a wrong `red` lets a case that pins nothing stand |
| How a case finds whether its temporary directory's file system folds case or reads two Unicode spellings as one, and how it reports the branch it did not run | None found | left to the build: each CI leg runs the branch its file system gives, and no program and no later phase reads which one ran beside the case's own result |
| Each further place, outside the policy root, that states the two refusals, the endings or what `agentic red` reads and that G11's searches did not print | A place the build does not find keeps the old reason, and the next reader is told to move HEAD's entry | left to the build: the proofer of the round reads each place the build found and rewrote, in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `agentic red` judges a name HEAD holds by what the file system answers for it, and ends every error at exit 2 with its own last line. `frame/design.md` *Scope* items 1 to 5; H1, H2 and H3 | Suites: `bin/test tests/skills/test_revert_check.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_shrunken_corpus_declines_to_judge.py -q -p no:xdist`. Each new case seen red against the code before the fix with `agentic red`, as contract rule 15 states. #1948 *Done when* 1, on the real path: `bin/agentic red --from <base> --tests "<python> check.py" pkg` in a fixture repository on the build machine's disk, whose base tracks the file `pkg/Util` and whose HEAD tracks `pkg/util/__init__.py`, ends at exit 2 with H2's refusal of HEAD's entry and `git status --porcelain --ignored` printing nothing after it; and the same world on a case-sensitive APFS volume the build makes under its scratch directory with `hdiutil create -fs "Case-sensitive APFS"` and detaches after, as G4 did, ends at a verdict with the same empty status (S2). #1948 *Done when* 2, on the real path: the same command in a fixture repository whose `PATH` holds git only as a link that the cases' first run removes, as G5 did, ends at exit 2 under a last line opening `agentic red: could not run` that names the marker; and the class that *Done when* 2 names is held by the cases of `frame/design.md` S11, an error of a type no arm names raised before and after the first write, a `SystemExit` that is no `gitcmd.Failed` with a code other than 0 and 2 and a plain `Exception` subclass among them, each ending at exit 2 under `agentic red: could not run`, seen red with `agentic red` or, where the code before the fix already ends it at 2, with `agentic mutate` on the unit the fix adds. The Windows run of the cases needs a platform the build's machine lacks, so the orchestrator takes it from the pull request's Windows legs of CI (`frame/questions.md` Q1) | `d04309322` |

## Overlap with the release

Neither the spawn nor #1948 names another work item of the release, so no row is written.

## Operational impact

No migration, environment variable or dependency is added. These behaviours a person sees change:

- On a file system that tells two spellings apart, as Linux's usually does, `agentic red` now runs over a file the commit holds whose name HEAD holds in another spelling, where it refused before (`frame/design.md` G4).
- On a file system that reads two spellings as one, as macOS's and Windows's do by default, the refusal of such a name says that what stands there is HEAD's and that nothing needs to move, where it asked the person to move HEAD's entry out of the work tree.
- An error that ended `agentic red` at exit 1, with no line of its own, now ends at exit 2 under `agentic red: could not run`.
- A `--tests` that names no command now ends on stdout under `agentic red: refused`, where argparse ended it on stderr. The exit stays 2.
- A file the commit holds and HEAD does not whose name the file system gives no answer for is refused at exit 2, naming the file and the error.
- Where a directory on the path of a file the commit holds stands on disk as a file HEAD tracks outside every named path, the run is refused at exit 2 as HEAD's entry. Before, it ran to a verdict and left that file deleted.
- Where it stands as an ignored or untracked file, the run is refused at exit 2 with a request to move that file out. Before, the run removed it.

Platforms the build cannot run: Windows (`frame/questions.md` Q1), and Linux, which the pull request's CI legs run. The change puts no question in front of a person.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-11 | What did the reading of the frame against the issue propose? 1 proposal: 0 agree, 1 agree with a change, 0 reject | The reading read the frame at `b895bfa90`; the framer folded its answer, scenario S11 and its cell of *Phases* row 1, at `695e86f95` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-11 | Does the item keep one review? No: it takes the default of three finding rounds, since the frame narrows an existing test, the `case` parameter of `test_refuses_a_file_the_commit_held_where_head_tracks_its_name` (`frame/design.md` *Removes*) | `routing.md` *Why this way*, the **Review** row, names this condition | `skills/implement/orchestration.md` *Under agentic*, the **Review** bullet |
