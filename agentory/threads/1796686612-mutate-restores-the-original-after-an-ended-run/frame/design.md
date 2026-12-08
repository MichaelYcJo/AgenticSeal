# Design: agentic mutate restores the original after an ended run (#1863)

## Grounding

The tree as read at `1bfe72671`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/implement/SKILL.md` *Document layout* | the work item's subject is the code, so the policy document this work changes, `docs/running/what-a-script-gates.md`, changes by `## Rule changes` for the settle and is not edited in this pull request; the plugin's own texts under `skills/` and `tests/` are edited in it (*Scope* items 3 to 5) |
| `docs/running/what-a-script-gates.md` *The checks* | `agentic mutate` has a row there that states what the command reads and what it refuses; this work adds a read and refusals, so the row changes (`## Rule changes`) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | the command is one of *The checks* and this work adds refusals to it, so `frame/plan.md` *Operational impact* holds the failure direction, the prompt budget, the platforms not tested and what the command reads, and `## Removes` holds what goes |
| `CONTRIBUTING.md` *The test layout* | the new module of *Scope* item 1 has its own test file, `tests/skills/test_mutation_copy.py`, with its `TARGET` |
| `agents/crafter.md` *Never*, "Restore a mutated file from HEAD" | no start restores a target from git; the only source of a restore is the copy (H1) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | the start decides a left copy only on facts it reads exactly: a lock the operating system holds, a sha256 compare and a JSON parser's result; a left copy whose target those facts do not prove is named and refused, and what its target should hold is the judgment of the agent that reads the refusal (S9, S10) |

- G1 `read`. `skills/verify/scripts/mutation_check.py`, its module
  docstring *What it does not protect*: the original is held in the
  process's memory for the length of one run and nowhere else. The restore
  runs on the way out of a run that ends normally, raises, or meets Ctrl-C.
  The script installs no handler for `SIGTERM` or `SIGHUP`:
  `grep -c 'signal.signal' skills/verify/scripts/mutation_check.py` printed
  `0` (`executed`).
- G2 `executed`. The script at `1bfe72671`, run from a `git clone
  --no-local` in the framer's scratch directory as
  `python3 <clone>/skills/verify/scripts/mutation_check.py t.txt --replace "A = 1" "A = 2" --tests "<a python line that sleeps 20 s while t.txt holds 2>"`,
  was sent one signal per run three seconds in, during the mutant's cases.
  `SIGTERM` ended it at exit 143 with `t.txt` holding `A = 2`; `SIGHUP` at
  exit 129 holding `A = 2`; `SIGKILL` at exit 137 holding `A = 2`. None
  printed anything. So a run ended by any signal but Ctrl-C leaves the
  mutant on disk today, and the two signals a host sends when a session or
  its terminal ends, `SIGTERM` and `SIGHUP`, are among them. A `SIGINT`
  sent by `kill` to the background job ran to its end and printed
  `SURVIVED`, because a non-interactive shell starts a background job with
  `SIGINT` ignored; that run says nothing of Ctrl-C at a terminal.
- G3 `read`. The command writes no output file of its own: the cases'
  output goes to an unnamed temporary file
  (`skills/verify/scripts/mutation_check.py`, its module docstring *The
  bound ends what the run started*), and the verdict goes to standard
  output. So the issue's "beside the run's own output" names no place in
  the tree, and this frame places the copy where the next start finds it
  (H1, `frame/plan.md` *Alternatives considered*).
- G4 `executed`. `git rev-parse --absolute-git-dir`, run in
  `skills/verify` of this worktree, printed
  `<home>/Documents/GitHub/AgenticSeal/.git/worktrees/fix-1863`;
  run in `skills` of the main checkout of the same clone, it printed
  `<home>/Documents/GitHub/AgenticSeal/.git`, where `<home>` stands for
  the home directory of the account that ran both; run in a directory
  of the scratch folder that no repository holds, it printed
  `fatal: not a git repository` and exited 128. So the answer is one
  directory per worktree, which keeps the copies of runs in two worktrees
  of one clone apart (S13), and a non-zero exit marks a target no work tree
  holds (S14). Git here is 2.50.1; `lib/gitcmd.py#OLDEST` is `(2, 30)`.
- G5 `read`. `.github/workflows/test.yml` runs the whole suite on ubuntu
  and on Windows, and on macOS on a pull request into `main`. So the cases
  of the lock run on all three, and the cases of `SIGTERM` and `SIGHUP`
  run where the platform has the signal (*Scope* item 2).
- G6 `executed`. `git grep -n -i -E "commit made before the run|in memory|this process's memory|held bytes|nothing is read from( or written to)? git|SIGKILL|from your own commit|restore from .agentic mutate.s copy|bytes it read"`
  outside `agentory/threads`, and `git grep -n -i mutate` over the same
  tree, at `1bfe72671`. The places that state what this work changes are
  each named by a *Scope* item, a `## Removes` row or the operation of
  `## Rule changes`: `skills/verify/scripts/mutation_check.py`, its module
  docstring, the docstring of its not-restored error and the line it
  prints on a restore that did not land (*Scope* item 3, `## Removes`);
  `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of
  one unit, one break at a time*, where it says nothing is read from git,
  that the first line printed is the verdict, and to restore from the
  commit made before the run (*Scope* item 4); `skills/implement/SKILL.md`
  *Commit before a mutation run, and restore from `agentic mutate`'s
  copy* (*Scope* item 4); the `agentic mutate` entry of
  `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`,
  which says the command "breaks and restores the one file it is named"
  (*Scope* item 5); and the row of `docs/running/what-a-script-gates.md`
  *The checks* (`## Rule changes`). These hold as they stand:
  `agents/crafter.md` step 6 and its *Never* line, which ask a commit
  before the run and no restore from HEAD; `CONTRIBUTING.md` and
  `docs/releasing/release-checklist.md`, which name the command and its
  batch; `skills/verify/SKILL.md` *A unit: `agentic mutate`*, which points
  at `skills/verify/agentic-mutate.md`.
- G7 `read`. `skills/implement/scripts/agentic.py`'s table of subcommands
  runs `mutate` as `skills/verify/scripts/mutation_check.py`, and
  `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`
  holds every subcommand of that table with what keeps it off a team's
  `specs/`, and asserts that the set of shipped commands equals its own.
- G8 `executed`. `cat agentory/config.json` printed no `File length` key,
  so no check of the tree limits a file's lines. The `Document token
  ceiling` governs the policy documents, and the one row `## Rule changes`
  rewrites grows `docs/running/what-a-script-gates.md` by a few clauses.
- G9 a claim of the issue's body, opened by nobody here: on 2026-12-05 a
  crafter of Owlery's release 0.5.0 met a mutant left in the tree after a
  restart, found only because its `git hash-object` before and after
  differed. No decision of this frame stands on it beyond the issue's
  request; the orchestrator answers it where the pull request quotes it.

## Scope

In scope:

1. `skills/verify/scripts/mutation_copy.py`, a new module and its own
   subject: the copy of a run's original (H1). It writes and flushes the
   copy and holds its lock, removes it, and at a start finds the copies
   ended runs left and decides each one: restored, removed or refused, or
   not restored where the start's own restore does not land (S7 to S11,
   S14, S19), each with the line H2 states. Its cases stand in
   `tests/skills/test_mutation_copy.py`.
2. `skills/verify/scripts/mutation_check.py`, the run. Before it reads its
   target it has the start decide the left copies, so a left mutant is
   never held as the original. It writes the copy before the baseline run
   and removes it after the last restore lands, keeping it where a restore
   did not land. On POSIX a `SIGTERM` or a `SIGHUP` ends the run the way
   Ctrl-C does: what the run started is ended and the target restored
   before anything is printed. Windows has no `SIGHUP`, and a `SIGTERM`
   there is raised only from inside the process, so on Windows a run ended
   by anything but Ctrl-C is restored by the next start (S7). Every
   restore of the run writes the bytes after the copy's first line. S1 to
   S6, S16, S18.
3. The same file's module docstring, the docstring of its not-restored
   error and the line it prints when a restore did not land: they state
   the copy, its place, the start's decision and the two signals, and the
   line names the copy as where the original stands, not the commit made
   before the run. Its table of verdicts gives each word of H2 the meaning
   H2 gives it, a start's line among them.
4. `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of
   one unit, one break at a time*, and `skills/implement/SKILL.md` *Commit
   before a mutation run, and restore from `agentic mutate`'s copy*: each
   states the copy and that the next start restores a target an ended run
   left. The first also says what the command reads from git, that a
   restore line comes before the verdict where a start restored a target,
   that a `not restored` names the copy to restore from, and, in its list
   of verdicts, each word of H2 with the meaning H2 gives it. Each sentence
   a case of `tests/behaviour/` pins and these edits rewrite changes with
   them.
5. `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`, the
   `agentic mutate` entry: it stays a command that walks no `specs/`, and
   its reason names the copies it reads at the start beside the one file
   it is named.

Out of scope:

- A copy for a run of an earlier build. An earlier build writes none, and a
  mutant it left stays for a person to find; S15 says what an earlier build
  does with a copy this build left.
- A start on a target in no git work tree finding a copy another target
  left there. Such a copy stands beside its own target (H1), so only a
  start on that target finds it (S14). Finding it from another target
  would need a walk of the file system, which no start can bound.
- Restoring a target from git, from the commit before the run or from any
  source but the copy (`agents/crafter.md` *Never*).
- `agents/crafter.md` and `skills/verify/SKILL.md`: their steps hold as they
  stand (G6), and #1868's issue, read on 2026-12-08, names both
  (`frame/plan.md` *Overlap with the release*).
- `.claude-plugin/plugin.json`: the version moves at the release in a pull
  request of its own (`docs/releasing/branch-and-release.md`).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the copy stands before the first mutant | Given a target in a git work tree, when a run of one pair or a batch reaches its baseline run, then the copy H1 names stands, holds the target's bytes as they were before the command started, names in `mutants` the hash of every pair's mutant, and is locked; it stands through every mutant's run | a case that reads the copy while the cases run; the real-path run of `frame/plan.md` phase 1 |
| S2 an ordinary end leaves no copy | Given a run that ends at `red`, `SURVIVED`, `no baseline`, `timed out`, `could not start` or `could not run`, when it returns, then the target holds its bytes as they were before the command started, written back from the bytes after the copy's first line and compared with the copy's `original`, and no copy stands. So a copy the run wrote wrong ends the first ordinary run at `not restored` (S6), and not first at a start after a kill | a case per verdict; a case whose copy's bytes after the first line are changed while a mutant's cases run, which ends at `not restored` with the copy kept |
| S3 a refusal writes no copy | Given an `OLD` that does not land once, a `.py` mutant that does not compile, a `--tests` holding a shell's operator, or a target that is not UTF-8, when the run refuses, then no copy was written and the target is untouched | a case per refusal |
| S4 Ctrl-C | Given a run in its baseline or in a mutant's cases, when Ctrl-C reaches it, then it prints `interrupted`, exits 2, the target holds its bytes as they were before the command started, written back from the copy as S2 states, and no copy stands | the cases of the interrupt, extended to the copy |
| S5 SIGTERM and SIGHUP on POSIX | Given a run in its baseline or in a mutant's cases, when the process receives `SIGTERM` or `SIGHUP`, then the cases' process group is ended, the target holds its bytes as they were before the command started, no copy stands, and the run exits 2 with an `interrupted` line naming the signal where standard output can still be written. Today the mutant stays (G2) | cases that signal the command's process, skipped where the platform lacks the signal; the real-path run |
| S6 a restore that did not land keeps the copy | Given a restore that does not land, when the run ends at `not restored`, then the copy stays and the line names its path as where the original's bytes stand | a case of the not-restored path |
| S7 the next start restores a left mutant | Given a copy whose run ended without its restore, `SIGKILL` among the ends, and whose target holds the bytes of a mutant its `mutants` names, when `agentic mutate` starts on any target whose git directory holds that copy, then before it reads its own target or writes anything it writes the copy's original bytes back, compares their sha256 with `original`, removes the copy, and prints a line naming the target and the copy ahead of its own lines; then it runs as asked, and its verdict and exit are the run's own | a case that leaves a copy and a mutant as a killed run does, then starts the command on another target; the real-path run, which kills the command |
| S8 a left copy whose target holds the original | Given a copy whose lock a start takes and whose target already holds the bytes `original` names, when a start meets it, then the copy is removed, nothing is written to the target, and the run goes on | a case |
| S9 a left copy whose target holds anything else | Given a copy whose lock a start takes and whose target holds neither the original nor a mutant it names, stands and cannot be read, or no longer exists, when a start meets it, then the start refuses at exit 2 before anything is written to any target, leaves the copy where it stands, and prints one line naming the copy and its target, saying that the original's bytes follow the copy's first line and that the copy is to be removed once the target holds what it should | a case with the target edited after the copy was left; on POSIX, a case whose target's mode lets nobody read it |
| S10 a copy the start cannot read | Given a copy the start cannot open, or a copy whose lock a start takes and whose first line is no JSON object of H1, whose `format` is not `1`, or whose bytes after the first line do not hash to its `original`, when a start meets it, then the start refuses at exit 2, writes nothing to any target, never removes it, and names it. A copy that no longer stands at its path when the start opens it is no left copy, and the start goes on without it | cases of a truncated copy, of a `format` of `2` and of a copy whose bytes after the first line were changed; on POSIX, a case whose copy's mode lets nobody open it |
| S11 two runs on one target | Given a run in progress on a target, when a second run starts on the same target, then the second refuses at exit 2 before anything is written, naming the run in progress, and the first run's verdict and restore are unchanged | a case that holds the copy's lock from another process, as a run in progress does |
| S12 two runs on two targets of one work tree | Given a run in progress on one target, when a run starts on another target of the same work tree, then it runs, and neither run reads, restores or removes the other's copy or target | a case |
| S13 runs in two worktrees of one clone | Given runs in two linked worktrees of one clone, when each starts, then each reads only the copies under its own worktree's git directory (G4) | a case over a repository with a linked worktree |
| S14 a target in no git work tree | Given a target in a directory no git work tree holds, or where git cannot start, when a run starts, then its copy stands beside the target as H1 states, a start on that target decides it as S7 to S10 and S19 do, and a start on another target does not see it | the existing cases' fixtures, which stand in no repository, and a case of a left copy there |
| S15 an earlier build | Given a copy this build left, when a build before this one starts on its target, then that build reads no copy, holds the left mutant as the file's original and restores that at its own end; the copy still names that mutant, so the next start of this build or a later one restores the original as S7 states | read from H1 and S7; no case runs an earlier build |
| S16 a copy that cannot be written | Given a git directory the run cannot write to, or a full disk, when the run would write its copy, then it refuses at exit 2 with the target untouched, and names the place it could not write | a case with a copies directory made read-only, on POSIX |
| S17 the texts state the copy | Given the files of *Scope* items 3 to 5, when a reader opens them in the tree, then each states the copy, its place and the start's decision, and none says the original is held in memory alone or that nothing is read from git | the cases of `tests/behaviour/` that read `skills/verify/agentic-mutate.md` and `skills/implement/SKILL.md`, and the proofer's reading |
| S18 an exception the run does not expect | Given a run whose copy is written, when an exception the run does not expect, such as an `OSError`, is raised while a mutant's cases run or while the run prints, then the target is written back from the copy as S2 states and the copy removed, or, where that restore does not land, the copy is kept as S6 states; the run exits 2 at `could not run` where standard output can still be written | a case that raises the exception inside a mutant's run and reads the target and the copy after it |
| S19 a start's own restore that does not land | Given left copies a start decides with none refused, one of which S7 would restore, when writing that copy's original to its target raises, or the target's bytes read back do not hash to the copy's `original`, then the start keeps that copy, prints for it the `not restored:` line of H2 naming the target and the copy, restores and removes each other copy it decided as S7 and S8 state, and exits 2 without reading its own target or running anything. No line of such a start opens `refused:` | a case whose left copy's target cannot be written, beside a second left copy the start restores, which reads the start's lines, both targets, both copies and the exit |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The copy of a run's original. **Place**: `<git dir>/agentic-mutate/<name>.copy`, where `<git dir>` is the path `git rev-parse --absolute-git-dir` prints when run in the target's directory, and `<name>` is the sha256 hex digest of the target's real path (absolute, symlinks resolved) encoded as UTF-8. Where that command exits non-zero or git cannot start, the copy is `<target>.agentic-mutate`, beside the target. **Bytes**: one line holding a JSON object and no newline inside it, then `\n`, then the target's bytes as they were before the command started, unchanged, to the end of the file. The object's keys: `format`, the number `1`; `target`, the target's real path; `original`, the sha256 hex digest of the bytes after the first line; `mutants`, the list of the sha256 hex digests of the bytes each pair's mutant puts on disk, in the order the pairs were given. **Life**: the run creates the copy and holds an exclusive lock on it from its creation until its last restore has landed, and writes and flushes the copy's bytes to disk before the baseline run. The lock is `fcntl.flock` with `LOCK_EX` on POSIX and `msvcrt.locking` over the copy's first byte on Windows, both of which the operating system releases when the process ends, `SIGKILL` included. The run removes the copy once its last restore lands, and keeps it where a restore did not land. **Reading**: a copy whose lock a start can take belongs to a run that ended; one whose lock it cannot take belongs to a run in progress, and the start neither reads nor touches it | the next start of `agentic mutate` of this build and of every later build, which decides it as S7 to S11 and S19 state; a person or the builder reading a refusal, who restores the target from the bytes after the first line |
| H2 | The lines a start prints. They come before anything the run prints, one for each copy the start restores, refuses or fails to restore, and each opens with one word that says what was written. `restored:`: a target that held a mutant its ended run's copy names was written back from the copy, the bytes read back hash to `original`, and the copy is removed (S7). `refused:`: nothing was written to any target, the copy is left where it stands, and the line names the copy (S9 to S11). `not restored:`: the start wrote the target this line names and the bytes did not land, so the target may hold the mutant or part of the original; the copy is kept, and the line names it as where the original's bytes stand (S19). A start that prints a `refused:` or a `not restored:` line exits 2 and runs nothing. The rest of each line is the build's | the builder, the crafter or the orchestrator that runs the command and reads its first lines and its exit; `skills/verify/agentic-mutate.md`'s list of verdicts and the table of verdicts in `skills/verify/scripts/mutation_check.py`'s module docstring, which give each word this meaning |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `agentic mutate` | the builder, the crafter or the orchestrator that builds itself, at each unit that adds behaviour; a round or the inspector re-running a claim | the tests command's exit code, against the file as it is and against each mutant; for a `.py` target, `compile`'s result over the bytes each mutant would put on disk, before anything is written or run | refuses a `.py` mutant that does not compile; names a `.py` file that does not compile as it is under the running interpreter as not compiled, and decides its mutants by the exit code alone; compiles no other kind of file | whether a red's failure is the unit's, an import error's or a collection error's: the builder reading the run, and the proofer and the inspector re-running it |
  to: | `agentic mutate` | the builder, the crafter or the orchestrator that builds itself, at each unit that adds behaviour; a round or the inspector re-running a claim | the tests command's exit code, against the file as it is and against each mutant; for a `.py` target, `compile`'s result over the bytes each mutant would put on disk, before anything is written or run; at its start, before it reads its target, each copy an ended run left under the git directory `git rev-parse --absolute-git-dir` answers in the target's directory, or beside the target where that command fails: whether its lock can be taken, its first line through `json`, the sha256 of its own bytes after that line against the `original` the line holds, and the sha256 of its target's bytes against the hashes that line holds | refuses a `.py` mutant that does not compile; names a `.py` file that does not compile as it is under the running interpreter as not compiled, and decides its mutants by the exit code alone; compiles no other kind of file; restores, before anything else, a target that holds a mutant its ended run's copy names, and removes a copy whose target holds its original; refuses at exit 2, writing nothing to any target, a left copy whose target holds neither, stands and cannot be read, or no longer exists, a copy it cannot open, a copy whose first line it cannot read, whose format it does not know or whose bytes after that line do not hash to the `original` the line holds, a target a run in progress holds, and a run whose copy cannot be written; where its own restore of a left copy does not land, ends at exit 2 at `not restored`, keeping that copy, once it has restored and removed the other copies it decided | whether a red's failure is the unit's, an import error's or a collection error's: the builder reading the run, and the proofer and the inspector re-running it; what the target of a refused copy should hold: the builder, which restores it from the copy or removes the copy |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the paragraph saying the original is held in the process's memory for one run and nowhere else, so a `SIGKILL` between the write and the restore leaves the mutation on disk, with the commit before the run as what bounds that loss | `skills/verify/scripts/mutation_check.py`, its module docstring *What it does not protect* | the copy H1 holds the original outside the process, and the next start restores it (S7); *Scope* item 3 states it in the docstring's place |
| the instruction to restore a target the run did not restore from the commit made before the run | `skills/verify/scripts/mutation_check.py`, its module docstring's table of verdicts, the docstring of its not-restored error and the line it prints; `skills/verify/agentic-mutate.md` *`agentic mutate` asks condition 2 of one unit, one break at a time* | the copy, which keeps the target's uncommitted bytes that a commit does not hold, is named in its place (S6, *Scope* items 3 and 4) |

No gate goes. The step that has the builder commit before a mutation run
(`skills/implement/SKILL.md` *Commit before a mutation run, and restore
from `agentic mutate`'s copy*) stays: it keeps a source of the target for a
run whose restore did not land and whose copy cannot be read either, and
the round reads a committed tree. What this mechanism caught is the issue's
account of one Owlery run (G9), the one catch record named; it costs each
run one `git rev-parse`, one write of the target's size flushed to disk,
and one listing of the copies directory.

Framed 2026-12-08 by framer, before the build.
