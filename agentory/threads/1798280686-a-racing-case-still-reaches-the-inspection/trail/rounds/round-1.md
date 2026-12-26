# Review round 1: 1798280686-a-racing-case-still-reaches-the-inspection

```aicd
target: 5be14d3f2 against origin/release/next
```

In this record `<clone>` is the round's clone of the branch at the target, `<out>` a directory beside it, and `<transcript>` the kept transcript of the proofer of run 1.

## Findings

### 1. A verifying round is told to answer before it reads the builder's line, and also to read that line first

```aicd
severity: must
kind: unforeseen defect
location: `skills/code-review/when-a-case-acts.md:125`, `tests/text/test_a_record_states_what_each_case_waits_for.py:122`
evidence: executed `git grep -n -F -e 'before it reads the builder' -e 'opens the record of the round' -e 'read the record of the' -e 'close block of the finding whose fix changed the file' 5be14d3f2 -- agents skills docs templates`
```

Why it matters: the section says "A round reaches its own statement before it reads the builder's". A fix pass writes the builder's line in the `answer:` of a close block (`skills/implement/fix-pass.md:150`). That block stands in the record of the round before, and a verifying round opens this record before anything else (`agents/proofer.md:36` and `:194`). So a verifying round over a fix that changed a test file cannot do what the sentence asks. It either reads its closes late, against its definition, or passes the sentence by. The sentence names the phase record as the place to keep closed, and nothing says how to take the line the round has already read.

The command printed the sentence, the two of `agents/proofer.md` and the one of `skills/implement/fix-pass.md`. It is a sample. `frame/design.md` *Scope* item 2 speaks of the phase record alone, so the fix leaves it true.

The fix below stood in the round's clone with the one of finding 2, and `tests/text`, `tests/docs` and three files of `tests/behaviour` passed. `frame/plan.md` *Phases* has run 1 taken again where a fix changes this section, so one retake answers for findings 1 and 2.

```markdown
**A round reaches its own statement from the cases, and never from the
builder's**: at step 4 of `agents/proofer.md` *Order of work*, before it opens
a phase record, and it compares the builder's with its own at step 5. A
verifying round has by then read the fix pass's line, which stands in a close
block of the record it opens first, and takes that line as a claim. A builder's
line that is absent, as in a record of an earlier release, or that leaves out a
case or a test file, is no finding and no nit, since the round's own statement
covers both.

In `test_the_round_reaches_its_own_statement_and_a_missing_line_is_no_finding`,
one fact more:

        "A verifying round has by then read the fix pass's line",
```

```aicd
verdict: fixed 6838b32c4
answer: The section of `skills/code-review/when-a-case-acts.md` now has a round reach its statement from the cases, take a line it has already read as a claim, and place a resumed proofer's draft where it reads the fix diff. The pasted snippet was rewritten for that: it said a round drafts before it opens a phase record, which a resumed proofer did at an earlier target, so the text reads "at this target". Read beside steps 4 and 5 of `agents/proofer.md` for a finding round, a fresh verifying round and a resumed one, no text asks for an order another rules out. The case seen red by `agentic red --from 51eb17309` over `agents/proofer.md` and the section, 2 failed with it among them. The finding's command, run again without the target, still prints `agents/proofer.md:36` and `:197`, which have a verifying round read the record of the round before first, as the new sentence allows, and `skills/implement/fix-pass.md:150`, which says where the builder's line goes and is true. Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its cases read tracked texts in the test's own process.
```

### 2. The order of the round's own answer stands only in a file that the round may open late or not at all

```aicd
severity: should
kind: promise not shown
location: `agents/proofer.md:48`, `skills/code-review/when-a-case-acts.md:125`, `tests/text/test_a_record_states_what_each_case_waits_for.py:180`
evidence: executed `git grep -n -F -e 'before it opens a phase record' -e 'records of step 5' 5be14d3f2 -- agents skills docs templates`, and a script that lists the tool calls of `<transcript>` in order
```

Why it matters: `frame/design.md` *Scope* item 2 promises that the round reaches its statement before it opens a phase record. The texts give the order, but not where it is needed. The sentence stands in `skills/code-review/when-a-case-acts.md` alone, and two rounds do not meet it in time:

- **A round that opens the file late.** Run 1 is one. Its proofer printed parts of the changed test files at call 12, the frame at call 13 and the phase record at call 14. It opened the round template at call 15 and the file on the class at call 17.
- **A round that finds no case of the class.** It never opens the file, so nothing tells it that its `none in` comes before the builder's. That is the case the judgment in `frame/plan.md` *Judgments of the run* worries about, where both parties write `none` over a racing case.

Step 4 of the proofer's definition already keeps the records closed until stage 1 is answered, and it asks for the file at that step, so run 1 departed from a text it held. The new sentence there does not help: "The record answers on its line" reads as an act of step 6, where the record is written, and that is when run 1 turned to it. Run 1 lost nothing by it, because the kept phase record held no such line. From this release on the phase record holds one, and a round that reads it first starts from the builder's answer. One run shows this, and its prompt also pointed at the phase record.

The fix puts the order into the definition, which the proofer holds from the start. The run after it shows whether it is enough.

```markdown
   the target. Draft that answer, a `none in` or a bare `none` included, at
   this step, before you open a record of step 5.

In `test_the_proofer_and_the_review_skill_name_the_rounds_line`, one fact more
for step 4:

        "Draft that answer, a `none in` or a bare `none` included, at this step",
```

```aicd
verdict: fixed 6838b32c4
answer: Step 4 of `agents/proofer.md` now has the round draft the answer, a `none in` or a bare `none` included, from the cases before it opens a record of step 5 at this target, the record of the round before excepted. The exception and "at this target" are added to the pasted snippet, since step 5 lists every earlier round record and a verifying round has read one at step 3. The case seen red by the same `agentic red` run. The finding's command prints `agents/proofer.md:45`, the stage-1 order, which stands as it stood before this work item, and `skills/code-review/when-a-case-acts.md:128`, the new sentence. Whether a spawned round follows it is run 1's, owed again as `gaps.md` row 5. Runs 2 and 3 are judged not owed again, since the changed sentences address a round and no builder acts on them. Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its cases read tracked texts in the test's own process.
```

### 3. No test holds the line's place in the closing memo or its words in the untranslated list

```aicd
severity: should
kind: promise not shown
location: `templates/setup/config.md:196`, `templates/records/sdd-gaps.md:18`, `skills/implement/SKILL.md:668`, `tests/text/test_a_record_states_what_each_case_waits_for.py`
evidence: executed `bin/agentic mutate` over each of the three texts, as the rows of `## Probes` give it
```

Why it matters: `frame/design.md` *Scope* items 5 and 11 promise these three statements, and the build's cases pin none of them. The round took each statement out in turn, and 2059 cases passed each time. An edit that drops one ships unseen. Without the memo's two, a repair of a `withheld` verdict finds no place for the line in the form it fills. Without the list's, a repository whose records are in another language is told by the list that holds every untranslated word that the label may be translated, and the round and the orchestrator look for it as spelt.

The case below passed in the clone at the target's texts. It failed with the label taken out of each of the three.

```python
# beside the other paths at the top of tests/text/test_a_record_states_what_each_case_waits_for.py
GAPS_TEMPLATE = os.path.join("templates", "records", "sdd-gaps.md")
CONFIG = os.path.join("templates", "setup", "config.md")


# after test_a_fix_pass_puts_the_statement_in_its_account
def test_the_memo_and_the_untranslated_list_name_the_statement():
    """A7 and H3, *Scope* items 5 and 11."""
    puts = "`skills/implement/fix-pass.md` *A fix covers the class, not the coordinate*"
    memo = "### 4. The closing memo holds only what the diff cannot show"
    for path, heading, *facts in (
        (GAPS_TEMPLATE, "## Not done", f"the line `{LABEL}` where {puts}"),
        (IMPLEMENT, memo, f"`{LABEL}` stands here where {puts}"),
        (CONFIG, "## What no key governs", f"`{LABEL}`", "`none` and `none in`"),
    ):
        holds(flat(section(read(path), heading)), path, *facts)
```

```aicd
verdict: fixed 6838b32c4
answer: Added `test_the_memo_and_the_untranslated_list_name_the_statement` as the finding gives it, its docstring citing *Scope* item 5. Seen red three times by `agentic mutate`, the label taken out of `templates/setup/config.md`, `templates/records/sdd-gaps.md` and `skills/implement/SKILL.md` in turn. The set of the plan's cell with the line-wrap and measured-documents files ended 1501 passed; `bin/agentic rules --check` and the `Fast checks` command exited 0, the latter run at `6838b32c4` with the memo's new row uncommitted; the suite is unverified, the broad run's. Read of the range at `f229b3776`: `agentic range agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection --from 5be14d3f2 --out <scratch>/range.txt` printed `range: 5be14d3f2dbc708fbf4ea7f0d7172defc6fc7b35..f229b37769a386e8530a39173eaf444b79029017`, `wrote: <scratch>/range.txt, 244 lines`, `bytes: 18719 in the file, 12525 in its hunks, 5984 in its records`, `bound: 40 lines, printed hunks cut at it: 0` and a `not printed whole` line for `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md`; the file was read to its last line and no statement needed a correction. The sample of the changed fact, the round's order: `git grep -n -F -e 'reaches its own statement' -e 'from its own reading' -e 'own reading' -- agents skills docs templates` with the two commands of findings 1 and 2; `docs/running/the-agent-set.md:258` holds, and the hits in `skills/verify/scripts` and `skills/code-review/scripts` are about another reading. A sentence that states the order in other words is outside the sample. Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its cases read tracked texts in the test's own process.
```

## Confirmations

What matched: whether the change does what the issue asks. For the builder it was answered for a crafter's phase, a session's phase, a fix pass with a close block, a repair with none, a work item with no phases and a phase with no such case, read at `skills/implement/SKILL.md:317`, `skills/implement/fix-pass.md:146` and `templates/records/sdd-phase.md:7`. For the round it was answered for a finding round with such a case and one with none, read at `agents/proofer.md:42` and `templates/records/sdd-round.md:40`. The records of the three runs were read for both, and the round of run 1 raised the archive case with an executed delay. Findings 1 and 2 are where the round's half does not hold.

What matched: whether what worked before still works. Every sentence that sent a party to the file on the class stands, no script changed, and `chain_check.py` still takes a record without `## Confirmations`.

What matched: whether the tests protect the change, for the two templates, the new section, the builder's rule, the fix pass, the proofer's step, the orchestrator's send-back and the three policy documents, read at `tests/text/test_a_record_states_what_each_case_waits_for.py`. Finding 3 names the places they leave out. The diff touches no seam between units of code, so no break of one is owed.

Cases that drive another program: none in `tests/text/test_a_record_states_what_each_case_waits_for.py`: its cases read tracked texts in the test's own process.

## Nits

| What differs | Location |
|---|---|
| The plan has the plugin clone drop this work item's directory alone, and `gaps.md` row 1 says every directory of `agentory/threads` was removed, since the records of #2146 and #2147 name the case too. A retake of run 1 follows the memo | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/frame/plan.md` *Phases* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a round with the texts of findings 1 and 2 drafts its answer before it opens a phase record: only a spawned proofer shows it | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/frame/plan.md` *Phases*, run 1 | the orchestrator, in the retake that row asks for |
| The repository's full suite, lint and typecheck at the commit that merges, `unverified` | `agentory/threads/1798280686-a-racing-case-still-reaches-the-inspection/gaps.md` *Not verified*, row 4 | the broad run |

## Probes

| Command | Result |
|---|---|
| `bin/agentic mutate templates/setup/config.md` with the whole item on the statement deleted, `--tests "bin/test tests/text tests/docs tests/lib/test_config.py tests/lib/test_gaps.py tests/lib/test_tables.py tests/skills/test_open_row.py tests/behaviour/test_unverified_rows_close.py tests/behaviour/test_the_frame_is_cut_by_reader.py tests/behaviour/test_the_inspector_inspects.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q" --out <out>/m-config` | `SURVIVED`, 2059 passed, no case failed |
| The same tests over `templates/records/sdd-gaps.md` with its clause on the line deleted | `SURVIVED`, 2059 passed, no case failed |
| The same tests over `skills/implement/SKILL.md` with the closing memo's sentence on the line deleted | `SURVIVED`, 2059 passed, no case failed |
| `bin/agentic mutate` over the same three files with the label taken out, under finding 3's case in the clone | red three times, each on `test_the_memo_and_the_untranslated_list_name_the_statement` |
| `bin/test tests/text tests/docs tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_every_shipped_agent_and_document_is_measured.py tests/behaviour/test_the_inspector_inspects.py -q`, with the fixes of findings 1 to 3 in the clone | 1134 passed |
