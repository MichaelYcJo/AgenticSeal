# Closing memo: 1796161679-a-re-cleared-work-item-says-so

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate over the phase: the repository-wide `ruff check`, `ruff format --check` and the full suite in `agentory/config.json`'s `Broad gate` | the orchestrator, through the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The CI legs of the stamp's test files, Windows and `pytest-wide`; the phase-boundary set ran on macOS only: `tests/skills/test_stamp.py`, the files that read `skills/verify/scripts/stamp.py` (`tests/skills/test_agentic.py`, `tests/skills/test_broad_gate.py`, `tests/lib/test_console.py`, `tests/lib/test_optin.py`, `tests/github/test_release_mark.py`), `tests/test_censuses.py`, `tests/text` and `tests/behaviour`, in one `-n 4` run | the orchestrator, through the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| closed *Done when* item 2 of the issue: what the stamp a person sees says at a re-clear | one run on the real path in a `git clone --no-local` of the branch under the scratch directory: first and second `--inspection`, then `--stop` on a `Stop` payload whose `cwd` was the clone printed one `systemMessage` carrying the stamp with its disc and the note headed `CLEARED AGAIN` with none, and a second `--stop` printed nothing; recorded in `trail/phases/phase-2.md` |
| How the harness shows that `Stop` message with the note after the stamp: the run read the `systemMessage` text with its colour codes stripped, and no terminal was looked at | the person, at the next `Stop` in a clone whose work item was cleared again |

## Not done

- `docs/checks/the-stamp.md` *The stamp* is not rewritten, by design: `frame/design.md` *Scope* item 1 leaves it to the settle through `## Rule changes`, since it is a document of the policy root and this work item's subject is the code. Until the settle, it says the drawer is silent for a work item stamped already, in the paragraph opening *Nor is the drawer's silence where it cannot draw* and in the sentence ending `withheld` and `undecided` queue nothing, and it states no note. `skills/code-review/gate-to-pull-request.md` was edited in place by phase 2, as *Scope* item 6 states.
- The unit comments `queue_for_written_inspection` carries in its body (*Precondition: ...*) still read true and were left.
- `README.md` and `README.ko.md` *What runs on your machine* say the inspector's `agentic stamp --inspection` writes the stamp's values under `<git-common-dir>/agentic-stamp/`, which the stamp's hook renames once drawn and nothing prunes. A note is one more values file in that directory with the same lifetime, so each sentence is still true and neither edition was edited; `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` pins their facts and still passes. `docs/running/what-a-script-gates.md` and `skills/verify/SKILL.md` *Form* say the stamp is drawn once per work item and what queues nothing; both stay true of the stamp and say nothing of a note, and the first is a document of the policy root, so the settle's.
