# Review round 3: 1797837804-records-are-written-for-their-readers

```aicd
target: 538763785, fixes 610175eaa..538763785
```

This is a verifying round over the fix diff `git diff 610175eaa 538763785`. That diff holds 8dcc25438, the orchestrator's rewrite of H4 of `frame/design.md`; 50084298d, the fix pass on round 2's finding 1; and the close in `trail/rounds/round-2.md`. The round read round 2's record first, then the issue and the diff, and reached each verdict again at the target. From round 2 it carried coordinates and the search on its finding's `evidence:` line, which it ran again here. `<clone>` below is the round's clone under its scratch directory.

The fix diff changes only docstrings and a frame row. It adds no unit and touches no seam a break could reach, so no break is owed.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-2#1
```
What holds: the three docstrings now give the dating rule `changed_sections.py#order` holds. A work item is dated by the commit that adds its design, or, where it has no design, by its first file:

- the module docstring of `skills/settle/scripts/changed_sections.py:33-36`
- the module docstring of `skills/settle/scripts/settle.py:56-58`
- the docstring of `settle.py#timeline` at `skills/settle/scripts/settle.py:1454-1456`

The search on round 2's `evidence:` line, run again in `<clone>`, prints `changed_sections.py:34`, which is now the start of the rewritten sentence, and `settle.py:119`, which is about the documents `--from` lists and not about merge order.

The round also searched the whole tree, this work item's records among them, for every other statement of what dates a work item in merge order. The pattern was `git grep -n -i -E "merge order|place in the order|adds? (its|their|each|the) (design|.?frame/design)|commits? that add(s)? (the|their|each|its) design"`, a sample of the fact's words. The statements that say what dates an item all agree with the code:

- `skills/settle/SKILL.md:91-94`
- `order`'s docstring at `skills/settle/scripts/changed_sections.py:344-350`
- `unordered`'s docstring at `skills/settle/scripts/changed_sections.py:396-400`
- `settle.py#UNORDERED`
- H4 of `frame/design.md:95`, whose new last sentence also matches the code's last place for an item no commit dates (`seen.get(None, len(seen))`)

Every other line the search printed says "in merge order" and names no dating rule: `README.md:544`, `docs/checks/the-fold.md:66`, `docs/releasing/release-checklist.md:54`, `changelog.md:4` and the frame's S7. A few lines are past-tense accounts of an earlier reader: `tests/skills/test_settle.py:4744-4749` and `:4905-4907`.

What matched: H4 of `frame/design.md`, rewritten at 8dcc25438, now states the dating rule the build holds, so round 2's nit no longer stands.

## Nits

| What differs | Location |
|---|---|
| H4's last sentence gives the dating rule of a shared root alone. In local mode the dry run dates a work item by its pull request's merge commit (`changed_sections.py#merge_order`), and H4 names that commit only as the commit read for sections. `skills/settle/local-mode.md` *The sections and the order*, which the settling session reads, states it. | `agentory/threads/1797837804-records-are-written-for-their-readers/frame/design.md:95` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The repository-wide suite, lint and typecheck at the target. This round ran none of them. The suite stays `unverified`, and `gaps.md` names its answerer. | `agentory/threads/1797837804-records-are-written-for-their-readers/gaps.md:7` | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| the `git grep` on round 2's finding 1 `evidence:` line, run again in `<clone>` as that line spells it | printed `skills/settle/scripts/changed_sections.py:34`, the opening of the rewritten sentence, and `skills/settle/scripts/settle.py:119`, a sentence on the documents `--from` lists |
