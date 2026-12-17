# Review round 3: 1797469223-the-readers-take-the-aicd-spellings

```iadd
target: fe4d7e43, fixes de2e60f9..fe4d7e43
```

This verifying round reviewed the fix range `de2e60f9..fe4d7e43`. That range is the fix commit 12102c14 and the close commit fe4d7e43. The fix commit changes `skills/code-review/scripts/chain_check.py` and `tests/skills/test_chain_check.py`, and the close commit adds the close block of round 2's finding 1. The round worked in a `git clone --no-local` of the repository checked out at fe4d7e43, in its scratch directory, written `<scratch>` below. It read `trail/rounds/round-2.md` first. Then it read issue #2017 through `gh issue view 2017`, `routing.md`, and the fix diff with the code that diff calls, `routing_trailers` and `trailer_findings` among it. Only after that did it open the frame, `frame/questions.md`, `gaps.md`, `changelog.md`, the phase records and `trail/rounds/round-1.md`. `agentory/parity.json` is not declared.

Carried from earlier rounds, not established again: how git's trailer parser matches a key, case-folded and printed as the commit carries it (`frame/design.md` G5, and round 1's probe), and the list of block readers that reach the blocks through `lib/fields.py#read` (G3). This round established each verdict below itself.

How the class of round 2's finding 1 was listed (contract rule 12). The class is a reader whose list of spellings is built from the statement of what a writer writes. The close's `answer:` listed it with `git grep -n -i -E 'aicd' -- . ':!agentory' ':!tests' ':!*.md'`, which finds each reader that takes the new spelling by name. This round ran that command again at fe4d7e43. It printed the lines the `answer:` names and no other, and the three that state a reader's list, `lib/fields.py:83-84`, `skills/settle/scripts/no_item_commits.py:51` and `skills/code-review/scripts/chain_check.py:2413`, are each literals. The round also listed the class from what produces it, the writer's statements: `git grep -n -E '(FIELDS|fields)\.(OPENER|INFO)\b|chain\.TRAILER|CHAIN\.TRAILER|\.TRAILER\b' -- ':!tests' ':!agentory'` and `git grep -n -E 'chain[_a-z]*\.KEYS|\.KEYS\b' -- ':!agentory'` printed nothing. Inside `chain_check.py`, `git grep -n -w TRAILER` prints only the comment and the statement at `:2412`, so no unit of the check reads the writer's key. `lib/fields.py` uses `OPENER` only in `assemble`, the writer, at `:532`. The class is whole by that second method: no reader outside the tests reaches a writer's statement.

## Findings

## Confirmations

```iadd
confirms: round-2#1
```
What holds: `skills/code-review/scripts/chain_check.py:2413` now reads `KEYS = ("IADD-Routing", "AICD-Routing")`, a literal built from nothing the writer's `TRAILER` at `:2412` states. The comment at `:2406-2411` says so, as round 2's snippet gave it. Executed: with `:2412` edited to `TRAILER = "AICD-Routing"` in the clone, `routing_trailers` read both the `IADD-Routing` and the `AICD-Routing` commit of a scratch repository, and `trailer_findings` judged each of them. Before the fix, the same edit left the `IADD-Routing` commit unread. The new case `Test_routing_trailers::test_a_change_of_the_key_a_session_writes_takes_no_key_from_the_check` failed with `KEYS` put back to `(TRAILER, "AICD-Routing")`, at its assertion on `KEYS`, which bears out the close's `seen red` claim. The fix replaces no mechanism, since `routing_trailers`, `trailer_findings` and `PRINTED_TRAILERS` read the same tuple as before. No mutant survived by the close's account, and the finding carried no `recurs:` line, so the close owed no further list. The phase record sentence `trail/phases/phase-2.md:9`, which HEAD no longer bears out, stands as the fix pass left it and is named in the `answer:`, as `skills/implement/fix-pass.md` has a phase record kept.

What matched: the change does what the issue asks of the trailer, executed. "The old spelling stays readable" now holds across the edit step 2 gives the writer, by the probe and the break in `## Probes`.

What matched: what worked before still works, read. `KEYS` holds the same two values at fe4d7e43 as at c4b80f6a, and the comment's edit changes prose alone. No other line of the check's code changed.

What matched: the tests protect the change, executed. The new case fails on the one break that matters, `KEYS` built from `TRAILER` again. It covers what the other cases of `Test_routing_trailers` do not: they read the keys with `TRAILER` in place and so cannot tell a literal tuple from a derived one. It mirrors `tests/lib/test_fields.py` `Test_assemble::test_a_change_of_what_a_command_writes_takes_no_spelling_from_the_reader`, which holds the same fact for the block's openers.

What matched: the fix diff touches no seam of the row in `skills/verify/SKILL.md` *The narrow command still has to be able to fail*. It splits no module and moves or narrows no behaviour, so the round broke no seam beyond the break of the fix's own case.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate (full suite, repository-wide lint and typecheck) over fe4d7e43; this round ran none of it, and the suite stands `unverified` | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/gaps.md` `## Not verified` | the orchestrator |
| Q3 still reads `open` with its default, the root's marker left to step 2's frame; whether it is closed as answered before the pull request | `agentory/threads/1797469223-the-readers-take-the-aicd-spellings/frame/questions.md` Q3 | the orchestrator |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_chain_check.py -q -p no:xdist -k test_a_change_of_the_key_a_session_writes_takes_no_key_from_the_check` in the clone, with `skills/code-review/scripts/chain_check.py:2413` edited to `KEYS = (TRAILER, "AICD-Routing")`, then restored | exit 1; 1 failed, 377 deselected; the case failed at `assert scope["KEYS"] == ("IADD-Routing", "AICD-Routing")`, with `'AICD-Routing' != 'IADD-Routing'` at index 0 |
| `python3 <scratch>/test_tmp_keys.py <scratch>/clone`, run with the clone's interpreter, with `skills/code-review/scripts/chain_check.py:2412` edited to `TRAILER = "AICD-Routing"`, then restored | exit 0; `KEYS` read `('IADD-Routing', 'AICD-Routing')`; over a scratch repository holding one commit under `IADD-Routing: 1700000000-old` and one under `AICD-Routing: 1700000001-new`, `routing_trailers` returned both, and `trailer_findings` gave two problems, one quoting each line under the key the commit carries |
