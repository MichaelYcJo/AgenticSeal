# Phase 2: 1797726828-closed-row-from-its-run

## What this phase found

**The frame holds as its correction rows correct it.** No departure was
needed. Phase 1's record says the memo's reader gives a command written
with `\|` back with the backslash. HEAD contradicts that:
`lib/tables.py#table_cells` reduces `\|` to `|`, and the case of
`tests/skills/test_close_row.py` that opens
"test_accepts_a_pipe_written_escaped_in_the_row" reads the command back
with the pipe alone. Judged against `lib/tables.py#unescaped`.

**Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.** The proofer reads each at round 1.

- The length at which the command writes the commit: the first 40
  hexadecimal digits of the name HEAD gives, `close_row.py#DIGITS`. A name
  as short as git makes unique today can name two objects once the
  repository grows, and the arm then refuses the row as "more than one", a
  wrong refusal. 40 digits is the most H1 reads and a full SHA-1 name, and
  a SHA-256 name is cut to it. Judged against H1, S2 and `frame/plan.md`
  *Operational impact*, the paragraph on the failure direction.
- An open row whose first word looks like `closed` and is not it: the
  command closes it with that word kept, as `closed Closed: S1`, since H3
  writes `closed ` and then the item as it stood. `lib/gaps.py` reads the
  row as closed after, with the item `Closed: S1`, and the arm reads the
  second cell alone. Judged against H3.
- Further places that state or cite how a closed row is written:
  `git grep -n -i "closes the row\|closes its row\|closed its row\|close its row\|close the row\|closes each row\|row it closes\|rows it closes\|closing the row\|closes a row\|closed by marking" -- skills agents docs templates CONTRIBUTING.md README.md hooks lib`,
  at the phase's tree, read line by line. Beyond the places *Scope* items
  4 and 6 name, each line it printed cites
  `skills/implement/before-the-preflight.md` *Orchestrator: the runs on
  the real path* for where the orchestrator closes a row, or speaks of the
  word `closed` or of the settle. Those lines hold as they stand. The search
  is on words, so a sentence that states the fact in other words stays a
  sample.

**Gaps of the frame, filled.** The proofer reads each at round 1, and the
orchestrator reads the second before it closes a row in a repository whose
records root is in local mode.

- The refusals H3 and S9 to S12 do not name. A git that names no repository
  holding the work item, no commit at HEAD before the run, or no status of
  the tree refuses before the run. A command that does not start, and a
  HEAD that names no commit after the run, refuse after it. Each exits 1
  and leaves the memo as it stood, as H3's "a refusal, a failed run among
  them" reads.
- A work item under the common git directory, where `agentory/` stands in
  local mode. H3 names "the work item's checkout", and there git answers
  "this operation must be run in a work tree" inside the records root. The
  command then takes the repository the caller stands in, where the work
  item stands under that repository's common git directory, and every path
  `git status` names refuses the run, since none is the work item's.
  Judged against H3, A14 and `skills/core/SKILL.md`'s opening paragraph on
  where the root is looked for.
- What "as written" is in S9's read-back. The reader gives the memo's open
  rows less the closed one, its closed rows plus that one at its line, and
  that row's second cell as the command composed it. A `|` in the cell is
  written `\|`, so a pipe in a command closes its row. A `\|` in a command
  lands as `\\|`, which `lib/tables.py#table_cells` reads as no row, so the
  read-back refuses it before the run.
- Where a path stands in the cell. The repository's top and the directory
  `--scratch` names are each matched as given and as their real path, and
  with each `\` written `/`, at a path's bounds as
  `lib/machine_paths.py#names` reads one. Where both hold the working
  directory, the deeper names it, so a clone under the scratch directory
  is `<root>`.
- Every word after the first `--` is the command's. The command splits its
  arguments there itself and parses the words before it, so a later `--`
  and an option of the command reach the command on every Python version.
- The line `agentic --help` prints for `close-row`, and the line of
  `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py#SHIPPED`
  that classifies it.
- The sixth operation's `to` is a table row with a check line under it. A
  line right under a table row reads as a row, so the row is the last of
  the table in `docs/running/what-a-script-gates.md` *The checks*, and the
  check line follows after one blank line.
- `skills/code-review/orchestration.md` names `gh run view <run>
  --exit-status`, which exits non-zero where the run failed, as the command
  that reads a dispatched run's result. `gh run view` without the flag
  exits 0 whatever the run's result, so a row closed on it would name a
  passing exit of a failed run.
- The case of S14 for the orchestrator's rule stands in
  `tests/text/test_the_memo_form_gives_the_closing_openings.py`, beside
  phase 1's cases of the form's home. It also reads the usage line of the
  command's docstring, so the rule and the command spell one usage.

**Cases seen red.** Each red run is `agentic red` against `5fcd1ffff`, the
commit before the phase. The case of the orchestrator's rule was seen red
three times, once for each text it holds. With the three texts as the base
holds them, it failed on the home's sentence naming `agentic close-row`:

```
bin/agentic red --from 5fcd1ffff --tests "bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -p no:xdist -k test_the_orchestrator_closes_a_runs_row_through_the_command" skills/implement/SKILL.md skills/implement/before-the-preflight.md skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as 5fcd1ffff holds them, exit 0 at HEAD b17dda9c8; 0 of 3 paths did not stand at 5fcd1ffff, and 0 files of HEAD's were taken out; 0.8s)
```

With `skills/implement/before-the-preflight.md` alone as the base holds it,
it failed on "The orchestrator takes each run it closes a row on through":

```
bin/agentic red --from 5fcd1ffff --tests "bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -p no:xdist -k test_the_orchestrator_closes_a_runs_row_through_the_command" skills/implement/before-the-preflight.md
agentic red: red (exit 1 with the paths as 5fcd1ffff holds them, exit 0 at HEAD b17dda9c8; 0 of 1 paths did not stand at 5fcd1ffff, and 0 files of HEAD's were taken out; 0.8s)
```

With `skills/code-review/orchestration.md` alone as the base holds it, it
failed on the dispatched run's row closing through `agentic close-row`:

```
bin/agentic red --from 5fcd1ffff --tests "bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -p no:xdist -k test_the_orchestrator_closes_a_runs_row_through_the_command" skills/code-review/orchestration.md
agentic red: red (exit 1 with the paths as 5fcd1ffff holds them, exit 0 at HEAD b17dda9c8; 0 of 1 paths did not stand at 5fcd1ffff, and 0 files of HEAD's were taken out; 0.7s)
```

The help line's case, the dispatch member `close-row` and the
classification case were seen red against `agentic.py` before the change,
3 failed:

```
bin/agentic red --from 5fcd1ffff --tests "bin/test tests/skills/test_agentic.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist -k 'close_row or close-row or every_shipped_command'" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as 5fcd1ffff holds them, exit 0 at HEAD b17dda9c8; 0 of 1 paths did not stand at 5fcd1ffff, and 0 files of HEAD's were taken out; 1.3s)
```

**Mutation claims.** `skills/implement/scripts/close_row.py` is new, so its
cases were shown able to fail by breaking its units. The first run broke
26 units at `324240d2c`: the rename's source, the work item's bound, the
row match, the order and the bounds of the path marks, the deeper base and
the scratch mark of the working directory, the cut to 40 digits,
`: exit 0`, the pipe's escape, the read-back of the cell, each refusal
before the run, the run with no shell, the replace, and the three
refusals after the run. Four of them break the seams the change touches:
`close_row.py#cell`'s call of `lib/closed_row.py#ran`, replaced by a
composition that refuses no backtick, which the case opening
"test_refuses_a_command_a_cell_cannot_hold" fails on; the reader's
refusals of the memo dropped, and the read-back's compare of the cell,
each a read through `lib/gaps.py#check_text`, which the cases opening
"test_refuses_a_memo_its_reader_refuses" and
"test_refuses_a_cell_another_row_or_a_reader_refusal" fail on; and the
refusal on a path `lib/machine_paths.py#named_in` names, which the case
opening "test_refuses_a_row_that_would_name_a_worktree" fails on.

```
bin/agentic mutate skills/implement/scripts/close_row.py --replace ... (26 pairs) --tests "bin/test tests/skills/test_close_row.py -q -x -p no:xdist" --out "<scratch>/mutants-close_row"
agentic mutate: 26 mutants, 26 red, 0 SURVIVED, 0 with no verdict (116.8s)
```

The second run broke the units local mode added at `c8b4d93f0`: the test
that the work item stands under the common git directory, the branch that
gives every path of the status in local mode, the call of
`close_row.py#common_top`, and the work item's bound again.

```
bin/agentic mutate skills/implement/scripts/close_row.py --replace 'if not gitcmd.inside(os.path.realpath(item), common):' 'if False:' --replace 'if p and (rel is None or not' 'if p and (False or not' --replace 'top, local = common_top(item, cwd)' 'top, local = None, "x"' --replace 'p.startswith(rel + "/")))' 'p.startswith(rel)))' --tests "bin/test tests/skills/test_close_row.py -q -x -p no:xdist" --out "<scratch>/mutants-close_row-3"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (37.5s)
```

The seam `skills/implement/scripts/agentic.py#TOOLS`, the call that wires
`close-row` to its script, was broken by pointing it at another script. The
case of `tests/skills/test_agentic.py` that opens
"test_accepts_each_tool_and_hands_its_script_every_argument" failed on it:

```
bin/agentic mutate skills/implement/scripts/agentic.py --replace '"skills/implement/scripts/close_row.py",' '"skills/implement/scripts/correction.py",' --tests "bin/test tests/skills/test_agentic.py -q -x -p no:xdist -k close" --out "<scratch>/mutants-agentic"
red: the cases failed against the mutation (exit 1) (0.8s)
```

`<scratch>` is this phase's scratch directory.

**S8 and S10 on the real path.** The run was in a `git clone --no-local` of
the branch at `c8b4d93f0`, under this phase's scratch directory. The
clone's `origin/release/next` was fetched from the repository's own
`refs/remotes/origin/release/next` at `660945045`. Two open rows were
written into this work item's `gaps.md` and committed in the clone as
`5404d3e58`, each spelt `before the preflight`:
"S8 on the real path, the probe row a run that exits 0 closes" and
"S10 on the real path, the probe row a run that exits 1 leaves open".
Each command below ran at the clone's top, `<clone>` being that clone.

```
bin/agentic close-row agentory/threads/1797726828-closed-row-from-its-run --row "a run that exits 0 closes" -- bin/agentic rules --check
agentic close-row: closed the row at line 9 of agentory/threads/1797726828-closed-row-from-its-run/gaps.md
```

It exited 0, and line 9 of the memo then read
``| closed S8 on the real path, the probe row a run that exits 0 closes | ran `bin/agentic rules --check` at `5404d3e585c65563f3e036ebad364f4101ee342c`: exit 0 |``.
`bin/agentic gate --preflight --base origin/release/next` then exited 1.
Its records arm printed one line, at `gaps.md:10`, the S10 row still spelt
`before the preflight`, and none at line 9. Its chain arm named the
records a later step writes: no round record, no `trail/gate.md` and no
`inspection.md`.

```
bin/agentic close-row agentory/threads/1797726828-closed-row-from-its-run --row "a run that exits 1 leaves open" -- git merge-base --is-ancestor HEAD origin/release/next
agentic close-row: the command exited 1, so the row stays open
```

It exited 1. `git -C <clone> diff` printed the same text before this run and
after it, as `cmp` of the two outputs exiting 0 shows.

**The suites.** Each command ran on macOS, at `c8b4d93f0`, which this
record's commit leaves as it stands outside the records.

- `bin/test tests/skills/test_close_row.py tests/skills/test_agentic.py tests/skills/test_gate_records.py -q`:
  exit 0, 550 passed.
- `bin/test tests/text tests/behaviour -q`: exit 0, 2267 passed, 26
  skipped. At `324240d2c` it exited 1 on two files that read
  `tests/skills/test_close_row.py`: a census that holds a `write_text`
  with no encoding, and `agentic layout --check`, which holds each unit
  test class to an accepting and a refusing case. `c8b4d93f0` repairs
  both.
- This is the plan's last phase. The test files outside `tests/text` and
  `tests/behaviour` that read a path it changed are the broad run's, whose
  `Broad gate` command runs their suite.
- The `Fast checks` key's command,
  `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`:
  exit 0 over the tree this record's commit holds, run before the commit.
