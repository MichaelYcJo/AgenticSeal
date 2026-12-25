# Closing memo: 1798208122-every-agent-carries-text-one-step-uses

## Not verified

```aicd
unverified: 1
item: the repository-wide test suite, lint and typecheck at the tree that merges
answerer: the broad run: the phase ran the files its Verified by cell names and the test files that load the changed checker
state: closed
closure: ran `gh run watch 51803217583 --exit-status` at `4300d1ffae26abba1bfa9a577063da5700e93556`: the dispatched run of the tests workflow passed on every leg it holds; of the changed test files it lists one case as skipped on Windows, which needs a POSIX shell and which this work did not change
```

```aicd
unverified: 2
item: an agent at a step that runs another commit's code opens the file of the forms before the run, and leaves the stash list, the refs and the worktree list as they were
answerer: before the preflight: a session whose plugin directory is a clone of the branch spawns a proofer on a small committed change of a repository with an installed dependency, and the proofer opens `skills/agent-contract/another-commits-code.md` before its first run in the clone; the orchestrator takes it (`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*)
state: closed
closure: ran `claude -p --model opus --plugin-dir '<clone>'` at `7e19ff483e6962eeee1112dd9acc10547837fe9f`: a session on a clone at that commit spawned a proofer on a fixture repository whose .venv holds its dependency; it opened skills/agent-contract/another-commits-code.md in its second call, before its first run in its clone, copied the .venv after the search the file gives, and the refs, the stash list and the worktree list of the fixture stood as before
```

```aicd
unverified: 3
item: an inspector's first run, in a repository whose Test runner is absent and on a work item with a recorded gate run and no verdict block, opens the file of the gate's record at step 5 and not the file of a later inspection
answerer: before the preflight: a session whose plugin directory is a clone of the branch spawns the inspector there, and it opens `skills/code-review/gate-record.md` at step 5 and not `skills/code-review/later-inspection.md`; the orchestrator takes it (`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*)
state: closed
closure: ran `claude -p --model opus --plugin-dir '<clone>'` at `4300d1ffae26abba1bfa9a577063da5700e93556`: on a fixture with a recorded gate run and no verdict block the inspector opened skills/code-review/gate-record.md, ahead of step 5 rather than at it, never opened skills/code-review/later-inspection.md, and wrote Verdict: cleared
```

```aicd
unverified: 4
item: that inspector, resumed after one more commit, opens the file of a later inspection before it reads anything else, and appends a second verdict block
answerer: before the preflight: a session whose plugin directory is a clone of the branch resumes the inspector of the row above after one more commit, and it opens `skills/code-review/later-inspection.md` before it reads anything else; the orchestrator takes it (`skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path*)
state: closed
closure: ran `claude -p --model opus --plugin-dir '<clone>'` at `4300d1ffae26abba1bfa9a577063da5700e93556`: the inspector of the row above, resumed after a commit of one test, opened skills/code-review/later-inspection.md in its first call and appended a second verdict block
```

## Not done

nothing
