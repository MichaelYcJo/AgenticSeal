# Review round 2: 1797857752-command-output-is-read-short

```aicd
target: be115e811, fixes 80b526074..be115e811
```

In this record `<scratch>` is this round's scratch directory, and `<clone>`
is the round's clone of the branch at `be115e811`, made in that directory
with `git clone --no-local`. This is a verifying round. Its range holds
round 1's record (`3bfa47ef`), the orchestrator's rewrite of
`frame/design.md` *Scope* item 1 (`d593be67`), the fix pass `970265317`, the
orchestrator's rewrite of the frame's two "names the file whole" sentences
(`5e89ba25`) and the closes (`be115e811`). The range holds no merge of the
base.

Carried from round 1, as coordinates and no verdict: the places round 1's
findings named, and its scratch probe's method, written again here as a new
probe. `frame/plan.md`, `frame/questions.md`, `frame/grounding.md`, `gaps.md`,
`trail/phases/` and `docs/` are unchanged by the range
(`git -C <clone> diff --quiet 80b526074 be115e811 -- <those paths>`, exit 0),
so the round read them at round 1 and read the range's changes to
`frame/design.md` and `changelog.md` here. Every verdict below was reached
at `be115e811`.

The orchestrator asked the round to read the tree for any other sentence
that now tells a party to print less than its step acts on, or that spells
the headings listing another way. The searches are in the confirmations of
round-1#1 and round-1#4. They found none, and each is a sample under
contract rules 12 and 19.

The chain check's run over this record printed no notice at a line of
`frame/design.md` and no line for a `File length` key. This round leaves
nothing open. What comes due is the orchestrator's runs on the real path,
then its broad run, in the order `skills/implement/orchestration.md`
*Orchestrator: the order inside a ticket* gives them, and the inspector's
spawn after them.

## Findings

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the rule's opening at `skills/agent-contract/SKILL.md:411-414` now
names the two forms and says that each names what the step reads, and it
licenses no other cut. The bullet ends "A step that names a file and no
section, or a heading that is not found, reads the file whole"
(`:427-429`). `frame/design.md:23-24` and the *Section* row at
`frame/design.md:93` say the same since `5e89ba25` (read). Finding 1's
search, run again with the wider pattern
`git -C <clone> grep -n -i -E "print less|prints less|read less|reads less|acts on less|less than (a|the|its) (command|step)|names (a|the) file whole" -- agents skills docs templates tests CONTRIBUTING.md README.md lib hooks` and over the work item's frame,
`changelog.md` and `gaps.md`, printed no sentence that licenses a cut. It
printed the frame's own descriptions of a short form at `frame/design.md:50`
and `:81` and `frame/plan.md:11` and `:44`, and
`skills/code-review/merge-of-the-base.md:86`, which is about a run's scope
(executed). A second search over the shipped texts for a cut by line count or
a short listing,
`git -C <clone> grep -n -E "\| *(head|tail)|tail -[0-9n]|head -[0-9n]|cut -c|--tb=|--stat|--name-only|grep -l|grep -c|first [0-9]+ lines|last [0-9]+ lines|only the (first|last)" -- agents 'skills/*.md' docs/running docs/forms docs/checks docs/layout templates CONTRIBUTING.md`,
printed rule 24's own forms, rule 1's refused `cmd | tail`, the inspector's
`--name-only` logs, which list the paths its step acts on, and
`skills/verify/SKILL.md:443`, *Capture once, filter locally*. That last one
reads a test run's summary and its `FAILED` lines, which is what its step
acts on, and the frame's *Out* leaves it as it stands (executed). The fix
replaces no mechanism and is no race, and the finding holds no `recurs:`
line.

```aicd
confirms: round-1#2
```
What holds: `skills/agent-contract/SKILL.md:426-427` reads "A search's context
lines (`-A`, `-B`, `-C`) are the search's own output and not a section read",
so a context search over code no longer becomes a read of each whole file.
`frame/design.md:22`, rewritten in `d593be67`, says the same and adds that a
file with no heading is never read whole for them (read). Finding 2's search,
run again in `<clone>`, printed the contract's line, the frame's line, the
measure's count at `frame/grounding.md:52` and the phase record's search
pattern at `trail/phases/phase-1.md:33`, and no other statement (executed).

```aicd
confirms: round-1#3
```
What holds: the rule's entry in `FACTS` at
`tests/text/test_the_agent_contract_holds_the_universal_rules.py:134` pins the
form for three `#` as a raw string, and the contract's line `:422` holds it
whole on one line (read). Round 1's break, run again in `<clone>`, changed
the form's end pattern to `/^#/p`. Three cases failed:
`test_each_section_holds_its_rule[24]`,
`test_each_form_of_a_command_rule_stands_whole_on_one_line[24]` and
`test_deleting_a_pinned_phrase_is_caught` for that spelling (executed, row 1
of `## Probes`). This agrees with the fix pass's mutation claim in the close.
The docstring at lines 38 to 42 now holds for both section forms.

```aicd
confirms: round-1#4
```
What holds: the listing is `git grep -n -E '^#{2,6} ' <file>` at
`skills/agent-contract/SKILL.md:425`, at the case's entry `:135` and at
`changelog.md:3` (read). Run over the contract, it lists `284:## 22` and then
`382:## 23` with no line between them, so a section taken from it holds all
of rule 22. Run over `skills/verify/SKILL.md`, it lists each heading of the
levels two to four. Over the shipped markdown under `agents`, `skills`,
`templates` and `docs`, it prints no line that stands inside a fenced block
(executed, row 3 of `## Probes`). A break that wrote the old spelling back
into the contract failed three cases of the contract's case (executed, row 2
of `## Probes`). The search for any other spelling of the listing,
`git -C <clone> grep -n -E "grep[^|]*'\^#|grep[^|]*\"\^#|\^#\{|\^#'|\^#\"|heading(s)? listing|listing of (the|a) (file's )?headings" -- .`
outside this work item's `trail/`, printed the rule, the case and its
description, `changelog.md:3` and the frame's generic "a listing of the
file's headings" at `frame/design.md:22`. It also printed
`agentory/threads/1797839224-config-shows-each-keys-choices/frame/design.md:23`,
another work item's dated fact about a command it ran, and a row of
`agentory/threads/1797678595-orchestration-md-cut-by-step/inspection.md:20`.
Neither tells a party how to list headings (executed).

What matched: the fix diff touches one seam, the case's entry for rule 24
against the contract's body, and both breaks the round ran on it failed (rows
1 and 2 of `## Probes`). The fix diff adds no unit of logic.

What matched: the suite is still labelled honestly. `gaps.md:8` names the
broad run as the answerer of the full suite, the lint and the typecheck, and
the range does not change it (read).

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the two shell forms and the listing's `-E` pattern read the same under GNU `sed` and `git grep` on Linux and under Git for Windows. The round ran BSD `sed` and the machine's `git` alone, and no case runs any of them. | `skills/agent-contract/SKILL.md:421-425` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| Break 1: in `<clone>`, the end pattern of the form for three `#` at `skills/agent-contract/SKILL.md:422` changed to `/^#/p` through the `Edit` tool, then `bin/test tests/text/test_the_agent_contract_holds_the_universal_rules.py -q -p no:xdist --tb=line`, the edit restored after | exit 1: 3 failed, 39 passed; `test_each_section_holds_its_rule[24]`, `test_each_form_of_a_command_rule_stands_whole_on_one_line[24]` and the deletion case for that spelling failed |
| Break 2: in `<clone>`, the listing at `skills/agent-contract/SKILL.md:425` written back as `git grep -n '^#' <file>` through the `Edit` tool, then the same command, the edit restored after | exit 1: 3 failed, 39 passed; the same three cases failed, the deletion case for the listing's spelling |
| `sh <scratch>/test_tmp_listing.sh <clone>`, a `test_tmp_*` probe run once | A: around rule 22 the listing prints `284:## 22` and `382:## 23` and nothing between. B: over `skills/verify/SKILL.md` it lists the headings of levels two to four, its two `####` headings among them. C: 0 lines inside a fenced block of the shipped markdown are printed |
