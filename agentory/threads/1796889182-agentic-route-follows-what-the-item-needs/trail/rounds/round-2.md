# Review round 2: 1796889182-agentic-route-follows-what-the-item-needs

```iadd
target: bad02e8b0, fixes f6c9d35f3..bad02e8b0
```

This is a verifying round. It read the range from round 1's target `f6c9d35f3` to `bad02e8b0`: the fix `c8b7db4d1`, the closes `99b18dc39` and `bad02e8b0`, and the framer's fold `62121256c`. The range holds no merge of the base. The round read `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md` whole at the target. The work item has no `agentory/parity.json`, so no comparison with an original is owed. The fix diff adds no case that drives a window or a process.

Facts carried from round 1 and not re-established: the readers of *A small change* that G4 names, and where they stand. The fix diff changes neither those files nor *A small change*. The verdicts below were each reached again at the target.

## Findings

### 1. The docstring of the case on the Implementation bullet still states the crafter signal as a step

```iadd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_waiver_decided_at_start.py:784-786`
evidence: executed `git grep -n -F 'more than one phase' -- .` and `git grep -n -e 'unless the plan' -e 'phases say' -e 'there the row' -- .` at `bad02e8b0`; read `tests/behaviour/test_waiver_decided_at_start.py:783-798`, `skills/implement/orchestration.md:765-773`, `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md:21`
reopens: round-1#1
recurs: round-1#1
```

Why the earlier close does not hold: round 1's finding 1 said the text gave the crafter signal as a step, and it listed `tests/behaviour/test_waiver_decided_at_start.py:783` among the places that state the signal. Its close is `fixed c8b7db4d1`, and it claims that "the two cases gained the assertions the finding gives". The bullet, the raise and `changelog.md` now state a weighed signal, and the new assertions hold that wording. But `c8b7db4d1` changed the case `test_the_implementation_bullet_reads_the_phases_and_no_count` and left its docstring as it was. The docstring still reads "#1929 S2: the session builds unless the plan has more than one phase". That is the reading the `chosen` row at `frame/plan.md:21` rejects, and the reading S2 now rules out: "A plan of more than one phase does not by itself make the row `crafter`". The case and finding 1 share one function, `test_the_implementation_bullet_reads_the_phases_and_no_count`.

Why it matters: the next person or agent that edits this case reads the docstring as the rule the case holds. It may write an assertion that the phase count sets the row, which is the defect finding 1 closed. `skills/core/SKILL.md` *The rule a mechanism is kept against* and contract rule 19 have a change remove, in the same commit, each comment that stood on the old fact. `skills/code-review/SKILL.md` *A paste-ready fix reaches every statement of the fact it repairs* names the docstring of the case a fix changes as one of those statements. Round 1's snippet did not name the docstring, so the gap began in round 1's record and the fix pass carried it forward. The fix pass was also bound to the docstring by its own rule.

The two searches printed, outside the round records, the skill's two weighed sentences at `skills/implement/orchestration.md:767` and `:878`, S2 at `frame/design.md:81`, the `chosen` row at `frame/plan.md:21`, and the case's lines `:784`, `:788`, `:792` and `:807`. They also printed `skills/implement/framing.md:232`, `tests/text/test_a_frame_names_what_the_build_fills.py:156` and `skills/verify/scripts/gate_copy.py:161`, which are about handovers and gate copies, not about the route. Only the docstring at `:784` still states the step. The searches are a sample under contract rule 12: they would not find a statement of the fact in other words.

```python
# tests/behaviour/test_waiver_decided_at_start.py, lines 784-786:
    """#1929 S2: the session builds unless the orchestrator judges the plan's
    phases more than it can hold beside the run, a plan of more than one phase
    being the signal it weighs; a count of lines or files is no ground for a
    crafter on its own, and *What the answer writes* cites the bullet and
    states no criterion."""
```

```iadd
verdict: fixed 544d675a2
answer: The docstring of `test_the_implementation_bullet_reads_the_phases_and_no_count` now says the session builds unless the orchestrator judges the plan's phases more than it can hold beside the run, a plan of more than one phase being the signal it weighs; no assertion changed, and the module gives `50 passed`. `git grep -n -F 'unless the plan has more than one phase' -- .` prints only this round's record
location: `tests/behaviour/test_waiver_decided_at_start.py`
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: the paragraph at `skills/implement/orchestration.md:851-859` no longer says that every work item takes the inspection and the broad run. Each work item keeps the records the checks read, and its pull request opens only on the broad run and a cleared inspection. An item answered `stop before the pull request` owes the two when its pull request opens, which agrees with `skills/implement/orchestration.md:621-622`. The paragraph places the decision on #1922 and gives no time for it. The case at `tests/behaviour/test_waiver_decided_at_start.py:825-839` holds each of those phrases. The fold `62121256c` rewrote S7 (`frame/design.md:86`), the *Grounding* row of the core's clause (`frame/design.md:9`) and the `chosen` row (`frame/plan.md:28`), and the target agrees with each of them. `changelog.md:3` now says the decision is taken on #1922 and gives no time. `git grep -n -F '#1922'` over `skills agents docs/running templates tests README.md CONTRIBUTING.md` printed only the paragraph and the case. Against `skills/implement/orchestration.md` restored from `f6c9d35f3`, the case failed on `assert "taken on its issue #1922" in kept`. Executed.

The round also read `frame/plan.md:18`, a `rejected` row that says the decision on the invariants "is taken after the benchmark is run again". That row cites G11, which records the owner's plan as dated 2026-12-10. It gives no step and no reader a time to act on, so the round opens nothing on it.

```iadd
confirms: round-1#3
```
What holds: `## Removes` row 5 (`frame/design.md:114`) names `tests/behaviour/test_waiver_decided_at_start.py#test_the_planning_bullet_counts_two_editions_as_one_document`, the behaviour that case held, and the case that holds what remains. *Scope* item 7 (`frame/design.md:62`) names both of the cases that `## Removes` takes. `git diff 7937740c6..bad02e8b0 -- tests` removes two test functions. One is row 4's `test_a_small_change_takes_the_light_route_by_the_review_bullet`, which was rewritten to S3. The other is row 5's case. So `## Removes` names every case the branch removes. Executed.

```iadd
confirms: round-1#4
```
What holds: the *Phases* row at `frame/plan.md:37` ends `| built `032c4f378` |` and has five cells. At the target, `python3 skills/code-review/scripts/run_path.py agentory/threads/1796889182-agentic-route-follows-what-the-item-needs` exits 0, draws `phase 1`, and no longer prints "not a 5-cell row" or "phases not read". Executed.

```iadd
confirms: round-1#5
```
What holds: `tests/behaviour/test_waiver_decided_at_start.py:745` asserts "*Why this way* says which the item takes" in the **Review** bullet. With that sentence taken out of `skills/implement/orchestration.md:787-788` in the clone, the module gave `1 failed, 49 passed`, and the failure was on that assertion. Round 1's probe gave `50 passed` for the same removal. Executed.

What matched: finding 1's fix in the skill text. The **Implementation** bullet (`skills/implement/orchestration.md:765-773`) names a plan of more than one phase as "the signal the orchestrator weighs", and gives `crafter` "where it judges the phases more than it can hold". The raise (`:877-879`) reads "a plan of more than one phase that the orchestrator judges more than it can hold beside the run". `changelog.md:3` agrees with both. Against the text restored from `f6c9d35f3`, `test_the_implementation_bullet_reads_the_phases_and_no_count` failed on `where it judges the phases more than it can hold`, and `test_a_route_is_raised_to_a_crafter_or_the_full_default` failed on `that the orchestrator judges more than it can hold`. The fold `62121256c` restated S2 (`frame/design.md:81`), S5 (`:84`) and the `chosen` row's Approach cell (`frame/plan.md:21`) as a weighed signal, and the target agrees with each. Round 1's close of finding 1 says the `chosen` row and S2 "already name a weighed signal, so no frame statement changes". At `f6c9d35f3`, S2 read "The signal for `crafter` is a build of more than one phase" and the Approach cell read "unless the build is more than one phase of the plan", so that claim did not hold of the frame then. The fold has since made it hold. Finding 1 above is about the docstring alone. Executed and read.

What matched: the line `routing.md:28` added to *Why this way* says that the item keeps the default of three finding rounds because it removes an existing case, `## Removes` row 5. Row 5 is that case. This is the sentence the **Review** bullet asks *Why this way* to hold (`skills/implement/orchestration.md:787-788`), and the diff bears it out. Read.

What matched: at the target, `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py -q` gave `152 passed`. These are the narrow modules of the phase's *Verified by* cell plus the line-wrap module. Executed.

What matched: the fix diff touches only `skills/implement/orchestration.md`, `tests/behaviour/test_waiver_decided_at_start.py` and the work item's records. It does not touch `skills/core/SKILL.md`, `skills/code-review/scripts/chain_check.py`, `lib/small_change.py` or `agents/inspector.md`, which *Scope* Out keeps unchanged. Executed, `git diff --stat f6c9d35f3..bad02e8b0`.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The phase's mutation run, `5 red, 0 survived`, was taken at `032c4f378`. The fix rewrote two of the mutated sentences, the crafter weighing and what the orchestrator decides of what no route drops, and nobody ran the mutation again | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/trail/phases/phase-1.md:13` | the orchestrator, should it weigh the claim |
| The phase boundary set `bin/test tests/text tests/behaviour -q` at the target; this round ran only the narrow modules | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/frame/plan.md:37` | the orchestrator, in the broad run |
| The suite over the whole tree, the repository-wide lint and the typecheck, labelled `unverified` | the whole tree | the orchestrator, in the broad gate |
| Whether an orchestrator acting on the new criteria picks the route the frame expects | `agentory/threads/1796889182-agentic-route-follows-what-the-item-needs/gaps.md:8` | the repository owner, through the re-measurement of #1922 |

## Probes

| Command | Result |
|---|---|
| In a clone at `bad02e8b0`: `bin/test tests/behaviour/test_waiver_decided_at_start.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_chain_hooks_hardening.py tests/behaviour/test_docs_line_wrap.py -q` | `152 passed` |
| In the clone, with `skills/implement/orchestration.md` restored from `f6c9d35f3`: `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`, then the file put back | `3 failed, 47 passed`: the Implementation bullet case, the raise case and the case on what no route drops, each on an assertion the fix added |
| In the clone, with "*Why this way* says which the item takes." taken out of `skills/implement/orchestration.md`: `bin/test tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist`, then the file put back | `1 failed, 49 passed`, on `test_the_review_bullet_routes_by_what_the_item_needs` at the assertion on that sentence |
| In the clone: `python3 skills/code-review/scripts/run_path.py agentory/threads/1796889182-agentic-route-follows-what-the-item-needs` | exit 0; it draws `phase 1` and prints no 5-cell notice |
