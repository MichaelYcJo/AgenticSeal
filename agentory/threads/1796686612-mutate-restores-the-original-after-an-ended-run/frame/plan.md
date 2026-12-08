# Implementation Plan: 1796686612-mutate-restores-the-original-after-an-ended-run

## Technical context

The tree as read at `1bfe72671`.

- `skills/verify/scripts/mutation_check.py`: the run, which holds the
  original in memory alone and restores it on the ways out it catches
  (`frame/design.md` G1), and which a signal other than Ctrl-C ends with
  the mutant on disk (`frame/design.md` G2).
- `skills/verify/agentic-mutate.md` and `skills/implement/SKILL.md`
  *Commit before a mutation run, and restore from `agentic mutate`'s
  copy*: the texts a builder runs the command from (`frame/design.md` G6).
- `skills/implement/scripts/agentic.py`: the table of subcommands
  `bin/agentic` dispatches `mutate` through, which this work leaves as it
  stands (`frame/design.md` G7).
- `.github/workflows/test.yml`: the platforms the suite runs on
  (`frame/design.md` G5).
- Git's answer for a target's git directory, one per worktree
  (`frame/design.md` G4).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The copy stands under the git directory of the target's worktree (H1), every start decides each copy there before it reads its own target, restoring a target that holds a mutant the copy names, removing a copy whose target holds its original, and refusing every other left copy by name | A person edits a target the copy names into the exact bytes of one of its mutants after the run ended, and the next start writes the original over that edit. The edit equals a mutant the person did not write, which no case can tell from the run's own leaving, and the restore line names the target | chosen: any start of the worktree finds every left copy, which the issue's "on its next start finds a copy left by an ended run" asks; a restore happens only where the target's bytes prove the run's own leaving, and nothing the run can prove is handed to an agent as a refusal. The copies stay out of the work tree, so no case that walks a directory meets them and no `git add` carries one |
| The copy stands beside the target, as `<target>.agentic-mutate`, for every target | A crafter restarted after a kill runs the command on another module: nothing finds the copy, and the mutant stays until someone runs `git status` or a hash and reads it, as the issue's Owlery run did (`frame/design.md` G9). A case that walks the target's directory meets the extra file during the baseline and every mutant, and a `git add -A` commits it | rejected; kept only for a target no work tree holds, where no git directory exists (S14) |
| The copy stands in the system's temporary directory | The directory is what `TMPDIR` names, which a host can set per session, so the restarted session looks in another place; on a Linux host whose `/tmp` is cleared at boot, a reboot removes the copy while the mutant stays in the tree | rejected |
| The copy stands in the user's cache directory under the home directory | A sandboxed session can write to its working tree and its temporary directory and not to the home directory, so every run refuses there; the copy also outlives the worktree it belongs to | rejected |
| A start that finds a left copy always refuses and names it, and never restores | Every killed run costs the builder a turn: it reads the refusal, compares the target with the copy and moves the bytes back by hand, which a sha256 compare decides exactly, and the agent doing it by hand may move the copy over an edit the person made | rejected |
| A start that finds a left copy always restores it | A person who saw the mutant, restored the file from the commit and went on editing loses those edits at the next start, the defect `agents/crafter.md` *Never* keeps a restore from HEAD from causing | rejected |
| A run in progress is told from an ended one by the process number it writes into the copy | After a restart a new process takes the number, and the copy reads as a run in progress for as long as that process lives, so nothing restores it; on Windows, Python's `os.kill(pid, 0)` ends the process it names rather than asking about it | rejected |
| Keep the structure: hold the original in memory alone, and add handlers for `SIGTERM` and `SIGHUP` | A `SIGKILL`, an out-of-memory kill or a power loss still leaves the mutant with no copy, and the issue's *Done when* asks for the copy and for the next start to find it. The premise that would keep the structure, that every end of the process passes through Python, is false for those ends | rejected |
| On POSIX, `SIGTERM` and `SIGHUP` end the run the way Ctrl-C does, so the run restores the target itself and leaves no copy | A host that sends a signal and then `SIGKILL` before the restore lands leaves the copy, which the next start decides (S7) | chosen: the two signals a host sends when a session or its terminal ends left the mutant on disk (`frame/design.md` G2), and a restore inside the run reaches the target even where no start follows |
| The copy is written before the baseline run, and not first before the first mutant | A run that ends at `no baseline` wrote and removed a copy it did not need | chosen: the restore's reach starts at the baseline, since the cases may write the target there, so a run killed during its baseline has its copy for the next start to judge |
| The start decides the left copies before the run reads its own target | none found | chosen: a start that reads its target first holds a left mutant as the target's original, and its own restore then writes the mutant back |
| A left copy the start cannot open, whose bytes after its first line do not hash to its `original`, or whose target stands and cannot be read is refused by name, as S9 and S10 of `frame/design.md` state | A copy or a target whose permissions a person changed stops every start of the worktree until someone reads the refusal and acts on it | chosen: none of the three facts proves what the target holds or what its original was, so neither a restore nor a removal stands on them; a start that went on without a word would leave on disk a mutant such a copy may name, the defect the issue closes, and the refusal is the cheaper mistake (*Operational impact*) |
| Such a copy is skipped, as a locked copy of another target is | The ended run's mutant stays on its target with no line naming it, and every later start skips the copy as well | rejected |
| A start whose own restore of a left copy does not land prints a line opening `not restored:`, keeps that copy, restores and removes each other copy it decided, and exits 2 without running (`frame/design.md` S19, H2) | A builder that reads only the exit sees its chain stop with no verdict, though the start wrote back the other targets | chosen: the verdict `not restored` already says the file may hold the break and the original's bytes stand in the kept copy, which is what happened; `refused` keeps its one reading, that nothing was written, which a builder stands on to know that no file changed; each other copy's restore is proven by its own target's bytes and does not wait on this one; and a run measured while a target may still hold a mutant can go red for a break that is not its own |
| The line opens `refused:`, and the verdict lists say a refusal of the start may have written | A builder reading `refused` can no longer tell from the word that no file changed, and has to read the rest of the line to learn whether a target was written | rejected |
| The start stops at the first restore that does not land | The mutants other ended runs left stay on disk until a later start, though each copy's own target proves its restore | rejected |
| The copy and the start's decision as a unit of `skills/verify/scripts/mutation_check.py` | That file's subject is one run of mutants; a second subject, a record that outlives the run and is read by the next one, joins it, which `agents/framer.md` *A new subject lives in a module of its own* refuses | rejected; the module of its own is `frame/design.md` *Scope* item 1 |
| Whether a start that removes a copy whose target holds its original prints a line | No reader breaks on either way: no file is written and nothing was restored, and the run that follows prints its own verdict | left to the build |
| Each place outside the policy root that states the in-memory restore, that nothing is read from git, or how to restore after a `not restored`, beyond the list of `frame/design.md` G6, and each sentence a case pins that *Scope* items 3 to 5 rewrite | The proofer of the round after the phase reads which places the build found and changed, in `trail/phases/phase-1.md` under `## What this phase found` | left to the build |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `agentic mutate` keeps a copy of the file it mutates under the repository's git directory for the length of the run, restores the file itself when the session ends it with `SIGTERM` or `SIGHUP`, and at its next start restores a file an ended run left holding a mutant, or names the copy and refuses where it cannot prove the file holds the run's own leaving. *Scope* items 1 to 5; H1 and H2 | The pytest suite, `bin/test <files> -q`, over `tests/skills/test_mutation_copy.py`, `tests/skills/test_mutation_check.py` and the cases of `tests/behaviour/` that read `skills/verify/agentic-mutate.md` and `skills/implement/SKILL.md`, `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py`, `tests/behaviour/test_a_builder_batches_the_mutants_of_one_file.py` and `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` among them; `bin/agentic layout --check` over the new test file. S1 to S16, S18 and S19 are each held by the case `frame/design.md` *User scenarios & acceptance* names. The *Done when* item, on the real path, from the phase's tree with `bin/agentic mutate` over a file of a repository the crafter makes with `git init` in its scratch directory, and a `--tests` that sleeps while the file holds the mutant: the copy listed under the repository's git directory while the mutant's cases sleep (the copy before the first mutant, S1); the command sent `SIGTERM`, then in a second run `SIGHUP`, with the file holding its bytes as before and no copy left (a restore on every exit path a run catches, S5); the command sent `SIGKILL`, the file holding the mutant and the copy standing, then `bin/agentic mutate` started on another file of the repository, which prints its restore line first, leaves the first file holding its bytes as before and removes the copy before it runs its own mutant (a left copy found at the next start before anything is mutated, S7); and a second run on the file while the first sleeps, refused with nothing written (S11). The Windows half of H1's lock is held by the suite's Windows leg in CI, which the orchestrator reads before the pull request opens | 835a3d008 |

Phase 1 built a start's restore that did not land with a line opening
`refused:`. The fix pass after round 1 rebuilds it to `frame/design.md`
S19 and H2, and builds the cases S9 and S10 name for a target and a copy
whose mode lets nobody read them.

## Overlap with the release

Read on 2026-12-08: `gh issue view` of #1867, #1868, #1856 and #1857, and
`git worktree list` with `git log` and `git diff --stat` from `e8a519ff1`
to each branch's tip that list printed.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1867, `fix/1867-close-blocks-are-placed-by-code`, its frame committed at `720db0539` and read at `b206c6cb9` | `docs/running/what-a-script-gates.md` *The checks*: #1867's `## Rule changes` adds a last row for `agentic close`, and this work's changes the `agentic mutate` row, so the settle writes both, in merge order, and neither pull request edits the file. `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`: #1867 adds a subcommand to `skills/implement/scripts/agentic.py`'s table, which that case holds equal to its own list (`frame/design.md` G7), so its build adds an entry; this work rewrites the `agentic mutate` entry of the same list (`frame/design.md` *Scope* item 5) | #1867 | the milestone orders #1867 first, and what this work meets of it is one line of one list and one row of a settle's group, so the rebase onto it costs one line where the two entries stand side by side, read inside the round this work spends anyway |
| #1868, `fix/1868-old-code-runs-without-git-stash`, which held only its `routing.md` at `cbf2e208d` | No file, as #1868's issue states its scope: it names `agents/crafter.md`, `skills/verify/SKILL.md` and the contract's rule 15, which this work leaves as they stand (`frame/design.md` *Scope*, out of scope). The two meet in what they describe: both are ways a builder shows a case can fail, a case seen red against older code for #1868, and a unit broken by `agentic mutate` here, and `skills/verify/SKILL.md` *A unit: `agentic mutate`* points at `skills/verify/agentic-mutate.md`, which this work changes | either | neither item, as its issue states it, changes a file the other changes, so either order merges without a rebase of the other's text. Where #1868's frame, once committed, changes `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the section that holds this work's paragraph, the item framed or folded second weighs the order again |
| #1856 and #1857 | none: both change `skills/code-review/scripts/run_path.py` as their issues state them, which this work does not read or change | either | no file and no rule meets |

## Operational impact

- No migration, no new environment variable and no new dependency: the
  lock, the JSON line and the hash come from Python's standard library.
- A new file under each worktree's git directory, `agentic-mutate/`, while
  a run lives or after one ended without its restore (H1). Removing a
  worktree removes it with the tree it belongs to.
- Failure direction: the command refuses more. It refuses where a left
  copy's target holds neither the original nor a mutant the copy names,
  cannot be read or no longer exists; where a copy cannot be opened, its
  first line cannot be read, or its bytes after that line are not the
  original the line names; where a run in progress holds the target; and
  where the copy cannot be written. A start whose own restore of a left
  copy does not land ends at `not restored`, which is no refusal, since
  it wrote that target; the copy it keeps still holds the original's
  bytes. A wrong refusal stops a builder's
  mutation run until it reads the named copy, restores from it or removes
  it. A wrong allow writes the original over a person's edit, or leaves a
  mutant with no copy, which is the defect this work closes. So the
  refusal is the cheaper mistake. The refusal that could fire on every
  run in one environment is an unwritable git directory, and such an
  environment refuses the `git commit` the builder makes before every
  mutation run as well (`skills/implement/SKILL.md` *Commit before a
  mutation run, and restore from `agentic mutate`'s copy*).
- Prompt budget: none. The command asks nobody, and a refusal is read by
  the agent that ran it.
- Platforms not tested by the build: the build's machine is macOS. Linux's
  and Windows' locks are run by the suite's CI legs; the `SIGTERM` and
  `SIGHUP` cases run on POSIX only, since Windows has no `SIGHUP` and
  raises `SIGTERM` only from inside the process. Nobody runs a kill of
  the command on Windows outside the suite.
- What it reads: the first line of each copy through `json`, a copy whose
  line does not parse as H1 states, whose `format` is not `1`, or whose
  bytes after that line do not hash to its `original` named and refused,
  never read in part; the lock through the operating system; the
  target's bytes through sha256. Whether a refused copy's target holds
  what it should is the judgment of the builder that reads the refusal.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-08 | What did the reading of the frame against #1863 propose? 2 proposals: 2 agree, 0 agree with a change, 0 reject. | The frame as the framer wrote it on `57dc48495`, read against the issue's *Done when*: P1, that every restore of the run writes the copy's bytes, since the line names the copy as the source of each restore and a row of *Alternatives considered* left the in-run restore's source to the build; P2, that a run ending on an exception it does not expect after the copy is written restores from the copy or keeps it, since the line says every exit path and no scenario named that end. The framer folded both on `4e1323d86` | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-08 | Where do round 1's findings go? `round-1#6`, the real user path in `frame/design.md` G4, and `round-1#8`, the refusals phase 1 added that the frame does not name, go to one fold of a fresh framer before the fix pass; the gaps phase 1 filled reach the framer in that fold, as `round-1#8` names them, and were held for it after the build rather than sent in a fold of their own. `round-1#1` to `round-1#5` and `round-1#7`, the real user path phase 1's record quotes, go to the fix pass, which takes them after the fold. | Each finding's `kind:` and `location:` lines in `trail/rounds/round-1.md` at `1262d8f05`: finding 6 is an `acted-on record` finding located in a frame sentence, finding 8 a `frame gap` finding, and finding 7 is located in `trail/phases/phase-1.md`, the builder's record | `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer*, the paragraph opening **A round's findings go where their `kind:` line sends them**; `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed is folded** |
| 2026-12-08 | Which verdict does the fix pass give a start that cannot remove a copy after it wrote a target, for `round-1#3`? `could not run`, from `main`'s `except`, outside H2's words; `refused:` stays for a start that wrote no target, and H2 gains no word. | The framer's hand-back of the fold `8c9986325`, which found that `round-1#3`'s first snippet prints `refused:` where the start may already have restored a target, while H2 gives `refused:` "nothing was written to any target"; the other way, a new word, would send H2 back to a fold for an end the issue does not name, and what it saves is the `restored:` lines a start printed before it, which the fix pass keeps where each line is printed as its restore lands | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed is folded**; `frame/design.md` H2 at `8c9986325` |
| 2026-12-08 | Does the chain `chain_check.py` names at round 3, `round-1#3`, `round-2#3`, `round-3#1`, stop the fixes? No: the count starts again at the first finding round that reviews the new design, and the fold `8c9986325` after round 1 changed the design (S19 and H2), so the chain counts `round-2#3` and `round-3#1`, two findings, and stops nothing. The signal stands all the same, one unit, `mutation_copy.py#start`, whose edges two fix passes chased: the fix pass over `round-3#1` takes no further edge, enumerates the paths out of `start`, a closed set of one function's guards, pins each with one case, and states the rule the function decides by; the read after it is the run's last, the verifying round or the inspector's confirmation, whichever `chain_check.py --worktree` names at that pass's close. | `chain_check.py --worktree` at round 3's commit, the notice of `lib/finding_chain.py#REACHED`; `trail/rounds/round-3.md` finding 1, its `regression:` and `recurs:` lines; the fold `8c9986325` | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*, the paragraphs opening **A chain of findings that reaches its third finding stops the fixes**, **Only a design change ends the stop** and **Where the signal is one mechanism whose edges each fix pass chased** |
| 2026-12-08 | Is the work's risk platform-specific, so that the other platforms run before the broad run? Yes: the copy is written in binary mode and locked with `msvcrt` on Windows, so the Linux and Windows legs of `tests` were dispatched on the branch three times: run 47955862090 at `1529e4099` failed twelve cases on one Windows shard, which `f169ba1e8` repaired in the cases alone and round 3 read; run 47957054847 at `f169ba1e8` and run 47959611681 at `f6c6ebcac` passed on every leg. | `gh run view <id> --json jobs` and the jobs' logs; `gaps.md` `## Not verified`, the closed rows of the legs and the row of Q1 | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **Where the work's risk is platform-specific** |
| 2026-12-08 | Which prefix the pull request's title takes: `fix:`. | `agentic mutate` left a mutant on disk where its run ended before the restore, a defect #1863 reports against what the command's verify file promised; the command now keeps the original in a copy and a later start restores it, and it adds no command and no argument. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
