# Inspection: 1798283699-a-joined-print-cuts-a-rule-file

In the commands below, `<clone>` is the inspector's clone at the audited commit, `<out>` a directory beside it, `<file>` is `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, and `<runs>` is the directory that holds what the orchestrator's sessions left.

## Claims re-run

| Claim | Source | Command | Result |
|---|---|---|---|
| The new cases fail against the texts before the change | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `agentic red --from ea0f5840d --tests "bin/test <file> -q -p no:xdist"` over the seven changed files of `skills/` | holds: red, exit 0. The failing cases are the core's paragraph, each of the four openings, step 1 and the batching texts |
| The three cases whose lead changed fail against the old framing text | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `agentic red --from ea0f5840d --tests "bin/test tests/text/test_a_case_the_frame_leaves_out_is_run.py tests/text/test_a_moved_rule_leaves_its_definition.py tests/text/test_the_handoff_before_round_one.py -q" skills/implement/framing.md` | holds: red, exit 0, one failing case in each file |
| The two shapes and the reason in the core are each held | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `agentic mutate skills/core/SKILL.md` with the claim's two breaks, `-k core_states` | holds: 2 red, each at the part taken out |
| The reason in the review skill's opening, the reason in step 1 and the words on reading the core first in the orchestration file's opening are each held | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `agentic mutate` on `skills/code-review/SKILL.md` and `skills/implement/orchestration.md` with the claim's breaks | holds: 3 red, each at the part taken out |
| `round-1#2`: the case fails when a batching text asks again for one command or one call | `trail/rounds/round-1.md` finding 2 | in `<clone>`: `agentic mutate` on `skills/agent-contract/SKILL.md` and `skills/implement/framing.md`, two breaks each, `-k batching_texts` | holds: 4 red, each naming the words it lost |
| `round-1#2`: the case fails when a removed copy of the rule returns | `trail/rounds/round-1.md` finding 2 | in `<clone>`: `agentic mutate` putting "in a call of its own" back into the opening of `skills/code-review/SKILL.md`, and into step 1 of `skills/implement/orchestration.md` | holds: 2 red at the assertion on those words |
| `round-1#3`: step 1 has the contract opened after the core is read, and a case holds it | `trail/rounds/round-1.md` finding 3 | in `<clone>`: `agentic red --from 4792ae868 --tests "bin/test <file> -q -p no:xdist -k step_1" skills/implement/orchestration.md`, and `agentic mutate` putting "beside the core" back | holds: red both times, at the words "after it has read the core" |
| The first judged clause of a small change, for `c7b3b0c0c` | `skills/implement/start-of-a-run.md` *A small change* | the two rows above | holds: the changed sentence of step 1 has a case that fails without it, and the rest of the commit is a case |
| The second judged clause of a small change, for `c7b3b0c0c` | `skills/implement/start-of-a-run.md` *A small change* | `git diff 3e9bb85ec HEAD -- . ':!agentory/threads'` | holds: one sentence that a session reads and one test file change, and no format a program reads |
| The records-only fix of `round-1#1` says what the finding asked | `trail/rounds/round-1.md` finding 1 | `git diff 3e9bb85ec..HEAD` over the work item's directory, against the finding's block, and the edits of the issue | holds: each text of the block stands. The finding asked for no change at `skills/implement/SKILL.md`, and none was made. Whether the deferral it writes counts is in the next table |
| The hook prints the rule | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `hooks/core-start.py` with `CLAUDE_PLUGIN_ROOT` and `cwd` set to it and `OWLERY_CHAIN` unset | holds: exit 0, the output opens `AICD core from` and holds the rule's lead once |
| S3: 9,476 characters for the plugin's own core and 9,688 for a clone's, against a cap of 10,000 | `trail/phases/phase-1.md` *What this phase found* | in `<clone>`: `core.whole` over the core, with a plugin root of 200 characters | holds: 9476, 9688 and 10000 |
| *Done when* 2: the two searches of the plan print nothing | `frame/plan.md` *Phases* | `git grep -nE 'in a call of\|shell shows' -- . ':!agentory/threads'`; `git grep -nE 'coordinate names in one call\|Where one call can open\|in one call whatever\|Bound each call' -- agents skills docs templates tests` | holds: the second prints nothing. The first prints the core, the size limit of `docs/layout/the-record-layout.md`, and lines of `<file>` that state the limit or refuse the copy |
| Both rows of `## Removes` are gone | `frame/design.md` *Removes* | the searches above, and `git grep -nEi 'command of its own\|call of its own\|one command\|30,000\|beside the core'` over `agents`, `skills`, `docs`, `templates`, `hooks`, `lib`, `bin` and the top documents, a sample | holds: no other text states that a file is printed by itself |
| Rows 1 and 4: no joined print of rule files was cut in a session with the core, or in the crafter it spawned | `gaps.md` *Not verified* | `<runs>/a21/order.txt` and `<runs>/a31/order.txt`, read | holds: the one cut output is `docs/running/the-agent-set.md` by itself, in `a21` |
| Rows 2 and 5: what the sessions with no core printed did first | `gaps.md` *Not verified* | `<runs>/b21/order.txt`, `<runs>/b22/order.txt`, `<runs>/b31/order.txt` and `<runs>/b13/order.txt`, read | holds: `b22` and `b31` printed the core in a message of one command. `b13` and `b21` joined it with `skills/implement/orchestration.md`, in 28,369 and 28,521 bytes, beside a second command that opened `skills/implement/start-of-a-run.md` |
| F16, as `56be3dd2d` rewrote its last sentences: the review and the settle session each printed the core first, by itself, and nothing was cut; the review session printed each supporting file in a command of its own, and parts of two files together in one command of 7,698 bytes; the settle session opened no supporting file after the core | `frame/grounding.md` F16 | `<runs>/c/order.txt` and `<runs>/d/order.txt`, and the commands of both transcripts in full, read | holds: the lists show each of these, and no output marked `CUT` |

## The change against the issue

| Item of the issue | Read against | Result |
|---|---|---|
| *Direction*: state the rule once, where every party holds it before it opens its first file; the frame weighs the core, the contract or the hook's line | `skills/core/SKILL.md`, the paragraph opening **One command prints one rule file.** | holds: it stands in the core |
| *Direction*: take the copy out of step 1 | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* | holds: the sentence is gone |
| *Direction*: this asks nobody to read less | `skills/core/SKILL.md`, the same paragraph; contract rule 10; `skills/implement/framing.md`, the paragraph opening **Bound each message, not the reading.** | holds: a longer file is printed in parts to its end |
| *Done when* 1, for a session the hook prints the core into and for an agent | `hooks/core-start.py`; the `skills:` list of each file of `agents/` | holds: each has the core before its first command |
| *Done when* 1, the two exceptions given at 20:24 KST | the branch's first commit outside `agentory/`, `1ba54ab4b`, at 20:28 KST | holds: both were written before it, so they are part of the item |
| *Done when* 1, for a session into which the hook printed no core and which comes in by a skill of the plugin | the third exception of the item, the owner's answer of 2026-12-27 below the first verdict block, and the openings of `skills/implement/SKILL.md`, `skills/code-review/SKILL.md`, `skills/settle/SKILL.md` and `skills/implement/orchestration.md` | holds: the owner accepts the exception and owes no mechanism here, so the item asks what the exception says, that such a session is told to print the core by itself first. Each opening says so. `changelog.md` names the case among the three that remain |
| *Done when* 2: no other text states it a second time | the searches of the table above | holds: the openings send a session to the core and state no part of the rule |
| *Done when* 3: the core the hook prints stays under the cap | `lib/core.py#CAP`, and the measure of the table above | holds: 9,688 characters at most, for a root of 200 characters |
| The sentences the diff adds outside the work item's directory | the seven files of `skills/` and the docstring of `<file>`, against HEAD | holds: none contradicts the code |
| The release note | `changelog.md` against HEAD and the issue | holds: each sentence matches. It does not say that the hook prints nothing where `OWLERY_CHAIN` is set, which `README.md` states; it speaks of a session that does not hold the core in the same entry |

## Notes

No note.

```aicd
target: 62299eb74885aa8a055044f5cdb8e2a505337c55 against origin/release/next
confirms: round-1#2
confirms: round-1#3
Verdict: undecided question: does the owner accept the third exception of *Done when* 1 of #2182, which the orchestrator wrote at 20:48 KST, after the build's first commit 1ba54ab4b at 20:28 KST: a session into which the hook printed no core, and which comes in by `implement`, `code-review` or `settle`, is only told to print the core first and by itself, and may still open its first supporting files before it has read the rule, as two of the orchestrator's sessions did with no output cut; or is a mechanism owed that puts the core into such a session?
```

Answered 2026-12-27 by the owner: the third exception is accepted. The session put the question with the exception recommended, and the owner agreed; no mechanism that puts the core into such a session is owed by this item.

```aicd
target: 501018fd53cf7bc12b015d81a2be3fdfe6513f5b against origin/release/next
confirms: round-1#2
confirms: round-1#3
Verdict: cleared
```
