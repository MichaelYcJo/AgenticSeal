# Inspection: 1798189009-an-unattended-wait-repays-the-context-each-minute

## Claims re-run

Each run was made in a clone of the audited commit under the inspector's scratch directory. `git status --porcelain` printed nothing there before the first run and after the last.

| Claim | Source | Command | Result |
|---|---|---|---|
| The phase's new cases are red against the frame's commit | `trail/phases/phase-1.md`, the first command block | `agentic red --from 9848c66f2 --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py tests/text/test_an_unattended_spawn_returns_at_the_hand_back.py -q" hooks/wait-for-spawned-agents.py docs/running/the-run.md skills/implement/orchestration.md skills/code-review/gate-to-pull-request.md` | holds: red, 27 failed at 9848c66f2, and the cases pass at HEAD |
| The second fix pass, 27fd8714a and 91e11cb40, which no round read: a case fails with the change taken out (first judged clause of *A small change*) | `frame/plan.md` *Judgments of the run*, the last row | `agentic red --from ccd8e9319 --tests "bin/test tests/hooks/test_wait_for_spawned_agents.py -q -p no:xdist" hooks/wait-for-spawned-agents.py` | holds: red. The S13 case alone fails, on the backslash the old command holds |
| The hook's cases notice a break of the pattern, of either of its two readers, of the count and of the join, the fallback and the quoting | `trail/phases/phase-1.md`, the second command block, and the pattern of 27fd8714a | `agentic mutate hooks/wait-for-spawned-agents.py` over `bin/test tests/hooks/test_wait_for_spawned_agents.py -q -n 8`, with nine `--replace` pairs: the pattern as `:..`, as `:[^ ]` and with nothing before the phrase; the hook's count by the bare phrase; `grep -cF`; `lines` for `lines[:last]`; `tests[0]` for the join; `continue` for `return SHORT_WAIT`; `file` unquoted | holds: 9 mutants, 9 red |
| The second fix pass alters no format another program reads (second judged clause), and is small by count | `frame/plan.md` *Judgments of the run*, the last row | `git show 27fd8714a 91e11cb40`; `python3 skills/code-review/scripts/chain_check.py --baseline <base> --root <root> --inspecting` | holds: the JSON the hook prints keeps its keys, and only the pattern inside the command's text changed. The check exits 0 and names no close and no owed round |
| The cases the second fix pass adds wait on a state | `tests/hooks/test_wait_for_spawned_agents.py`, `waited` | read by `skills/code-review/when-a-case-acts.md` | holds: the S13 assertion on the backslash reads the hook's finished output. `waited` appends the hand-back one second in, so on a shell slower than that the case on a mention would pass without showing anything. It would not fail, and it is red here against the pattern `:..` |
| S1 to S4 held on the real path at a63b7ef10: no model call between the spawn and the hand-back, then one refused stop and one foreground wait of 444 seconds, which ended 2 seconds after the hand-back | `gaps.md`, row 1 | the session's transcript, 08ff6766-ce95-456f-bb36-9873487cce93, read | holds: the `Agent` call carries `run_in_background` `false`. The wait's command is the hook's, with a count of 1. It ran from 10:09:00.4 to 10:16:24.2, and the hand-back arrived at 10:16:22.2. The session cost 0.27 USD. Only records follow a63b7ef10 outside the merge of the base, which does not touch the hook |
| At ccd8e9319 the session dropped the backslash and waited to the bound, and at both earlier commits the foreground agent ran about 170 seconds | `gaps.md`, row 1; `frame/grounding.md` F17 | `agentic cost` on the transcripts 4ceb3dd9-dce5-4b3b-b5dd-d0aad3a494fc and e28e3335-a5dd-4cfa-b0d6-f594c8c89039, and the command in the second, read | holds: the foreground call took 173 seconds in each. The second session's command holds a plain quotation mark, and its wait took 544 seconds |
| The accepted limit of H2: two records of this work item hold text the pattern matches once an agent has read them, and the hook and its case module do not | `frame/design.md` H2 | a search of each tracked file that holds the phrase, with its text encoded as JSON once and twice, for the pattern | holds: `frame/grounding.md` and `trail/rounds/round-1.md` match, encoded once, and no other file does |
| `## Removes` names nothing, and the wait of a minute stays only where a transcript cannot be read | `frame/design.md` `## Removes`; `changelog.md` | `git grep -n -i -e 'a minute at most' -e 'between its calls' -- . ':!agentory/threads'` | holds: each line printed speaks of the unreadable transcript |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Done when* 1: one of the two is chosen, with its reason, and the hook's text and `skills/code-review/gate-to-pull-request.md` agree on it | `docs/running/the-run.md` *The handoff*; `hooks/wait-for-spawned-agents.py`, `REASON` and `LONG_WAIT`; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*; `skills/implement/orchestration.md` | holds: the foreground spawn is chosen, for each agent of the plugin, with the cost of each poll as its reason. The longer wait serves the agent that runs in the background, such as a resumed one, which has no foreground form. The hook asks for the foreground spawn and gives the wait, and the gate's section sends the inspector's spawn and its resume to the same two |
| *Done when* 2: the next unattended run is read for its polling turns | `gaps.md`, row 2 | holds as a later act: it needs a run on a release that holds this work. The row names the act, who starts it, who reads it and where the figures go, and it stays open |
| The first option's cost: a failed gate can no longer stop the inspector early | `skills/code-review/gate-to-pull-request.md`, the paragraph opening **On the broad run's exit 1 spawn nothing more.** | holds: the orchestrator reads `gate.exit` after the inspector's hand-back, on exit 1 and on exit 2 |
| The second option's bound: up to what `skills/verify/SKILL.md` gives for one call, and no late hand-back | `hooks/wait-for-spawned-agents.py`, `BOUND` and `LOOK` | holds: 540 seconds, under the 600 of one call, and a look each 5 seconds ends the wait at the hand-back |
| The issue covers unattended runs only | `hooks/wait-for-spawned-agents.py`, `main`; the paragraphs added to the three documents | holds: the hook still prints nothing unless `CLAUDE_CODE_SESSION_ATTENDED` reads `0`, and each added rule opens with "Where nobody attends the session" |
| The release note | `changelog.md` | holds: each sentence was read against HEAD and the issue, and none is contradicted |

## Notes

| Record | What HEAD or the issue gives |
|---|---|
| `frame/plan.md` *Overlap with the release*, the row of #2147, whose `Merges first` cell reads #2148 | The base holds #2147, merged first as 7a0429a4f. The third row of *Judgments of the run* says so |

```aicd
target: 5aa7d841a2f672941d3df67eabfe309486f949aa against 1da8c853ff70c0b8828e1fef1a1d1b6bbd6474af
Verdict: cleared
```
