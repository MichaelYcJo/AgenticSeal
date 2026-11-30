# Inspection: 1795946401-routing-for-a-persons-eye

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The broad run stands at HEAD, or at a commit only the work item's records follow | `trail/gate.md`, its `run: d21b9d92 against 03c98e14` line | `git log --ignore-submodules=none --no-merges --name-only d21b9d92..HEAD ^03c98e14`, and `git merge-base --is-ancestor d21b9d92 HEAD` | holds: `d21b9d92` is an ancestor of HEAD, and the one commit after it, `1b98ea54`, touches only `agentory/threads/1795946401-routing-for-a-persons-eye/trail/gate.md` (executed) |
| The pull request body is `pr.md` above the records' line and the records' text below it | the body file the orchestrator composed with `agentic pr-body` | `agentic pr-body agentory/threads/1795946401-routing-for-a-persons-eye --body <the body file> --check` | holds: exit 0, `matches` (executed) |
| `uv run --no-project tests/run_tests.py -q tests/text tests/behaviour` passed at the tree phase 1 commits | `trail/phases/phase-1.md`, *Verified by* | the same command, at HEAD `1b98ea54` | holds: exit 0, 894 passed, 10 skipped; the one warning names `skills/code-review/SKILL.md:262`, a file the diff does not touch (executed) |
| No other statement of the list of signals `direct` is weighed on stands outside the records, so rewriting the list in place leaves no stale copy | `trail/phases/phase-1.md`, *What this phase found*, first paragraph | `git grep -n -i -E 'four signals\|six signals\|weighed on\|takes `direct`' -- . ':!agentory/threads/'` at HEAD and at `03c98e14`, and `git grep` on "what it touches", "how a defect", "change's size" and "Under agentic" | holds: at the base the list stood only at `skills/implement/orchestration.md:457`; at HEAD "four signals" stands nowhere and the list stands only at `skills/implement/orchestration.md:457`; `skills/implement/routing-question.md:58`, `skills/implement/routing-question.md:82` and `docs/method/iadd.md:42` name `direct` or cite *Under agentic* and state no list. A sample by wording (contract rule 12) (executed) |
| Nothing is removed | `frame/design.md` *Removes*, `changelog.md` | read the diff of `skills/implement/orchestration.md`, `git diff --ignore-submodules=none 03c98e14...HEAD` | holds: the diff rewrites the list's opening sentence in place and adds one paragraph; the changelog names no removal (read) |
| The list's opening states the count in the sentence that opens the list it counts | `trail/phases/phase-1.md`, *No departure* | read `skills/implement/orchestration.md:457-464` at HEAD | holds: "six signals", and six items follow, separated by semicolons (read) |
| Phase 1 is `ac57bd1c` and delivers design *Scope* items 1 and 2 | `frame/plan.md` *Phases*, Status cell | `git show --stat ac57bd1c` | holds: it changes `skills/implement/orchestration.md` and adds `changelog.md`, `gaps.md` and `trail/phases/phase-1.md` (executed) |
| #1690 changes another section of `skills/implement/orchestration.md` | `frame/plan.md` *Overlap with the release* | `git diff 03c98e14 cf03588a -- skills/implement/orchestration.md`, hunk headers | holds: #1690's one hunk opens at line 350, in *What the answer writes*; this work's hunks open at lines 454 and 468, in *Under agentic* (executed) |
| The text cites no other product | the spawn prompt, its note on the issue | `git diff 03c98e14...HEAD \| grep -i -c owlery` | holds: 0 (executed) |

## The parties

| Party | Says | Agrees with | Disagrees with |
|---|---|---|---|
| the design | G1: the issue's first two grounds join the list in *Under agentic* as signals, and one paragraph after the list sends work whose done is a person's eye to `direct` with the person's look ending it, or to a work item with `Automation` `no` and no round for the taste, closing with small, specified and tested as the case for `straight to the PR`; nothing removed | the issue's three grounds and *Done when*; the diff at `skills/implement/orchestration.md:457-485`; `routing.md` *Why this way* | none |
| the build | the diff adds "who decides that the work is done, a test, a reviewer or a person's eye" and "what a wrong result costs, behaviour or data that a later run inherits, or a minute's redo" to the list, and the paragraph opening **Work whose done is a person's eye is not routed through review rounds.**; `trail/phases/phase-1.md` says the frame held and nothing departed | the design's *Scope* items 1 and 2; the issue: ground 1 is the new list item and the paragraph's `direct` with the person's look, ground 2 is the new list item and "redone in a minute", ground 3 is the paragraph's last sentence, and *Done when* is met because the paragraph sends taste to `direct` or to the person's look in the middle and leaves it to no round; the section stands under *Orchestrator: how the work is routed*, the heading the issue names | none |
| the last round | no round ran: `routing.md` reads `Review` `straight to the PR` | `routing.md` *Why this way*: the diff touches no gate, hook or check script, only `skills/implement/orchestration.md` and the work item's records, so the grounds describe the diff | none |
| the changelog | the list now holds who decides that the work is done and what a wrong result costs; a new paragraph sends a person's-eye change to `direct` where a wrong result is redone in a minute, or puts the look in the middle with `Automation` `no`; small, specified and tested takes `straight to the PR` | the diff, sentence by sentence; the design G1 | none |
| the orchestrator's part of the pull request body | `pr.md`: `Closes #1688` and one quote of the prefix judgment | the quote is `frame/plan.md` *Judgments of the run*'s row word for word; `agentic pr-body --check` matched the body to the records | none |

`routing.md` answers `Implementation` `the session`, so no phase record is owed by a declared party; `trail/phases/phase-1.md` stands for phase 1 regardless. The work item's `routing.md` *Why this way* gives the orchestrator's grounds under `agentic`; read against the diff, they describe it. No `agentory/parity.json` stands, so no comparison with an original is owed.

```iadd
target: 1b98ea54 against 03c98e14
Verdict: cleared
```
