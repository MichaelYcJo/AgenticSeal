# Implementation Plan: the plugin's commands start in the eval sandbox (#1816)

## Technical context

The tree as read at `bb45a9ace`.

The work builds on `evals/scripts/noninferiority.py`, whose `run` prepares
each side's tree and PATH before it calls `claude plugin eval` (`frame/design.md`
G6, G7); on `tests/evals/test_noninferiority.py`, which holds that script's
cases; on `evals/README.md`, which states what `run` gives a session (G9);
and on `lib/launch.py`, whose floor rules out a shim to the Command Line
Tools' interpreter (G5).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. `run` refuses the side before the first session, on macOS, where the `python3` its PATH names has its base prefix under the home directory, as H1 states | A future Claude Code that lets a session load from under the home directory makes the refusal stop a run that would work, until the person puts another interpreter first on `PATH`; an interpreter outside the home directory that the sandbox also refuses passes, and its runs meet the block as every run does at `bb45a9ace` (Q1) | chosen: it reads two exact facts, a path and an exit code, costs one interpreter start per run, satisfies the issue's second *Done when* item with no session, and its real-path run spends nothing (G6). Why its failure direction is the cheaper mistake stands in *Operational impact* |
| A2. A `python3` under the tree's `.shims/` that runs an interpreter the sandbox can load, as `write_git_shim` does for `git` | No interpreter at a fixed path reaches the floor: the Command Line Tools' is 3.9.6 (G5). The shim would carry a list of install locations to search, would swap silently the interpreter the side runs for one the person's PATH does not name first, would rest on whether the sandbox loads Homebrew's framework, which nobody measured (Q1), and a machine with none would still need A1 | rejected |
| A3. `side_path` drops every PATH entry under the home directory, replacing the structure that hands the session the person's PATH minus installed plugins | Every tool installed under the home directory leaves the session, `uv` among them, and `python3` falls to whatever remains: on a stock Mac, Xcode's stub, which `lib/launch.py` refuses below the floor, so each plugin command still fails inside the session with another exit | rejected: keeping the structure stands on its premise that a session runs the person's own tools, which `side_path`'s docstring and `Test_side_path` hold (read) |
| A4. A first session that runs `python3` inside the sandbox, and a refusal on its exit | It proves the block exactly, and spends a paid session on every run and adds a case to the suite, which the owner's standing view of 2026-12-02 rules out | rejected |
| A5. Hand the eval a setting that lets its sessions read the interpreter's install directory | `claude plugin eval --help` names no such setting (G8), so whether the eval reads one is unmeasured, and it would widen what the plugin under evaluation can read of the person's home directory | rejected |
| A6. Refuse only an interpreter under `~/.pyenv` | A uv, asdf, mise or conda interpreter under the home directory has the same layout (G4) and passes, and its runs meet the same block | rejected |
| A7. The refusal's unit stands in `evals/scripts/noninferiority.py` beside `side_path` and `write_git_shim` | none found: the side's environment inside the sandbox is already that file's subject, and the unit reads the PATH `side_path` builds | chosen: the refusal judges the same environment the shim and the PATH prepare |
| A8. The refusal in a module of its own under `evals/scripts/` | The side's environment would stand in two files, the shim and the PATH in one and the refusal in the other, or the work would move both units, which no finding asks | rejected |
| A9. The message names the interpreter's base prefix, not its `libpython` file | none found | chosen: a build with no shared `libpython` loads its standard modules' libraries from the same prefix, so the prefix names what the sandbox refuses in both layouts (G2) |
| A14. A `python3` the operating system cannot start, such as a file with no `#!` line or one whose `#!` line names a missing file, is refused as H1 states, with exit 2 and a message naming the interpreter and the error | none found | chosen: round 1 finding 1 showed such a file raising out of the check, ending `run` in a traceback and exit 1, which the module's `Exit codes` paragraph reads as a record whose verdict is not `pass`. The orchestrator reads `run`'s exit by that paragraph, and the person reads the advice only in the refusal's message. Like a `python3` that exits nonzero, such an interpreter cannot start the plugin's commands inside a session either |
| A15. The error of a `python3` the operating system cannot start passes out of `run` as a traceback, and the texts stop promising exit 2 for it | `run` exits 1, which the orchestrator reads as a record whose verdict is not `pass`, and the person sees a traceback with no advice | rejected |
| A10. How `run` asks the interpreter for its base prefix, and where in `run` the check stands before the eval is called | none | left to the build: H1 fixes what the person and the orchestrator read, and no other program or later phase reads how the prefix is asked or where the check stands |
| A11. The message's wording beyond the facts H1 states | none | left to the build: the person reads the facts H1 fixes, and no program parses the message |
| A12. How the module's cases are kept from reading the host's own `python3` | none | left to the build: S6 holds the result on every host, and no other reader stands on how |
| A13. A further place outside the policy root that states what `run` gives a session in the sandbox, which G9's search did not print | none | left to the build: the proofer reads each such place the build changes in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1, 2 and 3; H1. H1's refusal of a `python3` the operating system cannot start (A14), folded after round 1, is built by round 1's fix pass, since phase 1 let that error through | `bin/test tests/evals/test_noninferiority.py -q` and `bin/test tests/text tests/behaviour -q`. The issue's first *Done when* item: each new case seen red against `run` at `bb45a9ace`. Its second: from a `git clone --no-local` of the branch, `env PATH=<dir>:/usr/bin:/bin /opt/homebrew/bin/python3.12 evals/scripts/noninferiority.py run --agent framer --tree <clone> --out <scratch>/side.json`, where `<dir>` holds a `python3` symlink to G4's uv-managed interpreter, exits 2 with H1's message and writes neither `side.json` nor `side.raw/`; the same run with `<dir>` holding a symlink to Homebrew's `python3.12` prints `claude is not on PATH` (S2). Neither PATH holds `claude`, so neither run can start a session (G6). The auto-mode classifier refused the framer's run of this command (G12); where it refuses the crafter's too, the orchestrator takes both runs. S6: the module's command run with a home interpreter first on PATH | `dc4f90c4` |

## Overlap with the release

The spawn names #1822 (`.github/workflows/test.yml`), #1804
(`.github/scripts/publish_release_note.py`, `release_mark.py` and their
cases under `tests/github/`, whose branch held a frame and a phase commit at
the fetch of 2026-12-04), #1685 (one paragraph of
`skills/implement/orchestration.md`), #1730 (`agentic pr-body` or the chain
check, reading the work items' screenshot links) and #1598 (inline section
cuts under `tests/`, whose issue's search prints nothing in
`tests/evals/test_noninferiority.py` at `bb45a9ace`, executed). None of
them changes a file this work changes, and no check one of them adds or
changes reads content this work adds, so none meets this work.

## Operational impact

On a macOS machine whose first `python3` has its base prefix under the home
directory, a pyenv or uv install among them, `noninferiority.py run` now
refuses the side with exit 2 until the person puts a `python3` at or above
the floor, installed outside the home directory, first on `PATH`. No
migration, environment variable, dependency or version move.

- The refusal blocks more. A wrong refusal stops a run that a later Claude
  Code would have let a home interpreter finish, and its message says what
  to put first on `PATH`. A wrong pass spends paid sessions whose graders
  measure the sandbox and not the agent (`frame/design.md` G1). On a Mac
  whose only interpreter at the floor lies under the home directory, every
  `run` is refused until another is installed. The runs of such a machine
  met the block in G1's record, so the refusal stops runs whose graders
  measured the sandbox.
- Prompt budget: the change puts no question in front of a person. The
  refusal is one message and exit 2.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-04 | What the reading of the frame at the spawn proposed: 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read `frame/design.md` and `frame/plan.md` at `82f845a51` against the issue's decisions and its *Done when*, and found no departure, no weaker promise, no fact stated twice and no gap to send to the framer. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-04 | Which prefix the pull request's title takes: `fix:`. | A side whose `python3` the eval's sandbox cannot load made every plugin command of a behaviour case exit 134, so a grader measured the sandbox and not the agent, a defect the issue reports; the change refuses that side before it spends anything. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
| 2026-12-04 | The prompt budget of *Operational impact* holds on a Mac without the Command Line Tools, whose `/usr/bin/python3` stub may open the system's install dialog. | The refusal starts the same `python3` the side's session started at its first plugin command before this change, so it adds no dialog a run did not already meet; the dialog is the operating system's and not a question the run puts; a stub that runs no Python cannot start, exits nonzero, or prints no absolute path, and the refusal reads each as exit 2; the last of the three was refused only from the inspection withheld at `12fb63dfe` on, which found an empty answer let through from a working directory outside the home directory. No machine here lacks the tools, so the dialog itself was not seen. | `frame/plan.md` *Operational impact*; round 2's *Not judged* |
