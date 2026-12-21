# Review round 3: 1797829130-a-should-is-deferred-unless-small

```aicd
target: eabc52a35, fixes e2f8e31d7..eabc52a35
```

The round read the commits after round 2's target against issue #2068, by the rules the tree holds at the target. It read `34aef172d` as code, and `5f2ebd464` and `eabc52a35` as records. The seen-red claims of `34aef172d`'s close are carried, not re-run.

## Findings

### 1. *The record* now gives a wrong sentence that leaves the issue unmet two grades

```aicd
severity: should
kind: unforeseen defect
location: `skills/code-review/SKILL.md:380-382`
evidence: read `skills/code-review/SKILL.md:372-383`
regression: round-2#1
```

Why it matters: the unit is the first bullet of *The record*. Round 2's finding 1 asked for a `must` clause for a finding that leaves a decision or a *Done when* item of the issue unmet, and the fix added it at `:373-375`. The bullet's later sentence still says, with no condition, "A wrong sentence an agent reads and acts on is `should`, as is a sentence of a record a later step acts on". Round 1's findings 1 and 2 were both kinds at once: wrong sentences an agent acts on that left *Asked* item 4 unmet. A proofer that reads the later sentence grades such a finding `should` again, the orchestrator defers it, and the inspector withholds, which is the path the fix was meant to end. This finding leaves no decision or *Done when* item of the issue unmet, so it stays a `should`. Its fix is one counted path.

```text
skills/code-review/SKILL.md:380-383:
  `should` is deferred unless its fix is small**. Unless it leaves the issue
  unmet as above, a wrong sentence an agent reads
  and acts on is `should`, as is a sentence of a record a later step acts
  on whose reader, acting on it, would do something wrong; a sentence that
  only reads badly is no finding.
```

```aicd
verdict: fixed 467720029
answer: By the rule this work item sets, a `should` with no `must` open whose fix is small is the orchestrator's after the round: one counted path, `skills/code-review/SKILL.md`, the record's paste-ready text. `tests/text/test_review_axes.py::test_a_should_is_deferred_unless_its_fix_is_small` pins the sentence; shown red with `agentic red --from d0b4b0035 --tests "bin/test tests/text/test_review_axes.py -q -k a_should_is_deferred_unless" skills/code-review/SKILL.md`, 1 failed at d0b4b0035's text and exit 0 at HEAD.
location: `skills/code-review/SKILL.md`, `tests/text/test_review_axes.py`
```

## Confirmations

```aicd
confirms: round-2#1
```
What holds: the bullet is gone from `skills/code-review/orchestration.md`. The default reads "that the exception below does not hold" again, with one exception standing below it (`:312`, `:324-328`, read). The `must` clause at `skills/code-review/SKILL.md:373-375` follows ground (a) of `agents/inspector.md:304-308` word for word. `tests/text/test_review_axes.py:708-713` pins it as an exact substring (read). `git grep -n -F "A finding that shows the issue or the frame unmet"` printed only lines of the work item's own records (executed).

```aicd
confirms: round-2#2
```
What holds: with the bullet gone, each sentence round 2's finding 2 listed states the one rule again. A finding that leaves the issue unmet is now a `must`, not a `should`, so "a `should` buys none" at `docs/running/the-run.md:13` holds (read).

```aicd
confirms: round-2#3
```
What holds: Scope item 4 of `frame/design.md` states the `must` clause. `changelog.md:7` and `:13` agree, and `gaps.md:8` names round 2. Rows 2 and 4 of *Judgments of the run* no longer disagree, which closes round 2's nit. S2, the operations of `## Rule changes` and *Operational impact* hold without the bullet (read).

What matched: what worked before still works. `34aef172d` touches only `skills/code-review/SKILL.md`, `skills/code-review/orchestration.md` and `tests/text/test_review_axes.py`. No script or `lib` module is touched, so the chain stop and the small count are unchanged (read `git diff --stat e2f8e31d7 eabc52a35`).

What matched: the seams. The fix diff touches only text that `tests/text/test_review_axes.py` reads by exact substring. The close's mutation claim covers both changed texts (read). No break was run.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The suite, the lint and the typecheck at the target: `unverified` | the whole tree | the orchestrator, by its broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F "A finding that shows the issue or the frame unmet" -- .` | lines in `trail/phases/phase-2.md` and in the round records only |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <root> --worktree` | the one refusal for this record is its open finding. The gate record and `inspection.md` are behind HEAD, which the orchestrator answers. The notice at `frame/design.md:119` is the one round 1 weighed and found to be no finding |
