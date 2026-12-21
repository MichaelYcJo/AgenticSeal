# Review round 4: 1797837804-records-are-written-for-their-readers

```aicd
target: a23056bf6, fixes 538763785..a23056bf6
```

This is a verifying round over the fix diff `git diff 538763785 a23056bf6`. The diff holds four commits:

- 568f2cfba, the orchestrator's rewrite of H4 of `frame/design.md` for local mode;
- 0da42a2d5, the prefix row of `frame/plan.md` *Judgments of the run*;
- 739919b18, the builder's repair of the inspection's reasons 2, 3 and 4;
- a23056bf6, the row that records the owner's narrowing of #2069 *Asked* 1.

The round read round 3's record first, then `inspection.md` at 7f8f6617f for the four withheld reasons, then the issue as its body stands now, then the diff. Round 3 closed no finding, so no close is answered here. From the earlier rounds the round carried coordinates only: where `changed_sections.py#order` and `#merge_order` live, and which files state who opens `frame/grounding.md`. It reached each verdict below again at the target. `<clone>` below is the round's clone under its scratch directory.

The prompt asked the round to read the repair against every sentence of the tree that says who opens `frame/grounding.md`. That reading is wider than the fix diff, and its one finding stands outside the diff.

## Findings

### 1. A test name still says no party that builds opens `frame/grounding.md`

```aicd
severity: should
kind: unforeseen defect
location: `tests/behaviour/test_the_frame_is_cut_by_reader.py:83`
evidence: executed `git grep -n -i -E "no (builder|party that builds)|builder (and|or) (the )?inspector|builds or inspects" -- . ':!CHANGELOG.md'`
```

Why it matters: the inspection withheld because `agents/framer.md:93-94` and `docs/layout/the-record-layout.md:206-210` said no builder opens the grounding. `skills/implement/SKILL.md:156` makes the builder "the party that builds a phase or makes a fix pass", and under `Implementation` `the session` that party is the orchestrator. `skills/implement/frame-reading.md:13-17` has the orchestrator read `frame/grounding.md` "before its own first edit of the build where it builds itself". The repair 739919b18 renamed the non-readers in those two sentences and in the layout case at `:177`, as the crafter and the inspector.

The case's name at `:83` was written at 4eed8c86 and still reads `test_no_party_that_builds_or_inspects_opens_the_grounding`. That is the sentence the inspection withheld on, now in the name of the case that pins the rule. The case's own docstring at `:84-86` and the module docstring at `:3-6` name the crafter and the inspector. So one file now says both things. That is the owner's 2026-12-21 word on a change that ends saying two different things. The name is what a failing run prints, and the next editor of the case reads it as the rule. No check names the case by its name: `git grep -n no_party_that_builds` prints this line alone.

```python
def test_the_crafter_and_the_inspector_open_no_part_of_the_grounding():
```

```aicd
verdict: fixed 0a1b4d287
answer: The case is renamed `test_the_crafter_and_the_inspector_open_no_part_of_the_grounding`, as the round gave it; no other text names the case (`git grep` outside `agentory/threads/` printed only the case's own line), and `bin/test tests/behaviour/test_the_frame_is_cut_by_reader.py -q` gave 10 passed. A small change by count: no counted file outside tests and records.
location: `tests/behaviour/test_the_frame_is_cut_by_reader.py:83`
```

## Confirmations

What matched: inspection reason 2 is answered. The two sentences now name the crafter and the inspector as the parties that do not open the grounding: `agents/framer.md:93-94` and `docs/layout/the-record-layout.md:206-210`. The round searched the whole tree, this work item's records among them, for every other sentence that says who opens `frame/grounding.md`. It ran `git grep -n -i grounding` filtered for the words open, read, builder, crafter, inspector, proofer, framer, orchestrator and party, which is a sample of the fact's words. Every sentence the search printed agrees with the repair, except the finding above:

- `agents/crafter.md:71`
- `agents/inspector.md:77`
- `agents/proofer.md:60`
- `skills/code-review/SKILL.md:40-42`
- the `frame/grounding.md` row of `skills/implement/SKILL.md:523`
- `skills/implement/frame-reading.md:13-17`
- `skills/implement/fold-and-reframe.md:47`
- the module docstring of `tests/behaviour/test_the_frame_is_cut_by_reader.py:3-6`
- `changelog.md`'s first entry and its first *Process changes* row
- this work item's `frame/design.md` *Scope* item 4, S2, the `## Rule changes` row on the layout, and the `## Removes` row on the design's grounding section
- `frame/plan.md` A1 and the phase 1 row

`skills/implement/SKILL.md:115-119` names the builder and the inspector among the readers of the frame. It also says each reads "each frame file its step opens", so it names no party that opens the grounding. `agents/crafter.md:71-73` says "a builder that finds a frame statement false of the tree names it". That is the crafter's own step, so it is no claim about the orchestrator.

What matched: inspection reason 3 is answered. The docstring of `lib/items.py#nothing_block` at `:104-106` names `lib/gaps.py` as its one caller. `git grep -n nothing_block` prints `lib/gaps.py:106` as the only call outside `lib/items.py` and its test, so the claim holds. That caller extends its errors with the block's form errors and reads no `why` value (`lib/gaps.py:106-109`), which is the part of the sentence a later editor acts on.

What matched: inspection reason 4 is answered. `changelog.md`'s first *Changed* entry now ends by saying the pull request's check and `agentic gate --preflight` "read no line of their `## Rule changes`". `git grep -n -i "rule changes\|RULE_CHANGES"` over `skills/code-review/scripts/`, `skills/verify/scripts/` and `lib/` prints nothing. The arm the inspection cited, `chain_check.py`'s read of the framer's mark at the end of a design, reads no line of that section. The rest of `changelog.md` was read against HEAD's code again, and it holds.

What matched: inspection reason 1 is answered by the owner. #2069 *Asked* 1, as its body stands now, asks for the principle in the template of `agentory/README.md` and as the rule of `skills/agent-contract/SKILL.md`. It says the record templates carry no copy. `templates/setup/agentory-README.md:122-130` states the principle and cites rule 6. `ls templates/records` prints eleven files, the count the new row of *Judgments of the run* gives. That row cites the issue as edited, and its ground is the owner's.

What matched: H4 of `frame/design.md:95`, rewritten at 568f2cfba, now names the local-mode dating, "the pull request's merge commit, as `skills/settle/local-mode.md` gives". That matches `changed_sections.py#merge_order` at `:380-388` and `skills/settle/local-mode.md:37-42`. Round 3's nit no longer stands.

What matched: the prefix row of *Judgments of the run* gives `feat:`. The work adds `frame/grounding.md` and the settle's new reading, and removes `--draft`. A user of the plugin writes and runs something different, so the row's ground holds.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The repository-wide suite, lint and typecheck at the target. This round ran none of them. The suite stays `unverified`, and `gaps.md` names its answerer. | `agentory/threads/1797837804-records-are-written-for-their-readers/gaps.md:7` | the orchestrator's broad run, as the `broad gate` check of the pull request's head |

## Probes

| Command | Result |
|---|---|
| a break in `<clone>`: `docs/layout/the-record-layout.md:210` put back to "no builder and no inspector opens it", then `bin/test tests/behaviour/test_the_frame_is_cut_by_reader.py -q -n0 -p no:cacheprovider -k test_the_layout_lists_the_grounding_and_its_readers`, then restored | `1 failed, 9 deselected`, so the repair's assertion catches the old sentence; `git status --porcelain` printed nothing after the restore |
| the `git grep` on finding 1's `evidence:` line, in `<clone>` | printed `tests/behaviour/test_the_frame_is_cut_by_reader.py:83`, `docs/running/the-broad-gate.md:295`, `tests/text/test_broad_gate_rule.py:502`, two lines of this work item's `inspection.md` and three of its `trail/rounds/round-1.md`; the two outside this work item are about a broad run, not the grounding, and the five inside it quote the sentences the repair rewrote |
