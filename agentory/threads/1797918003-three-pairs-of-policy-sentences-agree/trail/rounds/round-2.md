# Review round 2: 1797918003-three-pairs-of-policy-sentences-agree

```aicd
target: 8e8a559da, fixes 1072de6f0..8e8a559da
```

This verifying round was run by the proofer of round 1, resumed. It read the record of round 1, then the fix diff `1072de6f0..8e8a559da` outside the records with the code it calls, then the work item's records that the range changed. The fix diff changes `docs/running/the-agent-set.md`, `skills/core/SKILL.md` and `tests/text/test_the_rules_have_one_owner.py`. Where round 1's context had read a file, the round carried its coordinates and reached each verdict again at this target.

## Findings

### 1. The core's repaired cost sentence has two readings, and on one of them the bytes that two citing paragraphs send to it are not covered

```aicd
severity: should
kind: unforeseen defect
location: `skills/core/SKILL.md:65-66`, `tests/text/test_the_rules_have_one_owner.py:2856-2865`
evidence: read `skills/core/SKILL.md:64-72`, `docs/running/the-agent-set.md:398-413`; executed `git grep -n -F -e "read or printed" -- . ':!docs/experiments'`; executed `bin/test tests/lib/test_core.py -q -p no:xdist -k test_the_trees_core_stays_under_the_harness_cap` with the sentence of the fix below in place
regression: round-1
```

Why it matters: the unit is the second sentence of the core's paragraph opening **A document is cut by who opens it and at which step, so a party opens only what its step needs**, which 5fc9e97be rewrote as "Every spawn pays for each held byte, read or printed, on each later model call." `frame/design.md` *Scope* item 1 gave the fact as each byte the spawn's context holds, with a file it read and a command's output as examples. The repair made the sentence fit the harness cap and compressed those examples into "read or printed", and the defect comes from that compression. That phrase can be read in two ways. Read as a restriction, the sentence covers only bytes that the spawn read from a file or that a command printed. Read as an aside, it says that every held byte is one of those two kinds, which is false for the preloaded definition and skills and for the spawn prompt. `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* asks that text an agent follows has one reading. Two citing paragraphs are left with nothing under the restrictive reading. The paragraph of `docs/running/the-agent-set.md` opening **A spawn's payload is measurable** cites the core for "what those bytes cost", and those bytes are the definition, the skills and the instruction files the harness writes in. The paragraph opening **A section marked for one role** says a preloaded procedure is "paid for by every spawn it reaches" as the core states. Neither kind of byte is read or printed by the spawn. The sentence before the repair, "Each byte that a spawn's context holds", covered both.

The sentence below is five characters shorter than the repaired one, so the core stays under the cap of `lib/core.py#CAP`. The run on the `evidence:` line passed with it in place (`## Probes`). It covers every held byte, so contract rule 24 and the measurement paragraphs, which cite the core for a command's output and for a resumed agent's context, are still covered. The search on the phrase printed `tests/text/test_the_rules_have_one_owner.py:2863` and two records, `frame/design.md:11` (*Scope* item 1) and `frame/design.md:63` (S1). It did not print the core's own line, because that line wraps between "read or" and "printed". The search is a sample, since a statement in other words escapes it. The work item's `changelog.md:3` states the same wording in other words ("read from a file or printed by a command"). The snippet covers the core and the case. The case's docstring at `tests/text/test_the_rules_have_one_owner.py:2856-2858` already reads "each byte it holds" and owes nothing. The fix pass also owes `changelog.md:3`. The orchestrator corrects *Scope* item 1 and S1 in place.

```markdown
**A document is cut by who opens it and at which step, so a party opens
only what its step needs.** Every spawn pays for each byte its context
holds on each later model call. A form two parties exchange has one
```

```python
    assert (
        "Every spawn pays for each byte its context holds on each later model call."
        in core
    )
```

```aicd
verdict: fixed bbb484097
answer: The core now reads "Every spawn pays for each byte its context holds on each later model call.", the paste as read against `frame/design.md` *Scope* item 1 (86f634706); the case's assertion and the changelog follow, and the case is red with the core as 86f634706 holds it (`agentic red -k held_byte`). After bbb484097, `git grep -n -F -e "read or printed" -- . ':!docs/experiments'` prints only records: this round record, which quotes what the round read, and `trail/phases/phase-1.md:50`, which states what phase 1's repair wrote; HEAD holds the new sentence, and the hook's output is 9,992 characters where that record says 9,997.
location: `skills/core/SKILL.md:65-66`, `tests/text/test_the_rules_have_one_owner.py:2856-2865`, `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/changelog.md:3`
```

## Confirmations

```aicd
confirms: round-1#1
```
What holds: the models paragraph at `docs/running/the-agent-set.md:56-64` now states how a model is set as a rule: the field sets it, and the spawn's argument sets it where no field stands and takes precedence where one does. It names the inspector's field by its coordinate and makes no claim about which definitions hold none. `tests/behaviour/test_the_inspector_inspects.py` pins the field that the coordinate names. Round 1's search, run again at this target, printed only lines of the work item's records. The `answer:` lists those lines, and none of them states the universal as a fact of the tree. The fix replaced no mechanism and is not a race, and the finding holds no `recurs:` line, so the close owed no further list.

What matched: the seams the fix diff touches. The core's printed size is held by `tests/lib/test_core.py`, whose cap case failed on the dispatched CI at db34891c2, as the phase record states. That case passed with the shorter sentence of finding 1 in place (`## Probes`). The fact strings of the models paragraph's case match the paragraph word for word, and the build's `agentic red` claim in the close covers them.

## Nits

| What differs | Location |
|---|---|
| The row on whether de5a9228d is a small change says the inspector confirms round-1#1. At this target, a verifying round is owed because of the repair commits, and this round confirms round-1#1 | `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/frame/plan.md` *Judgments of the run* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck over the target, and the result of the CI dispatched at this target, which the orchestrator has not yet read. `gaps.md` labels them `unverified` | `agentory/threads/1797918003-three-pairs-of-policy-sentences-agree/gaps.md` *Not verified* | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F -e "name no model" -e "names no model" -e "sets theirs" -- .`, round-1#1's `evidence: executed` line | printed lines of the work item's `changelog.md`, `frame/design.md` and `trail/rounds/round-1.md` only |
| `bin/test tests/lib/test_core.py -q -p no:xdist -k test_the_trees_core_stays_under_the_harness_cap`, with the core's sentence set to "Every spawn pays for each byte its context holds on each later model call." | 1 passed; the core restored after the run |
| `git grep -n -F -e "read or printed" -- . ':!docs/experiments'` | `tests/text/test_the_rules_have_one_owner.py:2863`, the work item's `frame/design.md:11` and `frame/design.md:63`, and its `trail/phases/phase-1.md:50` |
