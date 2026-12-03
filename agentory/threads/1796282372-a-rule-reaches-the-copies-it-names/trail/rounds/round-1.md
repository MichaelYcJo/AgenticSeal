# Review round 1: 1796282372-a-rule-reaches-the-copies-it-names

```iadd
target: f736789b2 against release/next
```

A finding round over the whole branch, `1ad8d2619..f736789b2`, read in a `git clone --no-local` of the repository at `f736789b2`, the base `origin/release/next` at `1ad8d2619` and the merge base the same commit. No earlier round exists, so no fact is carried from one and every verdict below is this round's own. The records read whole at the target are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, and the issue #1718 was read with its body (no comments). No `agentory/parity.json` stands, and `agentory/config.json` has no `Pact` key and no `File length` key. The texts under review are the tree's copies of `skills/agent-contract/SKILL.md` rule 19, `skills/implement/fold-and-reframe.md`, `skills/implement/fix-pass.md` *The close blocks, last*, and the new `tests/text/test_a_rule_reaches_the_copies_it_names.py`.

## Findings

### 1. Rule 19 asks the search on the fact's names alone and turns it away from words, where S1 and the texts that cite it search each name and word

```iadd
severity: must
kind: promise not shown
location: `skills/agent-contract/SKILL.md:190-192`, `tests/text/test_a_rule_reaches_the_copies_it_names.py:55-63`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/changelog.md:3`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/changelog.md:9`
evidence: executed `git grep -n -i -e "name the fact carries" -e "names the fact carries" -e "name and word" -e "fact's names" -- .` at f736789b2 in the round's clone; read `skills/agent-contract/SKILL.md:188-197`, `skills/implement/fold-and-reframe.md:31-38`, `skills/implement/orchestration.md:190-195`, `skills/implement/SKILL.md:364-368`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md:63`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md:74`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md:84`
```

Why it matters: acceptance row S1 of `frame/design.md:84` promises that "the rule asks the search on each name and word the fact carries, not on the amended sentence's wording", and *Scope* item 1 (`frame/design.md:63`) says the same: "each name and word the fact carries, such as an identifier, a path, a value, a heading and the number of the row or clause". The built paragraph says "The search runs on each name the fact carries, an identifier, a path, a value, a heading or a row's number as `G9`, not on the amended sentence's words" (`skills/agent-contract/SKILL.md:190-192`). The words of the fact are gone. The old paragraph's floor, "found at least with `git grep` on its words", is gone too, and the new clause turns the search away from the sentence's words. A writer whose fact carries no identifier, such as "never fails the job" of the issue's row #1671 r1 f1, now reads that the search runs on names and not on those words. It leaves even a copy in the same words to the whole read. That is the reverse of what the issue asks.

The built texts that cite the rule still say "name and word". The fold has the framer "list each name and word the fact of each decision carries, as contract rule 19 names them" (`skills/implement/fold-and-reframe.md:31-32`), and rule 19 now names no word. The orchestrator searches "by each name and word the fact carries" (`skills/implement/orchestration.md:193`). The builder searches "by `git grep` on its words" (`skills/implement/SKILL.md:366`). Design *Scope* Out (`frame/design.md:74`) keeps those places because "Each names the fact's words, which item 1 keeps", and item 1 as built does not keep them. The case of S1 pins the narrowed wording (`tests/text/test_a_rule_reaches_the_copies_it_names.py:59-63`), so no case holds the promise's "and word". The phase record's claim that "no kind of sentence item 1 names was dropped" is true of the three kinds of sentence. It says nothing of the word half of the search.

The fix has to stay under H2's bound of fewer than 410 bytes of growth over `9a8378d52`. Adding "and word " costs 9 bytes, and "not on the amended wording" in place of "not on the amended sentence's words" saves 9. Measured in memory at the target, the file stays at 14,439 bytes, 407 over `9a8378d52` (see `## Probes`). The wrap below changes only which spaces are line ends.

```markdown
`skills/core/SKILL.md` *The rule a mechanism is kept against* states the
rule. What stood on the old fact, which the same commit removes or
corrects, is every other sentence, case and citation stating it. The search
runs on each name and word the fact carries, an identifier, a path, a
value, a heading or a row's number as `G9`, not on the amended wording;
rule 12 calls that a sample. It misses a sentence that states the fact in
other words, counts the list it changes, or says *the same* of the amended
one; reading each sentence of the records that state the present for the
fact finds those. A correction written beside the sentence it corrects
leaves both for the next reader to choose between.
```

```python
def test_the_search_runs_on_each_name_the_fact_carries():
    """S1. The first paragraph has the search run on each name and word of
    the fact, a row's number among them, and not on the amended wording."""
    first = _rule_19()[0]
    assert (
        "The search runs on each name and word the fact carries, an "
        "identifier, a path, a value, a heading or a row's number as `G9`, "
        "not on the amended wording" in first
    )
    assert "found at least with `git grep` on its words" not in first
```

The search above printed these statements of the fact. The snippets cover the rule and its case. The fix pass owes the rest, and the search is a sample under contract rules 12 and 19, since a statement in other words escapes it:

- `changelog.md:3`, "searches every name the fact carries" in the bold line and "The rule now has the search run on each name the fact carries"; and `changelog.md:9`, "run on each name the fact carries". The builder keeps that file, so both become "each name and word".
- `frame/design.md:106-107` and `:115` of `## Rule changes`, "run on each name the fact carries" and "The search now runs on the fact's names"; and `:131-132`, "for each name of the fact it changes", which the reading found and the search did not print. These are the framer's lines, so the fix pass names them in its hand-back for a fold.
- `trail/phases/phase-1.md:13` states its commit. Under the rewritten *The close blocks, last* it stays, and the close block's `answer:` names it with what HEAD holds.
- `frame/design.md:63`, `:66`, `:84`, `skills/implement/fold-and-reframe.md:31` and `skills/implement/orchestration.md:193` already say "name and word" and need no change.

The H2 measure the phase record quotes is taken again after the fix and quoted in the `answer:`.

```iadd
verdict: fixed 0789d3882
location: `skills/agent-contract/SKILL.md`, `skills/implement/fold-and-reframe.md`, `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/changelog.md`
answer: Rule 19's first paragraph now says the search runs on each name and word the fact carries, not on the amended wording (`0789d3882`, the finding's text with its wrap). The S1 case pins that sentence and was shown red with `agentic mutate` putting back "each name the fact carries" and "not on the amended sentence's words", both red, none survived. The statements of the same fact in files the pass writes were corrected: the fold's "finds stating the fact under none of those names" is now "under none of the names and words it listed" (`skills/implement/fold-and-reframe.md:38`, outside the finding's `location:`, named above), the S1 case's name and docstring, the S2 case's name, the S5 case's name, docstring and assertion, and `changelog.md` in `95c35751b` (the bold line, the rule sentence, "lists the fact's names and words" and the Why cell). The evidence command `git grep -n -i -e "name the fact carries" -e "names the fact carries" -e "name and word" -e "fact's names" -- .` was run again after the last fix commit and prints, outside `trail/rounds/round-1.md`: `skills/agent-contract/SKILL.md:191`, `skills/implement/fold-and-reframe.md:31` and `skills/implement/orchestration.md:193`, which say "name and word"; the test file, which now says it; `changelog.md` lines 3 and 9, which say it; `frame/design.md:37`, `:63`, `:66`, `:84`, `:88`, `:107`, `:115` and `:132` and `frame/plan.md:60`, the framer's fold of `47696468d` (it states the fact as names and words); and `trail/phases/phase-1.md:13` and `:16`, which stay. `trail/phases/phase-1.md` states what the phase found at `853c41558`, its Status cell's commit: its row for item 1 reads "The search runs on each name the fact carries, a row's number among them", and HEAD holds "each name and word the fact carries, a row's number among them" in rule 19 and the S1 case; its H2 line, "Shortening the wording of items 1 and 3 ... brought it under", stays as it reads. H2 after the fix, `wc -c skills/agent-contract/SKILL.md` at `95c35751b`: 14,439 bytes, 407 over the 14,032 of `9a8378d52`, so the bound of fewer than 410 holds. Probes: `bin/test tests/text tests/behaviour -q` at `95c35751b`, 1071 passed and 19 skipped; the five modules of the phase's second set were not re-run, since the fix touches no file they read beyond the text rule 19 states. The range was read with `agentic range agentory/threads/1796282372-a-rule-reaches-the-copies-it-names --from f736789b2 --out <scratch>/range.txt --fix-pass` at `95c35751b`, 439 lines, bound 40, none cut, read to the last line; the first run at `0789d3882` reported `not read: ... changelog.md has an uncommitted change`, which `95c35751b` committed, and was re-run. The frame files were read by their hunks, which the fold made, and no statement of `routing.md` or the frame stands in a hunk that HEAD contradicts.
```

### 2. The first `to` of `## Rule changes` copies a run of rule 19's new words into the policy document

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md:118-121`
evidence: executed `python3 skills/code-review/scripts/chain_check.py --baseline 1ad8d2619 --root . --worktree` in the round's clone at f736789b2; read `skills/agent-contract/SKILL.md:213-218`, `docs/running/the-agent-set.md:94-125`
```

Why it matters: the check printed this notice at the frame: "agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md:106  this `to` repeats a passage of `skills/agent-contract/SKILL.md`: 1 of its runs of 15 words stand there, one of them "the order in which the release's other items merge, even where the run chose it,"". The settle writes the `to` into `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*. The contract keeps the same words in rule 19's third paragraph (`skills/agent-contract/SKILL.md:215-216`). After the settle, two files would state the wording of one rule, and the next change to rule 19's list of states outside the branch would leave the policy document's copy standing. That is the kind of stale copy this work item exists to stop. The `to` needs only the reason and the effect, which it can state in its own words. The document's existing paragraph on the same rule already names states by kind and not in the contract's words (`docs/running/the-agent-set.md:109-125`).

The reworded lines below cleared the notice when the round's clone held them (see `## Probes`). The framer's fold that applies them can also take finding 1's "name and word" into lines 106-107 and 115 of the same `to`.

```markdown
    there. The same rule lets a count stand only in the sentence that
    opens its list, and names as states outside the branch the merge
    order of the release's other items, whoever chose it, and a phase's
    result that waits on such a state. Whether a sentence
    states the fact is the reader's judgment, so no script reads for one.
```

```iadd
verdict: fixed 47696468d
location: `agentory/threads/1796282372-a-rule-reaches-the-copies-it-names/frame/design.md`
answer: The framer's fold of round 1, `47696468d`, wrote the first `to` of `## Rule changes` in its own words ("the merge order of the release's other items, whoever chose it"), so it no longer repeats a run of rule 19's words, and took finding 1's "name and word" into the same `to`. This pass changed no line of it.
```

## Confirmations

What matched: H2, measured with `git show <commit>:skills/agent-contract/SKILL.md | wc -c` (executed): 14,032 bytes at `9a8378d52`, at `93483077b` and at the base `1ad8d2619`, and 14,439 bytes at `853c41558` and at `f736789b2`. That is 407 bytes of growth, fewer than 410. The phase record's figures are correct.

What matched: H1, read. The only hunk of `skills/implement/fold-and-reframe.md` covers its old lines 28 to 56. The three citations H1 pins stand unchanged: *An orchestrator's reading of the frame is answered in one exchange* at lines 14-15, *Order of work* steps 4 and 5 at lines 57-58, and *A mark is not the answer to a blocked step* at line 82.

What matched: *Scope* item 2, read at `skills/agent-contract/SKILL.md:206-207`. "or beside the list, where a change to the list meets it" is gone, and the sentence says a count stands only in the sentence that opens its list, "the one its members follow". The second paragraph's "the `git grep` this rule asks" now reads "the search this rule asks" (`skills/agent-contract/SKILL.md:203`), in step with the first paragraph.

What matched: *Scope* item 3 and S4, read at `skills/agent-contract/SKILL.md:213-218`. The list of examples adds "the order in which the release's other items merge, even where the run chose it", and the held sentence adds "or a phase's result that waits on it". The phase record says the build wrote no sentence on the order this item states against another. The word "other" keeps that order the item's own decision, the remedy "states what the work item decided" stands unchanged, and the S4 case pins the word "other". This round judges that reading sufficient. `templates/records/sdd-routing.md:17` and `templates/records/sdd-plan.md:27` agree with it.

What matched: *Scope* item 4, read at `skills/implement/fold-and-reframe.md:29-61`. (a) The fold lists the fact's names and words, runs `grep -rn -i` with one `-e` each over `agentory/threads/<work-item-id>/`, rewrites what the search prints and what the whole read finds under none of those names, and quotes the search in its hand-back. (b) One sentence has the framer read the *Judgments of the run* row against the frame as the fold leaves it, and name each contradicted statement it does not write, with `routing.md`, `gaps.md` and `changelog.md` among them. "name any defect in it" and "in a file you do not write" are gone. The kinds of sentence the fold rewrites follow finding 1 once rule 19 names words again.

What matched: *Scope* item 5, read at `skills/implement/fix-pass.md:247-255`. The new sentence fits the paragraph's opening, "A fix pass appends close blocks and writes no phase record" (`skills/implement/fix-pass.md:228`). The repair it cites is in `skills/implement/orchestration.md:217-218`, "a statement of a phase record that a repair corrects among them".

What matched: the build's `seen red` claim (executed). With the three texts put back to `38b925eff` in the round's clone, all seven cases of the new module failed. Each removal guard is a plain `not in` on the flattened paragraph, so putting the old words back fails it alone (read). This round did not re-run the build's `agentic mutate` run. The new module declares no `TARGET`, and its cases pin sentences that no other case pins: `git grep` over `tests` printed no other case on rule 19's sentences beyond the citation checks of `tests/text/test_the_rules_have_one_owner.py`. The third assertion of the S4 case pins an old clause of the same paragraph that the diff did not change. That clause leaves the text as the frame says, and this round opens no finding on it.

What matched: ten narrow modules pass at the target (executed, `bin/test` over `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, `tests/text/test_a_choice_left_to_the_build_owes_no_fold.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/hooks/test_edit_leaves_copies.py`, `tests/text/test_review_axes.py` and `tests/text/test_every_agent_reads_the_contract.py`, 328 passed). This is not the *Verified by* cell's whole `bin/test tests/text tests/behaviour -q`. The phase record carries no label of that run, and the suite stays `unverified`.

What matched: *Scope* item 0 and the phase record's table, read. Each row whose right cell names an item maps to the sentence the phase record names (`trail/phases/phase-1.md:11-19`). The row of #1671 r1 f1 names no item, as plan A11 weighs.

What matched: the `## Removes` rows against the diff, read. Each removed sentence or clause is gone from its file, and each lands where its row says. The design states that the work adds no mechanism, and no gate, hook or check changed. So `CONTRIBUTING.md` *What a change to a gate must carry* asks nothing more of it, and *Operational impact* states no version move, which matches `routing.md`'s *Order* bullet.

What matched: `docs/running/the-agent-set.md:97-98` still says "the `git grep` the same rule asks of the next change". Rule 19 now says "the search", so the word differs, but the paragraph's point holds and its reader would act no differently. No finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the whole suite, the repository-wide lint and format, and the *Verified by* cell's `bin/test tests/text tests/behaviour -q` run whole, which this round did not take (contract rule 2) | `gaps.md` `## Not verified`, first row | the orchestrator |
| Whether a writer acts on the rewritten sentences, which no case can start an agent to show | `frame/questions.md` Q1, `gaps.md` `## Not verified` | the settling session, at the next settle |

## Probes

| Command | Result |
|---|---|
| `git checkout 38b925eff -- skills/agent-contract/SKILL.md skills/implement/fold-and-reframe.md skills/implement/fix-pass.md && bin/test tests/text/test_a_rule_reaches_the_copies_it_names.py -q -p no:xdist`, in the round's clone, then `git checkout HEAD -- skills` | exit 1, seven cases failed, each on the sentence it pins; the clone was restored to the target |
| an in-memory Python replace of "each name the fact carries" with "each name and word the fact carries", and of "not on the amended sentence's words" with "not on the amended wording", over `skills/agent-contract/SKILL.md` at the target, measuring `len(text.encode())` | 14,439 bytes before and after, 407 over `9a8378d52`'s 14,032 |
| finding 2's lines put into the round's clone's `frame/design.md` with the `Edit` tool, `python3 skills/code-review/scripts/chain_check.py --baseline 1ad8d2619 --root . --worktree`, then `git checkout HEAD -- agentory` | the check printed no notice at `frame/design.md`; the clone was restored to the target |
