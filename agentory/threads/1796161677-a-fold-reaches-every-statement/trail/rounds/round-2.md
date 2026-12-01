# Review round 2: 1796161677-a-fold-reaches-every-statement

```iadd
target: 97b04fc05, fixes f84b2952e..97b04fc05
```

This is the verifying round after round 1's fix pass. The range `f84b2952e..97b04fc05` holds the round 1 record (`61d48b2ac`), the orchestrator's repair of `pr.md` (`a6171f152`), the framer's fold of A1, A2, H1, D2, D3 and D7 with the orchestrator's routing row (`99b563e4e`), the fix pass (`bcefceeb0`, `29b4a5990`, `26dc100f4`) and the close blocks (`97b04fc05`). The code the round reviewed is that range's diff of `skills/implement/orchestration.md`, `tests/text/test_the_rules_have_one_owner.py`, the frame, `changelog.md` and `pr.md`. The range holds no merge of the base.

Carried from round 1 and not re-established: where the paragraph, the citation in `skills/code-review/gate-to-pull-request.md` and rule 40 stand, and A4 to A7 as round 1 read them. The fix range does not touch the A4 sentence, the citation or any line of *Under agentic*: `git diff f84b2952e 97b04fc05 -- skills/implement/orchestration.md` prints one hunk, at line 180. Re-established at the target: every verdict below, the narrow cases, the body `agentic pr-body` composes, and that `agentory/config.json` declares no `File length` key and the tree holds no `agentory/parity.json`.

## Findings

### 1. The paragraph defines the records the orchestrator writes itself as a closed list, which leaves out records the tree gives it, and it sends every frame-file place to the framer

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:54`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:23`, `skills/implement/orchestration.md:190-199`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:9`, `tests/text/test_the_rules_have_one_owner.py:598-602`
evidence: read `skills/implement/orchestration.md:190-199`, `skills/code-review/orchestration.md:83-96`, `skills/code-review/orchestration.md:119-123`, `skills/code-review/orchestration.md:563-571`, `skills/implement/SKILL.md:407-408`, `skills/implement/SKILL.md:411`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:21`, `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/plan.md:23`; executed `git grep -n -i -e 'writes itself' -e 'its own records' -e 'one of its rows of' -e 'in a frame file goes' -e 'in a frame file to the framer' -e 'frame file it may not change' 97b04fc05 -- skills tests docs agents agentory/threads/1796161677-a-fold-reaches-every-statement`
regression: round-1#2
```

Why it matters: the unit is the pair of sentences the fix pass added at `skills/implement/orchestration.md:190-199`. The first says which places the orchestrator corrects in its own commit: "That is a record it writes itself, which is `routing.md`, `pr.md` or one of its rows of `frame/plan.md` *Judgments of the run*". The second routes the rest: "A place in a frame file goes to the framer as a decision". D7 and A2, as the framer's fold at `99b563e4e` wrote them, list the records the orchestrator writes itself as `routing.md`, `pr.md` and its rows of *Judgments of the run*, and send every other frame-file place to the framer. The fix built that list word for word, so the defect came from the fold and not from the build.

The tree gives the orchestrator more records than the list names. The second bullet of `skills/code-review/orchestration.md` *A round's findings go where their `kind:` line sends them, before the fix pass* already names who keeps each record (`:83-96`), and it disagrees with the new sentences at three places:

- `pr.<lang>.md` is the orchestrator's, beside `pr.md` (`:91-95`), and "no crafter writes either" (`:569-570`). A fold of a frame sentence that `pr.md` quotes makes the search print the rendering in `pr.<lang>.md`. That place is not in the list. It is not a frame file, and no crafter writes it, so neither route takes it. The reason list of the commit's body has no entry for it either.
- A row of `frame/questions.md` goes "to the party that opened it" (`:89-90`), and the orchestrator opens the rows the run writes (`skills/implement/SKILL.md:407`). The new route sends every place in a frame file to the framer, so the orchestrator would resume a framer to correct its own row. A keep file stands under `frame/` too. The bullet sends it to the fix pass (`:96`), while the new route reads it as a frame file.
- `changelog.md` is the orchestrator's to bring along in a commit after the build, a fix after the last round or a sibling's squash (`:119-123`). The search before that commit prints a second statement in the same `changelog.md`, and the paragraph sends it to a fix pass because the crafter writes the file. No fix pass follows a fix after the last round. This is the split between two writers of one file that D7's own grounds reject for a repair (`frame/plan.md:23`).

D2's rejected row says why a closed list fails: "Each change the section later gives the orchestrator needs its source added to the list, and until then the opening clause and the list read two ways at that commit" (`frame/plan.md:21`). The new list is that list, over records rather than commits.

The `git grep` above printed the statements of the list and of the frame-file route. They are `skills/implement/orchestration.md:192` and `:196`, A2 at `frame/design.md:54`, D7 at `frame/plan.md:23`, `changelog.md:3` and `:9`, and the pins at `tests/text/test_the_rules_have_one_owner.py:598` and `:602`. It also printed `trail/rounds/round-1.md:69`, a close block's quote, which stays. A search on these words is a sample under contract rules 12 and 19, and a statement of the list in other words escapes it. A2 and D7 are the framer's, and its fold writes them in its own words first. The snippet below is the paragraph and the pins the fix pass then builds to. The fix pass also owes `changelog.md:3`, whose list reads "its own records, `routing.md`, `pr.md` and its rows of *Judgments of the run*", and `:9`, whose route reads "sends a place in a frame file to the framer". The snippet covers neither.

```markdown
<!-- skills/implement/orchestration.md, from "The orchestrator corrects in that commit" to "goes to a fix pass." -->
The orchestrator corrects in that commit each place the search prints that
states the fact and that it may change itself. That is a record it keeps,
`routing.md`, `pr.md`, `pr.<lang>.md`, a row of `frame/questions.md` it
opened and its rows of `frame/plan.md` *Judgments of the run* among them,
as `skills/code-review/orchestration.md` *A round's findings go where their
`kind:` line sends them, before the fix pass* names who keeps each record;
`changelog.md` in a commit after the build that the paragraph opening **Two
commits after the build are yours, not the crafter's** of the same file
gives it; a statement the paragraph opening **The framer writes a
decision's fold** gives it to fold; or, in a repair, a record that the file
giving the repair lets it change. Each other such place has one of two
routes. A place in `frame/design.md`, in `frame/plan.md` outside
*Judgments of the run*, or in a row of `frame/questions.md` the framer
opened goes to the framer as a decision: a handover, a `chosen` row, and a
sentence of *Scope* or *Phases* that the search prints during a repair are
among them. A statement in a file the crafter writes, a keep file among
them, goes to a fix pass.

<!-- tests/text/test_the_rules_have_one_owner.py, rule 40, the pins at :598-599 and :602 -->
            "`routing.md`, `pr.md`, `pr.<lang>.md`, a row of "
            "`frame/questions.md` it opened and its rows of `frame/plan.md` "
            "*Judgments of the run* among them",
            "or in a row of `frame/questions.md` the framer opened goes to "
            "the framer as a decision",
```

```iadd
verdict: fixed d988eaf36
location: `skills/implement/orchestration.md:190-204`, `tests/text/test_the_rules_have_one_owner.py:596-615`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:3`, `agentory/threads/1796161677-a-fold-reaches-every-statement/changelog.md:9`
answer: The paste-ready fix was not applied: it widens the list, and the framer's fold at 5ce7f664e (A2, H1, D7 and the new rejected row) chose instead that the paragraph name no list of records and state no route of its own. Built to that fold: the paragraph now has the orchestrator correct "a place in a record it keeps, and a place the text that gives it the commit lets it change", that text being the paragraph opening **The framer writes a decision's fold** for a fold and, for a repair or another commit of its own, the file that gives it that commit; "Each other such place goes to the party that keeps its record", and the bullet opening "An `acted-on record` finding" of `skills/code-review/orchestration.md` *A round's findings go where their `kind:` line sends them, before the fix pass* names who keeps each record; the body's reason reads "the place states another fact, or goes to the party that keeps its record, which the body names". The list "`routing.md`, `pr.md` or one of its rows", the sentence "Each other such place has one of two routes", the two route sentences and the reason "goes to the framer, or goes to a fix pass" are gone. So `pr.<lang>.md`, a `frame/questions.md` row, a keep file and `changelog.md` after the build each reach the keeper that bullet names. changelog.md's Fixed item and Process changes row say the same and list no record. Rule 40 drops the pins of the removed phrases and pins the new correcting clause, the "party that keeps" sentence, the citation and the bullet's opening, and the body's reason; it was seen red against d988eaf36's parent text (five new phrases missing). `agentic mutate` at f20e4bbc9 turned "goes to the party that keeps its record," into "goes to the framer,", "and a place" into "or a place", and the body's reason into "or goes to the framer.", each red against rule 40; dropping the comma in the cited heading turned `tests/behaviour/test_a_cited_section_stands_in_its_file.py`'s `test_every_cited_section_stands_in_its_file` red, so the citation resolves; one probe that only moved the citation's line break stayed green, an equivalent mutant since the reader flattens whitespace. f20e4bbc9 takes the formatter's quote style for one pin, and cb1eb3e6f and d20aff901 rewrap the paragraph's lines to the wrap limit. The finding's command rerun at d20aff901, `git grep -n -i -e 'writes itself' -e 'its own records' -e 'one of its rows of' -e 'in a frame file goes' -e 'in a frame file to the framer' -e 'frame file it may not change' HEAD -- skills tests docs agents agentory/threads/1796161677-a-fold-reaches-every-statement`, prints `frame/plan.md:24`, the framer's rejected row naming the old list, which stands as the rejected approach, and `trail/rounds/round-1.md:69` and `trail/rounds/round-2.md:13`, `:19`, `:23`, `:28` and `:33`, records of what a party read, which stand; no statement in the paragraph, rule 40 or changelog.md prints.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds (executed and read): `skills/implement/orchestration.md:183-188` binds each change of the orchestrator's own to a record statement "whatever names the statement". It gives the fold, the narrowing and the repairs after a framer's hand-back, a round's finding or the inspector's verdict as "examples of such a commit, not a closed list", and it exempts a commit that only adds a row or a record. A1 (`frame/design.md:53`), D2 (`frame/plan.md:20`) and both entries of `changelog.md` say the same. The finding's command, `git grep -n -F -e "withheld\` verdict names" 97b04fc05 -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`, printed only `trail/rounds/round-1.md:20` and `:53`, the round's quotes of the old text. The close's claims hold: the pinned phrases stand at `tests/text/test_the_rules_have_one_owner.py:589-595`, and `git grep -q -F` of each new phrase at `99b563e4e`, the fix's parent, exited 1, so the pins fail against the old text. The fix replaced no mechanism and repairs no race, so the close owed no list beyond the statements of the fact.

```iadd
confirms: round-1#2
```
What holds (executed and read): a frame sentence the search prints during a repair now has a route. `skills/implement/orchestration.md:196-199` sends it to the framer as a decision, and H1's reason "goes to the framer" (`frame/design.md:65`) names that route in the body. The finding's command, `git grep -n -F -e 'to a fix pass' 97b04fc05 -- skills/implement/orchestration.md agentory/threads/1796161677-a-fold-reaches-every-statement`, printed the places the close names, each as it describes. The finding's case holds. The new list of records that the same fix wrote is finding 1 of this round, whose `regression:` line names this finding.

```iadd
confirms: round-1#3
```
What holds (executed and read): the paragraph no longer says that places under `trail/` "stay as they are". It names a statement of a phase record that a repair corrects as a place the commit changed, and it leaves unnamed only a `trail/` or `inspection.md` place the commit leaves (`skills/implement/orchestration.md:205-209`). H1 (`frame/design.md:65`), D3 (`frame/plan.md:26`) and `changelog.md:3` and `:9` say the same. The finding's command, `git grep -n -F -e 'what a party read' 97b04fc05 -- skills agentory/threads/1796161677-a-fold-reaches-every-statement tests`, printed the places the close lists. The remaining hits are the round 1 record, G3, `routing.md:17` and the rewritten statements.

```iadd
confirms: round-1#4
```
What holds (executed and read): `pr.md:7-8` quotes both cells of the second `## Removes` row of `frame/design.md:78` word for word, the naming cell first. `bin/agentic pr-body --body ../body.md --base 806484e08 agentory/threads/1796161677-a-fold-reaches-every-statement` in a clone at the target exited 0, and the body it wrote holds both lines. Claimed in `a6171f152`'s body: the search and its places left. Found: the command run at `a6171f152`'s parent printed those places, and also `frame/design.md:73` and `:75`, the `## Removes` heading and the table's header row, which the body does not name. A heading states no fact, so its reader, the settling session, does nothing differently, and that is no finding.

What matched, places under `trail/` in a commit that is no repair (read): a statement of a phase record printed by the search at a fold is in a file the crafter writes, so the route sentence at `:199` could be read to send it to a fix pass. The body sentence at `:207-209` leaves such a place unnamed "since such a place records what a party read or did", and the fix pass writes no phase record (`skills/code-review/orchestration.md:107`). The round takes that sentence to mean the place stays. It found no reader who would send it on, so this is no finding.

What matched, the new pins against their group (read): the pins at `tests/text/test_the_rules_have_one_owner.py:589-613` are rows of rule 40, run by the module's two parametrized tests. Each holds a sentence the fix added, which no other case held, and the old list's two phrases were removed with the sentence they pinned.

What matched, the frame's chosen rows against the paragraph (read): D2, D3 and D7 at `frame/plan.md:20`, `:26` and `:23` hold in `skills/implement/orchestration.md:183-209` as the rows state them, and so do A1 and A2 at `frame/design.md:53-54` and H1 at `:65`. Finding 1 holds that D7 and A2 are wrong in themselves, not that the build departs from them.

What matched, the orchestrator's routing row (read): the row added at `frame/plan.md:65` sends findings 1 to 3 to the framer and finding 4 to the orchestrator's repair. That matches the bullets of `skills/code-review/orchestration.md` *A round's findings go where their `kind:` line sends them, before the fix pass* for their `kind:` lines and locations. It names the commits only as coordinates.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check, which the build handed over `unverified` | `agentory/threads/1796161677-a-fold-reaches-every-statement/gaps.md:7` | the orchestrator, after the rounds leave no finding open |
| A7's search over a records root under the common git directory, read only, as round 1 left it; the fix range does not change H2 | `agentory/threads/1796161677-a-fold-reaches-every-statement/frame/design.md:59` | the orchestrator, should it want the run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/text/test_the_rules_have_one_owner.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/behaviour/test_waiver_decided_at_start.py -q -p no:xdist` in a clone at `97b04fc05` | exit 0, 176 passed, 1 warning naming `skills/code-review/SKILL.md:385`, a file the range does not change |
| `git grep -q -F '<phrase>' 99b563e4e -- skills/implement/orchestration.md` for six phrases the fix pinned | exit 1 for each: none stands in the fix's parent text |
| `bin/agentic pr-body --body ../body.md --base 806484e08 agentory/threads/1796161677-a-fold-reaches-every-statement` in the clone | exit 0; the body holds the two `## Removes` lines of `pr.md` |
| `grep -rn -i -e 'Removes' -e 'nothing in return' agentory/threads/1796161677-a-fold-reaches-every-statement/` in the clone at `a6171f152~1` | printed the places `a6171f152`'s body names, and `frame/design.md:73` and `:75`, which it does not |
