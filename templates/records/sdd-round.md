# Review round <N>: <work-item-id>

```aicd
target: 1a2b3c4 against main
```

## Findings

### 1. <what is wrong, as a symptom, in one line>

```aicd
severity: must
kind: unforeseen defect
location: `path:12`
evidence: read `path:12`
regression: round-1#1
recurs: round-1#1
```

Why it matters: <the grounds, each at its coordinate>

```<lang>
<the paste-ready fix: the artefact, not a description of it>
```

```aicd
verdict: fixed 1a2b3c4
answer: <the fix pass: what was done, why the finding does not hold, or where it went>
```

## Confirmations

```aicd
confirms: round-1#2
```
What holds: <what, at `path:line`, and how this round confirmed it>

What matched: <a question of stage 1 the round answered yes, and what the round ran or read for it, at `path:line`>

Cases that drive another program: <`none`, where the diff adds or changes no test file or test helper; a changed case whose window or process is not its own gets an item, read whole at the target, as `skills/code-review/when-a-case-acts.md` *The statement of a case* states; every test file or helper left without an item is named after `none in`, each with a few words on what the changed cases there drive>

One subject: `<the path the check's notice names>` <why the file the change grew past the guide still holds one subject, in one sentence>

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| <the command> | <what came back: what ran, never what was read> |
| <the command that ran a frame's "as today" of a failure, an interruption or a race; delete this row where the frame says none> | `at the base:` <what came back>, `at the target:` <what came back> |
