# Review round 2: 1797469223-the-readers-take-the-aicd-spellings

```iadd
target: c4b80f6a, fixes de5c29c9..c4b80f6a
```

This verifying round reviewed the fix range `de5c29c9..c4b80f6a`. That range is the orchestrator's frame commit 639e3468, the fix commits fc2694d8 and 5f4605c8, and the close commit c4b80f6a. The round worked in a `git clone --no-local` of the repository checked out at c4b80f6a, in its scratch directory. It read `trail/rounds/round-1.md` first. Then it read issue #2017 through `gh issue view 2017`, `routing.md` and the fix diff with the code that diff calls. Only after that did it open the frame, `gaps.md`, `changelog.md`, `frame/questions.md` and the phase records. `agentory/parity.json` is not declared.

Carried from round 1, not established again: the git behaviour round 1's probe showed under `trailer.separators`, and the list of block readers that reach the blocks through `lib/fields.py#read`. This round established each verdict below itself.

How the class of each closed finding was listed (contract rule 12). Finding 1's class is a reader whose list of spellings is built from the statement of what a writer writes, so step 2's move of the writer takes the old spelling from the reader. Every reader that takes the new spelling names it in code. So `git grep -n -i -E 'aicd' -- . ':!agentory' ':!tests' ':!*.md'` lists every statement of a reader's spellings. It printed three: `lib/fields.py:83-84`, `skills/settle/scripts/no_item_commits.py:51` and `skills/code-review/scripts/chain_check.py:2412`. The first two are literals. The third is built from the writer's key, and it is finding 1 below. Finding 2's class is a text that states what a reader takes and still names one spelling. `git grep -n -I -F 'IADD-Routing'` and `` git grep -n -I -E '`iadd`' ``, run outside `agentory/`, `tests/`, `evals/` and the changelog, printed 34 and 69 lines. The round read each line in its paragraph and sorted it by the test of `frame/design.md` G10. It found no further text that states what a reader takes in one spelling. A search on words such as `the opener`, `one opener` and `the routing trailer` found none either. Those two searches list each line that names a spelling, but a statement of the fact that names neither spelling escapes them, so that part of the class is a sample.

## Findings

### 1. The pull request's check builds the trailer keys it reads from the key a session writes, so step 2's move of the writer stops it reading `IADD-Routing`

```iadd
severity: should
kind: handover mismatch
location: `skills/code-review/scripts/chain_check.py:2406`, `skills/code-review/scripts/chain_check.py:2412`, `tests/skills/test_chain_check.py`
evidence: executed `git grep -n -i -E 'aicd' -- . ':!agentory' ':!tests' ':!*.md'` at c4b80f6a; executed `python3 <scratch>/test_tmp_keys.py <scratch>/clone` and `bin/test tests/skills/test_chain_check.py -q -k "trailer or Trailer or routing or Routing"` in the clone with `chain_check.py:2411` edited to `TRAILER = "AICD-Routing"`; read `skills/code-review/scripts/chain_check.py:2406-2412`, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/design.md` H3, `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/trail/phases/phase-2.md:9`
reopens: round-1#1
```

Why it matters: the fix for round 1's finding 1 rewrote `lib/fields.py`, so its reader's openers no longer come from the opener a command writes. The same defect still stands in `chain_check.py`, the other reader that keeps a writer's statement beside its own. The close's `answer:` built its list with `git grep -w -e INFOS -e OPENERS -e INFO`, which searches only the names of the unit the finding named, so it could not reach this one.

The comment at `chain_check.py:2406-2410` says "TRAILER is the key a session writes and KEYS the keys the check reads". The phase record claimed this is "the pair H2 states for blocks" (`trail/phases/phase-2.md:9`). The code writes `KEYS = (TRAILER, "AICD-Routing")` at `:2412`, so the check's keys are built from the writer's key. The same phase record says that `tests/behaviour/test_waiver_decided_at_start.py` and `tests/text/test_settle_reads_before_it_removes.py` spell from `TRAILER` the trailer a text must name, "a writer's key". So when step 2 moves the texts to `AICD-Routing`, its builder moves `TRAILER` with them.

The probe made that edit in the clone. `KEYS` then read `('AICD-Routing', 'AICD-Routing')`. `routing_trailers` returned only the `AICD-Routing` commit of a range that also held a commit under `IADD-Routing: 1700000000-old`, and `trailer_findings` judged that commit not at all. H3 tells #2017's second step that `chain_check.py` reads both keys. The issue says "The old spelling stays readable". After that edit, a pull request that still holds a session commit made under `IADD-Routing`, such as one made by a release before step 2, has that commit unjudged.

Six cases of `tests/skills/test_chain_check.py` fail on the edit, so the suite would stop it. But they fail where a formatted message names `chain.TRAILER` while the commit holds the literal `IADD-Routing`. A builder who reads the comment as "KEYS is apart from TRAILER" can then repair the cases by moving their literals and lose the old key unseen. That is the reading round 1 gave for `lib/fields.py`. `git grep -n -F 'KEYS = (TRAILER'` prints only `:2412`. The fix also owes the comment at `:2406-2410`, which the snippet covers, and a case like `tests/lib/test_fields.py` `Test_assemble::test_a_change_of_what_a_command_writes_takes_no_spelling_from_the_reader`, placed in `tests/skills/test_chain_check.py`.

```python
# The trailer a session's commit ends with (`docs/checks/the-routing-check.md` *At
# the pull request*), and its one value that names no work item. TRAILER is
# the key a session writes. KEYS are the keys the check reads, written as their
# own literals and built from nothing above, so that a move of TRAILER takes no
# key from the check; git's own trailer parser matches them case-folded, and a
# message quotes the key as the commit carries it.
TRAILER = "IADD-Routing"
KEYS = ("IADD-Routing", "AICD-Routing")
```

```iadd
verdict: fixed 12102c143618850014e6c2fa4300a57c61148cbc
answer: KEYS in skills/code-review/scripts/chain_check.py is now the literals ("IADD-Routing", "AICD-Routing"), built from nothing the writer's TRAILER states, and the comment above it says so, as the round's snippet gives it. The case tests/skills/test_chain_check.py Test_routing_trailers test_a_change_of_the_key_a_session_writes_takes_no_key_from_the_check runs the file with TRAILER moved to "AICD-Routing", the edit H2 gives step 2, and asserts KEYS stays ("IADD-Routing", "AICD-Routing"); shown red with agentic red --from de2e60f9 on chain_check.py, failing at the line asserting KEYS with ('AICD-Routing', 'AICD-Routing') at index 0, green at HEAD. No mechanism is replaced: routing_trailers, trailer_findings and PRINTED_TRAILERS read the same tuple, and the existing cases of Test_routing_trailers pass unchanged (tests/skills/test_chain_check.py and tests/skills/test_no_item_commits.py, 410 passed). agentic mutate over chain_check.py ran two mutants of the line, KEYS back to (TRAILER, "AICD-Routing") and KEYS to the one key, 2 red, 0 SURVIVED. The class, listed by git grep -n -i -E 'aicd' -- . ':!agentory' ':!tests' ':!*.md' after the fix: lib/fields.py:83-84 and skills/settle/scripts/no_item_commits.py:51 are literals built from nothing, and chain_check.py:2412 is now a literal too; the other lines it prints are docstrings, comments and message texts (chain_check.py:24, close_blocks.py:43, no_item_commits.py:15, settle.py:95 and :981, templates/setup/hygiene.yml:39 and :116, lib/fields.py:2, :9, :35, :401), none a list of spellings a reader takes by name. git grep -n -F 'KEYS = (TRAILER' now prints only trail/phases/phase-2.md:9 and :29. One sentence of a phase record is made false of HEAD: trail/phases/phase-2.md:9 says chain_check.py adds KEYS = (TRAILER, "AICD-Routing"), and HEAD holds KEYS = ("IADD-Routing", "AICD-Routing"); the line :29 quotes the mutation command as it ran then. The range read ran at the fix commit: agentic range agentory/threads/1797469223-the-readers-take-the-aicd-spellings --from c4b80f6a --out <scratch>/range.txt printed 229 lines, read to the last; it showed no statement HEAD contradicts, and changelog.md and gaps.md stay true, since nothing a command writes or a reader takes changes. The Fast checks command ran once, exit 0.
location: `skills/code-review/scripts/chain_check.py:2412`, `tests/skills/test_chain_check.py:5046`
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: the *Unread* cell of the `agentic close` row at `docs/running/what-a-script-gates.md:119` and the round-record paragraph at `docs/checks/the-pull-request-check.md:44` now name a fence whose info string is `iadd` or `aicd` and whose line is neither opener. Both carry the `to` text of the two operations 639e3468 added to `frame/design.md` `## Rule changes`. That matches the code, read: `lib/fields.py:512` names a fence whose first word, case folded, is in `INFOS` and whose line is not in `OPENERS`, and `skills/implement/scripts/close_blocks.py:138` prints the notices of that reader. The correction row of `frame/plan.md` *Judgments of the run* opens with the correction row's words and names the G10 sentences it corrects. The class search in the prose above found no third text of this kind.

What matched: the fix for finding 1 does what the round asked of `lib/fields.py`, executed. With `INFOS` and `OPENERS` put back to the shape derived from `INFO` in the clone, `bin/test tests/lib/test_fields.py -q -p no:xdist` failed on the new case alone, at the line asserting `INFOS == ("iadd", "aicd")`, with `('aicd', 'aicd')`. That bears out the close's `seen red` claim. The new case covers what `test_accepts_pairs_and_writes_the_block_the_reader_reads` in the same class does not: that the reader's spellings do not depend on the writer's.

What matched: what worked before still works, read. `lib/fields.py:83-84` gives the same tuples at c4b80f6a as at 836e5f1a, and the two document edits change prose alone.

What matched: the fix diff touches no seam of the row in `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It splits no module and moves or narrows no behaviour, so the round broke no seam beyond the break of the fix's own case above.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (full suite, repository-wide lint and typecheck) over c4b80f6a; this round ran none of it, and the suite stands `unverified` | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/gaps.md` `## Not verified` | the orchestrator |
| Q3 still reads `open` with its default, the root's marker left to step 2's frame; whether it is closed as answered before the pull request | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/questions.md` Q3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_fields.py -q -p no:xdist` in the clone, `<scratch>` being this round's scratch directory, with `lib/fields.py:83-84` edited to `INFOS = (INFO, "aicd")` and `OPENERS = tuple(FENCE + info for info in INFOS)`, then restored | exit 1; 1 failed, 198 passed; the failing case is `Test_assemble::test_a_change_of_what_a_command_writes_takes_no_spelling_from_the_reader`, at `assert moved.INFOS == ("iadd", "aicd")` |
| `python3 <scratch>/test_tmp_keys.py <scratch>/clone`, run with the clone's interpreter, with `skills/code-review/scripts/chain_check.py:2411` edited to `TRAILER = "AICD-Routing"` | `KEYS` read `('AICD-Routing', 'AICD-Routing')`; over a scratch repository holding one commit under `IADD-Routing: 1700000000-old` and one under `AICD-Routing: 1700000001-new`, `routing_trailers` returned only `('AICD-Routing', '1700000001-new')`, and `trailer_findings` gave one problem, for that commit alone |
| `bin/test tests/skills/test_chain_check.py -q -k "trailer or Trailer or routing or Routing"` in the clone with the same edit, then restored | exit 1; 6 failed, 16 passed, among them `Test_routing_trailers::test_refuses_a_commit_naming_a_work_item_no_declaration_names` and `Test_routing_trailers::test_reads_both_keys_of_one_commit_and_judges_each_value`, each failing where a message formatted with `chain.TRAILER` is looked for and the commit holds `IADD-Routing` |
