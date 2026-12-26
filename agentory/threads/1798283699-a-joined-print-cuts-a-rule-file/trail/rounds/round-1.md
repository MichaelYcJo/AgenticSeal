# Review round 1: 1798283699-a-joined-print-cuts-a-rule-file

```aicd
target: 3e9bb85ec against origin/release/next
```

This is the work item's first round, so it carries no fact from an earlier round. In the commands below, `<clone>` is the round's clone at the target, `<scratch>` is the round's scratch directory, and `<runs>` is the directory that holds what the orchestrator's sessions left. The round read those sessions' lists of commands and took no session again.

## Findings

### 1. A session with no core printed can still open its first supporting file before it holds the rule, and neither the issue nor the frame excepts that case

```aicd
severity: must
kind: promise not shown
location: `agentory/threads/1798283699-a-joined-print-cuts-a-rule-file/frame/design.md:39`, `skills/implement/SKILL.md:13`, `agentory/threads/1798283699-a-joined-print-cuts-a-rule-file/gaps.md`, `agentory/threads/1798283699-a-joined-print-cuts-a-rule-file/changelog.md:3`
evidence: executed `grep -n 'skills/core/SKILL.md' <runs>/b11/order.txt <runs>/b12/order.txt <runs>/b13/order.txt <runs>/b21/order.txt <runs>/b22/order.txt`
```

Why it matters: *Done when* 1 of the issue asks for a home which "a session and an agent hold before they open the first supporting file". It then excepts two cases by name, and one of them is a session that joins its first file with another because a text outside the plugin sent it there. The case here is neither. The plugin's own skill `implement` led the session in, and its opening told the session to print the core by itself.

In two of the five sessions on this wording, `b13` and `b21`, the session printed `skills/core/SKILL.md` and `skills/implement/orchestration.md` in one command. A second command of the same message printed `skills/implement/start-of-a-run.md`. Both sessions therefore opened two supporting files before they had read the rule. Row S8 of the frame says that such a session "holds H1 before it opens the first one", and the run on the real path shows that this does not always come. That the text only asks, and that the base did no better, is no ground to pass a case the item covers.

The harm the issue describes did not come. The joined commands gave 28,369 and 28,521 bytes, under the 30,000 the shell shows. That margin is about 1,500 bytes, no check holds it, and it is gone once the two files together grow by that much.

No surer text is worth its cost, in this round's judgment. The opening already asks for the core in a command of its own, before anything else the skill says. A clause that also names `skills/implement/orchestration.md` would be cheap to hold, but it is unproven: at two joins in five, telling a better wording from a lucky one takes many sessions at about USD 1.3 each, to prevent a cut that none of the five showed. Stating the rule itself in the skill would break *Done when* 2. A mechanism that puts the core into the context when the skill loads would be sure, but it would print the core a second time in each session the hook already served, or need a condition of its own.

So the fix is to decide the case and write it down. It falls under no bar of `skills/implement/frame-reading.md` *Each case left out is decided before the build*: the base opened the core later still, the issue covers the case only by a general word, and the harm did not come in it. The block below gives the text for each place. The orchestrator fills the date and time.

```markdown
Issue #2182, *Done when* 1, in place of "Two cases are excepted, deferred by the orchestrator on 2026-12-26 20:24 KST (UTC+0900).":

Three cases are excepted, the first two deferred by the orchestrator on 2026-12-26 20:24 KST (UTC+0900), and the third on <date, time and zone>.

and at the end of the same item:

A session into which the hook printed no core, and which takes up work through a skill of the plugin, is told to print the core by itself first, and may still join it with the first supporting files. It then holds the rule from its next message on.

frame/design.md, *Cases left out*, a third row:

| "which a session and an agent hold before they open the first supporting file" | A session into which the hook printed no core comes in by `implement`, `code-review` or `settle`, and joins the core with the first supporting files although the opening asks for the core by itself | The session reads the core together with those files, and holds H1 from its next message on. In two of five sessions it did so, in commands of 28,369 and 28,521 bytes that were not cut. A joined print past 30,000 bytes would be cut | The opening asks and nothing enforces it | A mechanism that puts the core into the context when the skill loads, which repeats the core in each session the hook served | deferred <date>, nothing owed: no output was cut in the case, and a further wording could be told from chance only by many paid sessions. The orchestrator wrote the exception into the issue |

frame/design.md, row S8, in place of "in a first command that opens nothing else, before any supporting file, so it holds H1 before it opens the first one. The text asks and nothing enforces it, as in S4.":

in a first command that opens nothing else, before any supporting file. The text asks and nothing enforces it, as in S4: a session that joins the core with its first supporting files holds H1 from its next message on (*Cases left out*).

gaps.md, `## Not done`, a third item:

- Case left out, deferred: a session into which the hook printed no core comes in by `implement`, `code-review` or `settle` and joins the core with the first supporting files, although the opening asks for the core by itself. It holds the rule from its next message on. Home: the exception stands in issue #2182, nothing owed.

changelog.md, in place of "Two cases are left as they were.":

Three cases remain. A session told to print the core by itself may still join it with the first files it opens.
```

```aicd
verdict: fixed 7e217e990
answer: The case is deferred in writing. `4792ae868` holds the third row of `frame/design.md` *Cases left out* and S8, and the issue's *Done when* 1 is the orchestrator's rewrite; `7e217e990` adds the third item of `gaps.md` `## Not done` and the sentence of `changelog.md`, both as the block gives them. No opening of a skill changed.
```

### 2. No case fails when the batching rule asks again for one command, or when a removed copy of the rule returns to the review skill

```aicd
severity: should
kind: promise not shown
location: `tests/text/test_a_file_opened_whole_fits_one_shell_call.py:404`, `skills/agent-contract/SKILL.md:121`, `skills/implement/framing.md:332`, `skills/code-review/SKILL.md:27`
evidence: executed the four `agentic mutate` commands of `## Probes` that read `SURVIVED`
```

Why it matters: rows S5 and S7 of the frame promise one home for the rule, and a batching rule that agrees with it. The build holds both by a search run once, and no case repeats it. The round put the reading "one command" back into contract rule 10 at both of its sentences, and into the framing paragraph at both of its sentences. It also put "each in a call of its own" back into the opening of `skills/code-review/SKILL.md`. Every case under `tests/text` passed against each break. Every agent preloads contract rule 10, so a later edit that says "one call" or "one command" there would tell each agent to do what the core forbids. The copy in step 1 of `skills/implement/orchestration.md` is held only against its old wording, by the case on pasted passages.

The case below passes at the target and fails against each of the five breaks. It goes at the end of the file.

```python
def test_the_batching_texts_ask_for_one_message_and_no_copy_of_the_rule_is_back():
    """S5, S7 and H3 of #2182."""
    contract = flattened(read("skills", "agent-contract", "SKILL.md"))
    framing = flattened(read("skills", "implement", "framing.md"))
    for text, part in (
        (contract, "Open every file a coordinate names in one message;"),
        (contract, "names is one message that takes every one of them"),
        (framing, "go out in one message of several calls"),
        (framing, "Each message of the reading after that holds about six"),
    ):
        assert part in text, part
    for text in (opening("skills/code-review/SKILL.md"), step_1()):
        assert "in a call of its own" not in text
```

```aicd
verdict: fixed c7b3b0c0c
answer: The case stands at the end of `tests/text/test_a_file_opened_whole_fits_one_shell_call.py` as the finding gives it. `agentic mutate` showed it red against each of the five breaks: two of `skills/agent-contract/SKILL.md`, two of `skills/implement/framing.md` and one of `skills/code-review/SKILL.md`, none survived. Cases that drive another program: none in `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`: the added and changed cases read Markdown files of the tree
```

### 3. Step 1 asks for the core in a message of its own, then has the contract opened "beside the core"

```aicd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:63`
evidence: executed `git grep -n -i -B1 -A1 -E 'beside the$|beside the core|goes out$' -- skills/implement/orchestration.md skills/implement/framing.md`; read `skills/implement/orchestration.md:41`
```

Why it matters: the first sentences of step 1 now ask for `skills/core/SKILL.md` "in a message that holds that one command and nothing else". Later in the same step the orchestrator "opens `skills/agent-contract/SKILL.md` once, beside the core". In `skills/implement/framing.md`, in a paragraph this change rewrote, "goes out beside the other reads" means the same message. A session with no core printed can so read the later sentence as leave to send the two together, which is the act the change sets out to stop. At the base the two sentences stood next to each other and did not conflict, because no text asked for the core alone. No session of the runs joined these two files, so this rests on the reading.

The search prints one statement in `skills/implement/orchestration.md`. The comment at `tests/text/test_the_rules_have_one_owner.py:759` uses the same words for another file's place, and it stands.

```markdown
   The orchestrator opens `skills/agent-contract/SKILL.md` once, after it has
   read the core. In every route, the orchestrator's own commands, its
```

```aicd
verdict: fixed c7b3b0c0c
answer: Step 1 reads "once, after it has read the core", as the finding gives it, and the case on step 1 now holds those words, seen red by `agentic red` against `4792ae868`; that file is beyond the finding's `location:`. The `evidence:` command run again prints `skills/implement/framing.md` "goes out beside the other reads", which stands because it speaks of a `wc -l` among one message's reads and not of the core, and `skills/implement/orchestration.md` "broad run beside the inspector's spawn", which is another fact. Step 1 changed after the two runs on the real path, so `gaps.md` rows 4 and 5 give them to the orchestrator.
location: `skills/implement/orchestration.md`, `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`
```

## Confirmations

What matched: whether the change does what the issue asks. *Done when* 1 holds for a session into which the hook prints the core, where a run of `hooks/core-start.py` gave the rule, and for each of the four agents, whose definitions preload the core. It holds for a session with no core printed that comes in by `implement`, `code-review`, `settle` or `skills/implement/orchestration.md` as far as each opening sends it to the core first; what such a session then does is finding 1. *Done when* 2 holds: the round's searches over `agents`, `skills`, `docs`, `templates`, `hooks`, `lib` and `bin` print no second statement. *Done when* 3 holds: at a plugin root of 200 characters the output is 9,476 characters for the plugin's own core and 9,688 for a clone's, against a cap of 10,000. No text of the change asks a party to read less. The two cases the issue excepts were read and not run: in the first, only a text outside the plugin leads there, and in the second the session is no party by the core's own first paragraph.

What matched: whether what worked before still works. Step 1 of `skills/implement/orchestration.md` still gives when each file is opened, the core comes earlier than before, and contract rule 10 still has the first read take every named file and the cases of one test file run in one command.

What matched: whether the tests protect the change, for the core's paragraph, the openings of `implement`, `settle` and `skills/implement/orchestration.md`, and step 1. Each break there turned a case red. The batching texts and the review skill's removed words are finding 2.

What matched: the diff touches no seam between units of code, since it changes texts and the cases that read them. The breaks of `## Probes` are of texts.

Cases that drive another program: none in `tests/text/test_a_file_opened_whole_fits_one_shell_call.py`, `tests/text/test_a_case_the_frame_leaves_out_is_run.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_handoff_before_round_one.py`: the changed cases read Markdown files of the tree

## Nits

| What differs | Location |
|---|---|
| The closure of row 1 says the crafter printed each skill file or part of one in a command of its own and joined two short templates once. The crafter of `a21` also joined a part of `skills/verify/SKILL.md` with the whole of `skills/implement/sentences-against-the-code.md` in one command of 13,365 bytes. It was not cut, so the row's conclusion stands | `agentory/threads/1798283699-a-joined-print-cuts-a-rule-file/gaps.md` *Not verified* |
| F13 leaves to the orchestrator's second run whether the Skill tool puts the whole body of `skills/implement/SKILL.md` into the context, and no record gives the answer | `agentory/threads/1798283699-a-joined-print-cuts-a-rule-file/frame/grounding.md` *F13* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a session that comes in by `code-review` or `settle` with no core printed follows the opening. The runs came in by `implement` alone, and the other two openings are worded differently | `skills/code-review/SKILL.md:17`, `skills/settle/SKILL.md:16` | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_a_file_opened_whole_fits_one_shell_call.py -q` in `<clone>` | 21 passed |
| `hooks/core-start.py` in `<clone>`, with `CLAUDE_PLUGIN_ROOT` and `cwd` set to it and `OWLERY_CHAIN` unset | exit 0; the output opens `AICD core from` and holds the rule's lead once; 9,383 characters |
| `core.whole` over the target's core, with a plugin root of 200 characters | 9,476 characters for the plugin's own core, 9,688 for a clone's |
| `git grep -nE 'in a call of\|shell shows 30,000' -- agents skills docs templates hooks lib bin ':!skills/core/SKILL.md'` | nothing printed |
| `git grep -nE 'coordinate names in one call\|Where one call can open\|in one call whatever\|Bound each call' -- agents skills docs templates tests` | nothing printed |
| `agentic mutate skills/core/SKILL.md`, three breaks: the lead, the last sentence, "in parts that each fit, to its end"; cases `bin/test tests/text -x -q`, as in each row below | 3 red, each at `test_the_core_states_each_part_of_the_rule` |
| `agentic mutate skills/implement/orchestration.md`: the removed copy put back into step 1 | red at `test_no_pair_of_rule_documents_shares_a_run` |
| `agentic mutate skills/implement/orchestration.md`: "in a message that holds that one command and nothing else" taken out of step 1 | red at `test_step_1_holds_the_core_before_it_opens_the_start_of_a_run` |
| `agentic mutate skills/implement/orchestration.md`: the opening's paragraph taken out | red at `test_an_opening_sends_a_session_to_the_core_before_a_supporting_file[orchestration]` |
| `agentic mutate skills/implement/SKILL.md`: the opening's paragraph taken out | red at `test_an_opening_sends_a_session_to_the_core_before_a_supporting_file[implement]` |
| `agentic mutate skills/settle/SKILL.md`: "as the single command of one message" and the order after it changed | red at `test_an_opening_sends_a_session_to_the_core_before_a_supporting_file[settle]` |
| `agentic mutate skills/agent-contract/SKILL.md`: "in one message" changed to "in one command", and "one message that takes" to "one command that prints" | 2 `SURVIVED` |
| `agentic mutate skills/implement/framing.md`: "in one message of several calls" changed to "in one command" | `SURVIVED` |
| `agentic mutate skills/implement/framing.md`: "Each message of the reading" changed to "Each call of the reading" | `SURVIVED` |
| `agentic mutate skills/code-review/SKILL.md`: ", each in a call of its own" put back after "before round 1" | `SURVIVED` |
| the case of finding 2 in `<clone>`, at the target and against the five breaks of the four rows above | passes at the target; 5 red |
| the lists of commands under `<runs>`, read for `CUT` | the cut outputs in the runs on the second wording are `templates/setup/config.md` by itself in `b12`, `b13` and `b21`, and `docs/running/the-agent-set.md` by itself in `a21`; no joined print of rule files is among them |
