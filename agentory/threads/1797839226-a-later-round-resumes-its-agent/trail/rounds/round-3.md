# Review round 3: 1797839226-a-later-round-resumes-its-agent

```aicd
target: f933846e9, fixes 1a0692de0..f933846e9
```

This is a verifying round. Its range holds the following commits:

- `bfbc666f5`: the orchestrator's rewrite in place of `frame/design.md` *Scope* item 1 and G10. Findings 2 and 3 of round 2 are answered by one definition of the word "spawn".
- `8dfe350ef`: the fix pass's definition sentence and the fold's sentence.
- `458a3153f`: the inspector's description.
- `f933846e9`: the closes.

The range holds no merge. The proofer of rounds 1 and 2 ran this round, resumed. What it held served only as coordinates, and each verdict below was reached again at `f933846e9`. The orchestrator's prompt asks two things: whether the definition reconciles each sentence round 2 named, and whether any sentence of the tree still says something other than the rule. This round read the tree for both. In this record `<scratch>` is this round's scratch directory, `<scratch-2>` is round 2's, and `<clone>` is this round's clone at the target.

## Findings

### 1. The definition of "spawn" stands in a skill, and the policy root it reinterprets outranks it

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:45`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:55`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:91`, `docs/running/the-run.md:8`, `docs/forms/the-round-record.md:125`, `skills/code-review/orchestration.md:100-102`, `tests/text/test_a_later_round_resumes_its_agent.py:160`
evidence: executed `git -C <clone> grep -n -F -e "spawned after the last fixes" -e "each spawn of the inspector audits" -e "before each spawn of the inspector" -- docs`, `python3 <scratch-2>/later_runs.py` from `<clone>`; read `skills/implement/SKILL.md:67`, `skills/implement/SKILL.md:177-179`, `skills/code-review/orchestration.md:72-102`
reopens: round-2#2
```

Why it matters: the close of round 2's finding 2 rests on the sentence at `skills/code-review/orchestration.md:100-102`. Where a text of the plugin names the start of a verifying round, a fix pass or a later inspection a spawn, that start is a resume or a fresh spawn as the rule gives. For the five sentences of the list that stand in `skills/` that holds, and this round confirms it below. For the two that stand in the policy root it does not hold.

`skills/implement/SKILL.md:177-179` ranks the documents: "policy (the policy root, `docs/` unless `agentory/config.json`'s `Policy root` names another) > SDD (`agentory/threads/`) > the ticket > existing code". The texts under `skills/` and `agents/` are this work's subject, which `frame/design.md` *Grounding* calls the code and not the policy root. So the skill's definition ranks below the sentences it reinterprets. A reader of `docs/running/the-run.md:8` meets "It is spawned after the last fixes are committed" in the document that outranks the skill. By the precedence, it takes the policy's word over the skill's gloss. The same holds for "before a verifying round's spawn" and "that round's spawn prompt" at `docs/forms/the-round-record.md:125`.

`skills/implement/SKILL.md:67` also says a work item whose subject is the code states the rules its work changes in `## Rule changes`, and its build writes each operation into the policy root. Who runs a verifying round is such a rule. G10 (`frame/design.md:45`) and *Scope* item 1 (`:55`) conclude that a sentence of the policy root which names the start a spawn "says the rule and is not rewritten". The build acted on that conclusion and wrote no operation for these sentences. The conclusion stands on a lower document glossing a higher one, so a reader who builds on it builds wrongly. The policy root keeps a statement of who starts a later round that only the skill corrects.

The fix keeps the orchestrator's decision: one definition, no rewrite of each sentence. It moves the definition into the policy root through one operation, at the sentence G10 names. The skill's sentence then cites it, so the fact stands in one place. The operation's `to` copies no 20-word run of the skill, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses between two rule documents. The case at `tests/text/test_a_later_round_resumes_its_agent.py:160` moves to the new text.

```markdown
<!-- frame/design.md ## Rule changes, one operation added -->
- change
  file: docs/running/the-run.md
  section: The run
  from: It is spawned after the last fixes are committed,
  to: It is spawned after the last fixes are committed, and here and in every other text of the plugin a verifying round, a fix pass or an inspection after the work item's first that a sentence calls spawned is started by resume or by a fresh spawn, whichever `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* gives it,

<!-- frame/design.md G10 (:45) and the last two sentences of Scope item 1 (:55), rewritten in place -->
G10: ... The sentence states when the round starts. The build writes into it, through the operation of `## Rule changes`, what the word means in each text of the plugin for a later round, fix pass or inspection.
Scope item 1: ... What the word "spawn" means in every other text is stated once, in the policy root, by that operation, and this paragraph cites it.

<!-- skills/code-review/orchestration.md:100-102 -->
states. What a text of the plugin means where it calls a later round, fix
pass or inspection spawned is `docs/running/the-run.md` *The run*'s.
```

```python
# tests/text/test_a_later_round_resumes_its_agent.py, in test_the_word_spawn_of_another_text_means_the_rule
    assert "is `docs/running/the-run.md` *The run*'s" in rule
    assert (
        "is started by resume or by a fresh spawn, whichever `skills/code-review/orchestration.md`"
        in flat("docs/running/the-run.md")
    )
```

```aicd
verdict: deferred #2082
answer: The chain of `round-3#1` stopped the fixes; the owner approved phase 2 of this work item on 2026-12-21, `frame/design.md` *Scope* item 8 at e0511b6b2, which builds this finding's ground as a new design that round 4 reviews.
```

### 2. The policy root's two statements of when the preflight runs still name the inspector's spawn alone

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:55`, `docs/running/the-broad-gate.md:224`, `docs/running/what-a-script-gates.md:122`
evidence: executed `git -C <clone> grep -n -F -e "each spawn of the inspector audits" -e "before each spawn of the inspector" -- docs`; read `docs/running/the-broad-gate.md:224-227`, `skills/code-review/gate-to-pull-request.md:503-514`, `skills/implement/SKILL.md:177-179`
reopens: round-2#3
```

Why it matters: the close of round 2's finding 3 holds for the six sentences under `skills/` and for the inspector's description, which now reads "Spawn for the work item's first inspection ... and start it again for each later one". It does not hold for the two sentences of the policy root, for the reason finding 1 gives.

`docs/running/the-broad-gate.md:224` reads "The orchestrator runs the preflight at the commit each spawn of the inspector audits, ... so the arm has read the records before every audit". `docs/running/what-a-script-gates.md:122` has the records arm run at "the preflight, before each spawn of the inspector". Both outrank `skills/code-review/gate-to-pull-request.md:510-514`, which has the preflight precede a resume "either way". A reader of the policy root reads that the preflight comes before a spawn and is silent on a resume. Read that way, "before every audit" no longer follows from the paragraph's own words. *Scope* item 1 says the two are not rewritten.

The operation of finding 1 states the meaning for every text of the plugin, the policy root's among them, so it answers these two sentences as well. The fix pass owes no second operation. It owes only the reading that the operation's `to` reaches "an inspection after the work item's first", which it does.

```markdown
<!-- no text beyond finding 1's operation: its `to` names an inspection after the work item's first in every text of the plugin -->
```

```aicd
verdict: deferred #2082
answer: The chain of `round-3#1` stopped the fixes; the owner approved phase 2 of this work item on 2026-12-21, `frame/design.md` *Scope* item 8 at e0511b6b2, which builds this finding's ground as a new design that round 4 reviews.
```

### 3. The run's table counts segments from two sources that disagree for a resumed agent

```aicd
severity: should
kind: unforeseen defect
location: `skills/verify/orchestration.md:352`
evidence: read `skills/verify/orchestration.md:264-286`, `skills/verify/orchestration.md:333-352`, `docs/running/measuring-a-run.md:9-44`, `skills/verify/scripts/session_cost.py:3428-3436`
```

Why it matters: the orchestrator's prompt asks for any count of runs that is now false. The run's table takes its `Segments: count, minutes and tokens per kind` row from "the agent completion notices, or the subagent transcripts". A resumed agent writes one transcript and hands back once per resume. `skills/verify/scripts/session_cost.py` (`report_work_item`'s docstring) prints "one row per segment, one per slice for a resumed agent". Under this work's rule, every verifying round and every inspection after the first resumes its agent, so the two sources the row allows give two counts.

Take a work item whose rounds 2 to 4 run in one resumed proofer. Its completion notices count three segments, and its transcripts count one. The table is "this run beside the last run measured, with the same rows in the same order every time" (`skills/verify/orchestration.md:333-335`). A run read from its transcripts therefore shows fewer segments than one read from its notices. The difference comes from the source and not from the run. Done when 2 reads each later round's and inspection's cost against `frame/design.md` G3 on this row. Before this work only a fix pass resumed. The rule makes the resume the default for two more acts, so the row's "or" now changes its number. No case pins the row.

```markdown
<!-- skills/verify/orchestration.md:352 -->
| Segments: count, minutes and tokens per kind | the rows of `agentic cost --work-item`, one per segment and one per slice of a resumed agent's transcript, which is one per completion notice; never a count of the subagent transcripts, which counts a resumed agent once |
```

```aicd
verdict: deferred #2082
answer: The chain of `round-3#1` stopped the fixes; the owner approved phase 2 of this work item on 2026-12-21, `frame/design.md` *Scope* item 8 at e0511b6b2, which builds this finding's ground as a new design that round 4 reviews.
```

## Confirmations

```aicd
confirms: round-2#1
```
What holds: `skills/code-review/orchestration.md:232-235` now has the fold's return resume the fix pass or spawn it fresh where the paragraphs opening **A fix pass resumes the implementer** and **A fix pass also takes a fresh spawn** give a fresh spawn. It names no ground of its own, so it reaches the threshold, the missing session and the posted cost reading (read). `grep -n "fresh by the threshold"` over the file exits 1 (executed). The command on round 2's `evidence:` line printed 25 lines, each a citation of the fix pass's heading or of its paragraphs, or one of those paragraphs. None states a ground the paragraphs do not give (executed). `test_the_word_spawn_of_another_text_means_the_rule` pins the new words and the old ones' absence (read). The close names no replaced mechanism, no race and no `recurs:` line, so the fix owes no list.

What matched: the definition reconciles the sentences of round 2's findings 2 and 3 that stand under `skills/` and `agents/`. These are `skills/code-review/orchestration.md:3`, `:185`, `:189` and `:216`, `skills/implement/orchestration.md:153`, `skills/implement/before-the-preflight.md:110`, `skills/implement/decisions-after-the-frame.md:101`, `skills/code-review/gate-to-pull-request.md:186`, `:315`, `:330` and `:391`, and `skills/verify/orchestration.md:172`. Each names the start of a verifying round, a fix pass or a later inspection, or the prompt that starts one, and none states a ground or a count of its own. The definition at `:100-102` ranks with them, so the gloss holds for them (read). `skills/implement/orchestration.md:153` and its own `:144` now agree under the definition. A round after a phase is a finding round, which the rule makes fresh, so "spawns the round after that phase" says the rule (read).

What matched: the inspector's description at `agents/inspector.md:4-8` states a true count. One spawn opens the work item's inspections, and each later one starts "as `skills/code-review/orchestration.md` gives" (read). No other sentence of the tree counts the inspector's runs: `git grep -i -E "once per work item|spawned once|one spawn|one inspector"` printed the stamp's "once per work item", which counts stamps; `docs/forms/the-inspection.md:9`'s "spawned once the changelog fragment is written", where "once" means "when"; and the meter's comments in `skills/verify/scripts/session_cost.py`. None of them counts the inspector's runs (executed).

What matched: the fix diff added no clause outside its two paragraphs. `python3 <scratch-2>/later_runs.py`, run again at the target, printed 157 clauses against round 2's 150. The seven new ones stand in `skills/code-review/orchestration.md` paragraph 12, the definition, and paragraph 20, the fold's sentence (executed, `diff` of the two listings' counts per paragraph).

## Nits

| What differs | Location |
|---|---|
| *Scope* item 1 says the definition was decided after round 2 "which found the word in seventeen more sentences of the tree". Round 2's findings 2 and 3 list eight and nine sentences, so the count holds. It is a count stated of a named record, and it stays | `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:55` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs. It reads the harness's `background_tasks`, and no file of the tree states whether a resume is listed there. This round carries the row from round 2 | `hooks/wait-for-spawned-agents.py:120` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1: the cost of each later round and inspection under the rule | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `f933846e9`: `unverified` | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `grep -n "fresh by the threshold" <clone>/skills/code-review/orchestration.md` (round 2's finding 1, run again) | exit 1: the old sentence is gone |
| `git -C <clone> grep -n -i -E "fresh (crafter|spawn)|spawns? a fresh crafter|resumes? the (implementer|crafter)" -- skills agents docs ':!docs/experiments'` (round 2's finding 1, run again) | 25 lines. None states a ground of a fresh fix pass outside the two paragraphs |
| `python3 <scratch-2>/later_runs.py` from `<clone>` (round 2's findings 2 and 3, run again) | 157 clauses. The 7 beyond round 2's 150 are the definition and the fold's sentence |
| `python3 <scratch-2>/../round-1/flat_spawns.py` from `<clone>` | the same four paragraphs as at round 2, each reconciled by the definition |
| `git -C <clone> grep -n -F -e "spawned after the last fixes" -e "each spawn of the inspector audits" -e "before each spawn of the inspector" -e "Spawn once per work item" -- docs agents tests` | `docs/running/the-run.md:8` and `docs/running/what-a-script-gates.md:122` in the policy root, a comment of `tests/behaviour/test_the_inspector_inspects.py:1464`, and the absence assertion of `tests/text/test_a_later_round_resumes_its_agent.py:180`. The line-broken sentence of `docs/running/the-broad-gate.md:224` was read by line |
