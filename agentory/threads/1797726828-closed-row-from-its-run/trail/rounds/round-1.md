# Review round 1: 1797726828-closed-row-from-its-run

```aicd
target: cd7ea5f18 against 660945045
```

`<scratch>` below is this round's scratch directory, and `<clone>` is
`<scratch>/clone`, a `git clone --no-local` of the repository checked out at
`cd7ea5f18`, where every run of this round took place. No earlier round
exists, so this round carried no fact from one. The build's mutation claims
for `lib/closed_row.py`, `skills/implement/scripts/close_row.py` and the new
units of `skills/verify/scripts/gate_records.py` were read as claims and not
run again. The two seams the diff wires, the call of `closings` in
`gate_records.py#main` and the `close-row` entry of
`skills/implement/scripts/agentic.py#TOOLS`, were broken again (`## Probes`).

## Findings

### 1. `agentic close-row` run from a clone under `--scratch` writes the work item's HEAD as the commit the run read, whatever commit the clone has checked out

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/scripts/close_row.py:331-388`, `skills/implement/scripts/close_row.py:468-480`, `tests/skills/test_close_row.py`
evidence: executed `bin/test tests/skills/test_tmp_round1.py -q -p no:xdist -s` in `<clone>`, the case `test_tmp_stale_scratch_clone_cell_names_the_worktree_head`; executed `git grep -n -F "HEAD name" -- skills docs agents lib` in `<clone>`; read `skills/implement/scripts/close_row.py:361-364`, `skills/implement/SKILL.md:730`, `skills/implement/before-the-preflight.md:60-67`
```

Why it matters: the form's home says the commit of `ran` names "the commit
of the work item's branch whose tree the run read" (`skills/implement/SKILL.md:730`),
and the inspector and the records arm read the cell on that word. The
command reads only the work item's checkout: `refusals_before` takes
`head(top)` and `outside(top, rel)` (`close_row.py:361-366`), and `main`
compares `head(top)` before and after the run (`close_row.py:473-476`). The
run itself starts in the caller's working directory, which `--scratch` lets
stand in a clone under the scratch directory, and S12's own case runs from
`<scratch>/clone` (`tests/skills/test_close_row.py:248`). Nothing reads that
clone's HEAD or its status.

The probe made a repository with an open row, cloned it into a scratch
directory, committed once more in the repository, and ran `close-row` from
the clone with `--scratch`. The clone stood at `107bc48`. The command exited
0 and wrote `` ran `... -c 'print(open(...).read())'` at `f2a9bbe964b3…`: exit 0, in `<scratch>/clone` ``.
`f2a9bbe` is the repository's new HEAD, whose tree the run never read. The
records arm passes the row, since HEAD is that commit. A clone left behind
by an earlier run, or one with a patched file in it, produces the same cell.
The run on the real path that a crafter or the orchestrator takes in a clone
of rule 22 is the common case, so the orchestrator's closings of S-rows
are where this cell will come from.

`frame/plan.md` A8 accepts a cell whose commit is the branch's HEAD for a
run "taken on another repository, or on a build of the base", where the
cell's words say what was built. A stale clone of the work item's own
repository is neither: its HEAD is a commit the repository holds, and the
command could read it. H3 of `frame/design.md` writes "the commit HEAD
named in the work item's checkout", and H1 the commit "whose tree the run
read"; the build follows H3, and in this case the two part. A correction
row on H3 is the orchestrator's.

The search above printed `close_row.py:139` and `close_row.py:199` for the
command's own words. It is a search on words, a sample: the statements of
which commit the cell names also stand, in other words, in the docstring of
`close_row.py` (*Before the run* and *The row*), in
`skills/implement/before-the-preflight.md:67` ("exits 0 at the commit HEAD
named before it"), in the `agentic close-row` row of
`docs/running/what-a-script-gates.md:124`, and in H3. The fix below changes
the code and its case. The fix pass owes the docstring's *Before the run*
paragraph the new refusal. The row of `docs/running/what-a-script-gates.md`
lists only some refusals today, so it needs no edit. Where the fix pass does
extend it, the sixth operation of `## Rule changes` must be corrected by the
orchestrator in the same act, since the records arm reads that `to` against
the document.

```python
# skills/implement/scripts/close_row.py, beside the other sentences.
RUN_TREE = (
    "the working directory stands in a work tree of the repository whose "
    "HEAD names `{there}` while the work item's HEAD names `{commit}`, so "
    "the cell would name a commit whose tree the run did not read: check "
    "out `{commit}` there, or run from the work item's checkout"
)
RUN_TREE_UNCLEAN = (
    "the work tree the working directory stands in holds changes: {paths}, "
    "so the run would read a tree no commit holds"
)


def run_tree(cwd, top):
    """`(commit, paths, why)` of the git work tree CWD stands in where that
    tree is not TOP's and its HEAD is a commit TOP's repository holds: its
    HEAD and every path its status names. `(None, [], "")` where CWD stands
    in TOP's tree, in no work tree, or in a work tree of another repository,
    which `frame/plan.md` A8 leaves to the cell's words."""
    other, _why = top_of(cwd)
    if other is None or os.path.realpath(other) == os.path.realpath(top):
        return None, [], ""
    there, why = head(other)
    if there is None:
        return None, [], why
    held, _why = _git(top, "cat-file", "-e", f"{there}^{{commit}}")
    if held is None:
        return None, [], ""
    paths, why = outside(other, None)
    return there, paths or [], why


# In refusals_before, after `at = where(cwd, top, scratch)`:
    there, dirty, why = run_tree(cwd, top)
    if why:
        refusals.append(NO_STATUS.format(why=why))
    elif dirty:
        listed = ", ".join(f"`{p}`" for p in dirty)
        refusals.append(RUN_TREE_UNCLEAN.format(paths=listed))
    elif there is not None and commit is not None and there != commit:
        refusals.append(RUN_TREE.format(there=there, commit=commit))
```

Precondition: `top_of` gives git's own spelling of both tops, so the
`realpath` comparison holds on a file system that folds case. A clone made
with `git clone --no-local` holds the repository's commits, so `cat-file -e`
answers for it; a clone of another repository answers no and keeps A8's
case. The case for `tests/skills/test_close_row.py#Test_main` is the probe
above turned round: a clone under `--scratch` one commit behind the
repository, a run from it, and exit 1, the memo unchanged, the command not
run, and the line naming both commits; with a second member where the clone
is at HEAD and holds an untracked file.

### 2. On macOS the records arm passes `` recorded in `GAPS.md` ``, the memo's own file named in another case

```aicd
severity: must
kind: promise not shown
location: `skills/verify/scripts/gate_records.py:503-519`, `tests/skills/test_gate_records.py`
evidence: executed `bin/test tests/skills/test_tmp_round1_case.py -q -p no:xdist -s` in `<clone>`; read `skills/verify/scripts/gate_records.py:513-514`, `agentory/threads/1797726828-closed-row-from-its-run/frame/design.md:251`
```

Why it matters: S3 promises that the arm refuses a `recorded in` row
"when ... the path is the memo's own". `Closings.record` tells the memo by
comparing `os.path.normcase(realpath(target))` with the memo's real path
(`gate_records.py:513-514`). `realpath` resolves links and `..` and keeps
the letters' case, and `normcase` folds case on Windows alone. macOS's
default file system folds case, so `GAPS.md` under the work item opens the
memo, `isfile` holds, the two strings differ, and the row passes as closed
on a record. The probe wrote a memo whose closed row reads
`` recorded in `GAPS.md`: words `` and `closings` returned nothing, with
`GAPS.md` a file there. A memo cannot record its own row's closing (A9), and
the arm is the one reader that refuses it before the inspector. No case
holds a path that names the memo in another case, though the memo's second
row of `## Not verified` names that read among what the platforms decide.

The replaced lines handle two inputs: a path that resolves to the memo
through `..` or a symbolic link (`realpath`), and on Windows one that
differs in case (`normcase`). The fix keeps both and adds the file system's
own answer, which also catches a hard link to the memo.

```python
        target = os.path.normpath(gitcmd.under_root(self.item, rel))
        rooted = rel.startswith(("/", "\\")) or os.path.splitdrive(rel)[0]
        real = os.path.realpath(target)
        if rooted or not gitcmd.inside(real, os.path.realpath(self.item)):
            return LEAVES_ITEM.format(path=rel)
        memo = os.path.join(self.item, self.r.optin.GAPS)
        if os.path.normcase(real) == os.path.normcase(os.path.realpath(memo)) or (
            os.path.isfile(target)
            and os.path.isfile(memo)
            and os.path.samefile(target, memo)
        ):
            return THE_MEMO.format(path=rel)
```

```python
    # tests/skills/test_gate_records.py, in Test_closings
    def test_refuses_the_memo_named_in_another_case(self, tmp_path):
        """S3: `GAPS.md` is the memo where the file system folds case, and
        names no file where it does not; the row is refused on either."""
        cell = "recorded in `GAPS.md`"
        files = {"gaps.md": memo_of(TABLE + f"| closed a | {cell}: words |\n")}
        item, rel = item_at(tmp_path, files)
        found = records.closings(R, str(tmp_path), item, rel)
        assert [(path, line) for path, line, _s in found] == [(f"{ITEM}/gaps.md", 7)]
        folds = (tmp_path / ITEM / "GAPS.md").is_file()
        said = (
            "`GAPS.md` is the memo's own path" if folds else "no file stands at `GAPS.md`"
        )
        assert said in found[0][2], found
```

Precondition: `os.path.samefile` compares the device and file numbers
`os.stat` gives, on Windows the volume serial and file index; both files
exist by the `isfile` checks before it, and an unreadable one raises
`OSError` as the `isfile` calls below it already may. The case is red
against the code at the target on macOS, where the probe ran; on Windows
`normcase` already refuses the row, and on Linux `GAPS.md` names no file,
so there it holds the refusal as a pin.

## Confirmations

What matched: whether the change does what the issue asks. It builds both
designs, A and B. The records arm refuses the closed rows of `dd24fcfd`
reason 3 and `56ccd756` reason 2 as their records hold them, through
`tests/skills/test_gate_records.py#Test_closings` and the `Test_main` case
that opens `test_refuses_an_open_and_each_closed_row` (read), and the break
of its wiring showed the second fail (executed, `## Probes`). The
`recorded in` opening passes the cell of `dd24fcfd` once it is respelt on
the round record it cites, as the probe
`test_tmp_dd24fcfd_respelt_recorded_in_passes` showed (executed). G2 and A5
state that escape, and *Scope*, *Out* item 1 leaves it to the inspector, as
the issue's item 3 leaves a cell's claims. The issue's item 1 count stands
in G3 and *Operational impact* (read).

What matched: whether what worked before still works. The read of an open
row, `answerers`, is unchanged, and `closings` stands beside it
(`gate_records.py:413-430`, read). `lib/gaps.py`, `agentic unverified`,
`agentic pr-body` and `agentic settle` are unchanged and read the cell
whole (read). The records arm over the branch's own work item at
`cd7ea5f18` printed "read, and nothing refused" and exited 0 (executed).
The arm runs in no workflow, so no open pull request turns red (read,
`.github/workflows/`).

What matched: whether the tests protect the change. With the call of
`closings` taken out of `gate_records.py#main`, the case
`test_refuses_an_open_and_each_closed_row_of_one_memo_on_its_line` failed;
with the `close-row` entry of `TOOLS` pointed at another script, the
dispatch case failed (executed, `## Probes`). A 40-digit name of no object
is refused as no commit, not named as unread (executed, probe
`test_tmp_forty_digit_absent_commit`).

## Nits

| What differs | Location |
|---|---|
| The second row's reasons say the arm's read of a record's path that opens with `\`, names a drive, or names the memo in another case turns on the platform, so the pull request checks answer it. No case of phase 1 reads such a path: `tests/skills/test_gate_records.py#Test_closings.test_refuses_a_record_that_does_not_stand` holds `/etc/hosts`, `../outside.md` and `frame/../gaps.md` alone. The row's Item, the cases, still closes on the checks | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md:8` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck at the audited commit; the memo labels them for the broad run, and that label is honest | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the orchestrator, by the broad run |
| The cases of both phases on Linux and Windows, among them `close_row.py#placed` over a path with `\` and `shlex.join` over a Windows interpreter's path | `agentory/threads/1797726828-closed-row-from-its-run/gaps.md` `## Not verified` | the pull request checks, `.github/workflows/test.yml`, read by `agentic pr-wait` |
| The issue's second *Done when* item, the count in the pull request body. *Operational impact* holds it (2 of the 5 grounds answered, and G3's 181 rows), and `agentic pr-body` copies it; the body's first part is written after the verdict | `agentory/threads/1797726828-closed-row-from-its-run/frame/plan.md` *Operational impact* | the orchestrator, then the inspector |
| Whether `skills/implement/before-the-preflight.md` should say how an absence search, which exits 1 when it finds nothing, closes a row through `agentic close-row`. The command refuses a non-zero exit, and the text names `sh -c` only for a pipe or a variable; G3 counts 7 cells that state an absence. The round found no sentence that misleads, only a step the text leaves to the orchestrator | `skills/implement/before-the-preflight.md:60-75` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_closed_row.py -q -p no:xdist` in `<clone>` | the runner's first call there, which built the clone's virtual environment: 48 passed |
| `bin/test tests/skills/test_tmp_round1.py -q -p no:xdist -s` in `<clone>`, three probes | 3 passed. A run of `close-row` from a scratch clone at `107bc48`, the repository's HEAD at `f2a9bbe`, exited 0 and wrote `at` `f2a9bbe964b3af1eede5e5d87042dca853f93df8`. The row of `dd24fcfd` spelt `` recorded in `trail/rounds/round-1.md` `` with that file standing gave `closings` nothing. `` ran `x` at `dddd…` `` (40 digits, no object) gave "git reads … as no commit of this repository" |
| `bin/test tests/skills/test_tmp_round1_case.py -q -p no:xdist -s` in `<clone>` | 1 passed: on macOS `GAPS.md` is a file under the work item, and `` recorded in `GAPS.md` `` gave `closings` nothing |
| `found += closings(r, root, item, rel)` taken out of `gate_records.py#main` through `Edit`, then `bin/test tests/skills/test_gate_records.py tests/skills/test_close_row.py -q -p no:xdist`, then restored | 1 failed, `Test_main::test_refuses_an_open_and_each_closed_row_of_one_memo_on_its_line`; 153 passed |
| The `close-row` entry of `agentic.py#TOOLS` pointed at `skills/implement/scripts/close_blocks.py` through `Edit`, then `bin/test tests/skills/test_agentic.py -q -p no:xdist -k "close_row or each_tool"`, then restored | 1 failed, `test_accepts_each_tool_and_hands_its_script_every_argument[close-row-...]` |
| `.venv/bin/python skills/verify/scripts/gate_records.py --base 660945045 --root .` in `<clone>` | exit 0, "agentory/threads/1797726828-closed-row-from-its-run: read, and nothing refused" |
| `bin/agentic layout --pairs` in `<clone>` | the new help-line case pairs with the help-line cases of `gate`, `close` and `correct`, each pinning another tool's line; the two `Test_row_line` cases differ by a pipe; the two `Test_closings` cases of `dd24fcfd` and `56ccd756` hold the two rows the issue names. None covers nothing its group covers |
