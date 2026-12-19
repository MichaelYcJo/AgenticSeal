### Changed

- **`agentic path` and `agentic pr-body` order a work item's steps by their commits in at most three git commands, where they asked one for each pair of commits (#2034).** Placing each step, question and judgment of a work item asked git whether one commit's history holds another once a pair, so ordering N commits took N times N-1 commands. `lib/record_history.py` now reads the history of the commits one ordering names once, with `cat-file --batch-check`, `merge-base --octopus` and `rev-list --parents`, and answers each pair from it as `merge-base --is-ancestor` would. The slowest case of `tests/skills/test_run_path.py` fell from 19.7 s to 5.5 s run alone.

### Process changes

| Date | Change | Why | Source |
|---|---|---|---|
| 2026-12-19 | The census sweep of `tests/behaviour/test_every_tracked_file_meets_every_census.py` is a case per tracked file, beside one case that fails where git lists no file to judge | one case over every file ran on one pytest-xdist worker for a minute of the suite's six | #2034 |
