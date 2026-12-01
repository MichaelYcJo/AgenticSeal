# Closing memo: 1796098499-a-new-subject-lives-in-its-own-module

## Not verified

| Item | Who must answer |
|---|---|
| the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | the orchestrator, once the review rounds settle |
| whether the installed workflow, run by GitHub Actions on a ready pull request, refuses a file past the limit in a repository whose committed `agentory/config.json` holds the key. Phase 1 ran the workflow's own command line in a scratch repository with a payload of a ready pull request, and no machine of the build has GitHub Actions | a person, as row Q1 of `frame/questions.md` names |
| what a proofer does under the tree's `agents/proofer.md` (A17, A18 of `frame/design.md`): over a scratch repository whose frame places a subject in a module of its own, whose build put that subject's logic into another subject's file and grew a counted file past the guide, the round record holds a finding for the placement and, for the grown file, a `One subject:` line or a finding to split it. Phase 3's text cases hold what the definition states; the run spawns an agent, which the crafter does not (`skills/agent-contract/SKILL.md` rule 6) | the orchestrator, who takes the run and closes this row as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |

## Not done

**The check judges no limit on a base it cannot diff.** On a base that shares no commit with HEAD, `skills/code-review/scripts/chain_check.py` exits 2 with "cannot diff against" before any of its arms runs, as it did before this work, so the length arm gives neither A13's notice nor a refusal there. The reading gives both, and its case in `tests/lib/test_file_length.py` holds them. D15 of `frame/plan.md` *Alternatives considered* keeps that exit as it stands and holds A13 of the reading alone: the pull request already fails on the exit 2, at a draft too, and moving the exit would decide for every arm what a pull request with no readable diff means, which the issue does not ask.
