# Closing memo: 1797547200-the-specifications-links-move-to-aicd

## Not verified

| Item | Who must answer |
|---|---|
| closed Row S1 on the real path: each address the READMEs and the manifest give opens | on 2026-12-18 at `7ac75ac8`, `curl -s -L -o /dev/null -w '%{http_code}'` of each `https://` address `git grep` printed from `README.md`, `README.ko.md`, `.claude-plugin/plugin.json` and `docs/method/aicd.md` printed `200` for `https://aicd-workflows.pages.dev`, `https://aicd-workflows.pages.dev/ko/` and `https://github.com/MichaelYcJo/aicd-workflows`, and `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.md` printed the path `spec/aicd.md` (the orchestrator) |
| closed The suite over the whole tree, and the repository-wide lint and typecheck | answered by the run block of `trail/gate.md`, `run: ba523a3d against dbe8d714`, written only for a run that passed, with no `on-base:` and no `on-base-by-hand:` line, and the inspection `cleared` at `24ce9660`, whose commits after `ba523a3d` change the work item's records alone |
| closed The new cases on Linux and Windows: every run of this phase was on one macOS machine | answered by the checks of pull request #2025 at its head `54e7a6a1`: the `pytest` legs `ubuntu-latest` 3.12 and the four `windows-latest` 3.12 shards passed (`gh pr checks 2025`, read 2026-12-18) |

## Not done

- No record under `agentory/threads/` is rewritten: each keeps the names it was written with, as the issue's *Done when* asks.
- `docs/method/aicd.md` keeps citing `README.md` for the line and the tagline and quotes neither (`frame/plan.md` *Alternatives considered*).
