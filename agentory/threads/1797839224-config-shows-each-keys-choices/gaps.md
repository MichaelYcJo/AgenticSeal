# Closing memo: 1797839224-config-shows-each-keys-choices

## Not verified

```aicd
unverified: 1
item: the full suite, the repository-wide lint and format, and the typecheck, over the tree this phase leaves
answerer: the broad run: the CI check named by the Test runner key on the pull request's head, which agentic pr-wait reads
state: closed
closure: settle, answered: the `broad gate` check of #2085 at `94f20ece7` passed, beside lint and the pytest legs on ubuntu-latest and windows-latest
```

```aicd
unverified: 2
item: Done when 1: /agentic:config run in a headless claude -p session in a scratch repository whose config.json holds two keys, read for every row of Each key's choices and the two keys' current values
answerer: not kept: the table form held this row closed and kept no answerer for it
state: closed
closure: ran `claude -p /agentic:config --model sonnet --plugin-dir . --settings '<scratch>/settings.json' --output-format stream-json --verbose --max-turns 12` at `2f0298a5d`: a headless claude -p session on sonnet, with this worktree as the plugin and the installed agentic disabled, ran /agentic:config in a scratch repository whose config.json held the two language keys; it printed all sixteen keys with each current value or not carried, the values each takes and each default, Test runner with local as its default and a check name as its other value
```

## Not done

nothing
