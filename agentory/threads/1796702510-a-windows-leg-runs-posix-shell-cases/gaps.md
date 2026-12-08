# Closing memo: a Windows leg runs the POSIX shell cases (#1880)

## Not verified

| Item | Who must answer |
|---|---|
| closed: S1 and Q1: that the four Windows shards of `.github/workflows/test.yml` run the five cases of `tests/behaviour/test_a_run_of_another_commits_code_writes_nothing_another_worktree_reads.py` through Git Bash at `C:\Program Files\Git\bin\bash.exe` (G6: no run read `bash.exe` there) and pass, which also answers whether contract rule 22's forms and the guarded module's forward-slash fill of `<worktree>` and `<scratch>` pass under Git Bash (Q1). The build's machine is macOS. Where a case is red, `frame/design.md` *Scope* item 6 applies | the orchestrator ran `gh workflow run test.yml --ref test/1880-a-windows-leg-runs-posix-shell-cases` at `34e3873b5` (run 47985861797): each of the four Windows shards ran with `AGENTIC_TEST_POSIX_SHELL: C:\Program Files\Git\bin\bash.exe`, no shard's `-rfEs` lines name a case of the guarded module as skipped or failed, and the run's durations artifact lists its nine cases; the two failures each job reports, `Test_agentic_layout::test_accepts_this_repositorys_tests` and `test_every_file_no_module_file_declares_meets_every_census`, are this branch's own and go to the fix pass |
| closed: the broad gate: the full suite, the repository-wide lint and the typecheck | the orchestrator ran `bin/agentic gate --base origin/release/next --record agentory/threads/1796702510-a-windows-leg-runs-posix-shell-cases` at `6146ff43a`, the merge of the base, against `origin/release/next` at `632eb4cc3`, committed in `de57c3bdf`: `BROAD GATE PASSED`, `suite ✓ 7186 passed · 22 skipped`, `chain ✓ exit 0` |

## Not done

- The six cases of G9 that call `bash` by name, the four that run a POSIX wrapper of `bin/`, #1863's Windows cases and `COMSPEC` in `skills/verify/scripts/gate_key.py` are outside the work (`frame/design.md` *Scope*, out), and no case of them was changed.
- The job name a Windows shard reports now carries the `posix_shell` value, which `frame/plan.md` *Alternatives considered* names; no run read the name.
