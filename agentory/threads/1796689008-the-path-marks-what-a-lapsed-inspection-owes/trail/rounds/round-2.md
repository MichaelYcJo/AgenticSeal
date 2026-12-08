# Review round 2: 1796689008-the-path-marks-what-a-lapsed-inspection-owes

```iadd
target: d49be67ca, fixes c6b1f4274..d49be67ca
```

This is a verifying round. Its range is the fold `ec91c5a18`, the fix pass's code `3b7213593`, the memo and changelog commit `46dddc4a5` and the close blocks of `d49be67ca`. The range holds no merge, and the repository declares no `agentory/parity.json`. The orchestrator's prompt, the commit messages, the close blocks, `gaps.md` and the new case's docstring were read as claims.

Carried from round 1 as coordinates, and not re-established: where the reading of a lapse lives (`run_path.py#_lapsed`, `chain_check.py#follows_inspection`, `lib/merged_base.py#second_parent`), and that the body's path section reaches none of it. Round 1's probes of A4 and S8 were not carried. They were written again from its `## Probes` row and run at the target, with the fixture that now checks out the work item's branch.

The orchestrator's prompt says that `chain_check.py --worktree` names a verifying round owed for round 1's findings 2 and 4. The check names no such round. It refuses the two closes, because the commit each names touches no path its finding's `location:` line names, and that is finding 2 below.

## Findings

### 1. Where a tag shares the work item's branch name, the drawing reads its own branch as another branch and says on stderr that `heads/<name>` is checked out

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/run_path.py:987`, `lib/routing.py:302-314`, `tests/lib/test_routing.py:522`
evidence: executed `bin/test tests/skills/test_tmp_round2.py::Test_tmp_round2 -q -s -p no:xdist` in the round's scratch clone at the target; executed `git rev-parse --abbrev-ref HEAD` and `git rev-parse --symbolic-full-name HEAD` in a scratch repository on a branch `feat/x` with a tag `feat/x`; executed `git grep -n current_branch -- . ':!agentory'` and `git grep -n -e abbrev-ref -e 'branch --show-current' -e symbolic-ref -- skills lib hooks bin` at the target; read `lib/routing.py:392-442`, `skills/code-review/scripts/run_path.py:976-1012`, `skills/code-review/scripts/run_path.py:1290-1305`
regression: round-1
```

Why it matters: the unit is `_on_own_branch` (`run_path.py:976-993`), which `3b7213593` added. H1 says the lapse is read "where the branch checked out there is the one the `Branch` row of the work item's `routing.md` names". A17's `chosen` cell says the guard costs neither the hook nor `agentic path` without an argument a drawing they make today, because both read a work item only on the branch its `Branch` row names. The fix reads the checked-out branch through `lib/routing.py#current_branch`, which runs `git rev-parse --abbrev-ref HEAD`. The hook and `item_of` (`run_path.py:1301`) read it through `own_declarations`, which runs `git rev-parse --symbolic-full-name HEAD` and strips `refs/heads/` (`lib/routing.py:423-442`). The defect comes from that difference: git abbreviates a ref to its shortest unambiguous name, so where a tag shares the branch's name, `--abbrev-ref` prints `heads/<name>`.

The probe built the S1 state on the work item's branch `feat/the-work`, added a tag `feat/the-work`, and committed two files after the verdict. `current_branch` gave `'heads/feat/the-work'`. The drawing ended at `inspection 1` with no step marked. Its one note said "the branch checked out is `heads/feat/the-work`, not `feat/the-work`, which `routing.md` names". That sentence is false, and the lapse that stands is not drawn. The control, the same state with no tag, drew `round 2 now`, `gate 2` and `inspection 2`. In the scratch repository, `--abbrev-ref` printed `heads/feat/x`, and `--symbolic-full-name` printed `refs/heads/feat/x`. So `agentic path` with no argument selects the work item, and then says it stands on another branch. The trigger is narrow, since it needs a tag that shares the branch's name. But in that state the command tells a person something wrong about the checkout.

The class is every reader of the checked-out branch's name through `--abbrev-ref`. The two `git grep` runs listed one such reader, `lib/routing.py#current_branch`. They also listed its callers: `run_path.py:987`, `chain_check.py:2195`, `checks_release.py:281` and `broad_gate.py:300`. The three older callers predate this work, and each reads the branch only where `GITHUB_HEAD_REF` is unset. `gate_base.py:234` reads an upstream ref and not the branch checked out, so it is outside the class. The fix below repairs the reader once, so it reaches every caller. If the fix pass repairs `_on_own_branch` alone, the three older callers stay in the class, and the pass owes them a row of `gaps.md` `## Not done`.

The replaced lines handle four inputs, and the snippet keeps each one:

- A branch checked out gives its name.
- A detached HEAD prints `HEAD`, which does not open with `refs/heads/`, so it gives `""`.
- A git that does not start or does not finish raises `gitcmd.Failed`, which gives `""`.
- A non-zero exit, such as an unborn branch, gives `""`. Both forms exit 128 on an unborn branch, executed in the scratch repository.

`BRANCH_REF` is defined at module level in `lib/routing.py`, so the name resolves when the function is called. The snippet assumes git prints the full ref with `/` on every platform, and it assumes nothing else at the OS boundary.

```python
def current_branch(cwd):
    """The checked-out branch, or "" when detached, unreadable or where git
    did not answer.

    The name is read off the full ref `refs/heads/<name>`, as
    `own_declarations` reads it: `--abbrev-ref` prints `heads/<name>` where
    a tag or another ref shares the branch's name. A detached HEAD matches
    no declaration. That is the correct direction: nothing on a detached
    HEAD is the work item a branch was declared for.
    """
    try:
        out = gitcmd.git(cwd or ".", "rev-parse", "--symbolic-full-name", "HEAD")
    except gitcmd.Failed:
        return ""
    name = out.stdout.strip() if out.returncode == 0 else ""
    return name[len(BRANCH_REF) :] if name.startswith(BRANCH_REF) else ""


# tests/lib/test_routing.py, in Test_current_branch:
    def test_accepts_the_branch_where_a_tag_shares_its_name(self, tmp_path):
        repo = git_repo(tmp_path / "repo")
        git(repo, "checkout", "-q", "-b", "feature/x")
        git(repo, "tag", "feature/x")
        assert routing.current_branch(str(repo)) == "feature/x"
```

```iadd
verdict: fixed ccffe38aa
answer: `_on_own_branch` now reads the branch as `lib/routing.py#own_declarations` reads it for the hook: `git rev-parse --symbolic-full-name HEAD` with `refs/heads/` taken off. `lib/routing.py#current_branch` and its three callers older than this work (`chain_check.py`, `checks_release.py`, `broad_gate.py`) are left as they are, as the orchestrator's last row of `frame/plan.md` *Judgments of the run* decides, and `gaps.md` `## Not done` names them. The replaced lines' four inputs are kept: a branch gives its name, a detached HEAD gives none and the drawing says "HEAD names no branch" (member `detached` of the S11 case), a git that does not start gives the sentence of `Failed`, and a non-zero exit gives none. The new case `test_accepts_the_work_items_branch_where_a_tag_shares_its_name` was seen red with `ROUTING.current_branch(top)` in place of the new reading, and the three members of the S11 case stay green. One mutant survived, the `startswith(refs/heads/)` test set true. It is equivalent: `--symbolic-full-name HEAD` prints `refs/heads/<name>` or `HEAD`, and `HEAD` is shorter than the prefix, so the slice of it is empty either way. The `evidence:` search `git grep -n current_branch -- . ':!agentory'` still prints the older callers and `lib/routing.py`, which stand for the reason above.
```

### 2. Round 1's close blocks of findings 2 and 4 name `46dddc4a5`, which the chain check refuses, since the frame sentences they fix changed in `ec91c5a18`

```iadd
severity: must
kind: acted-on record
location: `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/trail/rounds/round-1.md:54`, `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/trail/rounds/round-1.md:100`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline e8a519ff1 --root <the branch worktree> --worktree` with the installed plugin's copy and with the branch's copy, before this record was written; executed `git show --stat --format= ec91c5a18` and `git show --stat --format= 46dddc4a5`; read `skills/code-review/scripts/chain_check.py:130-131`, `skills/code-review/scripts/chain_check.py:1573-1602`
```

Why it matters: the `verdict:` line is a field the chain check reads. For each close, the check reads that the `fixed` commit touches a path its finding's `location:` names, or a path the close block's own `location:` names. Both copies of the check printed this notice for finding 2, and the same notice for finding 4:

> reads `verdict: fixed 46dddc4a5`, and `46dddc4a5` touches no path its `location:` names (`agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md`, `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/frame/design.md`): it changed `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/changelog.md`, `agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/gaps.md`. A fix that went elsewhere names that path on a `location:` line of its close block

A ready pull request fails on it (`chain_check.py:130-131`), and no verifying round answers it. Only a corrected close answers it. The frame sentences both findings name, S8, H1 and G8 of `frame/design.md` and its `## Rule changes`, changed in `ec91c5a18`, which touches `frame/design.md`. The orchestrator's prompt read the notice as a verifying round owed, which is the wrong act this field led its reader to. Both closes hold in substance (*Confirmations*). The fix names the commit that changed the located file. Each `answer:` line stays as it stands, since each already cites `ec91c5a18` for the frame and `gaps.md` for the memo.

```markdown
verdict: fixed ec91c5a18
```

The line above replaces the `verdict:` line of the close block under finding 2 (`round-1.md:54`) and under finding 4 (`round-1.md:100`), in a new commit, inside each close's `iadd` fence.

```iadd
verdict: fixed f6d9ae575
answer: The `verdict:` line of the close blocks under finding 2 and finding 4 of `trail/rounds/round-1.md` now reads `fixed ec91c5a18`, the commit that changed the frame sentences their `location:` lines name. Each `answer:` stays as it stood.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: A4's failure scenario at `frame/plan.md:22` now states the wrong allow. A merge of another branch gives that branch's tip, a lapse that branch brings is not read, and the pull request's check still reads it. Round 1's two A4 probes were written again with the fixture that checks out the work item's branch, and run at the target, executed. Both printed `second_parent == other's tip: True`, the last steps `['fix 1', 'gate 1', 'inspection 1']` and no note. That is the miss the sentence states. `lib/merged_base.py:16-19` states it the same way, read. `git grep -n -F -e 'reached through another merge' -e 'gives no base' -- .` printed only `frame/plan.md:73`, the phase record and round 1, executed. The row at `plan.md:73` is a dated judgment that names the departure the fold took, and the target does not contradict it.

```iadd
confirms: round-1#2
```
What holds: S8 (`frame/design.md:64`) and H1's **Not read** clause (`frame/design.md:73`) name the failures the build reads as not read. H1 and the third out-of-scope bullet (`frame/design.md:48`) say that a `rev-list` or `diff-tree` inside the reading that exits non-zero reads as no later commit. The module docstring now says "git does not start or does not finish, the reading raises" (`run_path.py:106-111`), read. Round 1's S8 probe, with `rev-list` returning None, ran at the target, executed. It printed the last steps `['fix 1', 'gate 1', 'inspection 1']` and no note, which is H1's "held". The `gaps.md` `## Not done` row states the same fact. `git grep -n -F 'git fails' -- .` printed only round 1, the phase record and the dated judgment at `plan.md:73`, executed. The close's `verdict:` line is finding 2 of this round.

```iadd
confirms: round-1#3
```
What holds: *Scope* item 5 (`frame/design.md:41`) matches the cases at the target, read. Its `cleared` members are followed by no commit but the closing records, and it holds S6, and its `undecided` member holds S7 (`tests/skills/test_run_path.py:758`). S1 has a case of its own (`tests/skills/test_run_path.py:773`). Both cases passed in the narrow set, executed.

```iadd
confirms: round-1#4
```
What holds: `## Rule changes` holds the third operation on the hook's row (`frame/design.md:88-92`), and G8 (`frame/design.md:28`) names both rows, read. Its `from` text occurs once in `docs/running/what-a-script-gates.md`, and so does each of the two others, executed: `git grep -c -F` of each at the target printed `1`. The `to` text states what the hook does. The hook loads `MERGED_BASE` inside its guard (`hooks/ask-under-automation.py:240`), and its docstring names the module's absence among the failures that keep a work item (`hooks/ask-under-automation.py:65`), read. `gaps.md` `## Not verified` row 3 names three operations over the two rows. The close's `verdict:` line is finding 2 of this round.

What matched: S11 and H1's branch condition hold in `_on_own_branch` and `_lapsed` (`run_path.py:976-1012`), apart from finding 1, read. A checkout of another branch, a HEAD that names no branch and a `routing.md` with no `Branch` row read each return a reason, and `flow` writes it as one `LAPSE_NOT_READ` note (`run_path.py:1092-1094`). Nothing raises out of the guard, which stands outside the `try`: `current_branch` turns `Failed` into `""`, `_text_of` turns an unreadable file into None, and `parse` is string work, read. The guard comes after `_checkout`, so "git does not read the work item" is still said first, as H1 lists it.

What matched: the new case `test_refuses_to_read_a_lapse_in_a_checkout_of_another_branch` (`tests/skills/test_run_path.py:865`) can fail, executed. With the guard's call in `_lapsed` replaced by `why = None` in the scratch clone, each of its three members failed on `assert names[-1] == "inspection 1"`, which drew `inspection 2`. The clone was restored and `git status --short` printed nothing. Its docstring also claims it was seen red against `c6b1f4274`. That claim was read and not re-run: `run_path.py` at `c6b1f4274` equals `3b7213593^`, since `ec91c5a18` changed only records, and the guard-removed code is that code apart from docstrings. The case covers what no other case of its group does, a checkout that is not the work item's own branch. *Scope* item 4 places the not-read reading in `run_path.py`, and the guard stands there.

What matched: the fixture repair holds, executed. `named_repo` (`tests/skills/test_run_path.py:146`) names `main` and checks out `BRANCH`. `tests/skills/test_run_path.py` passed with `GIT_CONFIG_GLOBAL` pointing at a file that sets `init.defaultBranch` to `trunk`. `tests/conftest.py:276-278` overwrites `GIT_CONFIG_COUNT`, so the environment form of that setting does not reach the cases, and a global config file does. The fix pass's own run with `master` was read and not re-run.

What matched: the narrow set of phase 1's *Verified by* cell passed in the round's scratch clone at the target: `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q` printed `396 passed`, and `bin/agentic layout --check` exited 0, executed. `uvx ruff check` and `uvx ruff format --check` over the two Python files the range changes passed, executed. That narrow lint is no stand-in for the broad gate. Round 1's S5 probe ran again in the same file and still raised `AssertionError` with `second_parent` returning None, executed.

What matched: the diff of `gaps.md` takes no `## Not verified` row out, read. Rows 2 and 3 were rewritten in place, and each added line carries its item. Row 2 no longer names "runs on the real path" on Ubuntu and Windows. `frame/plan.md` *Operational impact* names only the CI legs for those platforms, and the row's reader dispatches the same legs either way, so no finding. The `## Not done` bullet that asked the orchestrator to fold A4 left after the fold took it. That bullet is a pending act and not a `## Not verified` row, read. The changelog fragment states the branch condition as `3b7213593` builds it, read. `gaps.md` labels the broad gate `unverified` and names the orchestrator, which is honest, read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The Linux and Windows legs of the `test.yml` dispatch on the branch, run 47961149155 at `d49be67ca`, still in progress when this round was written | `gaps.md` `## Not verified`, row 2 | the orchestrator |
| The broad gate: the full suite, the repository-wide lint and the format check of `agentory/config.json`'s `Broad gate` key | `gaps.md` `## Not verified`, row 1 | the orchestrator, after the last round |
| The first application of the three operations of `## Rule changes` | `gaps.md` `## Not verified`, row 3 | the settling session, in the settle after the release |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_run_path.py tests/lib/test_merged_base.py tests/hooks/test_ask_under_automation.py tests/skills/test_pr_body.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_every_entry_point_runs_at_the_floor.py -q`, in the round's scratch clone at the target | exit 0, `396 passed in 41.43s` |
| `GIT_CONFIG_GLOBAL=<a scratch file setting init.defaultBranch to trunk> bin/test tests/skills/test_run_path.py -q` | exit 0, `150 passed` |
| `bin/test "tests/skills/test_run_path.py::Test_flow::test_refuses_to_read_a_lapse_in_a_checkout_of_another_branch" -q -p no:xdist`, with `why = _on_own_branch(item, top)` in `_lapsed` replaced by `why = None` through the `Edit` tool, then restored | exit 1, `3 failed`, each `AssertionError: assert 'inspection 2' == 'inspection 1'` |
| `bin/test tests/skills/test_tmp_round2.py::Test_tmp_round2 -q -s -p no:xdist`, the probe file under `tests/skills/`, its fixture the `repo` of `test_run_path.py` | exit 0, `2 passed`. `test_tmp_tag_named_as_the_branch`: `current_branch: 'heads/feat/the-work'`, steps ending `['round 1', 'fix 1', 'gate 1', 'inspection 1']`, one note saying "the branch checked out is `heads/feat/the-work`, not `feat/the-work`". `test_tmp_lapse_on_own_branch_still_read`: steps ending `['inspection 1', 'round 2 now', 'gate 2', 'inspection 2']`, notes `[]` |
| `bin/test tests/skills/test_tmp_round1.py -q -s -p no:xdist`, round 1's probe file with the `repo` fixture of `test_run_path.py` imported | exit 0, `126 passed`, the run also collecting the imported `Test_flow`. A4-other and A4-through: `second_parent == other's tip: True`, last steps `['fix 1', 'gate 1', 'inspection 1']`, notes `[]`. S8 with `rev-list` returning None: last steps `['fix 1', 'gate 1', 'inspection 1']`, notes `[]`. S5 with `second_parent` returning None: the case raised `AssertionError` |
| `git rev-parse --abbrev-ref HEAD`, `git rev-parse --symbolic-full-name HEAD`, in a scratch repository on branch `feat/x` with tag `feat/x`, then on an unborn branch and at a detached HEAD | `heads/feat/x` and `refs/heads/feat/x`; on the unborn branch both forms exit 128; detached, `--symbolic-full-name` prints `HEAD` |
| `python3 skills/code-review/scripts/chain_check.py --baseline e8a519ff1 --root <the branch worktree> --worktree`, the installed plugin's copy and the branch's | exit 0, the pull request's state unknown; the two refusals of finding 2, the gate record and the inspection file absent, the body not read |
| `bin/agentic layout --check`, the probe files moved out of the clone | exit 0, `178 files read, 0 refused, 74 declare no TARGET` |
