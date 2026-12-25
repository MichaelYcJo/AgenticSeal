### Changed

- **A dispatch of this repository's `tests` workflow no longer runs the macOS and Python 3.14 legs unless it asks for them (#2154).** The legs run when the dispatch passes `-f wide=true`, or when its branch is under `release/`. The `broad gate` check passes on that skip, and it still fails where one of those legs is skipped on a push to `main` or on a pull request into a branch outside `release/`. So a defect that only one of the two legs shows may first appear at the release pull request.
- **A worker of a Windows shard that runs out of cases now takes cases another worker still holds (#2154).** Each of the Windows shards runs pytest with `--dist worksteal`, so that cases queued on a busy worker do not wait there while the shard's other workers are idle. The other legs hand out cases as before.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-25 | The orchestrator dispatches `tests` without `wide`, and passes `-f wide=true` only where an open `gaps.md` row waits on macOS or Python 3.14, or where one of those two legs failed on the branch's last run that ran them | each dispatch waited for legs that the work item's own pull request skips | https://github.com/MichaelYcJo/AgenticSeal/issues/2154 |
