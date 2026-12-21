# Phase 2: 1797828518-ci-is-the-broad-runs-evidence

## What this phase found

**Departures and gaps filled, each judged against the frame at HEAD and the owner's decision that `local` is the key's default and an absent key reads as it (`frame/design.md` H2).**

- The `to` of several operations says "`Test runner` at `local`". The documents written from them say "at `local` or holds no such key", since an absent key reads as `local`: `docs/forms/the-inspection.md`, `docs/running/the-review-and-parity-arms.md`. In `docs/running/the-broad-gate.md` the closing sentence reads "A repository whose key reads `local`, which an absent key reads as, keeps the recorded run", where the operation said "declares no key". The paragraph of that document states, as phase 1's `add` on `docs/checks/the-pull-request-check.md` does, that `local` reads as an absent key does.
- The hook prints `skills/core/SKILL.md` and the cap on its output (`lib/core.py#CAP`, held by `tests/lib/test_core.py`) left no room: with the row written in full the output was 10,284 characters. The row *No merge without the broad gate* names the protection and the holders of *Scope* item 8 in fewer words, and leaves out "which the inspector reads at HEAD itself". Three phrases elsewhere in the core went, with no fact lost: "Neither does it alone.", "with its reasoning" and "as the table gives them". At this phase's last commit the hook's output is 9,998 of 10,000 characters, so the next sentence the core gains needs one it loses.
- `frame/design.md` *Scope* item 13 has the setup ask "beside the `Broad gate` question". The one call of `skills/implement/bootstrap.md` carries four questions already, the most a call holds, so the question is a paragraph of the `Broad gate` question: the person who wants a check types its name in the answer's own words, and the orchestrator offers none and reads none off a workflow file. The orchestrator reads it at first setup, and the proofer reads whether a question of four is still one call.
- `skills/code-review/scripts/checks_release.py` still named the key `Broad gate check` and cited a section of that name, which phase 1 renamed. The docstring now names `Test runner` and its section, and the citation resolves (`tests/behaviour/test_a_cited_section_stands_in_its_file.py`).
- The pin the handoff named, `tests/text/test_the_person_is_told_where_each_issue_stands.py` line 49, is an entry of the table of step words of `docs/running/the-run.md`, not a sentence of `docs/releasing/branch-and-release.md`; it reads no document the `to` changes and stays as it was. The sentence the `to` writes is pinned in `tests/text/test_a_declaring_repository_takes_no_broad_run.py`.
- `agents/inspector.md` keeps the lead **Read the gate's record.** on step 5, since the core's row, `skills/code-review/orchestration.md` and both READMEs cite step 5 by it. The declared case is the first sentence under that lead. Where the key names a check the step reads no record, and a key that will not read is the preflight's refusal, which runs before the spawn.
- `skills/code-review/gate-to-pull-request.md` keeps the `on-base:` exception in its exit 1 row where a gate record stands, as `## Scope` item 10 says. The base of `agentic pr-body` in a declaring repository is the ref `skills/verify/scripts/gate_base.py#resolve_base` gives, since no gate report names it.
- The cases that pinned the old text now pin the new: `tests/behaviour/test_the_inspector_inspects.py` (the core's four rows, the held-by cell and the step the open rows are read in), `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py` (the row's two cells) and `tests/behaviour/test_waiver_decided_at_start.py` (the route's sentence).

**Census of the old name.** `git grep --no-color --no-line-number -i -P 'inspection without the broad' -- . ':!agentory/threads/1797828518-ci-is-the-broad-runs-evidence' | LC_ALL=C sort | diff - agentory/threads/1797828518-ci-is-the-broad-runs-evidence/frame/keep-2.txt` printed nothing and exited 0 at the last commit that holds code.

**Suites.** `uv run --no-project tests/run_tests.py -q <the files>` over the 118 test files that name a path the phase changed, the new file among them, printed `5229 passed, 25 skipped` at the last commit that holds code. Its first run, before the cases were repaired, printed `14 failed, 4920 passed, 25 skipped`: five of the line-wrap case over paragraphs the build had joined to one line, the core's cap, the cited-section case on the stale docstring above, and the pins of the old texts. `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`, the `Fast checks` key's command, exited 0 over the tree after the last run. The full suite, the repository-wide lint and the typecheck are the broad run's, which `agentic pr-wait` reads as the `broad gate` check of this work item's pull request.

**Seen red and mutation claims.** The phase adds no unit that runs and touches no seam: its code is a docstring, and its cases read the text of the documents. Each case of `tests/text/test_a_declaring_repository_takes_no_broad_run.py` was shown red with the sentence it pins changed, one `agentic mutate <file> --replace ... --tests "uv run --no-project tests/run_tests.py -q tests/text/test_a_declaring_repository_takes_no_broad_run.py -x -p no:xdist"` call for each file, and each printed its last line below. The core's row, `agents/inspector.md` (the description, *Job*, steps 3 and 5 and the rule on `cleared`), `skills/verify/orchestration.md`, `skills/implement/orchestration.md`, `skills/code-review/orchestration.md`, `skills/code-review/gate-to-pull-request.md` (the paragraph, the exit 1 row and the base) and `skills/code-review/merge-of-the-base.md` (the paragraph and the restored sentence "The inspector reads the row."):

```
agentic mutate skills/core/SKILL.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate agents/inspector.md --replace ... --tests "..."
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (1.5s)
agentic mutate skills/verify/orchestration.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate skills/implement/orchestration.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
agentic mutate skills/code-review/orchestration.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate skills/code-review/gate-to-pull-request.md --replace ... --tests "..."
agentic mutate: 5 mutants, 5 red, 0 SURVIVED, 0 with no verdict (1.3s)
agentic mutate skills/code-review/merge-of-the-base.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
```

The setup's paragraph and the three single-sentence documents, `skills/implement/bootstrap.md`, `docs/running/the-broad-gate.md` (two sentences), `docs/releasing/branch-and-release.md` (two sentences) and the one-sentence mutants of `skills/implement/SKILL.md`, `skills/implement/before-the-preflight.md`, `skills/implement/agentic-route.md`, `docs/forms/the-inspection.md`, `docs/running/the-review-and-parity-arms.md`, `docs/method/aicd.md`, `README.md`, `README.ko.md` and `agentory/config.json` (the key set to `local`); a call with one mutant prints the runner's last line:

```
agentic mutate skills/implement/bootstrap.md --replace ... --tests "..."
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (1.0s)
agentic mutate docs/running/the-broad-gate.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate docs/releasing/branch-and-release.md --replace ... --tests "..."
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.7s)
agentic mutate agentory/config.json --replace ... --tests "..."
1 failed, 1 passed in 0.04s
```

Two first runs left a survivor each and were repaired. The merge sentence of `docs/running/the-broad-gate.md` was pinned by no case, so the case now pins it; `docs/forms/the-inspection.md`, `docs/running/the-review-and-parity-arms.md`, `README.md` and the second sentence of `docs/releasing/branch-and-release.md` survived a first mutant whose replaced words stood outside the pinned sentence, and each was red once the replaced words were the pinned ones.

**The next phase needs** nothing: this is the last phase. This repository now declares `"Test runner": "broad gate"`, so its own preflight, inspection and pull request read the declared case.
