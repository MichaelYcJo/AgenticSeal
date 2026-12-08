# Review round 1: 1796769425-a-late-question-holds-no-agentic-run

```iadd
target: e5b2402bd against origin/release/next
```

This round reads phases 1 and 2, built through `f99bb8917` and in `4a6d3bd9e`, with the fold `2a7244c5a` between them. Phase 3 stands unbuilt because it waits on #1875's rule in the release branch, so its *Scope* items 11 and 13 and the S15 and S17 rows are not read here. This is the first round, so no fact is carried from an earlier record; every verdict below is this round's own.

## Findings

### 1. No case holds S1 where the records root stands under the common git directory

```iadd
severity: must
kind: promise not shown
location: `tests/hooks/test_ask_under_automation.py:508-523`, `tests/hooks/test_spawn_marks_orchestrator.py:51-55`
evidence: executed `grep -n -e '".git"' -e "common" tests/hooks/test_ask_under_automation.py tests/hooks/test_spawn_marks_orchestrator.py`, and the probe `test_tmp_s1_with_the_root_under_the_common_git_directory` of `## Probes`; read `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:67`
```

Why it matters: the paragraph above the acceptance table of `frame/design.md` says "S1 holds where the records root is in the tree and where it is under the common git directory", and the S1 row asks for a case that runs both hooks' commands. Every fixture of the session's reading builds the root in the tree. `orchestrated` at `tests/hooks/test_ask_under_automation.py:508-523` calls `mark_root(repo / "agentory")` and writes the declaration under `linked / "agentory"`. `opted_in` at `tests/hooks/test_spawn_marks_orchestrator.py:51-55` does the same. The grep printed no fixture that puts a root under `.git/agentory`, only the marks' directory and one object path. Local mode takes a different path through both hooks. `optin.home_at` falls through to `<git-common-dir>/agentory/` in `hooks/spawn-marks-orchestrator.py:83`, and `lib/routing.py#declarations` in `lib/worktree_runs.py:95` reads every worktree's items from that one shared root, keeping each by its branch. The probe ran both commands with the root under `.git/agentory` and the call was refused, naming the item, its branch and the linked worktree. So the code keeps the promise today, and no case would turn red if a later edit read only `<top>/agentory`.

```python
    def test_refuses_the_marked_session_where_the_root_is_under_the_common_git_directory(
        self, tmp_path
    ):
        """S1, local mode: the records root stands under the clone's common
        git directory, so the `Agent` hook finds it there and marks the
        session, and the other worktree's work item is read from that one
        root by the branch its worktree has checked out."""
        repo = git_repo(tmp_path / "repo")
        linked = tmp_path / "linked"
        git(repo, "worktree", "add", "-q", "-b", BRANCH, str(linked))
        path = declare_automation(repo / ".git" / "agentory", "yes", BRANCH, ITEM)
        with open(path, "a", encoding="utf-8") as f:
            f.write("\n" + ANSWERED + "\n")
        assert not (repo / "agentory").exists()
        marked(repo)
        reason = refused(run(asked_by(SESSION, repo, question("Which scope?"))))
        assert ITEM + " on branch " + BRANCH + " in " in reason, reason
        assert os.path.normpath(str(linked)) in reason, reason
```

The case goes in `Test__others` of `tests/hooks/test_ask_under_automation.py`. `marked` asserts only that the `Agent` hook printed nothing. So the fix pass may also add a spawn case to `tests/hooks/test_spawn_marks_orchestrator.py` that asserts `marks(repo) == [SESSION]` with the root under `.git/agentory`. Each case is shown red as contract rule 15 states, for example against a `hooks/spawn-marks-orchestrator.py` whose root test reads only `os.path.isdir(os.path.join(top, "agentory"))`.

```iadd
verdict: fixed 896723787
answer: Added the proofer's case `Test__others::test_refuses_the_marked_session_where_the_root_is_under_the_common_git_directory` after reading it against the frame and the code (it runs both hooks' commands, the root only under `.git/agentory`, and asserts the refusal names the item, its branch and the linked worktree), and a spawn case `test_a_spawn_marks_where_the_root_is_under_the_common_git_directory` asserting `marks(repo) == [SESSION]` there, because `marked` in the first asserts only that the `Agent` hook printed nothing. Both seen red by `agentic mutate hooks/spawn-marks-orchestrator.py` replacing `optin.home_at(top)` with a test of `<top>/agentory` alone, run once over both cases with `-k common_git_directory`: 2 failed, the spawn case at `marks(repo) == [SESSION]` and the refusal case at `refused` on the empty output, each on the guard it names. Nothing of the code changed, as the finding says.
```

### 2. The worktree's refusal still tells the session a call answers for no other worktree's work item

```iadd
severity: should
kind: unforeseen defect
location: `hooks/ask-under-automation.py:284-285`, `tests/hooks/test_ask_under_automation.py:165-168`, `tests/hooks/test_ask_under_automation.py:14-16`
evidence: executed `git grep -n -F "for no other worktree's" -- . ':!agentory/threads'`; read `hooks/ask-under-automation.py:352-377`, `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:123`, `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md:48`
```

Why it matters: `_reason` prints its worktree-only text wherever the session's reading gives no work item. That text says "A call answers for the work item whose branch is checked out in the worktree it is made from, and for no other worktree's." Since phase 1 that is false as a statement of the hook. A session that has spawned one of the plugin's agents is refused, by `_others` at `hooks/ask-under-automation.py:352-377`, for a work item of another worktree whose `routing.md` the orchestrator answered. The session reads the refusal at the step it is refused, and acts on it. An orchestrator told this rule may move its question to a worktree that holds no work item. If it is marked, it is refused there a second time, for the work item the first refusal told it did not count.

The phase 1 record says the build kept this text so that the cases pinned to it stand unchanged. Contract rule 19 has the change correct, in the same commit, every case that states the old fact, so a pin is changed with the fact and not kept for its own sake. The frame's `## Removes`, at `frame/design.md:123`, says "The sentences and cases that say a call answers for no other worktree are changed in place by *Scope* items 6 and 7". The pinned case at `tests/hooks/test_ask_under_automation.py:165-168` and the hook's text show they were not. The `left to the build` row at `frame/plan.md:48` gives the round this place, beyond those *Scope* item 7 names.

The `git grep` printed the hook's line and the case's line, and nothing else outside the work item's records. The search is a sample on the sentence's words, so a statement of the same fact in other words escapes it. One such statement came from reading: the module docstring of the cases, at `tests/hooks/test_ask_under_automation.py:14-16`, sends the reader to `Test_own_declarations` alone for which work items a call answers for. The fix covers all three.

```python
# hooks/ask-under-automation.py, in `_reason`, the `else` branch's `held`
        held = [
            "Work items whose `Automation` row does not read `no`: "
            + "; ".join(name + " on branch " + branch for name, branch in items)
            + ". A call answers for the work item whose branch is checked out in "
            "the worktree it is made from, and, for a session that has spawned "
            "one of the plugin's agents, for a work item of another worktree of "
            "this clone whose `routing.md` the orchestrator answered. A work "
            "item whose `inspection.md` is cleared at HEAD is not read here, "
            "since its run has ended. Where a run ended without such an "
            "inspection, checking out another branch in that worktree ends this "
            "refusal, and that work item's records take nothing from this call."
        ]
```

```python
# tests/hooks/test_ask_under_automation.py, in
# `test_refuses_a_question_under_automation_yes_with_the_rule`
        opened = (
            "A call answers for the work item whose branch is checked out in "
            "the worktree it is made from, and, for a session that has spawned "
            "one of the plugin's agents, for a work item of another worktree of "
            "this clone whose `routing.md` the orchestrator answered."
        )
```

```text
tests/hooks/test_ask_under_automation.py, module docstring, the sentence at lines 14-16:
Which work items a call answers for is `tests/lib/test_routing.py`'s
`Test_own_declarations` for the worktree a call is made from, and
`tests/lib/test_worktree_runs.py` for the other worktrees of the clone, and
the registration is held by `tests/behaviour/test_chain_hooks_hardening.py`.
```

```iadd
verdict: fixed 896723787
answer: Fixed in the three places the finding names, read first against `## Removes`: `_reason` now says a call answers for the checked-out work item and, for a session that has spawned one of the plugin's agents, for a work item of another worktree whose `routing.md` the orchestrator answered; the pin `opened` in `test_refuses_a_question_under_automation_yes_with_the_rule` states the same and is seen red by `agentic mutate` putting the old sentence back (1 failed at `assert opened in reason`); the module docstring of the cases sends the reader to `tests/lib/test_worktree_runs.py` for the other worktrees. Also corrected where touched, as the record asks: the docstring of `test_reads_nothing_where_git_cannot_list_the_worktrees` now says git still lists the removed worktree as prunable and the reading skips it, with the case of git listing none left to `tests/lib/test_worktree_runs.py`, and the hook's docstring now states the `rev-parse --show-toplevel` and `--git-common-dir` the session's reading starts on every call and the `git worktree list` it adds for a marked session. `git grep -n -F "for no other worktree's" -- . ':!agentory/threads'` printed nothing after the last fix commit. The changelog fragment states the refusal text (location also `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/changelog.md`). A sentence of `trail/phases/phase-1.md` is false of HEAD and stays as it reads, as the fix-pass rule has it: its bullet that the session's refusal has its own head "where the worktree's reading's text stays as it was, so the cases pinned to that text stand unchanged"; HEAD changes that text and the pin.
location: `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/changelog.md`
```

### 3. The rule change for the settle says a doubled answer line is named in a refusal, and the hook names none

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/design.md:114`
evidence: executed `git grep -n -F "names such a line" -- .`; read `lib/routing.py:146-165`, `lib/worktree_runs.py:104-107`, `tests/lib/test_worktree_runs.py:93-100`
```

Why it matters: the third operation of `## Rule changes` is the text the settle writes into `docs/running/what-a-script-gates.md` *The checks*. Its `to` says the hook "reads a `routing.md` that holds the orchestrator's answer line twice, or in another spelling, as one the orchestrator did not answer, and names such a line in a refusal it makes for another work item". "Such a line" takes in the doubled line. The code names no doubled line. `orchestrator_lines` at `lib/routing.py:146-165` counts each line that `ANSWERED` matches whole in `exact`. It puts in `near` only a line that opens with `Answered`, holds `orchestrator` and is not that line. `other_runs` at `lib/worktree_runs.py:104-107` adds only `near` to `unread`. The docstring of `tests/lib/test_worktree_runs.py:93-100` says so: a doubled line is named nothing as unread. S4 and `changelog.md` state what the code does. The `git grep` printed this one line of the frame. It is a sample on the phrase's words, and no other statement of the doubled line being named was found by reading S4, H2, `changelog.md`, the README entries and `CONTRIBUTING.md`. The settle copies the sentence into the policy root. A reader of that policy who wrote the line twice then waits for a refusal that names it, and none comes.

```text
  to: reads no work item of another worktree where the payload holds no `session_id`, where the mark cannot be read, where git does not list the worktrees, or for a listed worktree that cannot be read; reads a `routing.md` that holds the orchestrator's answer line twice, or in another spelling, as one the orchestrator did not answer, and names a line in another spelling, one that opens with `Answered`, holds `orchestrator` in any case and is not that line, in a refusal it makes for another work item; names a question holding the marker with its case changed as not read and refuses the call; reads no other spelling
```

```iadd
verdict: fixed 5316de896
answer: Answered by the fold `5316de896`, not by the finding's paste: its third `to` of `## Rule changes` names a line in another spelling, one that opens with `Answered`, holds `orchestrator` in any case and is not the answer line, in a refusal made for another work item, and says nothing of a line written twice, which is how `lib/routing.py#orchestrator_lines` and `lib/worktree_runs.py` behave (a doubled line is read as no answer and named nowhere). The paste would have named the same set without the narrowing to that `routing.md`. The fold also gave the plan template's cell a `left to the build` row. No code changed for this finding. Account of the read: at HEAD 0bb11c482, `bin/agentic range agentory/threads/1796769425-a-late-question-holds-no-agentic-run --from e5b2402bd --out <scratch>/range.txt --fix-pass` printed `range: e5b2402bd53b1014503de8888314fdfcb6199e27..0bb11c482159903dd4824f468b889d999b9c8d6f` and the file is 535 lines; read lines 1 to 36, 87 to 135 and 508 to 535; not read lines 37 to 86 (the plan.md hunk of the fold) and 136 to 507 (the rest of the hook hunk and the hunks of the two test files), which are the verifying round's to read. The sample `git grep -n -F "for no other worktree's" -- . ':!agentory/threads'` printed nothing at HEAD. Narrow set at HEAD: `bin/test` over `tests/hooks`, `tests/lib/test_routing.py`, `test_session_mark.py`, `test_worktree_runs.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `test_every_entry_point_runs_at_the_floor.py`, `test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `test_every_tracked_file_meets_every_census.py`, `test_this_repository_passes_its_own_checks.py` and `tests/text`: 682 passed; `uvx ruff check .` and `uvx ruff format --check .` clean. The harness's own firing of the two entries stays the open row of `gaps.md` `## Not verified`. No mutant survived in this pass.
location: `agentory/threads/1796769425-a-late-question-holds-no-agentic-run/frame/plan.md`
```

## Confirmations

What matched: each handover word for word. H1 at `lib/session_mark.py:34-79`: one empty file named for a `session_id` that `NAMEABLE` reads whole, under `<common>/agentic-session-marks/`. Its one writer is `mark` and its one reader is `marked`, called from `hooks/spawn-marks-orchestrator.py:85` and `hooks/ask-under-automation.py:366`. H2 at `lib/routing.py:143`: `ANSWERED` read with `fullmatch` over the lines `shown` gives, `\S+` for the date, counted once. H3 at `hooks/hooks.json`: the second `PreToolUse` entry, `matcher` `Agent`, in the three-part ` || ` shape. H4: the files stand at the paths *Scope* items 1 to 3 name. All read.

What matched: the `chosen` rows the two phases build. A1 is the spawn mark. A9 counts only an orchestrator-answered item (`lib/worktree_runs.py:104-107`). A11 is the early return at `hooks/ask-under-automation.py:368-372`, reached only where the own item reads `no` and has not ended. A12: nothing prunes a mark. A14 is the `Agent` matcher. A16 and A18 are in the new paragraph of *Under agentic* (`skills/implement/orchestration.md:847-868`). A20 is the one statement above the first `##` of `skills/code-review/orchestration.md:16-21`. All read.

What matched: S2 to S12 each have a case, and the cases ran green: 316 passed over the twelve modules of `## Probes`, executed. S7, S3 with two sessions' identifiers, and the near line named for a second work item in S4 were read against the code paths they reach. The G2 case at `tests/hooks/test_ask_under_automation.py:210` is unchanged and green.

What matched: the gaps the build filled. Phase 1's matcher in `tests/hooks/test_core_start.py#command` and `#start`, and the `(event, matcher)` pairs of `tests/behaviour/test_chain_hooks_hardening.py`, are now *Scope* item 6 after the fold `2a7244c5a`. Phase 2's wording of the `templates/records/sdd-plan.md` cell names the new kind of row by the paragraph's lead. No reader breaks on it, since `agentic pr-body` reads only the prefix row of *Judgments of the run*. All read.

What matched: the two sentences phase 2 named as possibly in tension. `skills/verify/orchestration.md:167` "the orchestrator puts it to the person" names no channel. The new paragraph lists that architecture question among what only a person can give. It has the orchestrator name it in its report and put no question while another work item of the request runs. The verify sentence holds under that reading, and the hook refuses the question that reading forbids. `skills/code-review/orchestration.md:719` "or relays one to a person" is answered by the statement at lines 16-21, which says a finding relayed to a person is a line of the report and no question. Read; neither contradicts the new text.

What matched: the phase records' claims about a removed worktree and the inspection reader. A listed worktree whose directory is gone is skipped (`tests/lib/test_worktree_runs.py:102-117`, and the probe of `## Probes`, which shows git still lists it). An inspection reader that is absent keeps the item (`tests/hooks/test_ask_under_automation.py:637-652`). Executed and read.

The commit `123681938` ("fix: lint") carries no `IADD-Routing` trailer and the body `x`, as the crafter said. `docs/checks/the-routing-check.md` *At the pull request* judges no commit that has no such trailer, so the commit trips no check. A squash merge also leaves no trace of it in the base. Read; no finding.

Two of the build's texts say more than they pin, and neither is a finding. The case `test_reads_nothing_where_git_cannot_list_the_worktrees` at `tests/hooks/test_ask_under_automation.py:690-699` says in its docstring that "git prunes its entry: git lists no run". The probe shows git still lists the removed worktree as `prunable`, so the case holds the S12 member "a listed worktree's directory is gone", not "git does not list the worktrees". That member is held only at the library level, by `tests/lib/test_worktree_runs.py:120-123`. The hook's docstring at `hooks/ask-under-automation.py:115-117` says it starts one `git rev-parse` per call, plus `home_at`'s. Since this change, `_others` also starts `optin.repo_root`'s `rev-parse --show-toplevel` on every call, and from a linked worktree `git_common_dir`'s `rev-parse --git-common-dir`, whether or not the session is marked. The *Cost* paragraph of `frame/plan.md` *Operational impact* omits that per-call cost too. `CONTRIBUTING.md` *What a change to a gate must carry* asks for no cost, so no reader of that paragraph acts differently.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The harness firing the `Agent` entry and writing the mark in a real session, and the same session's late call then refused | `gaps.md` `## Not verified`, first row | the orchestrator of the run that loads the release carrying this work |
| The new hooks and modules on Linux and Windows | `.github/workflows/test.yml` | the pull request's CI |
| The suite over the whole tree, the repository-wide lint and the typecheck: `unverified` | `agentory/config.json` `Broad gate` | the orchestrator, at the broad gate (contract rule 2) |
| Phase 3: *Scope* items 11 and 13, S15 and S17 | `frame/plan.md` *Phases*, row 3 | the round that reads phase 3, which the orchestrator spawns after it is built |

## Probes

| Command | Result |
|---|---|
| `bin/test` over `tests/hooks/test_ask_under_automation.py`, `tests/hooks/test_spawn_marks_orchestrator.py`, `tests/hooks/test_core_start.py`, `tests/lib/test_session_mark.py`, `tests/lib/test_worktree_runs.py`, `tests/lib/test_routing.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, `tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_a_cited_commit_outlives_the_squash.py`, `tests/behaviour/test_every_entry_point_runs_at_the_floor.py` with `-q`, in the worktree at `e5b2402bd` | exit 0, 316 passed |
| `test_tmp_round1.py::test_tmp_a_removed_worktree_is_still_listed`, run once from the round's scratch directory with the worktree's interpreter: a linked worktree made, its directory removed, then `git worktree list --porcelain` | git still printed the worktree's `worktree` and `branch refs/heads/feature/x` lines, followed by `prunable gitdir file points to non-existent location` |
| `test_tmp_round1.py::test_tmp_s1_with_the_root_under_the_common_git_directory`, the same run: a root marked under `.git/agentory`, none in the tree, the declaration of `feature/x` there with the answer line; both hooks' scripts run with payloads in the S1 shape and `CLAUDE_PLUGIN_ROOT` unset | the `Agent` hook printed nothing and wrote one mark named for the session; the `AskUserQuestion` hook printed a deny naming `1780000000-a-work-item on branch feature/x in` the linked worktree |
