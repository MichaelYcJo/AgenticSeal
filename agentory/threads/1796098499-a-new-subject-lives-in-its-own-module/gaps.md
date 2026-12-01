# Closing memo: 1796098499-a-new-subject-lives-in-its-own-module

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| whether the installed workflow, run by GitHub Actions on a ready pull request, refuses a file past the limit in a repository whose committed `agentory/config.json` holds the key. Phase 1 ran the workflow's own command line in a scratch repository with a payload of a ready pull request, and no machine of the build has GitHub Actions | a person, as row Q1 of `frame/questions.md` names |

## Not done

**A13 is not built into the check.** On a base that shares no commit with HEAD, `skills/code-review/scripts/chain_check.py` exits 2 with "cannot diff against" before any of its arms runs, so the length arm never gives A13's notice there and never judges the limit. The reading gives both, and its case holds them. Running the arm on such a base would change how the check treats that base for every arm, which no *Scope* item names, and the pull request already fails on the exit 2. Whether the check should judge the limit there is the framer's to decide, through the orchestrator, as `trail/phases/phase-1.md` states.
