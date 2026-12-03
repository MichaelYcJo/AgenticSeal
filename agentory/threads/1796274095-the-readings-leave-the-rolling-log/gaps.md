# Closing memo: 1796274095-the-readings-leave-the-rolling-log

## Not verified

| Item | Who must answer |
|---|---|
| The `tests` workflow's Windows legs over phase 1's commits: the cases of `tests/skills/test_session_cost.py` and `tests/skills/test_reading_pull.py` ran on macOS only | the orchestrator, by dispatching the `tests` workflow on the branch (`frame/plan.md` *Phases*, phase 1 *Verified by*) |
| The `tests` workflow's Windows legs over phase 2's commits: the cases of `tests/github/test_release_readings.py` and `tests/github/test_publish_release_note.py` ran on macOS only | the orchestrator, by dispatching the `tests` workflow on the branch (`frame/plan.md` *Phases*, phase 2 *Verified by*) |
| The real path phase 2's cell names, `DRY_RUN=1 TAG=v0.49.0 REPO=MichaelYcJo/AgenticSeal python3 .github/scripts/publish_release_note.py`, as typed: it ran and exited 0 but printed only that a release already stands at `v0.49.0`, so it never reached the readings block. The same script ran over the same tag with `release_exists` replaced by False from a driver, every read real and `DRY_RUN=1` held, and printed a note ending with H3's line for no reading. That run is a stand-in for one function, so the readings block of a note the workflow writes is not seen on the real path | the person of `frame/questions.md` Q2, at the publish run of the release carrying this work |
| GitHub's limit on a release body, 125,000 characters, which `release_readings.py#BODY_LIMIT` holds: no run created a release near it | the person of `frame/questions.md` Q2, who reads the first note that carries readings; a release past the limit fails at `gh release create` with GitHub's own answer |
| The `tests` workflow's Windows legs over phase 3's commits: the cases of `tests/behaviour/test_release_hygiene.py`, `tests/behaviour/test_a_declared_label_reaches_the_tracker.py` and `tests/skills/test_session_cost.py` ran on macOS only | the orchestrator, by dispatching the `tests` workflow on the branch (`frame/plan.md` *Phases*, phase 3 *Verified by*) |
| The run's reading posted as a comment on #1803 and on this work item's own pull request: the real path was run read-only, since contract rule 6 withholds a post from the crafter | the orchestrator, who posts at the run's end (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |

## Not done

The broad gate was not run, as contract rule 2 gives it to the orchestrator. `docs/` was not edited: its operations are the settle's (`frame/design.md` `## Rule changes`).

| Not done | Who answers |
|---|---|
| Round 1 finding 2's `--notes-file` change in `release_mark.py`: the note still goes to `gh release edit` in argv, as `publish_release_note.py` passes it to `gh release create`. The bound is Linux's 131,072 bytes for one argument. With `MARK_ROOM` a note is at most 121,000 characters when published and about 123,000 after the mark's edit, so the argument passes the bound only where some 8,000 of its bytes are more than its characters, which readings that are mostly ASCII tables do not reach. Both calls and the cases that read `--notes` from argv (`tests/github/test_release_mark.py`, `tests/github/test_publish_release_note.py`) would change together, outside the frame's *Scope* | the orchestrator, for `agentory/follow-up.md` |
| `release_readings.py#as_text` reads a code span within a run of lines that no blank line parts, and no container: a span whose opener and closer stand in two list items, or in a quote and the text after it, is read as one by the module and as two backtick runs by GitHub, so a `<` between them can stay raw and open a fold. A fence opener inside a list item or a quote is not read as one, so what follows it is escaped. The probe over the container shapes was not made | the person of `frame/questions.md` Q2, who reads the first note that carries readings |
