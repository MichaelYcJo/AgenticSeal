# Closing memo: 1797547200-the-specifications-links-move-to-aicd

## Not verified

| Item | Who must answer |
|---|---|
| Row S1 on the real path: each address the READMEs and the manifest give opens | closed: on 2026-12-18 at `7ac75ac8`, `curl -s -L -o /dev/null -w '%{http_code}'` of each `https://` address `git grep` printed from `README.md`, `README.ko.md`, `.claude-plugin/plugin.json` and `docs/method/aicd.md` printed `200` for `https://aicd-workflows.pages.dev`, `https://aicd-workflows.pages.dev/ko/` and `https://github.com/MichaelYcJo/aicd-workflows`, and `gh api repos/MichaelYcJo/aicd-workflows/contents/spec/aicd.md` printed the path `spec/aicd.md` (the orchestrator) |
| The suite over the whole tree, and the repository-wide lint and typecheck | the orchestrator's broad run |
| The new cases on Linux and Windows: every run of this phase was on one macOS machine | the pull request's checks (`.github/workflows/test.yml`, which runs on `pull_request`) |

## Not done

- No record under `agentory/threads/` is rewritten: each keeps the names it was written with, as the issue's *Done when* asks.
- `docs/method/aicd.md` keeps citing `README.md` for the line and the tagline and quotes neither (`frame/plan.md` *Alternatives considered*).
