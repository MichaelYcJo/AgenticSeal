# Review round 2: 1797829130-a-should-is-deferred-unless-small

```aicd
target: e2f8e31d7, fixes 7be7bda97..e2f8e31d7
```

The round read the commits after round 1's target against issue #2068, read through `gh issue view 2068`, by the rules the tree holds at the target. The repair of the withheld inspection, `38ad67bb0`, got the closest reading. Carried from earlier records, not re-established: the inspector's red run of round 1's third finding's case (`inspection.md` *Claims re-run*), and the probe's figures. Round 1's findings 1 and 2 stand `deferred #2074`. The repair reached the ground of both, as *Confirmations* says. Each `should` below is graded by the paragraph opening **A `should` is deferred unless its fix is small**, including its new bullet.

## Findings

### 1. The new bullet gives a `should` whose fix is not small a fix and a round, which the issue refuses

```aicd
severity: must
kind: decision changed
location: `skills/code-review/orchestration.md:329-336`, `skills/code-review/SKILL.md:372-373`, `tests/text/test_review_axes.py:691-697`
evidence: read the issue's *Asked* 2 and *Done when* 1, `skills/code-review/orchestration.md:303-309`, `agents/inspector.md:304-323`, `frame/plan.md` A1
regression: round-1
```

Why it matters: the unit is the bullet **A finding that shows the issue or the frame unmet**. It ends "It is fixed in the run, and a round reads the fix unless the core's row gives it to the inspector". The issue says a `should` whose fix is not small "is deferred to an issue" (*Asked* 2) and "No round in a run stands only to read `should` fixes" (*Done when* 1). The frame's A1 is chosen because "no round is spawned for a `should`". The repair added this bullet, which spawns a round for a `should`. The defect came from the repair's reading of the inspector's rule, not from the frame. Its grounds stand only in *Judgments of the run* row 4. The issue does not leave this open, so that row is no ground.

The bullet's reason, "since the inspector withholds", holds for only one of its three cases. Ground (a) of `agents/inspector.md:304-308` covers a *Done when* item or a decision of the issue. A `## Removes` row that a round named is no ground (b), which covers only "a defect ... that no round named". An operation of `## Rule changes` stands in `frame/design.md`, and `:320-323` says none of those records "is a ground". So for those two cases the bullet buys a round on a withhold that never comes.

The issue's case does not need a `should` rule. `skills/code-review/SKILL.md:372-373` already makes "a defect to fix before merge" a `must`, and a finding the inspector withholds on is one. Graded `must`, it keeps its fix pass and round by *Asked* 3, and *Done when* 1 holds. This finding is graded the same way. Under the bullet, it shows *Asked* 2 and *Done when* 1 unmet.

```text
skills/code-review/SKILL.md:372-373, the first sentence of the bullet:
- A finding is a defect. `must` is a policy clause or a promise the
  change breaks, a decision or a *Done when* item of the issue the change
  does not meet, on which `agents/inspector.md` withholds as ground (a)
  whatever the severity, or a defect to fix before merge; `should` is a defect the

skills/code-review/orchestration.md:329-336: delete the bullet
  **A finding that shows the issue or the frame unmet.**

tests/text/test_review_axes.py:691-697: drop the three strings that pin the
bullet, and pin the new `must` clause in the case that reads
skills/code-review/SKILL.md *The record*. Finding 3 lists the records this
fix also rewrites.
```

```aicd
verdict: fixed 34aef172d
answer: Applied the record's paste-ready fix after reading it against the frame and the code: `skills/code-review/SKILL.md` *The record* now makes a finding that leaves a decision or a *Done when* item of the issue unmet a `must`, on which `agents/inspector.md` withholds as ground (a); the bullet **A finding that shows the issue or the frame unmet** is deleted from `skills/code-review/orchestration.md`, and the default's first sentence reads "that the exception below does not hold" again. The case `test_a_should_is_deferred_unless_its_fix_is_small` lost the bullet's four pins and pins the new `must` clause. Seen red with `agentic mutate` over `skills/code-review/SKILL.md`, two mutants, 2 red, 0 SURVIVED, and with a mutant putting "no exception below holds" back in the default, red. A `## Removes` row or an operation of `## Rule changes` shown unmet is no ground of the inspector's, so it takes the severity its finding deserves and no rule of its own.
location: `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md`, `tests/text/test_review_axes.py`
```

### 2. The sentences the repair restated still say a `should` that is not small goes to an issue, against the bullet it added

```aicd
severity: should
kind: unforeseen defect
location: `docs/running/the-run.md:13`, `docs/running/the-run.md:16-19`, `docs/running/the-run.md:48-49`, `README.md:349-352`, `README.ko.md:348-351`, `docs/forms/the-round-record.md:17-18`, `skills/code-review/orchestration.md:303-309`, `skills/code-review/orchestration.md:340-346`, `skills/implement/before-the-preflight.md:139`, `tests/behaviour/test_chain_hooks_hardening.py:643`, `tests/text/test_review_axes.py:700-712`
evidence: executed `git grep -n -e 'a `should` buys none' -e 'only where its fix is small' -e 'Every other `should` is deferred' -e 'pass the bound is closed' -e 'small fix is fixed in the' -e '고치는 양이 작을' -e 'takes a home that costs no round' -e 'no round stands only' -e 'Only a `must`, or an item' -- docs skills README.md README.ko.md agents`
regression: round-1
```

Why it matters: the units are the sentences `38ad67bb0` rewrote in `docs/running/the-run.md` and both READMEs, together with the bullet it added. The frame's Scope item 1 makes the paragraph the one statement of the rule, and every other text cites it. The repair added an exception to the paragraph, and in the same commit it rewrote the citing sentences without that exception. So the defect came from the repair.

The rule now holds both readings. One orchestrator reads *The run* (`:16-19`, "otherwise goes to an issue") or the paragraph's own `:340-346` ("closed `deferred #<N>`", "Every other `should` is deferred") and defers a `should` that shows the issue unmet. Another reads the bullet and fixes the same finding. The search printed each line above except `docs/running/the-run.md:16`, which wraps, and which the round read. The search is a sample. Under the bullet, this finding shows *Asked* 4 unmet, in the same way round 1's finding 1 did, and operations 2, 3 and 6 of `## Rule changes` set these sentences. So it is not deferred.

```text
With finding 1's fix: no edit. Each sentence holds once the bullet is gone.

Where finding 1 is rejected, each place above names the bullet after its
"otherwise" clause, for example docs/running/the-run.md:16-19:
  A `should` is fixed in the run only where its fix is small, read by the
  inspector or, beside an open `must`, by the verifying round that `must`'s
  fix pass owes, or where its finding shows the issue or the frame unmet,
  and otherwise goes to an issue, as ...
The same applies to the header at :13 ("a `should` buys none"), :48-49, both
READMEs, docs/forms/the-round-record.md:17-18, orchestration.md:303-309 and
:340-346, before-the-preflight.md:139, and the two cases that pin those words.
```

```aicd
verdict: fixed 34aef172d
answer: Held by finding 1's fix: the sentences it names state the rule without the bullet, as the record says, and the bullet they disagreed with is gone, so no edit was made for this finding. The `evidence:` command ran again at 34aef172d and printed `README.ko.md:348`, `README.md:349` and `:351`, `docs/forms/the-round-record.md:18`, `docs/running/the-run.md:13` and `:48`, `skills/code-review/orchestration.md:303`, `:307` and `:333`, and `skills/implement/before-the-preflight.md:139`; each stands because it says a `should` is fixed only where its fix is small and otherwise goes to an issue, which the paragraph states once. The search is a sample, as the finding says.
```

### 3. The frame and the release note do not state the decision the repair made

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:36-44`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:65`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:100-103`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:120-121`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md:153-156`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/plan.md:51`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/changelog.md:7`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/changelog.md:13`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/gaps.md:8`
evidence: read the lines named, `skills/implement/decisions-after-the-frame.md:10-58`
```

Why it matters: `skills/implement/decisions-after-the-frame.md` has a decision made after the frame written into the frame in place, and no *Judgments* row corrects the frame. The repair's decision stands only in *Judgments of the run* row 4 and in `changelog.md:7`.

Scope item 1 holds no such bullet, and S2 closes every `should` that is not small `deferred`. The `to` of operations 2, 3 and 6 is what the settle writes, and each sends such a `should` to an issue. *Operational impact*, which `agentic pr-body` copies into the body, says the same. The release note contradicts itself: `changelog.md:13` says "only a `must` buys a round", and `:7` gives that `should` a round. `gaps.md:8` closes *Done when* 1 on the real path with "no round opens only to read a should's fix" and "no verifying round", but this round reads the repair.

The fix touches the records alone, so it is small. Under the bullet, it also shows operations of `## Rule changes` contradicting the rule.

```text
With finding 1's fix:
- frame/design.md Scope item 4 gains: "A finding that shows a decision or a
  *Done when* item of the issue unmet is a `must`, in
  skills/code-review/SKILL.md *The record*."
- changelog.md:7: replace the sentence "A `should` whose finding shows ...
  and a round reads the fix." with "A finding that shows a decision or a
  *Done when* item of the issue unmet is a `must`."
- frame/plan.md *Judgments of the run* row 4: its answer becomes "graded
  `must`" (the orchestrator's row).
- gaps.md:8 ends: "; the repair of the withheld inspection at cb83dd366 was
  read by round 2."
Where finding 1 is rejected: Scope item 1 gains the bullet, S2 gains
"unless its finding shows the issue or the frame unmet", and operations
2, 3 and 6, plan.md:51 and changelog.md:13 name it. gaps.md:8 changes as above.
```

```aicd
verdict: fixed 34aef172d
answer: Rewritten in place for the path finding 1 takes: `frame/design.md` Scope item 4 gains the sentence that a finding that shows a decision or a *Done when* item of the issue unmet is a `must`, in `skills/code-review/SKILL.md` *The record*; `changelog.md` line 7 states the same in place of the sentence about a `should` that shows the issue unmet, and line 13 already says only a `must` buys a round, so the two agree; `gaps.md` row 8 ends with "round 2 read the repair of the withheld inspection at `cb83dd366`". The operations of `## Rule changes` and S2 are left as they state the rule once the bullet is gone. The row of *Judgments of the run* is the orchestrator's, and was rewritten. The frame is a file the builder does not write; the one sentence of Scope item 4 was added at the orchestrator's instruction.
location: `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/design.md`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/changelog.md`, `agentory/threads/1797829130-a-should-is-deferred-unless-small/gaps.md`
```

## Confirmations

```aicd
confirms: round-1#3
```
What holds: the homes table at `docs/running/the-run.md:46-48` and `:62` takes a new issue only where no open issue owns the ground. Rung 3 fits that case. Finding 3's searches, run again together as `git grep -n -e "agreed to act" -e "new issue is not the default" -- . ':!agentory/threads' ':!docs/experiments'`, printed only the docstring at `tests/text/test_review_axes.py:727` (executed). The chain stop at `skills/code-review/orchestration.md:409` names "an issue that owns the ground or a new one" (read). The inspector's red run is carried.

Round 1's finding 2 is deferred to #2074 item 2. The repair deleted its sentence, and the paragraph at `skills/code-review/orchestration.md:437-441` still reads whole (read). Round 1's finding 1 is deferred to #2074 item 1. The repair rewrote its sentences to name the open `must`'s verifying round, and finding 2 above reads them again.

What matched: what worked before still works. `lib`, `skills/core`, `agents` and the scripts of `skills/code-review` and `skills/implement` are not in the fix diff, so the chain stop and the small count are unchanged (executed `git diff --quiet 7be7bda97 HEAD -- lib skills/core skills/code-review/scripts skills/implement/scripts agents`, exit 0).

What matched: the seams. The fix diff touches only text that `tests/text/test_review_axes.py` reads by substring. The mutation claim in `trail/phases/phase-2.md` *What the repair of the withheld inspection found* covers them. Reading settles it: each assertion is the exact restated words, joined. The survivor is the bullet's bold label, which nothing cites (read). No break was run.

## Nits

| What differs | Location |
|---|---|
| Row 2 answers "Does a round 2 run after round 1? No.", and row 4 and this record show that one ran | `agentory/threads/1797829130-a-should-is-deferred-unless-small/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the lint and the typecheck at the target: `unverified` | the whole tree | the orchestrator, by its broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -e "agreed to act" -e "new issue is not the default" -- . ':!agentory/threads' ':!docs/experiments'` | one line, `tests/text/test_review_axes.py:727` |
| finding 2's `evidence:` search | ten lines, each inside a place its `location:` names; the wrapped `docs/running/the-run.md:16` and `skills/code-review/orchestration.md:345` were read |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` | the three findings above are open. The gate record and `inspection.md` are behind HEAD, so the orchestrator answers them. The notice at `frame/design.md:119`, "a test pins text this operation takes out of `docs/running/the-run.md`: `tests/text/test_review_axes.py:645` holds "a chain of findings joined by `reopens:` or `recurs:` lines", and the `to` does not", is the one round 1 weighed. It is no finding: the case reads the signals row of `skills/code-review/orchestration.md`, which stays |
