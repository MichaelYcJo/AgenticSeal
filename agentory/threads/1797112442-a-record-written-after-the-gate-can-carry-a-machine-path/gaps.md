# Closing memo: 1797112442-a-record-written-after-the-gate-can-carry-a-machine-path

## Not verified

| Item | Who must answer |
|---|---|
| The suite over the whole tree, the repository-wide lint and the format check | the orchestrator, in the broad gate |
| The Linux and Windows spellings of the home directory: the Windows cases of `tests/lib/test_machine_paths.py` read `ntpath` on this machine, and a run on a Windows runner reads `USERPROFILE` and git's own spelling of a worktree's path | the pull request's checks of `.github/workflows/test.yml`, read by the orchestrator through `agentic pr-wait` |
| Phase 2 of `frame/plan.md`: the rule of `skills/agent-contract/SKILL.md` rule 6 that has an agent write `<root>`, and the rows of *User scenarios & acceptance* that name the proofer's reading of it | the crafter of phase 2, then the proofer in the round |

## Not done

Nothing of phase 1's scope. `docs/running/what-a-script-gates.md` and `docs/running/the-run.md` are the settle's, by `frame/design.md` `## Rule changes`. `tests/censuses.py#real_identifiers` is left as the frame's *Out* leaves it.
