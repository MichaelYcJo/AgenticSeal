# Review round 2: 1797839226-a-later-round-resumes-its-agent

```aicd
target: 1a0692de0, fixes 791010f29..1a0692de0
```

This is a verifying round. Its range holds the orchestrator's fix of round 1's finding 1 (`2845a8e9b`). It holds the fix pass of findings 2 and 3 (`d05c67f9e`, `415660a15`, `d9190a39d`) and their closes (`b7ff76838`). It holds the rewrite of the later runs of the inspector with the two `change` operations it added (`1a0692de0`), the records commits `4dd7475e0`, `73ee0678c` and `ee0b46ace`, and the merge `65b611f01` of `origin/release/next`. The merge brought `89b1f425d` (#2075), and git resolved no path of it. So the code reviewed here is the branch's own commits, `git log --no-merges -p 791010f29..1a0692de0 ^89b1f425d`, read against the tree as merged (`skills/code-review/merge-round.md`).

The proofer of round 1 ran this round, resumed. What it held from round 1 served only as coordinates. Each verdict below was reached again at `1a0692de0`. The orchestrator's prompt widened the round to every sentence of the tree that says which agent runs a later round, fix pass or inspection, and how. The round read that class beyond the fix diff. Its ground is the owner's correction that `frame/plan.md` *Judgments of the run* keeps in its fourth row: one issue's change ends with no two sentences that say different things. In this record `<scratch>` is this round's scratch directory, `<clone>` is its clone at the target, and `<root>` is the branch worktree.

## Findings

### 1. The fold's return to a fix pass still names the threshold as the one ground for a fresh spawn

```aicd
severity: should
kind: decision changed
location: `skills/code-review/orchestration.md:230`
evidence: executed `git -C <clone> grep -n -i -E "fresh (crafter|spawn)|spawns? a fresh crafter|resumes? the (implementer|crafter)" -- skills agents docs ':!docs/experiments'`, `grep -n "fresh by the threshold" <clone>/skills/code-review/orchestration.md`; read `skills/code-review/orchestration.md:47-70`, `frame/plan.md` A13
reopens: round-1#1
```

Why it matters: the close of round 1's finding 1 holds for the two paragraphs it names. `skills/code-review/orchestration.md:65` now gives a fresh spawn where the work item's cost reading has been posted, and the bullet at `:92` names the fix pass. A third statement of when a fix pass runs fresh still stands in the same file. Where the hand-back leaves a finding open for a fold, the orchestrator "resumes the fix pass, or spawns it fresh by the threshold above" (`:230-231`). That sentence names one ground. The paragraphs above it name three: the threshold, a session that no longer exists, and a posted cost reading. An orchestrator at the fold's return, with a crafter below the threshold whose session is gone or whose run's reading is posted, reads that it should resume. The run then pays a failed resume, or, where the reading is posted, it runs a slice the release posts for no one. That is the loss A13 was chosen to prevent. The command found no other sentence that states a fix pass's fresh cases. `skills/code-review/orchestration.md:323-325` cites the fix pass's paragraph and holds. The search is a sample under contract rule 12, since a sentence in other words escapes it.

```markdown
<!-- skills/code-review/orchestration.md:230 -->
row that records the framer's rejection, and resumes the fix pass, or
spawns it fresh where the paragraphs opening **A fix pass resumes the
implementer** and **A fix pass also takes a fresh spawn** above give a fresh
spawn. **On the hand-back that leaves no
```

```aicd
verdict: fixed 8dfe350ef
answer: The fold's return now reads resumes the fix pass, or spawns it fresh where the paragraphs opening A fix pass resumes the implementer and A fix pass also takes a fresh spawn above give a fresh spawn, as the paste-ready fix gives it, so it names no ground itself and reaches the threshold, the missing session and the posted cost reading through the two paragraphs. The case test_the_word_spawn_of_another_text_means_the_rule in tests/text/test_a_later_round_resumes_its_agent.py holds the new words and that spawns it fresh by the threshold above is gone, and was seen red with agentic red --from bfbc666f5 over skills/code-review/orchestration.md, 1 failed and 7 passed there, exit 0 at HEAD. The search of the round's evidence stands as the round gave it, a sample, and I ran no other.
location: `skills/code-review/orchestration.md`, `tests/text/test_a_later_round_resumes_its_agent.py`
```

### 2. Eight sentences still call a later round's start a spawn, the policy root's among them

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-run.md:8`, `docs/forms/the-round-record.md:125`, `skills/code-review/orchestration.md:3`, `skills/code-review/orchestration.md:185`, `skills/code-review/orchestration.md:216`, `skills/implement/orchestration.md:153`, `skills/implement/before-the-preflight.md:110`, `skills/implement/decisions-after-the-frame.md:101`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:45`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:91`, `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:192`
evidence: executed `python3 <scratch>/later_runs.py` from `<clone>`, `python3 <scratch>/../round-1/flat_spawns.py` from `<clone>`, `git -C <clone> grep -n -F -e "spawned after the last fixes" -e "round's spawn prompt" -e "before a verifying round's spawn" -e "before it spawns the verifying round" -e "spawns the round after that" -e "spawns the next round or phase" -- evals tests`
reopens: round-1#2
```

Why it matters: the close of round 1's finding 2 rewrote the five sentences that order a verifying round's start, and they now hold. The fix pass left other sentences of the same class standing. Each still calls the start of a later round a spawn, while the rule at `skills/code-review/orchestration.md:72-101` has a verifying round resume the proofer. The close's answer names several of them and keeps them: `docs/running/the-run.md`, because G10 of `frame/design.md` read it as a statement of when; and the commit points, because round 1 judged them not owed. This round reaches its own verdict under the owner's correction of 2026-12-21. A sentence of the tree that the change leaves standing and that says something other than the rule is fixed in this pull request. Each of these says it:

- `docs/running/the-run.md:8`, in the policy root: "It is spawned after the last fixes are committed". G10 concluded that the sentence holds, and the fix pass acted on that conclusion. A verifying round that is resumed is not spawned, so G10's conclusion is false at the target.
- `docs/forms/the-round-record.md:125`, in the policy root: "before a verifying round's spawn", and "a close it doubts goes into that round's spawn prompt". A resumed round has no spawn prompt. Read literally, the doubt has no place to go.
- `skills/code-review/orchestration.md:185`: "A close the orchestrator doubts goes into the verifying round's spawn prompt". It is the same instruction, in the orchestrator's own file.
- `skills/code-review/orchestration.md:216`: "committed before it spawns the verifying round". A case pins this sentence at `tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:192`.
- `skills/implement/orchestration.md:153`: "in the commit before a verifying round's spawn". The point it cites, at `:144`, already reads "A spawn of a crafter or a proofer, and a resume of one", so these two sentences of one file disagree.
- `skills/implement/before-the-preflight.md:110`: "before it spawns the round after that phase or fix pass".
- `skills/implement/decisions-after-the-frame.md:101`: "before the orchestrator spawns the next round or phase".
- `skills/code-review/orchestration.md:3`: the file's description of its reader, "the session that spawns the proofer and the crafter for each round".

Round 1's script, run again at the target, prints the last four of these and no sentence that orders a verifying round's start. That confirms the five sentences its close names. The wider script folds each paragraph onto one line. It prints each clause where "spawn" or "fresh" stands near a round, a proofer, an inspector, an inspection, a crafter or a fix pass. It printed 150 clauses, and each one was read. The clauses that start a framer, a phase's crafter or the first inspector say what the rule says, and stand. The clauses that cite the rule stand too. The search is a sample under contract rule 12: a sentence that starts a round in other words escapes it.

Each policy-root sentence takes a `change` operation in `frame/design.md` `## Rule changes`, as the two of `docs/forms/the-inspection.md` took one. G10 is the orchestrator's rewrite in place. The rest is the fix pass's. The case at `:192` moves with the sentence it pins.

```markdown
<!-- frame/design.md G10, rewritten in place -->
**G10. `docs/running/the-run.md` *The run* said a verifying round "is spawned after the last fixes are committed"** (read). A resumed round is not spawned, so the build rewrites the sentence through the operation of `## Rule changes`.

<!-- frame/design.md ## Rule changes, three operations added -->
- change
  file: docs/running/the-run.md
  section: The run
  from: It is spawned after the last fixes are committed,
  to: It starts after the last fixes are committed, resumed or spawned as `skills/code-review/orchestration.md` gives,
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: before a verifying round's spawn, since that round can read only what a commit holds,
  to: before a verifying round starts, since that round can read only what a commit holds,
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: a close it doubts goes into that round's spawn prompt, or into the inspector's where no round follows the pass.
  to: a close it doubts goes into the prompt that starts that round, or into the inspector's where no round follows the pass.

<!-- skills/code-review/orchestration.md:3 -->
This file is the orchestrator's: the session that starts the proofer and the

<!-- skills/code-review/orchestration.md:185 -->
orchestrator doubts goes into the prompt that starts the verifying round, since that

<!-- skills/code-review/orchestration.md:216 -->
committed before it starts

<!-- skills/implement/orchestration.md:153 -->
  before a verifying round starts, or, where no round follows the pass, in

<!-- skills/implement/before-the-preflight.md:110 -->
leftover a crafter's hand-back names before it starts the round after that

<!-- skills/implement/decisions-after-the-frame.md:101 -->
orchestrator starts the next round or phase. That fix pass is the
```

```python
# tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:192
            "committed before it starts the verifying round, and before the "
```

```aicd
verdict: fixed 8dfe350ef
answer: By the orchestrator's decision written into frame/design.md Scope item 1, the eight sentences are not rewritten and add no Rule changes operation. The rule's paragraph in skills/code-review/orchestration.md now says once that where a text of the plugin names the start of a verifying round, of a fix pass or of an inspection after the work item's first a spawn, that start is a resume or a fresh spawn as that paragraph and the fix pass's give, and the case test_the_word_spawn_of_another_text_means_the_rule pins the sentence, seen red with the sentence removed by agentic red --from bfbc666f5. Each sentence stands under it: docs/running/the-run.md:8 and G10 of the frame, docs/forms/the-round-record.md:125, skills/code-review/orchestration.md:3, :185 and :216 with the case at tests/text/test_a_records_commit_stands_at_a_point_where_a_committed_tree_is_read.py:192, skills/implement/before-the-preflight.md:110 and skills/implement/decisions-after-the-frame.md:101. skills/implement/orchestration.md:153 against its own :144 differs in the word alone, since :144 says a spawn and a resume of a crafter or a proofer is a point and :153 names the same point as a round's spawn, so it stands too. None of the eight names a ground of a fresh spawn other than the paragraph's. I read the 150 clauses of the round's script as the round did and fixed no other sentence for this finding. The search is a sample under contract rule 12, and a sentence that starts a round in other words is the part it did not reach.
location: `skills/code-review/orchestration.md`, `tests/text/test_a_later_round_resumes_its_agent.py`
```

### 3. Nine sentences still describe a later run of the inspector as a spawn, the policy root's and the inspector's own description among them

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:4`, `skills/code-review/gate-to-pull-request.md:186`, `skills/code-review/gate-to-pull-request.md:315`, `skills/code-review/gate-to-pull-request.md:330`, `skills/code-review/gate-to-pull-request.md:391`, `skills/code-review/orchestration.md:189`, `skills/verify/orchestration.md:172`, `docs/running/the-broad-gate.md:224`, `docs/running/what-a-script-gates.md:122`, `agentory/threads/1797839226-a-later-round-resumes-its-agent/frame/design.md:91`
evidence: executed `python3 <scratch>/later_runs.py` from `<clone>`, `git -C <clone> grep -n -F -e "each spawn of the inspector audits" -e "before each spawn of the inspector" -e "inspector's spawn prompt" -e "Spawn once per work item" -e "The inspector spawned beside the next run" -e "the spawn beside it" -- tests`; read `skills/code-review/gate-to-pull-request.md:503-519`
```

Why it matters: `1a0692de0` rewrote each sentence that ordered a later run of the inspector with "spawn … again". The rule of `skills/code-review/orchestration.md:72` has an inspection after the work item's first resume the inspector that ran last. These sentences still describe that run as a spawn, and none of them contains "again":

- `agents/inspector.md:4`, the definition's description, which the orchestrator reads when it picks the agent: "Spawn once per work item, before the pull request opens". A run can now hold a fresh spawn at the threshold, after the posting, or where the harness cannot resume, beside resumed re-runs, so "once" is false.
- `skills/code-review/gate-to-pull-request.md:186`: "name `<scratchpad>/<work-item-id>/issue.md` in every spawn of the inspector the run makes: this one, each one again that this section gives, and the one after a merge". A resume of a later run is no spawn, so the order stops reaching it.
- `skills/code-review/gate-to-pull-request.md:315`: "naming that directory in the inspector's spawn", and `skills/verify/orchestration.md:172`: "names that directory in the inspector's spawn". Both hand the kept output to the run after a failed gate.
- `skills/code-review/gate-to-pull-request.md:330`: "The inspector spawned beside the next run reads `inspection.md`".
- `skills/code-review/gate-to-pull-request.md:391`: "the broad gate again and the spawn beside it, with no round". It stands in the paragraph where `1a0692de0` wrote "start the inspector beside it" two lines above, so the paragraph now uses both words for one act.
- `skills/code-review/orchestration.md:189`: "the doubt goes into the inspector's spawn prompt".
- `docs/running/the-broad-gate.md:224`, in the policy root: "The orchestrator runs the preflight at the commit each spawn of the inspector audits, the spawn after a repair of the records alone among them, so the arm has read the records before every audit". The skill's paragraph at `skills/code-review/gate-to-pull-request.md:503` has the preflight precede a resume "either way". The policy root names the spawn alone. Its conclusion, "before every audit", no longer follows from its own words.
- `docs/running/what-a-script-gates.md:122`, in the policy root's table of checks: the records arm runs at "the preflight, before each spawn of the inspector".

The lead "Every spawn of the inspector follows the preflight" and the sentences "Each spawn of this paragraph follows the preflight" stand. The paragraph they open or cite says, at `skills/code-review/gate-to-pull-request.md:510-514`, that each later run is a resume or a fresh spawn and that the preflight precedes it either way. `tests/behaviour/test_the_inspector_inspects.py` cites that lead by its words. A break run here showed the regex that this file's `TestPreflightBeforeEachSpawn` reads still holding the paragraphs that now say "start" (*Probes*). The sentences that start the work item's first inspector, as `skills/implement/orchestration.md:99` and `docs/running/the-broad-gate.md` *One act, one owner* do, describe a fresh spawn and stand. No case pins a sentence of this finding's list.

```markdown
<!-- agents/inspector.md:4, the description -->
  The final, independent inspector. Spawn for the work item's first
  inspection, before the pull request opens, and resumed or spawned again for
  each later run as `skills/code-review/orchestration.md` gives: once the build
  and any review rounds have ended and the

<!-- skills/code-review/gate-to-pull-request.md:186 -->
name `<scratchpad>/<work-item-id>/issue.md` in the prompt of every run of the
inspector the run makes, resumed or spawned: this one, each one again that this
section gives, and the one

<!-- skills/code-review/gate-to-pull-request.md:315 -->
naming that directory in the prompt that starts the inspector. Where the failure form ends

<!-- skills/code-review/gate-to-pull-request.md:330 -->
pull request.** gives it. The inspector started beside the next run reads

<!-- skills/code-review/gate-to-pull-request.md:391 -->
gate again and the inspector's start beside it, with no round. The orchestrator's broad

<!-- skills/code-review/orchestration.md:189 -->
prompt that starts the inspector, since the inspector reads that close at step 4 of

<!-- skills/verify/orchestration.md:172 -->
  `HEAD` is the file `suite.txt`, and it names that directory in the
  prompt that starts the inspector. The inspector runs each file again

<!-- frame/design.md ## Rule changes, two operations added -->
- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: The orchestrator runs the preflight at the commit each spawn of the inspector audits, the spawn after a repair of the records alone among them,
  to: The orchestrator runs the preflight at the commit each run of the inspector audits, resumed or spawned, the run after a repair of the records alone among them,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the preflight, before each spawn of the inspector, and the broad run
  to: the preflight, before each run of the inspector, resumed or spawned, and the broad run
```

```aicd
verdict: fixed 458a3153f
answer: By the same decision the sentences stand under the rule's definition of the word spawn and no Rule changes operation is added: skills/code-review/gate-to-pull-request.md:186, :315, :330 and :391, skills/code-review/orchestration.md:189, skills/verify/orchestration.md:172, docs/running/the-broad-gate.md:224 and docs/running/what-a-script-gates.md:122. The one sentence the definition does not reconcile is the description in agents/inspector.md, which said Spawn once per work item, a count a resumed or later run makes false beyond the word. It now reads that the inspector is spawned for the work item's first inspection and started again for each later one as skills/code-review/orchestration.md gives, and the case test_the_word_spawn_of_another_text_means_the_rule pins both the new opening and that the old one is gone; it was seen red with agentic red --from 8dfe350ef over agents/inspector.md, 1 failed and 7 passed there, exit 0 at HEAD. The paragraphs of gate-to-pull-request.md that start the inspector keep the preflight citation that TestPreflightBeforeEachSpawn pins. The search is the round's script and is a sample, and the part it did not reach is a sentence that starts an inspection in other words.
location: `agents/inspector.md`, `tests/text/test_a_later_round_resumes_its_agent.py`
```

## Confirmations

```aicd
confirms: round-1#3
```
What holds: `agents/inspector.md:436-440` now reads that each read and each run the re-run rule gives is taken again at HEAD, and that a claim of the earlier audit the rule does not reach stands as it does for an inspector spawned fresh. That is the paste-ready fix, and it gives a resumed inspector one reading, the fresh one's (read). `tests/text/test_a_later_round_resumes_its_agent.py:107-113` pins both clauses, and deleting either fails its `in` assertion (read). The close names no replaced mechanism, no race and no `recurs:` line, so the fix owes no list.

What matched: the merge of the base. `git show --cc 65b611f01` printed no hunk, so git resolved no path. The merge brought `skills/commit-pr-convention/SKILL.md`, `skills/verify/SKILL.md`, `skills/writing-style/SKILL.md`, `tests/behaviour/test_chain_hooks_hardening.py` and #2075's records. None of them holds a sentence of this work's rule or of the classes of findings 2 and 3 (executed, `later_runs.py` printed none of those paths). The row of `frame/plan.md` *Judgments of the run* that names the merge states those paths (read).

What matched: the fix diff's seams hold. The cases the fixes re-pointed assert the new words, and `SPAWNS_THE_INSPECTOR` in `tests/behaviour/test_the_inspector_inspects.py:1476` gained the "start" spellings. With the preflight citation removed from the paragraph of `skills/code-review/gate-to-pull-request.md:205-216`, `TestPreflightBeforeEachSpawn` failed (executed, *Probes*), and the file was put back.

## Nits

| What differs | Location |
|---|---|
| G6 still reads "where the orchestrator spawns it" of the verifying round and "several paragraphs that say 'spawn the inspector again'". The section is dated to `a35a89a90`, which held those words, and the sentence added to G6 names the five further starts | `frame/design.md` *Grounding* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the plugin's `Stop` hook holds an unattended turn while a resumed agent runs, as it holds one for a spawned agent. It reads the harness's `background_tasks`, and whether a resume is listed there is the harness's behaviour, which no file of the tree states | `hooks/wait-for-spawned-agents.py:120`, `docs/running/the-run.md:214` | the orchestrator, by a run on the real path of an unattended resume |
| Done when 2, and Q1: the cost of each later round and inspection under the rule | `gaps.md` `## Not verified`, row 1; `frame/questions.md` Q1 | the next milestone's orchestrator, a later act after the release |
| The full suite, the repository-wide lint and the typecheck at `1a0692de0`: `unverified` | `gaps.md` `## Not verified`, row 2 | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| `git -C <clone> grep -n -F "An act of any of the three" -- skills tests` (round 1's finding 1, run again) | exit 1, nothing printed: the old bullet is gone |
| `python3 <scratch>/../round-1/flat_spawns.py` from `<clone>` (round 1's finding 2, run again) | four paragraphs: `skills/code-review/orchestration.md` paragraphs 1 and 20, `skills/implement/before-the-preflight.md` paragraph 9 and `skills/implement/decisions-after-the-frame.md` paragraph 6, which finding 2 of this round names. None of the five sentences round 1 named |
| `python3 <scratch>/later_runs.py` from `<clone>` | 150 clauses, each read: findings 2 and 3 name the ones that say something other than the rule |
| Break: the sentence "Each spawn of this paragraph follows the preflight, as the paragraph opening **Every spawn of the inspector follows the preflight** below states." taken out of `skills/code-review/gate-to-pull-request.md:214` through `Edit`, then `bin/test tests/behaviour/test_the_inspector_inspects.py -q -k TestPreflightBeforeEachSpawn -p no:xdist` | 1 failed, 2 passed: `test_each_paragraph_that_spawns_the_inspector_cites_it` named the paragraph. Put back through `Edit`, and `git status --porcelain` printed nothing |
