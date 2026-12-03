# Design: the plugin's commands start in the eval sandbox (#1816)

## Grounding

The tree as read at `bb45a9ace`.

| Policy clause | What it fixes for this work |
|---|---|
| `CONTRIBUTING.md` *What a change to a gate must carry*, the item opening **What it removes** | The refusal is a mechanism this work adds, so `## Removes` says why no existing mechanism can go, with what the refusal catches against what it costs |
| `CONTRIBUTING.md` *What a contribution is asked for* | The two suite commands phase 1's *Verified by* cell names |
| `evals/README.md`, the paragraph under the title that opens "Run the suite through `noninferiority.py run`" | It states what `run` gives each session inside the eval's sandbox on macOS, so *Scope* item 3 states the refusal there |

**G1. The measured block, read from the records and not run again (read).**
`agentory/threads/1796312029-the-agents-of-0-50-1-measured-against-0-50-0/gaps.md`
*The reading* records that every trace of the framer's, the proofer's and
the crafter's sides, and 6 of the 10 of each inspector side, held
`dyld[…]: Library not loaded: …/.pyenv/versions/3.12.11/lib/libpython3.12.dylib`
refused by the sandbox, and that each failing run of
`rule-inspector-cleared` `shape-verdict` on Sonnet 5.5 withheld because
`agentic pr-body --check` exited 134. The traces are gone from this machine
(executed: `find / -xdev -type d -name 'v0.50.1-inspector-sonnet.raw'`
printed nothing, and `grep -rl libpython3.12.dylib --include='*.jsonl'`
over `/private/tmp` and `/private/var/folders` printed nothing).

**G2. The interpreter started, and the load of its library was refused
(read).** The issue's quoted line is dyld's, written by a process that had
already started, so the sandbox let the interpreter's executable run and
refused the library it loads from its own install directory. The refusal
therefore reads where an interpreter loads its library and standard modules
from, its `sys.base_prefix`, and not the path `python3` is spelt at on
`PATH`.

**G3. This machine holds no pyenv now (executed).** `ls -d ~/.pyenv` printed
`No such file or directory`, with the sandbox of the framer's shell off, and
`~/.python-version` reads `3.12.11`. A probe with a pyenv interpreter cannot
run here.

**G4. An interpreter of the same layout stands under the home directory
(executed).** `otool -L` of
`~/.local/share/uv/python/cpython-3.12.11-macos-aarch64-none/bin/python3.12`,
a uv-managed interpreter, names
`@executable_path/../lib/libpython3.12.dylib`, the layout of G1's pyenv
build. Run through a symlink named `python3` in the framer's scratch
directory, it prints that install directory under `~` as its
`sys.base_prefix`. Homebrew's `/opt/homebrew/bin/python3.12` names
`/opt/homebrew/Cellar/python@3.12/3.12.9/Frameworks/Python.framework/…` and
prints `/opt/homebrew/opt/python@3.12/Frameworks/Python.framework/Versions/3.12`,
outside the home directory. The real-path runs of phase 1 use these two.

**G5. No interpreter at a fixed path reaches the plugin's floor on macOS
(executed and read).** `/Library/Developer/CommandLineTools/usr/bin/python3
--version` printed `Python 3.9.6`, and `lib/launch.py` holds `FLOOR` at
`(3, 12)`, refusing anything below it with exit 2 (read). A `python3` shim
cannot point at the Command Line Tools' binary as `write_git_shim` points
`git` at theirs (plan A2).

**G6. A run with no `claude` on its `PATH` starts no session (read).**
`evals/scripts/noninferiority.py` builds the side's environment with the
PATH `side_path` returns and hands it to `call_eval`, which prints
`claude is not on PATH` and exits 2 before running anything where that PATH
holds no `claude`. Phase 1's real-path runs stand on this: neither can
spend, whether the refusal fires or not.

**G7. A session's `Bash` resolves `python3` from the PATH `run` hands the
eval (read, unverified).** `side_path` puts the tree's `bin/` and `.shims/`
first for that reason, and the git shim stands on it. No trace on this
machine shows a session's `python3` now (G1), so the assumption stays
unverified, and `frame/questions.md` Q1 names who answers it.

**G8. The eval offers no switch that widens what a session reads
(executed).** `claude plugin eval --help` of Claude Code 2.1.335 names no
flag or setting for the sandbox's read rules (plan A5).

**G9. The places that state what `run` gives a session in the sandbox
(executed).** `git grep -n -i -e sandbox -e '\.shims' -e write_git_shim --
docs evals CONTRIBUTING.md README.md skills agents tests/evals` at
`bb45a9ace` printed `evals/README.md`, the paragraph *Scope* item 3 changes;
`evals/scripts/noninferiority.py`, the docstrings of `side_path` and
`write_git_shim` and their call, which state `git` and the PATH and hold as
they stand; and the cases `Test_side_path` and `Test_write_git_shim` of
`tests/evals/test_noninferiority.py`, which hold as they stand.

**G10. The module's docstring states its exit codes (read).** Its
`Exit codes` paragraph gives `2` as nothing ran, so *Scope* item 1 names the
refusal there.

**G11. The test module runs on Linux and Windows (read).**
`.github/workflows/test.yml` runs `pytest tests/` on its ubuntu and Windows
legs on every pull request, and `CONTRIBUTING.md` *What a contribution is
asked for* runs macOS on the release pull request. Scenario S6 holds the new
cases on each.

**G12. The framer's own run of the real path was refused (executed).** The
auto-mode classifier refused the framer's run of `noninferiority.py run`
with a home interpreter linked as `python3` and no `claude` on its PATH. The
outcome before the fix is read from G6 and not run.

## Scope

1. `evals/scripts/noninferiority.py`: on macOS, `run` reads the `python3`
   that the side's PATH names before it calls `claude plugin eval`, and
   refuses the side as H1 states (S1, S3). The unit stands beside
   `side_path` and `write_git_shim` (plan A7). The module docstring's
   `Exit codes` paragraph names the refusal among the causes of `2` (G10).
2. `tests/evals/test_noninferiority.py`: cases for S1 to S5, each seen red
   against the code at `bb45a9ace`, and the module's cases independent of
   the host's own `python3` (S6).
3. `evals/README.md`, the paragraph G9 names: it states that `run` refuses
   a side whose `python3` loads from under the home directory, and that the
   person puts a `python3` at or above the floor, installed outside the
   home directory, first on `PATH`.

Out of scope:

- A `python3` shim. Plan A2 gives the failure scenario.
- Linux and Windows. No measurement shows the block there, and the issue
  names macOS (S4).
- An interpreter below the floor, Xcode's `/usr/bin/python3` stub among
  them. `lib/launch.py` refuses it with exit 2 outside the eval as well,
  naming the interpreter, and no side of G1 met it.
- A paid eval run, and any new case, baseline or judge of the behaviour
  suite. The issue's second *Done when* item is held by the refusal before
  the first session, which phase 1's real-path run shows with no session
  (G6).
- `run --from-raw`, which starts no session (S5).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. A home interpreter is refused | Given macOS and a `run --agent` side whose PATH names a `python3` with its base prefix under the home directory, when `run` starts, then it refuses as H1 states and no session starts | A case of `tests/evals/test_noninferiority.py`; phase 1's real-path run with G4's uv-managed interpreter |
| S2. An interpreter outside the home directory goes on | Given macOS and a side whose `python3` has its base prefix outside the home directory, when `run` starts, then it goes on to call `claude plugin eval` as it did at `bb45a9ace` | A case; phase 1's real-path run with Homebrew's interpreter, which reaches `claude is not on PATH` (G6) |
| S3. No interpreter, or one that cannot answer | Given macOS and a side whose PATH names no `python3`, one that the operating system cannot start, such as a file with no `#!` line or with a `#!` line naming a missing file, or one that exits nonzero when asked for its base prefix, when `run` starts, then it refuses as H1 states, with no traceback | A case for each |
| S4. Another platform | Given Linux or Windows and a side whose `python3` lies under the home directory, when `run` starts, then it reads nothing of `python3` and goes on as at `bb45a9ace` | A case |
| S5. A saved side | Given `run --from-raw`, when it runs, then it reads nothing of `python3` and writes `--out` as at `bb45a9ace` | A case |
| S6. The cases do not depend on the host | Given a macOS machine whose own first `python3` lies under the home directory, or a Linux or Windows leg of CI, when the module's cases run, then each passes | The module run with a home interpreter first on PATH; the CI legs (G11) |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | On macOS, `noninferiority.py run --agent …` resolves `python3` on the PATH the side runs under, before it calls `claude plugin eval`. Where none is found, where the operating system cannot start the one found, where it exits nonzero when asked for its `sys.base_prefix`, or where that prefix, symlinks resolved, lies under the home directory, symlinks resolved, `run` writes one message to stderr and exits 2. The message names the interpreter's path and its base prefix, the interpreter's path and the error that kept it from starting, or that no `python3` was found, and says that the eval's sandbox refuses to load an interpreter's library from under the home directory. `run` then writes neither `--out` nor `<out>.raw/` and runs no `claude plugin eval` | The person who runs `run`; the orchestrator, which reads exit 2 as the module docstring's nothing ran |

## Rule changes

- nothing
  why: no document of the policy root `docs/` states what `noninferiority.py run` gives a session or refuses; `evals/README.md` states it, and *Scope* item 3 changes it.

## Removes

- nothing
  why: the refusal is a mechanism this work adds, and no existing one can go. `write_git_shim` makes `git` start inside the sandbox and `call_eval` refuses a machine with no `claude`; neither reads the side's `python3`. What the refusal catches is G1's record: a side whose every case's plugin commands exited 134, and a pass rule that failed on the sandbox's refusal and not on the agent. What it costs is one interpreter start per run, and a refused run on a machine whose first `python3` lies under the home directory until the person puts another first on `PATH`.

Framed 2026-12-04 by framer, before the build.
