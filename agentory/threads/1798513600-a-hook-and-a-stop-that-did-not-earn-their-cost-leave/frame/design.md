# Design: a hook and a stop that did not earn their cost leave

The tree as read at `b88e0a926`.

## Scope

1. **The `PostToolUse` hook leaves** (#2208): `hooks/edit-leaves-copies.py`, its entry in `hooks/hooks.json`, and every statement R1 marks so.
2. **`lib/stale_copies.py` stays for `agentic replace`.** `located` loses its last caller and goes. The docstring names the command as the one caller.
3. **The cases of the shared look move from the hook's command to the look or to `agentic replace`.** `tests/hooks/test_edit_leaves_copies.py` is the only holder of what the look finds, so each of its cases that holds a behaviour of `lib/stale_copies.py` stands after the change in `tests/lib/test_stale_copies.py` or `tests/skills/test_record_replace.py`, or a case there already holds that behaviour. Only a case of the payload or of the printed object goes. The two cases of `Test_located` hold through `read_as` that a root that is a link is refused before its marker is read.
4. **The wait of a fix for a fold leaves** (#2209): the section of `skills/implement/fix-pass.md`, the paragraph of `skills/implement/fold-and-reframe.md` on a fold sent for a unit, and every statement R2 marks so.
5. **What a fix pass does in the wait's place is said once, by the rules that stand.** It builds what its fix needs, and a gap it fills is named as `skills/implement/SKILL.md` *The frame is judged before it is built to* already states for a fix pass. No new rule is written.
6. **The answered rows leave `agentory/follow-up.md`**: the eleven rows of *Schedulable items with nowhere else to go* that ask about #1613, #1612, #1614, #1615, #1623, #1632 and #1633, #1659, #1631, #1751, #1786 and #1787. #2205 answers the first five and #2206 the others, #1633 among them. The row on #2192 stays.
7. **`changelog.md` holds the two removals**, the hook's under `### Removed`.

Out: the false sentences of the release note, #2210, which the owner put after this release; and any mechanism in place of either removal.

### Cases left out

The frame leaves out no case the issues' words cover: what each removal loses is S2 and S4.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 an edit prints nothing | Given a repository that uses the plugin, when a session or a subagent edits a work item's record with `Edit`, then no hook of the plugin runs after it | `hooks/hooks.json` holds no `PostToolUse` entry, held by `tests/behaviour/test_chain_hooks_hardening.py` |
| S2 the command still names the copies | Given a record whose replaced words stand in another record, when `agentic replace` replaces them, then its output and exit code are those of `b88e0a926` | the cases of `tests/skills/test_record_replace.py`; one run at the base and at HEAD over the same records, compared whole |
| S3 the look keeps its cases | Given `lib/stale_copies.py`, when a behaviour a case of the hook's test file held is broken, then a case that stays goes red | the phase record's list of each old case with the case that holds it now or why it goes, and `agentic mutate` over `lib/stale_copies.py` |
| S4 a fix pass builds what its fix needs | Given a finding whose fix needs a new function, file or other part the frame does not name, when the fix pass reads its rules, then no sentence has it wait, and the next round reads the part | the search of R2 at HEAD; a read of `skills/implement/fix-pass.md` and `skills/implement/decisions-after-the-frame.md` |
| S5 a finding goes to a framer in the cases that stay | Given a decision that leaves a design choice open, or a regression the frame caused, when the orchestrator routes it, then it goes to a framer as before | a read of `skills/implement/decisions-after-the-frame.md` and `skills/code-review/the-rounds.md` |

## User flow

The work changes no flow a user follows. A session sees one note fewer after an edit.

## Data & interfaces

None. No later phase, other person or other program reads anything new.

## Rule changes

| Rule | Document |
|---|---|
| The orchestrator reads the places that `agentic replace` names. No look follows an `Edit`: the search the paragraph opening **A commit that changes a statement reaches every statement of the fact** already asks for covers it, and is not said a second time | `skills/implement/decisions-after-the-frame.md`, *Orchestrator: a decision made after the frame is committed* |
| A framer answers a decision only where it leaves a design choice open; a fix that needs a new part is no such case by itself | `docs/running/the-agent-set.md`, each paragraph R2 names |

## Statements of a rewritten fact

A search on words is a sample. The builder also reads whole each file below that it changes, for a statement in other words.

### R1 the hook after an edit

*Scope* items 1 to 3 change it.

```
git grep -n -i -E 'PostToolUse|edit-leaves-copies|edit_leaves_copies' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `CONTRIBUTING.md`, the list of the hooks the plugin registers, and "whose frame chose the `PostToolUse` one" | the entry and the clause go |
| `README.md` and `README.ko.md`, the item opening **`PostToolUse`**, and the sentence on what the hooks put into the session's context | the item goes, and the sentence loses its clause |
| `SECURITY.md`, "`PostToolUse` hook, which reads a work item's records" | the clause goes |
| `docs/running/what-a-script-gates.md` *The checks*, the hook's row, and the row of `agentic replace` | the first goes, and the second says what the look reads without the hook |
| `skills/code-review/pr-first-part.md`, "where the plugin's `PostToolUse` hook" | `agentic replace` alone names a changed quote's place |
| `skills/implement/decisions-after-the-frame.md`, "In a record of the work item, each of the two names the places" | `agentic replace` alone names them |
| `skills/implement/scripts/record_replace.py`, its docstring | rewritten |
| `lib/stale_copies.py`, its docstring, with "a hook's context to a file" and the statements that name `located` | rewritten |
| `agentory/follow-up.md` | *Scope* item 6 |
| `tests/`, each line the search prints | rewritten or removed with what it holds |

### R2 the wait of a fix for a fold

*Scope* items 4 and 5 change it.

```
git grep -n -i -E 'waits? for (the|a) fold|unit a fix needs|needs a unit|unit (that )?(the|no) frame|open for (the|a) fold|UNIT_STOP|defines a unit|what a unit is' -- . ':!agentory/threads' ':!docs/experiments'
```

| Statement | The build |
|---|---|
| `skills/implement/fix-pass.md`, the opening's last sentence, the section, and "A fix among them that needs a unit" | removed |
| `skills/implement/fold-and-reframe.md`, the opening paragraph, "or a fix needs a unit the frame does not name", and the paragraph opening **A fold sent for a unit a fix needs** | the clauses and the paragraph go. "changing a unit the frame already names" goes with the paragraph |
| `skills/implement/decisions-after-the-frame.md`, the example in the first paragraph, and "It also sends a round finding whose fix needs a unit" | removed |
| `skills/implement/SKILL.md`, "In a fix pass, a gap whose fill needs a unit" | removed. The sentence before it stands |
| `skills/code-review/orchestration.md`, "A hand-back that leaves a finding open for the fold", and the bold sentence after it | the first goes. The second opens on the end of the fix pass, with no condition on a finding left open for a fold |
| `skills/code-review/the-rounds.md` *A regression is routed by comparing the fix with the frame*, "where what the fix did is add a unit the frame does not hold" | removed. The route is an ordinary fix pass |
| `agents/framer.md`, "A coordinate names a unit of code in two places" | one place: a `## Removes` row |
| `docs/running/the-agent-set.md`, "or where a fix needs a unit that no frame sentence names", "and so does a unit a fix needs", and "what a unit is, the fix pass's stop and its reason" | removed |
| `agentory/follow-up.md` | *Scope* item 6 |
| `tests/`, each line the search prints | rewritten or removed with what it holds |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The hook and its registration | `hooks/edit-leaves-copies.py`, and `hooks/hooks.json` `PostToolUse` | The owner decided it on 2026-12-29 in #2208: an `Edit` that followed was seen to act on 8 of 32 notes, a lower bound. `agentic replace` keeps the look |
| The hook's cases | `tests/hooks/test_edit_leaves_copies.py` | *Scope* item 3 gives each case of the look its place |
| The look's entry for the hook | `lib/stale_copies.py#located` | `read_as` answers the same with the reason |
| The case that compares the hook with the command | `tests/skills/test_record_replace.py#Test_main.test_accepts_and_names_the_places_the_hook_names` | No hook is left to compare with. `#Test_main.test_accepts_and_names_each_place_in_path_order` holds that the command names each place in order |
| The wait of a fix for a fold, and the fold that answers it | `skills/implement/fix-pass.md` *A fix that needs a unit the frame does not name waits for the fold*, and `skills/implement/fold-and-reframe.md`, the paragraph opening **A fold sent for a unit a fix needs** | The owner decided it on 2026-12-29 in #2209: no recorded pass waited |
| The pins on both | `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_review_axes.py`, `tests/behaviour/test_chain_hooks_hardening.py`, `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py`, each line R1 or R2 prints; and `tests/text/test_a_later_round_resumes_its_agent.py` and `tests/text/test_a_moved_rule_leaves_its_definition.py`, one assertion each on a sentence that goes, which neither search prints | They hold what the rows above remove. A case that also holds a rule that stays keeps that part |
| The answered rows | `agentory/follow-up.md` *Schedulable items with nowhere else to go* | #2205 and #2206 hold the answers |

Framed 2026-12-29 by the session, before the build.
