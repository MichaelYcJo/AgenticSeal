# Closing memo: 1797112442-a-record-written-after-the-gate-can-carry-a-machine-path

## Not verified

| Item | Who must answer |
|---|---|
| The suite over the whole tree, the repository-wide lint and the format check | the orchestrator, in the broad gate |
| The Linux and Windows spellings of the home directory: the Windows cases of `tests/lib/test_machine_paths.py` read `ntpath` on this machine, and a run on a Windows runner reads `USERPROFILE` and git's own spelling of a worktree's path | the pull request's checks of `.github/workflows/test.yml`, read by the orchestrator through `agentic pr-wait` |
| closed by round 1 at `26cc93a81`, target `d321c5a6b`: the proofer read `skills/agent-contract/SKILL.md:69-76` and wrote under *What matched* that rule 6 has an agent write the repository's path as `<root>` in a command a record quotes as typed or as it ran, and that `agentic pr-body` refuses the home directory and a worktree's path and reads no other path. A reading of the rule, not a run of an agent that follows it. Whether an agent that quotes a command it ran writes `<root>` in place of the repository's path: the rule stands in `skills/agent-contract/SKILL.md` rule 6, and no case reads it, as the row *The rule at the producer* of `frame/design.md` *User scenarios & acceptance* has it | the proofer, reading rule 6 in the round |

## Not done

Nothing of phase 1's scope. `docs/running/what-a-script-gates.md` and `docs/running/the-run.md` are the settle's, by `frame/design.md` `## Rule changes`. `tests/censuses.py#real_identifiers` is left as the frame's *Out* leaves it.
