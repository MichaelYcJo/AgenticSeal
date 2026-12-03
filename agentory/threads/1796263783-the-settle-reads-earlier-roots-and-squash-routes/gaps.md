# Closing memo: 1796263783-the-settle-reads-earlier-roots-and-squash-routes

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the format check) over HEAD of phase 1 | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| `bin/test tests/skills/test_settle.py -q`, `bin/test tests/text/test_settle_reads_before_it_removes.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q` and `bin/agentic layout --check` were run at `8f8371339` and passed; the files outside those runs that read `settle.py` were not run | the orchestrator, in the broad gate |

## Not done

Phase 2's *Scope* items 4, 5 and 6 and the two rows of `frame/design.md` *Removes*, the `## Rule changes` operation on `docs/running/what-a-script-gates.md`, and `changelog.md` are phase 2's and are not started. No plan of an older layout is read or named, by `frame/design.md` *Scope*, out of scope.
