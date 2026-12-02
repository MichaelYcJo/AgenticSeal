# Phase 1: 1796171340-the-gate-quote-keeps-the-refusal

## What this phase found

The frame held against the tree. Every coordinate of `frame/design.md` *Grounding* and each of the three print paths it lists opened as stated, and no `chosen` row or handover needed a change. Two departures from its wording, and no gap.

**Where the order is stated.** `frame/design.md` *Scope* item 2 puts H1 in the module docstring's `Exit:` paragraph. The build states it in an `Order:` paragraph directly above `Exit:`, because H1 holds a line on stdout as well as the exit-2 line, and `Exit:` is the paragraph about codes. The file-length entry cites `Order:` and no longer says its own order, and the clause of `Exit:` that sent the file-length notices after the reason is gone. Judged against `frame/design.md` *Removes*, whose three rows land on the same statement, only under another paragraph heading.

**Gathering is one list.** The `left to the build` row on gathering: every notice waits in one `deferred` list in `_checked` and prints in `finally`, on stderr where the code is 2 and on stdout otherwise, the file-length arm's after the rest. The declared run's `notices`, gathered before an exit 2, are still not printed, as at `25c8efa25`; only the carried declarations' notices, which printed before the exit 2's reason there, now print after it. This is the second `left to the build` row, and the gate's quote holds the reason either way.

**Seen red.** Each case below was run against `chain_check.py` at `840eb9815`, the tree before the fix, with the case alone in place:

- `tests/skills/test_broad_gate.py` `test_quotes_the_trailer_refusal_beside_more_notices_than_it_quotes`: red on `assert "no-such-item" in out`, the quote held the judged line, the notice that nothing is declared and six `no work item` notices.
- `tests/skills/test_chain_check.py` `test_prints_a_trailer_refusal_before_more_notices_than_the_gate_quotes`, ready and draft: red on `assert 11 < 2`, the refusal at line 11 of the output and the first `no work item` notice at line 2.
- `test_prints_a_declared_runs_refusal_before_the_notices_it_gathered`: red on `assert 13 < 1`, the verifying round's refusal at line 13 and the first not-read notice at line 1.
- `test_prints_the_reason_before_the_carried_notices_where_the_check_stops`, return and raise: red on `assert said not in seen.out`, the carried notices on stdout.

**Mutations**, each one command of `agentic mutate` on `skills/code-review/scripts/chain_check.py`, run after the commit. Each replaced a deferral by an immediate print, or the final order by the reverse, and each came back `red`, except two that first came back wrong and were repaired:

- the undeclared run's `why` notice printed at once: `SURVIVED` against the first version of the case, which checked only the `no work item` notices; the case now also asserts the `why` line stands after the refusal, and the mutant is `red`.
- the file-length notices printed before the deferred ones (`length_notices + deferred`): `SURVIVED` against the first version, since no case held both kinds in one run; the declared-run case now adds files grown past the guide and asserts they are the last lines, and the mutant is `red`.
- the undeclared run's trailer notices printed at once, the declared run's gathered notices printed at once, and the carried notices printed at once: `red`.

**Where the cases stand.** `agentic layout --check tests` refuses a class whose name is no function's, so the cases stand in `Test_main` beside #1727's, which cover the same function; they are not a new class.

**The run on the real path** (*Verified by*, the *Done when* item "a refusal reaches the gate's quote"). In a `git clone --no-local` of this worktree at `2da841230`, branch `probe` cut there, nine empty commits carrying `IADD-Routing: no work item` and a tenth carrying `IADD-Routing: no-such-item`, the command `python3 skills/verify/scripts/broad_gate.py --preflight --base 2da841230 --root <clone> --keep-output <dir>` exited 1 and printed this `PREFLIGHT FAILED` form for the chain arm, the commit shas as the clone's:

```
  chain    exit 1
           chain-check: `--inspecting`: the broad gate's own run, judged as a ready pull request whatever the pull request's state, which it does not read
           commit 9724a252 carries `IADD-Routing: no-such-item`, and no routing declaration this pull request judges names that work item: commit its `routing.md`, naming this branch, or correct the trailer
           this pull request declared neither way, so the review-chain check judged the commit trailers and nothing else. ...
           commit d0c84459 carries `IADD-Routing: no work item`: ...
           (four more of the same)
           full output: <dir>/chain.txt
```

The refusal stands second, where the probe of `frame/design.md` *Grounding* at `25c8efa25` held it only in `chain.txt`.

**The set**, run at `9b520560` with the records of this commit in the tree. `bin/test tests/skills/test_chain_check.py tests/skills/test_broad_gate.py -q`: 557 passed, 1 skipped. `bin/test tests/text tests/behaviour -q`: 992 passed, 11 skipped. Before the records were written the second run failed two files, `tests/behaviour/test_chain_hooks_hardening.py` (no `gaps.md` yet) and `tests/behaviour/test_this_repository_passes_its_own_checks.py` (`agentic layout --check` refused my first placement of the cases, fixed above). Both ran on macOS.
