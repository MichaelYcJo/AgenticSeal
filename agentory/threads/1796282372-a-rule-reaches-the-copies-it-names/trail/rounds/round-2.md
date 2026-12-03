# Review round 2: 1796282372-a-rule-reaches-the-copies-it-names

```iadd
target: 9ecb54e94, fixes f736789b2..9ecb54e94
```

A verifying round over the fixes of round 1, `f736789b2..9ecb54e94`, read in a `git clone --no-local` of the repository at `9ecb54e94`. The base is `origin/release/next` at `1ad8d2619`, which is also the merge base, and the range holds no merge (`git log --merges f736789b2..9ecb54e94` printed nothing). The range holds the round 1 record `2acbab2bb`, the framer's fold `47696468d` (`frame/design.md` and `frame/plan.md`), the fix commits `0789d3882` (rule 19, `skills/implement/fold-and-reframe.md`, the new module) and `95c35751b` (`changelog.md`), and the close blocks at `9ecb54e94`. The records read whole at the target are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md` and `trail/rounds/round-1.md`. No `agentory/parity.json` stands, and `agentory/config.json` has no `Pact` key and no `File length` key.

Carried from round 1 and not re-established: the `## Rule changes` target sections in `docs/running/the-agent-set.md`; the measure of H2 at `9a8378d52`, `93483077b` and `1ad8d2619` (14,032 bytes); G9's list of the cases that read the three files; and round 1's judgment that `docs/running/the-agent-set.md:97-98` ("the `git grep` the same rule asks") changes nothing its reader does. The H1 citations of `skills/implement/fold-and-reframe.md` were carried by coordinate: the fix changed one line of that file, line 38, and added or removed none, so the citations stand at lines 14-15, 57-58 and 82, where round 1 read them. Every verdict below is this round's own.

## Findings

No finding. Both of round 1's closes hold, and the units the fix range added or changed hold no defect this round found.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: rule 19's first paragraph now has the search run "on each name and word the fact carries, an identifier, a path, a value, a heading or a row's number as `G9`, not on the amended wording" (`skills/agent-contract/SKILL.md:190-192`, read). That is what *Scope* item 1 and acceptance row S1 promise (`frame/design.md:63`, `:84`). The S1 case pins the sentence (`tests/text/test_a_rule_reaches_the_copies_it_names.py:55-64`, read). The case can fail: with only rule 19 and the fold file put back to `f736789b2`, the S1 case and the S5 case failed and the other five passed (executed, `## Probes`). The close's `answer:` claims "both red, none survived" for its mutants, and the revert probe agrees for the two sentences the fix changed. The close's class covers the fact's other statements. Round 1's evidence command, run again at the target (executed, `## Probes`), prints "name and word" or "names and words" at every statement of this work item outside the round records: rule 19:191, `skills/implement/fold-and-reframe.md:31`, `skills/implement/orchestration.md:193`, the module's S1 and S5 cases, `changelog.md:3` and `:9`, and `frame/design.md:63`, `:66`, `:84`, `:88`, `:107`, `:115` and `:132`. The exceptions are `frame/design.md:37` (G7, *Grounding*, dated to `9a8378d52`) and `frame/plan.md:60` (the orchestrator's dated row on round 1, which names the old statement as the cause of the routing). A wider search on "names of the fact", "what no name", "names search", "none of those names", "each name of the fact" and "under none of its names" printed only lines of `trail/rounds/round-1.md` (executed). That search is a sample under contract rules 12 and 19, and a statement of the fact in other words escapes it. The reading of `frame/design.md`, `frame/plan.md`, `changelog.md` and `gaps.md` whole at the target found none. The fold's `47696468d` also rewrote plan A7's "the names search" to "rule 19's search", and design *Scope* Out's "Each names the fact's words, which item 1 keeps" (`frame/design.md:74`) is true again of rule 19. The close says the phase record's row for item 1 (`trail/phases/phase-1.md:13`, "each name the fact carries") stays and names it with what HEAD holds. That is what `skills/implement/fix-pass.md` *The close blocks, last* asks of a sentence a fix makes false of HEAD, and the phase record states the commit of its Status cell, `853c41558`. The fix replaced no mechanism, is no fix of a race, and its finding holds no `recurs:` line, so no list of *A close is confirmed only where the fix covered its class* is owed beyond the statements above. H2 holds: `skills/agent-contract/SKILL.md` is 14,439 bytes at `0789d3882`, `95c35751b` and `9ecb54e94`, 407 over `9a8378d52`, fewer than 410 (executed).

```iadd
confirms: round-1#2
```
What holds: the first `to` of `## Rule changes` now names "the merge order of the release's other items, whoever chose it" in its own words (`frame/design.md:119-121`, read). The check that printed round 1's notice at that `to` prints no notice at `frame/design.md` at the target (executed, `chain_check.py --baseline 1ad8d2619 --root . --worktree` in the clone, `## Probes`). The fold also took round 1's "name and word" into the same `to` (`:107`, `:115`) and into the second `to` (`:132`), and the second `to` states what `skills/implement/fold-and-reframe.md:31-38` and `:46-51` hold.

What matched: the fix pass's account names its closing read as partial (read, its hand-back as the caller relays it): `skills/implement/fold-and-reframe.md`'s hunk was read by `git diff` and `git grep`, and the frame files by the `--fix-pass` hunks. This round read the fold's first rule whole at the target (`skills/implement/fold-and-reframe.md:29-62`, read) and the frame files whole. In the rule, the one changed line agrees with *Scope* item 4(a) and with the sentences around it, and the frame holds no sentence the fix range made false beyond those the close names.

What matched: the new words of `skills/implement/fold-and-reframe.md:38`, "finds stating the fact under none of the names and words it listed", carry *Scope* item 4(a)'s wording, where the fold is the subject. The rule addresses the framer as "you", so "it" has no antecedent that did the listing, and a reader may take it for the search. Under either reading the framer reads the three frame files for sentences that state the fact under none of the searched names and words, so the reader does nothing different, and this round opens no finding on it. "the names and words you listed" would leave one reading. The line is 85 columns, inside the 88 that `tests/behaviour/test_docs_line_wrap.py` holds, and that module passes (executed).

What matched: outside the fix range, design *Scope* Out (`frame/design.md:74`) cites "`frame/plan.md` A17" for the paragraph of `skills/implement/orchestration.md` that holds the orchestrator's `grep -rn -i`. The row that weighs that paragraph is A15 (`frame/plan.md:30`), and A17 weighs the two `add` operations. The citation has read A17 since the first frame `426eac877` (executed, `git blame -L 74,74` and `git show <commit>:frame/plan.md` at `426eac877`, `93483077b` and `f736789b2`), so the fix range did not make it. The bullet states its own decision and reason, so its reader does nothing different, and this round opens no finding. A later fold or the inspector can correct the row's number.

What matched: the renamed and reworded cases. `test_the_search_runs_on_each_name_and_word_the_fact_carries`, `test_the_whole_read_finds_what_no_name_or_word_finds` and `test_a_fold_searches_the_names_and_words_before_it_reads_the_frame_whole` cover what they covered at `f736789b2`, and the S1 and S5 assertions follow the rewritten sentences (read, the module's diff). No case was added, so no case is read against a group.

What matched: seven narrow modules pass at the target (executed, `bin/test` over `tests/text/test_a_rule_reaches_the_copies_it_names.py`, `tests/text/test_the_rules_have_one_owner.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, `tests/text/test_a_moved_rule_leaves_its_definition.py`, `tests/text/test_the_agent_contract_holds_the_universal_rules.py` and `tests/hooks/test_edit_leaves_copies.py`, 272 passed). The close's claim that `bin/test tests/text tests/behaviour -q` passed at `95c35751b` (1071 passed, 19 skipped) was not re-run. `git grep` over `tests`, `skills`, `agents`, `docs`, `hooks`, `lib` and `templates` for the replaced phrases printed only rule 19, the fold file and the new module (executed), so no other module reads the words the fix changed. The suite stays `unverified`.

What matched: `gaps.md`, `routing.md`, `frame/questions.md` and phase 1's Status cell did not change in the range, and each still reads true of the target (read). `changelog.md:3` and `:9` state rule 19 and the fold as the target holds them (read).

Nothing stays open after this round. What comes due is the orchestrator's: its runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate: the whole suite, the repository-wide lint and format, and the *Verified by* cell's `bin/test tests/text tests/behaviour -q` run whole, which this round did not take (contract rule 2) | `gaps.md` `## Not verified`, first row | the orchestrator |
| Whether a writer acts on the rewritten sentences, which no case can start an agent to show | `frame/questions.md` Q1, `gaps.md` `## Not verified` | the settling session, at the next settle |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i -e "name the fact carries" -e "names the fact carries" -e "name and word" -e "fact's names" -- .` at `9ecb54e94` in the round's clone | the lines named under `confirms: round-1#1`, with the round 1 record's own lines and two lines of the released item `1796161677-a-fold-reaches-every-statement`, which this item does not change |
| `git show <commit>:skills/agent-contract/SKILL.md \| wc -c` for `9a8378d52`, `f736789b2`, `0789d3882`, `95c35751b` and `9ecb54e94` | 14,032, then 14,439 at each of the other four |
| `git checkout f736789b2 -- skills/agent-contract/SKILL.md skills/implement/fold-and-reframe.md && bin/test tests/text/test_a_rule_reaches_the_copies_it_names.py -q -p no:xdist`, then `git checkout HEAD -- skills` | exit 1: the S1 case and the S5 case failed, five passed; the clone was restored to the target |
| `python3 skills/code-review/scripts/chain_check.py --baseline 1ad8d2619 --root . --worktree` in the round's clone at `9ecb54e94` | exit 0; no notice at `frame/design.md`; "a verifying round is owed" for `round-1#1`, and the gate record and inspection not yet written |
