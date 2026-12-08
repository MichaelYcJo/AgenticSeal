# Closing memo: 1796686163-close-blocks-are-placed-by-code

## Not verified

| Item | Who must answer |
|---|---|
| The broad gate (the full suite, the repository-wide lint and the typecheck) at the head of phase 1; only the narrow suites of phase 1's cell ran | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| The Linux and Windows legs of the suite for `skills/implement/scripts/close_blocks.py`, which replaces the round record through a file beside it and keeps the record's line ends; the build ran on macOS only, and its one surviving mutant (`newline=""` of the write) is equivalent only where a write adds no carriage return | the orchestrator, which takes the run as `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* states |
| S14's promise of what a fix pass does under the new text: the first fix pass of a run on the release that carries this work writes a closes file and runs `agentic close`; the act applies the promise first, since a crafter spawned in this run follows the installed release's `skills/implement/fix-pass.md` and types its `agentic`, which has no `close` | the orchestrator of that run, which reads its first fix pass, as `frame/plan.md` *Phases* gives the act |

## Not done

Nothing of phase 1's *Delivers* cell is left. `README.md` and `README.ko.md` hold no row for `agentic close`, since neither holds one for `agentic range` or `agentic mutate`, and `frame/design.md` *Scope* names no README row. The policy documents `docs/forms/the-round-record.md` and `docs/running/what-a-script-gates.md` still state the hand-written close and hold no row for the command: `frame/design.md` *Rule changes* states their new text, and no file under `docs/` is in this diff.
