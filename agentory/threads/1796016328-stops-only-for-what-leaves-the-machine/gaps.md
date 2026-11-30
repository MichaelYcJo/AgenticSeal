# Closing memo: 1796016328-stops-only-for-what-leaves-the-machine

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator |
| The hook on Linux and Windows. Phase 1 ran on macOS alone, and no leg starts the command's `py -3` half | the `tests` workflow's Linux and Windows legs at the pull request, read by the orchestrator; the `py -3` half, the repository owner on Windows hardware |
| The second paragraph of `docs/running/the-run.md` *The run*, on acts that leave the machine, acts that destroy what the run did not make, and secrets (design S7 and S8). No case holds it | the proofer's rounds and the inspector, by reading it against #1681's *Done when* |

## Not done

Where a run whose `Automation` row does not read `no` writes its defaults and the acts it left when its `Destination` reads `stop before the pull request`. `docs/running/the-run.md` *The run* has the orchestrator quote each such row in `pr.md`, and no pull request opens on that destination. Phase 2 met the case at box 1's checked cell and wrote "where one opens" there. Rewriting the paragraph the hook prints is *Scope* item 1, phase 1's, and the frame does not name the case, so it is the orchestrator's to fold or to answer.
