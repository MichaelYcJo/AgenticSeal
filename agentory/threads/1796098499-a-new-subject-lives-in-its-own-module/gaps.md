# Closing memo: 1796098499-a-new-subject-lives-in-its-own-module

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| whether the installed workflow, run by GitHub Actions on a ready pull request, refuses a file past the limit in a repository whose committed `agentory/config.json` holds the key. Phase 1 ran the workflow's own command line in a scratch repository with a payload of a ready pull request, and no machine of the build has GitHub Actions | a person, as row Q1 of `frame/questions.md` names |

## Not done

**The check judges no limit on a base it cannot diff.** On a base that shares no commit with HEAD, `skills/code-review/scripts/chain_check.py` exits 2 with "cannot diff against" before any of its arms runs, as it did before this work, so the length arm gives neither A13's notice nor a refusal there. The reading gives both, and its case in `tests/lib/test_file_length.py` holds them. D15 of `frame/plan.md` *Alternatives considered* keeps that exit as it stands and holds A13 of the reading alone: the pull request already fails on the exit 2, at a draft too, and moving the exit would decide for every arm what a pull request with no readable diff means, which the issue does not ask.
