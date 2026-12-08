# Implementation Plan: 1796686163-close-blocks-are-placed-by-code

## Technical context

The tree as read at `bbab6130c`.

- `skills/code-review/scripts/chain_check.py`: its reader of a round record
  splits `## Findings` into one section per `### <n>.` heading and returns
  each finding with its verdict, `open` where it holds no close block; the
  command reads the record through it (`frame/design.md` G1).
- `lib/fields.py`: the one statement of the `iadd` grammar, with the close
  block's kind and a builder that refuses what the reader refuses
  (`frame/design.md` G2).
- `lib/sibling.py`: how one script of the plugin loads another by its path
  from the plugin's root (`frame/design.md` G1).
- `skills/implement/scripts/agentic.py`: the table of subcommands
  `bin/agentic` dispatches through (`frame/design.md` G3).
- `skills/implement/fix-pass.md` *The close blocks, last*, and
  `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
  crafter, and a fix pass resumes the implementer*: the texts the writers
  of close blocks follow (`frame/design.md` G6).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The writer of the closes, the fix pass or the orchestrator, writes one `closes: <n>` block per finding into a closes file outside the tree (H1) and runs `agentic close`, which places each block in its finding's section through the pull request check's own reader and refuses a second close and a close of a finding not open (H2) | A closes block names the wrong finding's number. The command places it, since the number is open; the round that follows the pass reads each close against its finding and finds it, as it finds a wrong close today | chosen: no close block is written into the record by hand, and a refusal reaches the party that can correct it inside the same spawn, since the writer runs the command itself. The writer of each block and the commit of the record stay as `docs/forms/the-round-record.md` *The round record* states them |
| Keep the structure: the fix pass appends its close blocks by hand, and runs the chain check over the record before it hands back, so a misplaced block is refused earlier | The pass places a block outside its finding, the check names it, and the pass moves it by hand; the next pass does the same, since nothing changed what makes the error. The premise that keeps hand placement, that it errs rarely enough, is the issue's report of two Owlery releases against it (`frame/design.md` G5), and the orchestrator's `--worktree` run already refuses the block before the pull request in this plugin (`frame/design.md` G4) without ending the class | rejected |
| The fix pass hands its closes back in its hand-back message, and the orchestrator places them, as Owlery's #869 has its daemon do | The orchestrator, a model and not code, copies the closes from the message into a file, so a block is again written by hand; a refusal found then costs a resume of the crafter. Owlery's daemon is code that runs between the agent and the record, and this plugin has no such code between the spawn and the orchestrator's commit | rejected |
| One run per finding, with the verdict, the answer and the location as arguments: `agentic close <record> <n> --verdict ... --answer ...` | An `answer:` holds backticks, quotes and `$`, so a shell argument cuts or expands it, and contract rule 21 asks for plain POSIX command lines; several findings take several runs, so a refusal in the third leaves two placed | rejected |
| The close block names its finding by a line of its own, so where it stands no longer matters | The record's form changes for every reader of it, the pull request check, `agentic pr-body`, `agentic path` and `.github/scripts/finding_counts.py` among them, and every record an earlier release wrote lacks the line | rejected |
| Placement as a flag of `chain_check.py` | `chain_check.py` is the pull request check, whose subject is reading the records; a writer in it puts a second subject into one module, which *A new subject lives in a module of its own* refuses | rejected |
| The command also commits the record | The orchestrator commits each step's close blocks together, once, after reading the pass's hand-back (`docs/forms/the-round-record.md` *The round record*, the paragraph on one writer); a commit by the command adds a record commit per run and takes the record out of the orchestrator's reading | rejected |
| A block whose number two `### <n>.` headings of the record carry is placed under the first of them, the one the round reader returns | The reader refuses the second heading whatever is placed (`skills/code-review/scripts/chain_check.py`), so the command would exit 0 on a record the pull request check still refuses. The number also names two findings, and nothing in the closes file says which one the writer closes. H2 refuses the number instead | rejected |
| The command also refuses a `fixed` commit the branch does not hold | The chain check's records arm already reads it at the orchestrator's `--worktree` run and at the pull request (`frame/design.md` G4), and the issue names placement alone | rejected |
| The number of blank lines around a placed block, and whether it goes before the trailing blank lines of its section | No reader breaks on either way: the round reader reads a block by its fence wherever it stands in its finding's section (`frame/design.md` G1), and no reader counts blank lines | left to the build |
| The name and the place of the closes file inside the writer's scratch directory | No reader breaks on either way: the writer passes the path to the command, and no other party reads the file | left to the build |
| Each place outside the policy root that states how a close block reaches a round record beyond the list of `frame/design.md` G6, and each sentence a case pins that *Scope* items 4 and 5 rewrite | The proofer of the round after the phase reads which places the build found and changed, in `trail/phases/phase-1.md` under `## What this phase found` | left to the build |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A fix pass, and the orchestrator where it closes a finding with no fix pass, put close blocks into a round record with a command instead of by hand: `agentic close` reads a file of `closes: <n>` blocks, places each at the end of its finding's section, and refuses a second close, a close of a finding that is not open and a block the grammar refuses, writing nothing then. *Scope* items 1 to 5; H1, H2 | The pytest suite, `bin/test <files> -q`, over the test files of the set the change falls in, `tests/skills/test_close_blocks.py`, `tests/lib/test_fields.py`, `tests/skills/test_agentic.py` and the `tests/text/` cases of `frame/design.md` G6 among them; `agentic layout --check` over the new test file. S1 to S13 are each held by a case that runs the command over files it writes. On the real path, from the phase's tree: `bin/agentic --help` (S13); `bin/agentic close` over a copy, in the crafter's scratch directory, of a round record a release tag holds with one finding's close block taken out, and a closes file for that finding (S1, S12); the same run again, which refuses the second close and leaves the record's bytes as the first run wrote them (S3); and a run whose closes file names a number the record holds no finding for (S4). S14: a case reading `skills/implement/fix-pass.md` and `skills/code-review/orchestration.md` in the tree holds the rule before the merge. What a fix pass does under that text is first applied by a later act, the first fix pass of a run on the release that carries this work, since a crafter spawned in this run follows the installed release's text and types its `agentic` (`frame/design.md` *Grounding*, the row of `CLAUDE.md`); the orchestrator of that run takes it | 26aa11e60 |

## Overlap with the release

Read with `gh issue view` on 2026-12-08: #1863 changes
`skills/verify/scripts/mutation_check.py`; #1868 changes
`agents/crafter.md`, `skills/verify/SKILL.md` and the agent contract's rule
15; #1856 and #1857 change `skills/code-review/scripts/run_path.py`.
`git branch -a` and `git ls-remote --heads origin` on 2026-12-08 printed no
branch for any of them, so no frame of theirs was read. None meets this
work as their issues state them. This work changes neither those files nor
the round record's form that `run_path.py` reads, and `agents/crafter.md`
stays as it reads (`frame/design.md` *Scope*, out of scope). Two places may
meet once their frames stand, and each is judged by the later item's
framer: `skills/implement/scripts/agentic.py`, whose subcommand table this
work adds a row to and whose `mutate` row #1863 may reword; and
`docs/running/what-a-script-gates.md` *The checks*, where this work's
`## Rule changes` adds a last row and #1863, #1856 or #1857 may state a
change to the row of their own command, which the settle applies in merge
order without one touching the other's row.

This work merges first, the order the milestone's description gave on
2026-12-08. No meet makes another order cheaper. The reason that
description gives, that the later items' fix passes write close blocks the
way this work settles, does not hold inside this run: a crafter spawned in
this repository follows the installed release's
`skills/implement/fix-pass.md` and runs its `agentic`
(`frame/design.md` *Grounding*, the row of `CLAUDE.md`), so the later
items' fix passes in this run write their close blocks by hand, and the
first passes to run `agentic close` are those of the run after the release
ships.

## Operational impact

- No migration, no environment variable and no new dependency: the command
  is standard-library Python, loaded through `bin/agentic` as every
  subcommand is. A round record an earlier release wrote is read as it
  stands (S12).
- The version does not move in this pull request; it moves at the release
  in a pull request of its own (`docs/releasing/branch-and-release.md`).
- Failure direction: the change blocks more, and earlier. A wrong refusal
  stops one close from being placed; the writer reads the refusal at once,
  in the same spawn, and the finding stays open, which the chain check
  names at the orchestrator's next `--worktree` run. A wrong placement, a
  block for the wrong but open finding, is allowed through, and the round
  after the pass reads every close against its finding. A refusal at the
  write is the cheaper mistake, because a block placed wrong today costs a
  repair turn and a record commit after the orchestrator's read.
- Prompt budget: none. The command asks no person anything.
- Platforms: the build runs on macOS. The work first ran on Windows in a
  dispatch of `.github/workflows/test.yml` on the branch. The run, its
  commit and its result stand in the row of *Judgments of the run* that
  asks whether the work's risk is platform-specific, and in `gaps.md`
  `## Not verified`, the row of the Linux and Windows legs. On Windows,
  `bin/agentic.cmd` starts the same script and the record is replaced
  whole. After that run, the pull request's CI runs the whole suite again
  on Linux and on Windows (the `pytest` job of the same workflow), on
  every run but a version move's own pull request into a release branch,
  and this pull request moves no version.
- What the gate reads: the file it is given, its `closes:` blocks and each
  line outside them, through `lib/fields.py`'s reader, and the round
  record's findings and sections, through the pull request check's reader. It names as not read a fence
  whose info string is `iadd` and whose line is not the opener, and decides
  nothing on it. Whether a close answers its finding is judged by the round
  that follows the pass, or by the inspector where no round follows it.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against #1867 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the framer wrote it on `720db0539`, read against the issue's request that no close block be written into the record by hand and that a second close or a close of a finding not open be refused: the writer of every close block, the fix pass's and the orchestrator's, runs `agentic close` (*Scope* items 4 and 5, S14), the two refusals stand in S3 and S4, and the placement in S1; the issue has no *Done when*, and the choice it left open between its two designs stands in the `chosen` row of *Alternatives considered* beside the hand-back row | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-08 | Does the refusal phase 1 added, of a `closes:` number that two `### <n>.` headings of the record carry, go to the framer's fold? Yes: it is a gap of the frame the builder filled, a case of failure H2's list of refusals does not name. | `trail/phases/phase-1.md` *What this phase found*, the bullet on a number two headings carry, at `102cb8cec`; `frame/design.md` H2 and S4 to S7; the other choices that bullet list names are names, message text and internal structure, which `agents/framer.md` *A frame states the plan and leaves the code to the build* leaves to every build, and take no fold | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed is folded** |
| 2026-12-08 | Where do round 1's findings go? `round-1#3`'s statements in `frame/design.md` H1, H2 and `## Rule changes`, and `round-1#4`'s sentence of *Operational impact*, go to the framer's fold, before the fix pass. `round-1#1`, `round-1#2`, `round-1#5`, `round-1#6` and `round-1#3`'s statements in `skills/implement/scripts/close_blocks.py`'s docstring go to the fix pass, which takes them after the fold. | Each finding's `kind:` and `location:` lines in `trail/rounds/round-1.md` at `6785f782c`: findings 3 and 4 are `acted-on record` findings located in frame sentences outside *Judgments of the run*, and finding 5 is located in `gaps.md`, which the fix pass keeps | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **A round's findings go where their `kind:` line sends them** |
| 2026-12-08 | Is `round-1#5`, a `gaps.md` row of a later act naming the settling session where the *Verified by* cell names another party, a problem that recurs in this run? Yes: `round-1#3` of #1868's work item found the same, and both rows follow the orchestrator's spawn prompts, which told each crafter to leave the row open for the settling session. The prevention home is the orchestrator's own spawn prompts from here on, which name the row's answerer as the cell names it; the sentence of `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2 that the prompts were drawn from, "which stays open for the settling session", goes to an issue, since no work item of this release changes that file: #1879, opened on 2026-12-08. | `trail/rounds/round-1.md` finding 5 at `6785f782c`; `trail/rounds/round-1.md` finding 3 of `1796686613-old-code-runs-without-git-stash` at its commit `a3c3d613a`; `skills/code-review/SKILL.md` *A promise is read four ways*, which has the row name the party the cell gives the run to | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A problem that recurs within a run gets a prevention home at once**; *Orchestrator: where a decision or a lesson is written* |
| 2026-12-08 | Does a verifying round follow round 2's fix pass? No: the inspector confirms `round-2#1`'s close. | `chain_check.py --worktree` at `54465ccd0` named `round-2#1` with the words of `CONFIRMATION_OWED`; of the two judged clauses, the fix rewrites a docstring that no program reads and changes no behaviour a case could hold, and it alters no format another program reads | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*; `skills/implement/orchestration.md` *A small change* |
| 2026-12-08 | Is the work's risk platform-specific, so that the other platforms run before the broad run? Yes: `agentic close` reads and writes the record with `newline=""` and replaces it with `os.replace`, whose behaviour differs on Windows, so the Linux and Windows legs of `tests` were dispatched on the branch before the broad run: run 47953006670 at `54465ccd0` passed on every leg, ubuntu 3.12 and 3.14, macOS 3.12 and the four Windows shards. | `skills/implement/scripts/close_blocks.py`; `trail/phases/phase-1.md` on the surviving mutant of the write's `newline=""`; `.github/workflows/test.yml` declares `workflow_dispatch`; `gaps.md` `## Not verified`, the closed row of the Linux and Windows legs | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **Where the work's risk is platform-specific** |
| 2026-12-08 | Which prefix the pull request's title takes: `feat:`. | The change adds a command, `agentic close`, which every writer of a close block now runs, and a refusal on the rule it states; a command is the table's first example of `feat:`, and where a change is more than one kind its prefix is the one highest in the table, though the issue was filed `fix:` for the hand placement it ends. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
