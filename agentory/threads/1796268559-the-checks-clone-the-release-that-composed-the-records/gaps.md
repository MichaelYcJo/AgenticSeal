# Closing memo: 1796268559-the-checks-clone-the-release-that-composed-the-records

## Not verified

| Item | Who must answer |
|---|---|
| The suite, `uvx ruff check .` and `uvx ruff format --check .` over the whole repository at the last commit of phase 1: only the files of the phase, the readers of the changed paths and `tests/text tests/behaviour` ran | the orchestrator, who takes the broad gate (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The Windows legs of the suite and the dispatched `tests` run: `bin/test tests/e2e -q` passed here, and the platform the legs need is not this machine's | the orchestrator, with the dispatched `tests` run `frame/plan.md` *Phases* gives phase 3 |
| closed A ready pull request whose record carries a `plugin:` line, read by the check of a release from before this work: row S19 holds by the probe of `frame/design.md` G2, and no case runs an older release | the orchestrator, 2026-12-03: in a `git clone --no-local` of phase 1's scratch repository with its `trail/gate.md` committed (`run: 7aac37c against 6cbfac5`, `plugin: 0.49.0`), `python3 -I <v0.49.0 worktree>/skills/code-review/scripts/chain_check.py --baseline base --root .` printed `agentory/threads/1799000001-an-item/trail/gate.md:5  \`plugin: 0.49.0\` is no field of a run block, which takes \`run:\` and \`grew:\``, and the same command with this branch's `chain_check.py` at `4137a4207` printed no line for `gate.md`. Whether that refusal is accepted is `frame/questions.md` Q1, which stands on its default |
| The suite, `uvx ruff check .` and `uvx ruff format --check .` over the whole repository at the last commit of phase 2: only `tests/skills/test_checks_release.py`, `tests/text` and `tests/behaviour` ran, and ruff over the two files of the phase | the orchestrator, who takes the broad gate (`skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*) |
| The cases of `tests/skills/test_checks_release.py` on the Windows legs and under Python 3.14: they run `git` and a child process from a copy of the plugin, and the file `GITHUB_ENV` names takes the platform's spelling of a path | the orchestrator, with the dispatched `tests` run `frame/plan.md` *Phases* gives phase 3 |
| The script on GitHub's runner against `https://github.com/MichaelYcJo/AgenticSeal.git`: both *Done when* items were run on the real path with a local origin standing in for the network, so `--depth 1` of the clone, which git ignores for a local path, and the tag of a release that holds this work were not exercised | a person, `frame/questions.md` Q2, which stands open on its default |

## Not done

Nothing of phase 1's or phase 2's *Delivers* cell was left. The template's step and its cases (*Scope* items 6 and 7), the sentences `agentic pr-checks` prints (item 8) and the documents a person reads (item 9) belong to later phases, and the settle's `## Rule changes` operations to the settle.
