# Closing memo: 1797918241-a-runs-reading-holds-the-orchestrator

## Not verified

```aicd
unverified: 1
item: #2118 Done when 2, which a later act applies first: each work item's orchestrator block of the run set against the table of #2115
answerer: a later act, phase 1: the reading step of docs/releasing/release-checklist.md *The release pull request*, taken by the orchestrator of the release, which comments on #2118
state: closed
closure: settle, a measurement no record asks for: it would have compared a run started from a cleared session with the table of #2115 as context; the lowest context at a first spawn posted since is 183,989 (#2178), so no such run is on record, and no open issue or rule waits on it
```

```aicd
unverified: 2
item: the full suite, the repository-wide lint and the typecheck (contract rule 2)
answerer: the broad run
state: closed
closure: ran `gh run view 50999877519 --exit-status` at `a2bc15357`: the dispatched run 50999877519 of test.yml at the pushed HEAD, whose lint, pytest legs and broad gate job all passed
```

```aicd
unverified: 3
item: the phase's cases on Windows and Ubuntu, which the build's macOS machine lacks
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: ran `gh run view 50999877519 --exit-status` at `a2bc15357`: the dispatched run 50999877519 of test.yml at the pushed HEAD, whose Windows and Ubuntu pytest legs passed
```

```aicd
unverified: 4
item: S9, S10 and S12 of frame/design.md on the real path, and Q1 of frame/questions.md: the first spawn of a session prints H1 with a number, the second prints none, both agents start, and whether the line reached the session and the person
answerer: before the preflight: the orchestrator, skills/implement/before-the-preflight.md *Orchestrator: the runs on the real path*; phase 2's record gives the steps
state: closed
closure: ran `claude -p --plugin-dir '<branch worktree>' --settings '{"enabledPlugins":{"agentic@agenticseal":false}}'` at `82dd7547f`: the orchestrator ran three headless sessions from a scratch repository holding a records root, with the branch's tree as the only agentic plugin (the installed one disabled by --settings); a hook that captured the Agent payload showed it holds transcript_path, naming the session's transcript. In the session that made three calls before its first spawn, the first PreToolUse:Agent printed H1 with 36,965 tokens, the transcript holds it as hook_success, hook_system_message and hook_additional_context, the session quoted the line it received, the second spawn printed nothing, both proofer spawns ran and returned, and the session's mark was written. In a session whose first spawn was its first model call, the hook made the mark and printed nothing, since the transcript then held no model call the hook could read, as S11 and S14 state
```

```aicd
unverified: 5
item: phase 2's cases on Windows and Ubuntu, which the build's macOS machine lacks
answerer: the pull request checks, `.github/workflows/test.yml`
state: closed
closure: ran `gh run view 50999877519 --exit-status` at `a2bc15357`: the dispatched run 50999877519 of test.yml at the pushed HEAD, whose Windows and Ubuntu pytest legs passed
```

## Not done

nothing
