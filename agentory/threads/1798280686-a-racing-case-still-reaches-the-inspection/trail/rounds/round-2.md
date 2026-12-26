# Review round 2: 1798280686-a-racing-case-still-reaches-the-inspection

```aicd
target: 899e8ea78, fixes 5be14d3f2..899e8ea78
```

In this record `<out>` is a directory beside the round's clone of the branch at the target.

## Findings

No finding.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `skills/code-review/when-a-case-acts.md:125` no longer asks a round to answer before it reads the builder's line. It has the statement come from the cases, says that a verifying round has read the fix pass's line by then, and has it take that line as a claim. Read beside `agents/proofer.md` steps 3 to 5 and its paragraph on a resumed proofer, the order can be followed in a finding round, in a fresh verifying round and in a resumed one. The finding's command, run at the target, no longer prints the old sentence.

```aicd
confirms: round-1#2
```
What holds: `agents/proofer.md:51` has the round draft its answer at step 4, from the cases, `none in` and a bare `none` included, before it opens a record of step 5. So the order reaches a round that opens the file on the class late or never. The older sentence at `agents/proofer.md:44`, on reaching the answers of stage 1 before the records of step 5, does not contradict it. Step 3 has already given a verifying round the one record it opens first, the new sentence excepts the same record, and every other record stays closed under both. Whether a spawned round follows the text is row 5 of `gaps.md`, which the orchestrator answers.

```aicd
confirms: round-1#3
```
What holds: `tests/text/test_a_record_states_what_each_case_waits_for.py:187` pins the three statements. The round deleted each one again, as round 1 did, and the case failed each time.

What matched: whether the fix does what the three findings ask and leaves what worked before. The diff changes two texts and one test module, and the sentence on a builder's line that is absent stands in its words.

What matched: whether the tests protect the fix. The two cases on the round's order fail against the texts before it, and the case on the memo and the list fails with each statement gone. The fix touches no seam between units of code, so no break of one is owed.

Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its changed cases read tracked texts in the test's own process.

## Nits

| What differs | Location |
|---|---|
| *Scope* item 2 has the round reach its statement at step 4 of `agents/proofer.md`, and the section now also places a resumed proofer's draft where it reads the fix diff, and has a line already read taken as a claim | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/frame/design.md` *Scope* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a spawned proofer drafts its answer before it opens a phase record, and still raises the archive case | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/gaps.md` *Not verified*, row 5 | the orchestrator |
| The repository's full suite, lint and typecheck, `unverified` | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/gaps.md` *Not verified*, row 4 | the broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -F -e 'before it reads the builder' -e 'opens the record of the round' -e 'read the record of the' -e 'close block of the finding whose fix changed the file' -- agents skills docs templates` | `agents/proofer.md:36` and `:197`, and `skills/implement/fix-pass.md:150` |
| `git grep -n -F -e 'before it opens a phase record' -e 'records of step 5' -- agents skills docs templates` | `agents/proofer.md:45` and `skills/code-review/when-a-case-acts.md:128` |
| `bin/agentic red --from 51eb17309 --tests "bin/test tests/text/test_a_record_states_what_each_case_waits_for.py -q -p no:xdist" agents/proofer.md skills/code-review/when-a-case-acts.md` | red: 2 failed, 10 passed, the two being `test_the_round_reaches_its_own_statement_and_a_missing_line_is_no_finding` and `test_the_proofer_and_the_review_skill_name_the_rounds_line`; exit 0 at HEAD |
| `bin/agentic mutate` over `templates/setup/config.md`, `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md`, the statement on the line deleted from each in turn, `--tests "bin/test tests/text/test_a_record_states_what_each_case_waits_for.py -q -p no:xdist" --out <out>` | red three times, each on `test_the_memo_and_the_untranslated_list_name_the_statement` |
