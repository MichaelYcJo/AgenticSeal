# Routing: 1796339289-a-release-note-goes-to-gh-as-a-file

| Axis | Answer |
|---|---|
| Review | through the review chain |
| Destination | open the pull request |
| Planning | the session |
| Implementation | the session |
| Automation | yes |
| Merge | the orchestrator |
| Branch | fix/1804-a-release-note-passes-the-argv-limit |

Answered 2026-12-04 by the orchestrator, before the first edit.

## Why this way

The repository owner answered question 1 with `agentic` and question 3 with `merge into the release branch` on 2026-12-04, in the one batch for the request that opened milestone `release: 0.50.3` (#1822, #1804, #1816, #1685, #1730 and #1598). The same batch approved the number 0.50.3. The orchestrator chose that #1822, #1804, #1816, #1685 and #1730 run side by side, since each changes files no other of them changes, and that #1598 starts once #1730 has merged; the milestone's description states that order. The version moves at the end of the release in a pull request of its own, so this item carries no move. The rows below are the orchestrator's, judged against `skills/implement/orchestration.md` *Under agentic*.

- **Planning, the session.** The issue fixes the change at its coordinates: `.github/scripts/publish_release_note.py`'s `gh release create --notes` call and the two `gh release edit --notes` calls of `.github/scripts/release_mark.py`, each to pass `--notes-file`, and the cases of `tests/github/test_publish_release_note.py` and `tests/github/test_release_mark.py` that read `--notes` from argv. The change lifts a size limit a release waits on, 131,072 bytes of one argument, so it takes a frame by `skills/implement/orchestration.md` *Orchestrator: when a work item is required*.
- **Implementation, the session.** The diff is three call sites and the cases' readers of argv, which threatens nothing the orchestrator has to hold.
- **Review, through the review chain.** Two files outside the tests change, so the change is not small by the counted clause of `skills/implement/orchestration.md` *A small change*.
- **Destination, open the pull request**, and the merge into the release branch is the orchestrator's by the owner's answer to question 3.
