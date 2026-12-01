# Closing memo: 1796161679-a-re-cleared-work-item-says-so

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate over the phase: the repository-wide `ruff check`, `ruff format --check` and the full suite in `agentory/config.json`'s `Broad gate` | the orchestrator, through the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The CI legs of the stamp's two test files, Windows and `pytest-wide`; only `uvx --with-requirements tests/requirements.txt python3 -m pytest tests/skills/test_stamp.py tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` ran, on macOS | the orchestrator, through the broad run (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| *Done when* item 2 of the issue: what the stamp a person sees says at a re-clear, which is Scope item 3 and phase 2 | the crafter of phase 2, and the person for what the screen shows |

## Not done

- `docs/checks/the-stamp.md` *The stamp* and `skills/code-review/gate-to-pull-request.md` are not rewritten. `frame/design.md` *Scope* item 1 says the document is rewritten in place, and its *Rule changes* and *Removes* give the same rewrite to the settle; the build took the second, since this work item's subject is the code (`skills/implement/SKILL.md` *Document layout*). Until the settle, the document says the drawer is silent for a work item stamped already, in the paragraph opening *Nor is the drawer's silence where it cannot draw* and in the sentence ending `withheld` and `undecided` queue nothing. Who reads it: the orchestrator, and the framer if the fold is wanted in place.
- The unit comments `queue_for_written_inspection` carries in its body (*Precondition: ...*) still read true and were left.
