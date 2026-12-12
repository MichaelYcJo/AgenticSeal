# Review round 1: 1797112442-a-record-written-after-the-gate-can-carry-a-machine-path

```iadd
target: d321c5a6b against release/next
```

A finding round over the branch at `d321c5a6b` against `release/next` at `5f6a980a7`. The round read issue #1960 and `routing.md` first, then the diff and the code it calls: `lib/machine_paths.py`, the new `_files` and `_leaks` of `skills/code-review/scripts/pr_body.py` and their two call sites, `lib/gitcmd.py#git`, `hooks/ask-under-automation.py`, which loads `pr_body.py` for `cleared_at_head` alone, and the two cases files. It then read the correction row of `frame/plan.md` *Judgments of the run*, and after it `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and both phase records, each whole at the target. This is the first round, so no fact is carried from an earlier one. The repository declares no `agentory/parity.json`, and `agentory/config.json` holds no `File length` key and no `Pact` key. The cases the diff adds start git only in repositories they make under their own temporary directory, so none drives a window or a process it does not own. Every probe ran in `<clone>`, a `git clone --no-local` of the branch at the target, with the virtual environment `bin/test` built inside it. `<scratch>` is the round's scratch directory.

## Findings

### 1. A worktree at a short path, such as `/app`, makes `agentic pr-body` refuse a line that names a path from the repository's root

```iadd
severity: should
kind: unforeseen defect
location: `lib/machine_paths.py:151-162`, `lib/machine_paths.py:25-29`, `tests/lib/test_machine_paths.py:62`, `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/frame/design.md:35`
evidence: executed `PYTHONPATH=tests:tests/skills .venv/bin/python -m pytest -p no:xdist -p no:cacheprovider -s -q <scratch>/test_tmp_left_edge.py` from `<clone>`; read `lib/machine_paths.py:151-162`
```

Why it matters: `names` checks only the character after a spelling. It never checks the character before it, so a spelling also matches as the tail of a longer path. A repository checked out at `/app`, `/src` or `/repo` is common in a container, and there the spelling of the worktree's path is `/app`. Any record line that holds `src/app/page.tsx` or `packages/web/app/x.py` then holds the text `/app` followed by `/`. The probe ran `named_in` with the worktree `/app` and got `[(1, ['worktree'])]` for both of those lines. With the worktree `/repo`, the line `https://github.com/o/repo/pull/1` was named the same way. The probe also ran `PR.main([item, "--records"])` with `MACHINE.worktrees` returning `[["/app"]]` over an `inspection.md` whose line 3 reads ``The change is in `src/app/page.tsx`.``. It exited 1 and printed `refused: agentory/threads/1799000000-a-body/inspection.md:3: names the path of a worktree of this repository; rewrite the line with a placeholder such as `<root>`, or with a path from the repository's root`.

That refusal is wrong on two counts. The line names no path of the machine. Its repair text also tells the orchestrator to rewrite the line as a path from the repository's root, which the line already is. `frame/plan.md` *Operational impact* calls the reading "two exact strings", and `skills/core/SKILL.md` *Judgment is spent where meaning is the question* calls a script that answers "these differ" where the meaning is the same the worst result. In a container, a work item whose records name any file under a directory with the worktree's name is stopped at `--records` and again at the body's write. No rewrite the refusal suggests repairs it, since the only form left is a placeholder for a file that is not a machine path at all.

The frame told the build to do this. `frame/design.md` *Scope* item 1, line 35, reads "A line names a path where it holds the path's text and the character after it is not a letter, a digit, `_` or `-`", and the module docstring at `lib/machine_paths.py:25-29` copies it. Neither says anything about the character before the spelling. The fix changes the code and the docstring together. The orchestrator writes a correction row for *Scope* item 1's sentence, since the fix pass does not edit the frame. A home directory such as `/root` has the same defect, but a line holding `x/root/` is rarer than one holding `src/app/`.

```python
def _word(char):
    """Whether CHAR continues a name: a letter, a digit, `_` or `-`."""
    return char.isalnum() or char in "_-"


def _tail(char):
    """Whether CHAR, standing before a spelling, makes the spelling the tail of
    a longer name or of a relative path: a character `_word` reads, `.` or
    `~`. A separator before it does not, so `file:///Users/x/home` still
    names `/Users/x/home`."""
    return _word(char) or char in ".~"


def names(line, spelling):
    """Whether LINE holds SPELLING where the line starts there or the
    character before it is not one `_tail` reads, and the line ends after it
    or the character after it is not one `_word` reads."""
    start = 0
    while True:
        at = line.find(spelling, start)
        if at < 0:
            return False
        end = at + len(spelling)
        before = at == 0 or not _tail(line[at - 1])
        if before and (end == len(line) or not _word(line[end])):
            return True
        start = at + 1
```

The docstring paragraph at `lib/machine_paths.py:25-29` gets the same edge: "**A line names a path where it holds the path's text, the character before it is not a letter, a digit, `_`, `-`, `.` or `~`, and the character after it is not a letter, a digit, `_` or `-`**". Then a case in `Test_names` of `tests/lib/test_machine_paths.py`, seen red against the current `names`:

```python
    def test_refuses_a_worktree_path_that_ends_a_longer_path(self):
        """A worktree at `/app` is not named by `src/app/`, `./app`, `~/app`
        or a URL whose path holds `/app/`, and is named where a separator,
        a space, a backtick or the line's start stands before it."""
        named_ = [(MP.TREE, MP.home("/app", posixpath))]
        for line in (
            "src/app/page.tsx",
            "see ./app/x",
            "~/app/x",
            "https://github.com/o/app/pull/1",
        ):
            assert MP.named_in(line, named_) == [], line
        for line in ("/app/x", "cd /app && ls", "`/app`", "file:///app/x"):
            assert MP.named_in(line, named_) == [(1, [MP.TREE])], line
```

```iadd
verdict: fixed f707b34c0
answer: Built to the correction row of `frame/plan.md` *Judgments of the run* on *Scope* item 1, not to the paste-ready fix's text: `names` in `lib/machine_paths.py` now also checks the character before a spelling, a word character, `.` or `~` there leaving it unnamed, and the module docstring states the same edge. The fix writes the check into the body of `names` and adds no `_tail` helper, since a helper is a unit neither the frame nor the correction row names. The replaced lines decided one thing, whether a spelling stands in a line as a path, and the fix keeps every input they decided by the after-edge, held by the cases of `Test_names` that passed before (`test_refuses_a_neighbour_of_the_home_directory_and_another_machines_path`, `test_accepts_the_home_directory_where_a_separator_or_the_end_follows`); it drops only the input the finding names, a spelling that is the tail of a longer path or follows `.` or `~`. The new case `Test_names.test_refuses_a_worktree_path_that_ends_a_longer_path` was seen red with `agentic red --from 959db5577` over `lib/machine_paths.py` (`1 failed`, then `agentic red: red`). `agentic mutate lib/machine_paths.py` ran five mutants of the before-edge, the edge removed, `.` dropped, `~` dropped, `_word` narrowed to `isalpha` and the line-start test inverted: the narrowing to `isalpha` first SURVIVED, and the case then gained `api/v2/app/x a-/app/y b_/app/z`, a digit, a dash and an underscore before the path, after which the four remaining runs gave `4 mutants, 4 red, 0 SURVIVED`. The rule holds for the home directory too, since `names` reads each spelling alike. Other statements of the rule: `git grep -n -i "character after\|next character\|after it is not"` printed the docstring and the case docstring of `tests/lib/test_machine_paths.py:66`, which says "next character" of the after-edge alone and stays true; the frame's sentence on item 1 is the correction row's to supersede. The line of `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/changelog.md` gains the edge, and the sample of that search did not cover texts that state the edge in other words. A Windows spelling such as `C:/Users/x/home` stands after a space or a quote and is named, and one preceded by a letter, as `xC:/Users`, is not.
```

### 2. On Windows under Python 3.13 or later, the `Test__leaks` cases that expect a refusal of the home directory fail, because their fixture home has no drive

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_pr_body.py:3744-3755`
evidence: executed `uv run --no-project -q --python 3.12 python -c "import ntpath; print(ntpath.isabs('/Users/x/home'))"`, which printed `True`, and the same with `--python 3.13` and `--python 3.14`, which printed `False`; read `tests/skills/test_pr_body.py:3744-3755`, `lib/machine_paths.py:82`, `.github/workflows/test.yml:135-138`
```

Why it matters: `at_home` sets both `HOME` and `USERPROFILE` to `/Users/x/home`. On Windows, `os.path` is `ntpath`, and `expanduser("~")` returns the value of `USERPROFILE` unchanged. `_spellings` at `lib/machine_paths.py:82` then asks `ntpath.isabs`. That returns `True` for a path with no drive on Python 3.12 and `False` from 3.13 on. On 3.13 or later the home directory is therefore not read. `HOME_UNREAD` is printed, and each case that asserts exit 1 on a line naming the home directory gets exit 0. That covers the parametrized `test_refuses_the_line_naming_the_home_directory`, `test_says_a_line_naming_both_and_joins_the_other_refusals`, the local-mode case and the `--records` half of `test_does_not_read_the_body_check`. The Windows legs of `.github/workflows/test.yml:135-138` pin Python 3.12, so the pull request's checks pass and say nothing. A contributor who runs `bin/test` on Windows with a newer Python, or the first change that moves those legs to the Python the Linux leg already runs, sees these cases fail while the code under test is correct. The code is right: a real `USERPROFILE` always has a drive. Only the fixture is wrong.

```python
# #1960: the home directory the cases below stand in for, which stands for
# `/Users/` followed by a login name. On Windows it is spelt with a drive,
# since `ntpath.isabs` reads a path with no drive as relative from Python 3.13
# on, and `expanduser("~")` there gives `USERPROFILE` as it stands.
HOME_DIR = "C:/Users/x/home" if os.name == "nt" else "/Users/x/home"
```

`LEAK`, `at_home` and the assertions read `HOME_DIR`, so they follow it. The literal `/Users/x/other` and `/Users/x/homer` lines of `test_accepts_another_machines_path_and_a_neighbour` stay as they are, since they must be refused by neither form on either platform.

```iadd
verdict: fixed dd7a35dff
answer: Fixed the fixture, as the finding asks and applied as written: `HOME_DIR` in `tests/skills/test_pr_body.py` is `C:/Users/x/home` where `os.name == "nt"` and `/Users/x/home` elsewhere, and `LEAK`, `at_home` and each assertion read it. The literal `/Users/x/other` and `/Users/x/homer` lines stay. This case change is not shown red as contract rule 15 asks: the failure it removes needs a Windows runner under Python 3.13 or later, and this machine runs macOS, so no run here reaches it (unverified). What was run: `uv run --no-project -q --python 3.13 python -c "import ntpath; print(ntpath.isabs('C:/Users/x/home'), ntpath.isabs('/Users/x/home'))"` printed `True False` (executed), which is the premise of the fix, and `bin/test tests/skills/test_pr_body.py` passes on this machine (read as no Windows result). Who answers the Windows run: the orchestrator, reading the pull request's checks of `.github/workflows/test.yml` through `agentic pr-wait`, which pin Python 3.12 and so would pass either fixture.
```

### 3. The *Local mode* promise that both forms read the worktrees of the clone the working directory stands in is held by no case

```iadd
severity: should
kind: promise not shown
location: `tests/skills/test_pr_body.py:3901-3923`, `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/frame/design.md:64`
evidence: executed `bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    named, notes = MACHINE.readings(root)' '    named, notes = MACHINE.readings(OPTIN.repo_root(os.path.abspath(item)))' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k Test__leaks"` from `<clone>`, which printed `SURVIVED` with 22 passed
```

Why it matters: the *User scenarios & acceptance* row *Local mode*, `frame/design.md:64`, promises that "both forms read its files and the worktrees of the clone the working directory stands in". The one case that names the row, `test_refuses_a_record_an_earlier_release_committed_and_a_rewrite_repairs`, writes only a line naming the home directory and runs only `--records`. The code keeps the promise today. `main` resolves `root` from the working directory where the item stands under the common git directory, and `_leaks` lists the worktrees there. But the mutant above lists the worktrees from the item's own path, and git finds no checkout there, so in local mode it reads no worktree at all. Every case of `Test__leaks` passed against it. A later edit that reads the worktrees from the item's path in local mode lets a record naming the clone's path through without a red case. Only the `TREES_UNREAD` note, which changes no exit code, would show it.

Add to the end of that case, after the rewrite that repairs the home directory's line, with the case's name and docstring saying it reads the worktree in local mode by both forms:

```python
        shown = os.path.realpath(str(repo))
        write(item, "inspection.md", f"# I\n\ngit -C {shown} log\n")
        for argv in (
            [str(item), "--records"],
            [str(item), "--body", str(tmp_path / "b.md")],
        ):
            capsys.readouterr()
            assert PR.main(argv) == 1
            out = capsys.readouterr().out
            assert (
                "inspection.md:3: names the path of a worktree of this repository"
                in out
            ), out
            assert shown not in out, out
        assert not (tmp_path / "b.md").exists()
```

It is seen red with the mutant of the `evidence:` line.

```iadd
verdict: fixed dd7a35dff
answer: Added the round's case under its own name, `Test__leaks.test_reads_the_worktrees_of_the_working_directorys_clone_in_local_mode`, in `tests/skills/test_pr_body.py`: a separate case in place of an appended tail to the earlier one, since the earlier case's name and docstring state the repair of an older record. It writes `git -C <the clone's real path> log` as line 3 of `inspection.md` of a work item under the common git directory and runs both forms from the clone's working directory, each exit 1 with the worktree refusal at `inspection.md:3`, the path printed by neither, and no body file. Seen red by the round's mutant: `bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    named, notes = MACHINE.readings(root)' '    named, notes = MACHINE.readings(OPTIN.repo_root(os.path.abspath(item)))' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -x -k Test__leaks"` printed `FAILED ...test_reads_the_worktrees_of_the_working_directorys_clone_in_local_mode` and `1 failed, 19 passed`, where the round found `SURVIVED` with 22 passed. No other mutant of the fix survived, and no case of the class changed.
```

## Confirmations

What matched: the change does what #1960's first *Done when* line asks for the incident it names. The write form now refuses a record line naming the home directory before `gh pr create`, which `skills/code-review/gate-to-pull-request.md:12-15` places after the body's write, and `--records` refuses it before the gate. `bin/agentic red --from 5f6a980a7 --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k Test__leaks" skills/code-review/scripts/pr_body.py lib/machine_paths.py` printed `21 failed, 1 passed` at the base and `red` overall (executed). The leak case's failing line is `assert PR.main(argv) == 1` on `assert 0 == 1`, which meets the second *Done when* line with a record naming `/Users/x/home/repo`. The case that passed against the base asserts that nothing is refused.

What matched: what worked before still works. `bin/test` ran each of these modules on its own in `<clone>`, and each exited 0: `tests/lib/test_machine_paths.py` with `tests/skills/test_pr_body.py` (255 passed), `tests/skills/test_agentic.py`, `tests/skills/test_chain_check.py`, `tests/behaviour/test_the_inspector_inspects.py`, `tests/hooks/test_ask_under_automation.py`, `tests/skills/test_run_path.py`, `tests/lib/test_closing.py`, `tests/lib/test_screenshots.py` and `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py` (executed). `bin/agentic pr-body <this item> --records` printed one `refused:` line, the missing prefix row of `frame/plan.md` *Judgments of the run*, and no machine-path line (executed).

What matched: the diff splits no module and removes, moves or narrows no case. `tests/skills/test_pr_body.py` gains one import and one class and loses no line, so the change touches no seam a break is owed on (read, `git diff 5f6a980a7..d321c5a6b`).

What matched: `skills/agent-contract/SKILL.md` rule 6 now has an agent write the repository's path as `<root>` in a command a record quotes as typed or as it ran. It says that `agentic pr-body` refuses the home directory and a worktree's path and reads no other path. That answers the `gaps.md` row which names the proofer (read, `skills/agent-contract/SKILL.md:69-76`).

## Nits

| What differs | Location |
|---|---|
| The fragment says the forms "read the text of each file under the work item's directory". The correction row on *Scope* item 2 states that a symbolic link and a file that is not UTF-8 text are not read. | `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/changelog.md:3` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite over the whole tree, the repository-wide lint and the format check, which the hand-over labels `unverified` | `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/gaps.md:7` | the orchestrator, in the broad gate |
| The Linux and Windows spellings of the home directory and of git's worktree listing, on real runners | `agentory/threads/1797112442-a-record-written-after-the-gate-can-carry-a-machine-path/gaps.md:8` | the orchestrator, reading the pull request's checks through `agentic pr-wait` |

## Probes

| Command | Result |
|---|---|
| `PYTHONPATH=tests:tests/skills .venv/bin/python -m pytest -p no:xdist -p no:cacheprovider -s -q <scratch>/test_tmp_left_edge.py`, from `<clone>` | 3 passed. `named_in` with the worktree `/app` named `src/app/page.tsx` and `packages/web/app/x.py`, and with `/repo` named `https://github.com/o/repo/pull/1`. `PR.main` under `--records` with the worktrees `[["/app"]]` exited 1 at `inspection.md:3` on a line naming `src/app/page.tsx` (finding 1) |
| `uv run --no-project -q --python <v> python -c "import ntpath; print(ntpath.isabs('/Users/x/home'))"` for `<v>` 3.12, 3.13 and 3.14 | `True`, `False`, `False` (finding 2) |
| `bin/agentic mutate skills/code-review/scripts/pr_body.py --replace '    named, notes = MACHINE.readings(root)' '    named, notes = MACHINE.readings(OPTIN.repo_root(os.path.abspath(item)))' --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k Test__leaks"` | `SURVIVED`, 22 passed (finding 3) |
| `bin/agentic red --from 5f6a980a7 --tests "bin/test tests/skills/test_pr_body.py -q -p no:xdist -k Test__leaks" skills/code-review/scripts/pr_body.py lib/machine_paths.py` | `red`: 21 failed and 1 passed at the base, exit 0 at HEAD |
| `git worktree list --porcelain` in a repository under `<scratch>/qp/` whose directory name holds Hangul and a space | the path printed unquoted, so `worktrees` reads such a path as git stores it |
| `bin/agentic layout --pairs`, and `bin/agentic layout --check` | no pair names a case the diff adds; the check exited 0 |
