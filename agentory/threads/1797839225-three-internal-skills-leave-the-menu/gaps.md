# Closing memo: 1797839225-three-internal-skills-leave-the-menu

## Not verified

```aicd
unverified: 1
item: S1: a headless session with this worktree as the plugin lists agentic:config and none of agentic:writing-style, agentic:commit-pr-convention, agentic:verify among its slash commands
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: ran `claude -p ok --model haiku --plugin-dir . --settings '<scratch>/settings.json' --output-format stream-json --verbose --max-turns 1` at `378b4732b`: the session listed agentic:config and none of the three; the same run with the base tree as the plugin listed all three
```

```aicd
unverified: 2
item: S2: in the same kind of session, a Skill call on each of writing-style, commit-pr-convention and verify loads its body
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: ran `claude -p 'Call the Skill tool once each with skill agentic:writing-style, agentic:commit-pr-convention and agentic:verify' --model haiku --plugin-dir . --settings '<scratch>/settings.json' --output-format stream-json --verbose --max-turns 6` at `378b4732b`: three Skill calls each returned Launching skill, and the session printed each body heading
```

```aicd
unverified: 3
item: The full suite, the repository-wide lint and the typecheck over the tree at the last commit of phase 1
answerer: the broad run: the orchestrator reads the broad gate check of this work item's own pull request with agentic pr-wait, which agentory/config.json names in Test runner
state: closed
closure: settle, answered: the `broad gate` check of #2083 at `9f3017af5` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

## Not done

nothing
