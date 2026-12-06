# Closing memo: 1796339289-a-release-note-goes-to-gh-as-a-file

## Not verified

| Item | Who must answer |
|---|---|
| closed the broad gate: the full suite, the repository-wide lint and the format check (`skills/agent-contract/SKILL.md` rule 2) | answered: `agentic gate` passed at `6c87f167c` against `f8d890656`, the run block of `trail/gate.md`, which the gate appends only after a passing run of the `Broad gate` key of `agentory/config.json` (`uvx ruff check .`, `uvx ruff format --check .` and the whole suite) |
| closed a real `gh release create` and `gh release edit` reading `--notes-file`: the cases fake `gh`, and the next release's publish and mark jobs are the first run on the real path | answered: 0.50.3's `publish-release` run 47254841861 at `c2ea730d4`: its `publish` job printed `published the release at v0.50.3` and its `mark` job passed, each through `--notes-file` (`publish_release_note.py`, `release_mark.py`); the note `gh release view v0.50.3` returns holds 29,801 characters |

## Not done

nothing
