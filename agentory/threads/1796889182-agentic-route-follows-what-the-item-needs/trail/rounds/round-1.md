# Review round 1: 1796889182-agentic-route-follows-what-the-item-needs

```iadd
target: f6c9d35f3 against origin/release/next
```

This is the work item's first round, so nothing was carried from an earlier record: every fact below was opened or run at the target. The work item has no `agentory/parity.json`, so no comparison with an original is owed. The round read issue #1929 and its comment, `routing.md`, the frame, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole, and the diff of `skills/implement/orchestration.md`, `skills/code-review/orchestration.md` and `tests/behaviour/test_waiver_decided_at_start.py` against the base.

## Findings

### 1. A plan of more than one phase sends the build to a crafter as a step, where the plan's chosen row has the orchestrator weigh it

```iadd
severity: should
kind: decision changed
location: `skills/implement/orchestration.md:765-772`, `skills/implement/orchestration.md:875-877`, `tests/behaviour/test_waiver_decided_at_start.py:782-808`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/changelog.md:3`
evidence: read `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md:21`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md:10`, `skills/implement/orchestration.md:765-772`, `skills/implement/orchestration.md:875-877`; executed `git grep -n -F 'more than one phase' -- .` and `git grep -n -F 'there the row' -- .` at the target
```

Why it matters: every orchestrator under `agentic` reads the **Implementation** bullet when it writes the `Implementation` row, and the raise paragraph once the frame is drawn. The chosen row of `frame/plan.md` *Alternatives considered* (`frame/plan.md:21`) names the failure of this design, "A plan of two short phases reads as the signal, and the orchestrator spawns a crafter the build did not need", and answers it with "The text gives the signal as what the orchestrator weighs and not as a step, so it may keep such a build". The `Grounding` row of `frame/design.md:10` says the same of every criterion: "none as a step to run". The built text does not keep that answer.

- The bullet, at `skills/implement/orchestration.md:766-768`, reads "The signal of that is a plan of more than one phase, each built and verified before the next, and there the row reads `crafter`". "there" reads as wherever the plan has more than one phase, so the phase count decides the row and nothing is weighed.
- The raise, at `skills/implement/orchestration.md:875-877`, reads "`Implementation` `the session` takes `crafter` where the frame, once drawn, holds a plan of more than one phase". That sentence is the "when X, do Y" form `skills/core/SKILL.md` *A rule is guidance for a judgment, not a sequence to execute* says can only be executed. A framer's plan of two short phases then sends the build to a crafter, the 2.3-times cost the bullet itself cites. That is the result the chosen row says the text avoids, and that the issue's Asked 1 ("the orchestrator's own build where the diff fits its context") asks to avoid.

The `to` of `## Rule changes` for `docs/running/the-agent-set.md` already calls the criterion "a judgment ... read off the phases of the plan", so only the skill's two sentences, the cases that pin them and the changelog's sentence state it as a rule. `git grep -n -F 'more than one phase' -- .` printed these places: `skills/implement/orchestration.md:876`, `tests/behaviour/test_waiver_decided_at_start.py:783`, `:787` and `:804`, the changelog at line 3, `frame/design.md:81` and `frame/plan.md:21`. It also printed `skills/implement/framing.md:232` and `tests/text/test_a_frame_names_what_the_build_fills.py:156`, which speak of handovers and not of the route. S2 at `frame/design.md:81` names a "signal", which the fix keeps, so the frame needs no edit. The search is a sample under contract rule 12, and it does not find a sentence that states the criterion in other words.

```text
skills/implement/orchestration.md, the Implementation bullet (lines 765-772):

- **Implementation**: `the session`, unless the build is more than the
  orchestrator can hold beside the run. The signal the orchestrator weighs
  for that is a plan of more than one phase, each built and verified before
  the next, and where it judges the phases more than it can hold, the row
  reads `crafter`, which `docs/running/the-agent-set.md` *What a spawn
  costs* gives the grounds of. A count of lines or files is no ground for
  `crafter` on its own: one plain session built each diff of the benchmark's
  lean side, and a crafter cost 2.3 times a plain session given the same
  frame (`docs/experiments/2026-12-10-iadd-against-vanilla.md`).

The same file, the raise (lines 875-877), the sentence becomes:

that. `Implementation` `the session` takes `crafter` where the frame, once
drawn, holds a plan of more than one phase that the orchestrator judges more
than it can hold beside the run, as the **Implementation** bullet weighs it.

tests/behaviour/test_waiver_decided_at_start.py, add to
test_the_implementation_bullet_reads_the_phases_and_no_count:

    assert "where it judges the phases more than it can hold" in bullet
    assert "and there the row reads" not in bullet

and to test_a_route_is_raised_to_a_crafter_or_the_full_default:

    assert "that the orchestrator judges more than it can hold" in raised

changelog.md, line 3: "`crafter` where the plan has more than one phase
rather than by the size of the diff" becomes "`crafter` where the
orchestrator judges the plan's phases more than it can hold beside the run,
rather than by the size of the diff".
```

```iadd
verdict: fixed c8b7db4d1
answer: The paste-ready text was applied: the **Implementation** bullet now names a plan of more than one phase as "the signal the orchestrator weighs", and the row reads `crafter` "where it judges the phases more than it can hold"; the raise reads "a plan of more than one phase that the orchestrator judges more than it can hold beside the run, as the **Implementation** bullet weighs it". The two cases gained the assertions the finding gives, and `changelog.md` line 3 reads "where the orchestrator judges the plan's phases more than it can hold beside the run". `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_docs_line_wrap.py -q` gave `104 passed`; `frame/plan.md`'s `chosen` row and S2 already name a weighed signal, so no frame statement changes
location: `skills/implement/orchestration.md`, `tests/behaviour/test_waiver_decided_at_start.py`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/changelog.md`
```

### 2. The paragraph on what no route drops says every work item takes the inspection and the broad run, and predicts when #1922 decides

```iadd
severity: should
kind: unforeseen defect
location: `skills/implement/orchestration.md:850-857`, `tests/behaviour/test_waiver_decided_at_start.py:821-831`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md:86`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md:28`
evidence: read `skills/implement/orchestration.md:621-622`, `skills/implement/orchestration.md:816-817`, `skills/implement/orchestration.md:850-857`, `docs/running/the-review-and-parity-arms.md:111-113`; executed `git grep -n -F 'Every work item takes' -- .` and `git grep -n -F '#1922' -- skills agents docs/running templates tests` at the target
```

Why it matters: the paragraph is the text every orchestrator under `agentic` reads when it routes. Two of its sentences do not hold.

- "Every work item takes the inspector's cleared inspection, the broad run, and the records ..." (`skills/implement/orchestration.md:851-853`) is a universal about every work item. `skills/implement/orchestration.md:621-622` says that under `stop before the pull request` "nothing runs at the end", and `docs/running/the-review-and-parity-arms.md:111-113` says the broad run's record "is owed when a pull request opens". The **Destination** bullet (`skills/implement/orchestration.md:816-817`) gives `stop before the pull request` under `agentic` where the issue or the person asks for the branch back. An orchestrator on such an item reads two instructions that disagree, and on one reading it spends a broad run and an inspection on a branch it hands back. The core's rows hold the two at the pull request ("No pull request without a cleared inspection"), and the table row at `skills/implement/orchestration.md:846` scopes them the same way: "a work item whose pull request opens without ...".
- "Whether a route may drop one of them is decided on the plugin's issue #1922 ... after the benchmark runs again" (`skills/implement/orchestration.md:854-857`) predicts the state after a later act: the benchmark's second run and a decision taken on an issue. Contract rule 19 holds such a sentence the same way as a value outside the branch, because those acts make no commit on this branch. Once #1922 decides to keep all three, no change edits the paragraph, and it goes on saying the decision is pending. The chosen row at `frame/plan.md:28` weighs this ("The sentence on #1922 goes stale once that decision is taken, and the work that takes the decision rewrites it"), but a decision that keeps the three rewrites nothing. The issue's Asked 2 asks the text to name where the decision is taken, and it does not ask the text to say when.

`git grep -n -F 'Every work item takes' -- .` printed only `skills/implement/orchestration.md:851`. `git grep -n -F '#1922'` over `skills agents docs/running templates tests` printed `skills/implement/orchestration.md:855` and `tests/behaviour/test_waiver_decided_at_start.py:823` and `:828`. The frame states the timing at `frame/design.md:86` (S7, "after the benchmark is run again") and at `frame/plan.md:28`. Once the text changes, the target contradicts both sentences, which the inspector reads, so the fix pass owes them too, through a fold where the framer's text changes. `changelog.md:3` goes out as a published release's note, which contract rule 19 lets stand. The searches are a sample under contract rule 12.

```text
skills/implement/orchestration.md, lines 850-857:

**No route drops the inspection, the broad run or the records the checks
read.** Every work item keeps the records under `agentory/threads/` that the
checks of the invariants read, `routing.md` among them, and its pull request
opens only on the broad run and the inspector's cleared inspection, as
`skills/core/SKILL.md` *Judgment is not licence to skip a party* holds them.
An item answered `stop before the pull request` owes the two when its pull
request opens. Whether a route may drop one of them is the plugin's
decision, taken on its issue #1922 against the benchmark of 2026-12-10, and
no orchestrator decides it for an item.

tests/behaviour/test_waiver_decided_at_start.py,
test_under_agentic_names_what_no_route_drops: the assertion on
"decided on the plugin's issue #1922" becomes

    assert "taken on its issue #1922" in kept
    assert "after the benchmark runs again" not in kept
    assert "its pull request opens only on the broad run" in kept
    assert "Every work item takes" not in kept

and its docstring says the decision is placed on #1922 with no time named.

frame/design.md S7 (line 86): "It says that whether a route may drop one of
them is decided on #1922, the issue that holds the benchmark, after the
benchmark is run again" becomes "It says that whether a route may drop one
of them is the plugin's decision, taken on #1922, the issue that holds the
benchmark", and the row adds "It holds the inspection and the broad run at
the pull request, and an item answered `stop before the pull request` owes
them when its pull request opens".

frame/plan.md line 28, the Failure scenario cell: "The sentence on #1922
goes stale once that decision is taken, and the work that takes the
decision rewrites it" becomes "The sentence names where the decision is
taken and not when, so the decision leaves it true whichever way it goes".
```

```iadd
verdict: fixed c8b7db4d1
answer: The paragraph now reads as the finding's fenced block gives it: every work item keeps the records the checks read, its pull request opens only on the broad run and the inspector's cleared inspection, an item answered `stop before the pull request` owes the two when its pull request opens, and the decision is "the plugin's decision, taken on its issue #1922 against the benchmark of 2026-12-10", with no time named. The case asserts the four phrases the finding gives. The frame's statements went to the framer as a decision, and its fold `62121256c` rewrote S7, the *Grounding* row of the core's clause, and the `chosen` row's Approach and Failure scenario cells. `changelog.md` now says the three stay at every pull request (`a later commit of this pass`)
location: `skills/implement/orchestration.md`, `tests/behaviour/test_waiver_decided_at_start.py`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md`
```

### 3. `## Removes` does not name the case the build removed

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md:106-113`
evidence: read `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/trail/phases/phase-1.md:7`, `CONTRIBUTING.md:416-424`, `CONTRIBUTING.md:441-446`; executed `git diff 7937740c6..f6c9d35f3 -- tests/` at the target
```

Why it matters: `CONTRIBUTING.md:420-424` says what a work item removes is listed under `frame/design.md` `## Removes`, and `CONTRIBUTING.md:441-446` says `agentic pr-body` copies that section into the pull request body. The diff removes `test_the_planning_bullet_counts_two_editions_as_one_document` from `tests/behaviour/test_waiver_decided_at_start.py`, which pinned the clause "counting a document kept in two languages as one document" (#1704, A4). The four rows of `## Removes` at `frame/design.md:110-113` do not name it. The phase record claims the gap (`trail/phases/phase-1.md:7`: "The case is removed with the clause"), and the diff matches that claim. But the phase record is not copied into the body, so the body's reader is not told that a case went. This item's own S4 makes a removed test the signal for the full default of rounds, which makes the omission matter more here.

```text
frame/design.md ## Removes, a row after row 1:

| The case that pinned the **Planning** bullet's clause counting a document kept in two languages as one document (#1704, A4) | `tests/behaviour/test_waiver_decided_at_start.py#test_the_planning_bullet_counts_two_editions_as_one_document` | It can go with the ground of row 1: once no count of documents is a ground for `framer`, the clause has nothing to count, and `test_the_planning_bullet_gives_a_framer_to_an_open_choice_and_counts_nothing` holds that no count of documents stands in the bullet |
```

```iadd
verdict: fixed 62121256c
answer: The framer's fold added a `## Removes` row for `tests/behaviour/test_waiver_decided_at_start.py#test_the_planning_bullet_counts_two_editions_as_one_document`, at the end of the table so row 3 keeps its number, naming the behaviour it held and that `test_the_planning_bullet_gives_a_framer_to_an_open_choice_and_counts_nothing` holds that no count of documents stands after; *Scope* item 7 now names both cases `## Removes` takes
location: `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/design.md`
```

### 4. The `frame/plan.md` *Phases* row has six cells, so `agentic path` reads none of its phases

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md:37`
evidence: executed `python3 skills/code-review/scripts/run_path.py agentory/threads/1796889182-agentic-route-follows-what-the-item-needs` in a clone at the target; read `skills/code-review/scripts/run_path.py:499-504`
```

Why it matters: the Status cell of a phase row is a field a script reads (`skills/code-review/scripts/run_path.py:499-504` reads the cell at the `Status` header's index). The commit `f6c9d35f3` filled the cell by writing the commit after a second pipe where the empty Status cell stood, so the row now ends with two pipes side by side and then the Status text. That leaves an empty fifth cell and puts `built 032c4f378` in a sixth cell the header does not have. `agentic path` at the target prints "has a `Phase | Stands on | Delivers | Verified by | Status` table that stops at `| 1 | ...`, which is not a 5-cell row ... every row below it would go unread". Its drawing then shows "phases not read", so a person following the run is told the phase is not there. A renderer that drops the extra cell shows the Status as empty.

```text
frame/plan.md line 37, the end of the row:

... who is asked before it runs (`routing.md` *Why this way*) | built `032c4f378` |
```

```iadd
verdict: fixed c8b7db4d1
answer: The doubled pipe is gone, and the row ends `| built `032c4f378` |` with five cells; `grep -c '|| built'` on the file prints 0
location: `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md`
```

### 5. No case holds the Review bullet's sentence that *Why this way* says which reading the item takes

```iadd
severity: should
kind: promise not shown
location: `tests/behaviour/test_waiver_decided_at_start.py:724-751`
evidence: executed the probe `test_tmp_sentences.py` (the *Probes* row below), which took "*Why this way* says which the item takes." out of `skills/implement/orchestration.md:786-787` and ran `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`: `50 passed`
```

Why it matters: S4 at `frame/design.md:83` promises "*Why this way* says which of the two the item takes", and its *Verifiable how* cell names a case of *Scope* item 7. The `Review` row has two answers and no third, and `frame/plan.md:16` rejects a third answer because "*Why this way* says which reading the item takes, and the inspector reads it against the diff". So this sentence is the only record of whether a chain item takes one review or the default of three, both for the orchestrator that weighs ending the rounds at round 1 and for the inspector (`frame/design.md` G7). The probe took the sentence out and the module stayed green. Each of the other sentences it took out (the one review capping nothing, "where a change is both", both new raises, the count of documents, "no orchestrator decides it") turned the module red.

```python
# tests/behaviour/test_waiver_decided_at_start.py,
# test_the_review_bullet_routes_by_what_the_item_needs, beside the other
# assertions on `bullet`:
    assert "*Why this way* says which the item takes" in bullet
```

```iadd
verdict: fixed c8b7db4d1
answer: `test_the_review_bullet_routes_by_what_the_item_needs` now asserts "*Why this way* says which the item takes" in the bullet, beside the assertion on "where a change is both"; the module gives `50 passed` at `c8b7db4d1`
location: `tests/behaviour/test_waiver_decided_at_start.py`
```

## Confirmations

What matched: the seven cases the build added or rewrote fail against the base's text. The round restored `skills/implement/orchestration.md` and `skills/code-review/orchestration.md` from `7937740c6` in a clone at the target and ran `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`, which gave `7 failed, 43 passed`, one failure for each new or rewritten case. That matches the phase record's `seen red` claim (`trail/phases/phase-1.md:11`), six failing before the review chain's sentence changed and the seventh after it. Executed.

What matched: at the target, `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py -q` gave `152 passed`. These are the narrow modules of the phase's *Verified by* cell plus the line-wrap module, and S6's cases that read *A small change* stay green unchanged. Executed.

What matched: the new criteria answer Asked 1. The **Planning** bullet (`skills/implement/orchestration.md:754-764`) gives `framer` to an open design choice and states no count of documents. The **Implementation** bullet (`:765-772`) states no count of lines or files as a ground, with the weighing defect of finding 1 aside. The **Review** bullet (`:773-791`) gives one review to every change that neither the issue fixes nor is a refactor of wiring or a removed, moved or narrowed test, and applies no counted clause. Read.

What matched: what the frame keeps still holds at the target. *A small change* (`skills/implement/orchestration.md:683-711`) keeps its heading, its three clauses and their leads, and its closing paragraph still gives the counted clause to `lib/small_change.py` for the commits after the last round record. The readers G4 names were each opened at their cited line: `agents/inspector.md:179-200`, `skills/code-review/orchestration.md:205-226`, `docs/running/the-agent-set.md:280-296`, `skills/code-review/when-a-case-acts.md:56-59` and `docs/checks/the-pull-request-check.md:57-83`. Each cites the subsection for the commits after the last round record, and none cites it for a route. Read.

What matched: the raises and the combinations table still hold. The two existing raises and "A route is not lowered" stand at `skills/implement/orchestration.md:868-885`, and the table under **Three combinations do not stand** (`:842-848`) is unchanged. Only the sentence `## Removes` row 3 names went from below the table, and nothing in the new text has an orchestrator route an item again (S8). Read.

What matched: the core's invariants and their checks are unchanged. The diff touches neither `skills/core/SKILL.md`, `skills/code-review/scripts/chain_check.py`, `lib/small_change.py` nor `agents/inspector.md`. The new paragraph cites the core and restates no invariant. Executed, `git diff --stat 7937740c6..f6c9d35f3`.

What matched: the `from` of each `## Rule changes` operation stands in its file at the target. The chain check, run under `--worktree` before this record was written, refused no operation and printed no notice at a line of `frame/design.md`. Executed.

What matched: `gaps.md` `## Not verified` names the owner for the issue's second *Done when* item. That is the later act and the party the phase's *Verified by* cell gives, the second run of #1922's benchmark by the owner, so the open row is no finding. Read.

Gaps no finding opens, each a coordinate:

- The Review bullet's last sentence, on work never headed for a reviewer and on work whose done is a person's eye (`skills/implement/orchestration.md:787-791`), stands as S3 says it stays, but no case pins it. The probe took it out and the module stayed green. The sentence was unpinned before this diff too, and the diff does not change it.
- "where a change is both, the default holds" (`skills/implement/orchestration.md:786`) reads with "both" as the two kinds the sentence names, each of which already keeps the default. It can also be read, as S4 means, as a change the issue fixes that also removes a test, which the same sentence's "never goes `straight to the PR`" already settles. Either reading leads the orchestrator to the same route.
- `skills/verify/orchestration.md:23-24` still says "the review chain runs three finding rounds by default". It gives the broad gate's timing a reason and routes nothing, so no reader acts on it.
- The **Planning** bullet leaves an issue that neither leaves a choice open nor names the place and what stands there after. That gap stood before the diff, with "fixes the change at its coordinate". The **Review** bullet routes such an item through the chain, so the review side has one reading.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The phase's mutation run, `5 red, 0 survived`, was read and not run again | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/trail/phases/phase-1.md:13` | the orchestrator, should it weigh the claim; finding 1's fix changes two of the mutated sentences |
| The phase boundary set `bin/test tests/text tests/behaviour -q` after its two line-wrap fixes and the added `gaps.md`; the phase record shows the run before the fixes (`3 failed`) and no run after them, and this round ran only the narrow modules | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/trail/phases/phase-1.md:15` | the orchestrator, in the broad run |
| The suite over the whole tree, the repository-wide lint and the typecheck, labelled `unverified` | the whole tree | the orchestrator, in the broad gate |
| Whether an orchestrator acting on the new criteria picks the route the frame expects on owlery#1130, and how often a framer's plan holds more than one phase | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/gaps.md:8` | the repository owner, through the re-measurement of #1922 |

## Probes

| Command | Result |
|---|---|
| In a clone at the target with `skills/implement/orchestration.md` and `skills/code-review/orchestration.md` restored from `7937740c6`: `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` | `7 failed, 43 passed`: the six cases the build added and the case it rewrote failed |
| In a clone at the target: `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py -q` | `152 passed` |
| `test_tmp_sentences.py`, in the round's scratch directory, run once with the clone's interpreter: it took one sentence at a time out of the clone's `skills/implement/orchestration.md`, ran `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`, and put the file back | red (`1 failed, 49 passed`) without "The one review caps nothing ...", "where a change is both, the default holds", the raise to `crafter`, the raise to the default of three, the count of documents, "no orchestrator decides it for an item" and the no-row clause of the **Planning** bullet; green (`50 passed`) without "*Why this way* says which the item takes." and without the Review bullet's sentence on work never headed for a reviewer and work whose done is a person's eye |
| In a clone at the target: `python3 skills/code-review/scripts/run_path.py agentory/threads/1796889182-agentic-route-follows-what-the-item-needs` | exit 0; it names the *Phases* row of `frame/plan.md` "not a 5-cell row" and draws "phases not read" |
