# Closing memo: 1796263783-the-settle-reads-earlier-roots-and-squash-routes

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the format check) over HEAD of phase 2 | the orchestrator, by `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* |
| The files of the repository outside the phase runs that read `settle.py`, `skills/settle/SKILL.md` or `skills/settle/local-mode.md`, which the phases' runs did not take | the orchestrator, in the broad gate |
| The Windows leg of `tests/skills/test_no_item_commits.py::Test_log_of::test_refuses_a_path_that_opens_like_a_commit_header`, which round 1's fix pass made skip where the machine cannot hold the path | the orchestrator, from the next `tests` run |

## Not done

- A plan of an older layout is neither read nor named, by `frame/design.md` *Scope*, out of scope.
- A file only a merge commit's own resolution added or deleted is not read by either reader, and the bullets of `skills/settle/SKILL.md` say so.
- Two mutants of `skills/settle/scripts/no_item_commits.py` stayed alive and are left so, each equivalent to the code it changes. `[^/]*` for the first `[^/]+` of `ITEM_FILE_RE`, the records root's name, reads the same paths, because git holds no path that opens with `/`. A header test that takes any text where it takes a hash reads the same commits, because `log_of` reads a field in the place of a status or a path as one, whatever it opens with.
- Round 1's fix pass fixed a failure no finding names, the Windows leg of run 47022415623. `tests/skills/test_no_item_commits.py::Test_log_of::test_refuses_a_path_that_opens_like_a_commit_header` wrote a path holding U+0001 and U+001F, which Windows cannot hold (`OSError: [Errno 22]`). The case now skips where the machine cannot hold the path, as phase 1's `test_a_path_opening_with_the_commit_marker_is_no_commit` does. It was shown to skip by a probe that made `Path.write_text` raise that `OSError` for such a path (executed, 1 skipped).
