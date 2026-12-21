# Review round 2: 1797814042-a-fact-stands-in-one-record

```aicd
target: 55dfe01a2, fixes 55157c795..55dfe01a2
```

This round verifies round 1. It read `trail/rounds/round-1.md` first, then issue #2065 through `gh issue view 2065 --json body,comments`, which returned the body as folded on 2026-12-21 and its one comment, then `routing.md`, then the range `55157c795..55dfe01a2`. That range holds the two fix commits `4acc4e586` and `4ca604776`, and the orchestrator's frame rewrites `361c19f90` and `55dfe01a2`. The round worked in the branch's own worktree at `55dfe01a2`, whose status was clean, and ran nothing that writes. `agentory/parity.json` is not declared, so no parity review ran.

Carried from round 1 and not re-established: the four seams of the build's diff and their breaks, since the fix diff touches none of them; the reading of `gaps.md:10` as a later act; and round 1's row of `## Not judged` on *Asked* item 2, which stays the orchestrator's. Every verdict below was reached at this round's target.

## Findings

### 1. The records arm's refusal of a row spelt `before the preflight` names two of its three closings, and leaves out a run only a person can take

```aicd
severity: should
kind: unforeseen defect
location: `skills/verify/scripts/gate_records.py:142-149`, `tests/skills/test_gate_records.py:150-154`
evidence: executed `python3 skills/verify/scripts/gate_records.py --base 7616bad68`; executed `git grep -n -e 'closes before the preflight' -e 'only a person can take' -- agents skills docs templates lib`; read `skills/implement/before-the-preflight.md:29-47`
reopens: round-1#1
```

Why it matters: round 1's close of this finding holds for `BY_HAND` and for the route of a later act, and not for every route of the section the message cites. The old `BEFORE_PREFLIGHT` ended "or it takes the opening of its kind with what that kind owes". That clause covered every other closing at once, a run only a person can take among them, which the old rules respelt `a person, Q<n>`. The fix replaced it with the route of a later act alone. The rewritten section, `skills/implement/before-the-preflight.md:29-47`, gives a row of this spelling three ways out:

- the orchestrator takes the run and closes the row;
- where the phase's *Verified by* cell gives the run to a later act, it closes the row `` recorded in `frame/plan.md` `` and opens it again through `agentic open-row --answer later-act`;
- where only a person can take the run, it closes the row `` recorded in `frame/questions.md` ``, since a person's run is a row of `frame/questions.md` and no row of the memo (H2).

The message names the first two only. The orchestrator reads this message at its preflight, and the round's run of the arm at the target printed it for this work item's own `gaps.md:9`. An orchestrator holding a row for a run on a platform its machine lacks finds no route in the message. It can still take the second route by rewriting the *Verified by* cell in place, which H1 lets it do. That route opens a memo row for a person's run, which is the pair H2 removes. The case at `tests/skills/test_gate_records.py:150-154` pins the two routes and not the third.

The search above is a sample, as contract rules 12 and 19 call a search on words. It printed one refusal that names how a row of this spelling closes, this constant, and the docstring line `skills/verify/scripts/gate_records.py:24`, which names no route. Contract rule 14 asks that the new text be pinned in the same commit.

```python
# skills/verify/scripts/gate_records.py
BEFORE_PREFLIGHT = (
    "the row is spelt `{opening}`, so it closes before the preflight: its "
    "answerer takes the run and closes it with `agentic close-row`; where "
    "the phase's *Verified by* cell gives the run to a later act, it closes "
    "the row on `frame/plan.md` with `agentic close-row --record` and opens "
    "it again with `agentic open-row --answer later-act`; and where only a "
    "person can take the run, it closes the row on `frame/questions.md` with "
    "`agentic close-row --record`, as "
    "`skills/implement/before-the-preflight.md` *Orchestrator: the runs on "
    "the real path* states"
)
```

The case `Test_answerers.test_refuses_the_row_of_2a7d2e5c_spelt_before_the_preflight` gains `assert "on `frame/questions.md` with `agentic close-row --record`" in said`. Its assertion `"closes it with `agentic close-row`" in said` still holds under the text above.

```aicd
verdict: fixed 110bedcae
answer: The orchestrator made this fix after the last round, by the row *No fix that no round reads*: the tail is small by count, one counted path, and the inspector reads it. `BEFORE_PREFLIGHT` now names the three closings `skills/implement/before-the-preflight.md` *Orchestrator: the runs on the real path* gives, as the record's paste-ready text gave it, and `Test_answerers.test_refuses_the_row_of_2a7d2e5c_spelt_before_the_preflight` pins the third with the assertion the record gave. Shown red: `agentic red --from 55dfe01a2 --tests "bin/test tests/skills/test_gate_records.py -q -k spelt_before_the_preflight" skills/verify/scripts/gate_records.py` gave 1 failed at 55dfe01a2's script and exit 0 at HEAD. `bin/test tests/skills/test_gate_records.py -q` gave 96 passed. The finding's search, rerun at HEAD, prints the constant, the docstring line `skills/verify/scripts/gate_records.py:24`, which names no closing, and three lines of rule text that state the closings and are no refusal.
location: `skills/verify/scripts/gate_records.py`, `tests/skills/test_gate_records.py`
```

### 2. Three sentences of the frame still say a leftover's home takes no row of *Judgments of the run*, which the narrowing of H2 and *Scope* item 5 did not reach

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/plan.md:58`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/plan.md:43`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md:428`
evidence: executed `git grep -n -i -e "leftover" -- agentory/threads/1797814042-a-fact-stands-in-one-record/frame agentory/threads/1797814042-a-fact-stands-in-one-record/gaps.md agentory/threads/1797814042-a-fact-stands-in-one-record/changelog.md`; executed `git show 7616bad68:templates/records/sdd-plan.md`; read `templates/records/sdd-plan.md:39`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md:117-120`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md:222`
reopens: round-1#2
```

Why it matters: round 1's close does not hold because the fact still stands in three more places. `361c19f90` narrowed H2 and *Scope* item 5 to a finding's home, and `4ca604776` narrowed the changelog. The close's `answer:` says the finding's search "was not rerun for hits beyond those the finding names". That search covered no path under `agentory/threads`, so it could not print the frame's other statements. At the target, the template's placeholder at `templates/records/sdd-plan.md:39` names "the home of a leftover that holds no close block, such as a file that fails at the base". These three sentences of the frame say the opposite:

- `frame/plan.md:58`, the *Delivers* cell of phase 1: "a leftover's home and an answer after the batch take no row of *Judgments of the run*". `agentic path` draws this cell into the pull request body, and the inspector holds phase 1 to it.
- `frame/plan.md:43`, row A17: "phase 1 takes the correction rows, the leftovers' homes and the answers after the batch out of the table". The row is a rejected one, but this clause says what the work does.
- `frame/design.md:428`, the `## Removes` row for the placeholder: it removes "the leftover's home" from the placeholder, and its third cell says "No row takes them (H1, H2)". `agentic pr-body` copies `## Removes` into the pull request body. The placeholder at the base, `7616bad68`, held "a leftover's home", and the build kept a narrowed form of it, so the placeholder still gives that row.

An inspector holding the tree to any of the three finds the template naming the row they say is gone, which is the frame-against-tree withhold the issue counts. A search on words is a sample, as contract rules 12 and 19 say. The search above read the whole frame for "leftover", and a statement of the fact that does not use the word would escape it.

```text
frame/plan.md *Phases*, phase 1's Delivers cell, the clause
  "and a leftover's home and an answer after the batch take no row of *Judgments of the run*"
becomes
  "and a leftover finding's home and an answer after the batch take no row of *Judgments of the run*"

frame/plan.md *Alternatives considered* A17, the clause
  "phase 1 takes the correction rows, the leftovers' homes and the answers after the batch out of the table"
becomes
  "phase 1 takes the correction rows, the homes of findings moved out of the run and the answers after the batch out of the table"

frame/design.md ## Removes, the row whose Coordinate is `templates/records/sdd-plan.md` *Judgments of the run*
  first cell:  "The correction row's opening, the home of a finding moved out of the run and the answer after the batch in the placeholder of *Judgments of the run*"
  third cell:  "No row takes them (H1, H2); the home of a leftover that holds no close block stays in the placeholder"
```

These are frame sentences, so the orchestrator rewrites them in place, as it did at `361c19f90`.

```aicd
verdict: fixed 2584e5069
answer: The orchestrator rewrote the three frame statements in place with the record's text: phase 1's *Delivers* cell and A17 of `frame/plan.md`, and the `## Removes` row of `frame/design.md` for the template's placeholder. The class is every statement in the work item's records that a leftover's home takes no row of *Judgments of the run*: `git grep -n -i leftover` over the frame and `changelog.md`, rerun at HEAD, prints no other such statement; line 264 of `frame/design.md` is an operation's `from`, the text as it stood. The same commit rewrote the changelog's refusal of a held text to both directions, which round 1's nit rewrote in operation 19's `to` and the round did not reach in `changelog.md`. The commit touches the work item's records alone, so the inspector reads it.
location: `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/plan.md`, `agentory/threads/1797814042-a-fact-stands-in-one-record/frame/design.md`, `agentory/threads/1797814042-a-fact-stands-in-one-record/changelog.md`
```

## Confirmations

What matched: whether what worked before still works. The fix diff changes the text of two refusals, one template placeholder and one row of `docs/running/what-a-script-gates.md`, and the assertions that pin them. No condition under which either refusal fires changed: the records arm at the target still exits 1 on `gaps.md:9` alone, now with the new `BEFORE_PREFLIGHT` text (executed, *Probes*). The same run shows that operation 19's `to` and its document agree, since the arm reads each operation of `## Rule changes` against its document and refused none. Round 1's nit is corrected (executed).

What matched: whether the tests protect the change. Each new assertion of `tests/skills/test_close_row.py:305`, `:350` and `:368`, `tests/skills/test_gate_records.py:151-154` and `tests/text/test_the_rules_have_one_owner.py:1152` names words the replaced text did not hold, so each fails against the text before the fix. The round read this, and it agrees with the `agentic red` runs the close blocks report (read). The fix diff touches no seam the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* names: it changes no call, no wiring and no behaviour a case held, so it owes no break.

What matched: the class of round-1#1's other message. `BY_HAND` at `skills/implement/scripts/close_row.py:141-146` names `agentic close-row --taken-at <commit>`, which `skills/implement/before-the-preflight.md:77-84` gives for a run taken in another repository's tree. Round 1's search, run again at the target, prints no other refusal or docstring that tells a party to write a memo opening by hand. It prints the same hits the close's `answer:` lists (executed). Claimed in that `answer:`: "the module docstring of `close_row.py`" was reworded. Found: the module docstring of `skills/implement/scripts/close_row.py` held no such sentence at `55157c795`, and what the fix reworded is the comment above `BY_HAND` at `:137-140`. The claim stands in a close block no later step acts on, so it gives no finding.

What matched: the suite's `unverified` label is honest. `gaps.md:7` gives the broad gate to the broad run and `gaps.md:8` gives the Linux and Windows cases to the pull request checks of `.github/workflows/test.yml`, and the fix pass changed neither row (read).

The chain check, run with `--worktree`, printed notices at lines 249, 256, 288, 350 and 370 of `frame/design.md` `## Rule changes`. None of those operations changed in this round's range. Each notice names a case that holds a citation or a fragment the operation's `from` held, such as "`frame/plan.md` *Judgments of the run*", "step 4 of `agents/inspector.md`" or "the row of `". The documents still hold those words in other sentences. The one longer pin, "names the home and the party" at `tests/text/test_the_rules_have_one_owner.py:1141`, asserts that the words are absent. No notice names a pin of a rule's wording, or a `to` that repeats a passage another file keeps, so the round takes no finding from them. The check refused nothing else in this record, and printed no line for the `File length` key, which `agentory/config.json` does not set.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|

## Probes

| Command | Result |
|---|---|
| `python3 skills/verify/scripts/gate_records.py --base 7616bad68` in `<root>` at `55dfe01a2`, round-1#1's `evidence: executed` line run again | exit 1, one line: `gaps.md:9`, the row spelt `before the preflight`, refused with the new `BEFORE_PREFLIGHT` text |
| `git grep -n -i -e 'respel' -e 'takes another opening' -e 'takes the opening' -e 'spelt in the opening' -e 'by hand' -- agents skills docs/running docs/forms lib templates`, round-1#1's search run again | no hit names a memo opening a party writes by hand, beyond the six the close's `answer:` lists |
| `git grep -n -F 'Judgments of the run' -- agents skills docs/running docs/forms docs/checks docs/layout templates hooks lib` and `git grep -n -i -e 'leftover' -e 'moved to' -e 'moves out' -- skills agents docs/running docs/forms templates`, round-1#2's searches run again | 77 and 22 lines; the hits on a leftover's home are `templates/records/sdd-plan.md:39`, `docs/running/the-run.md:175` and `docs/running/the-agent-set.md:283`, and the last two send a finding's home to its close block |
| `git grep -n -i -e "leftover" -- <the work item's frame, gaps.md and changelog.md>` | the three statements of finding 2 at `frame/plan.md:43`, `:58` and `frame/design.md:428`, beside the narrowed `frame/design.md:117`, `:201`, `:222` and `changelog.md:7` |
