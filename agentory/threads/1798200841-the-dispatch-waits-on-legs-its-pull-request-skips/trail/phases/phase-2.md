# Phase 2: 1798200841-the-dispatch-waits-on-legs-its-pull-request-skips

## What this phase found

The frame held: no departure and no gap. From the `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- The wording of the sentences on H4: the workflow comment above the pytest line, the clause in `CONTRIBUTING.md` *Running the checks* and the docstrings of the shard test. The comment says that work stealing moves queued cases, and does not say that no worker keeps a module's last cases.
- The case of S8 is `test_the_pytest_line_hands_the_split_to_pytest`, extended. `pytest-wide` runs the same steps through the YAML alias, so it holds that no pytest line names `--dist` outside `${{ matrix.split && '--dist worksteal' }}`, which is empty on a leg with no `split`.

The read of the sentences against the code rewrote the lead of the dispatch paragraph phase 1 wrote in `CONTRIBUTING.md`: it said a dispatch runs the legs its pull request runs, which `-f wide=true` contradicts. It now opens "A dispatch runs macOS and Python 3.14 when asked".

The account of the search, over the facts the work removed or changed. The facts are R1, R2, the gate's passing line and the dispatch running every leg:

```
git grep -n -i -E 'pytest[-_]wide|WIDE_IF|every leg|macos leg|dispatch run|and Python 3\.14|every run but|a dispatch\b|release pull request (runs|is where)' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'n auto|matrix\.(split|store)|worksteal' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'lint and the suite|runs? every leg|every leg runs?|run all seven' -- . ':!agentory/threads' ':!docs/experiments'
git grep -n -i -E 'workflow_dispatch|dispatch' -- . ':!agentory/threads' ':!docs/experiments' | grep -i -E 'leg|macos|3\.14|test\.yml|suite|ci '
```

The places the first two print are covered by the rows of `frame/design.md` *Statements of a rewritten fact*. What the last two print and the build leaves standing:

- `.github/scripts/version_only.py` and `tests/github/test_version_only.py`: each says the release pull request runs every leg, which it does. The line of the script on a failed `version-only` job speaks of the legs of `pytest`.
- `.github/workflows/test.yml`, the comment on the concurrency group: the release pull request runs every leg.
- `skills/code-review/orchestration.md`, `skills/code-review/gate-to-pull-request.md` and `skills/implement/orchestration.md`: they ship to every repository, and `frame/design.md` *Scope* leaves them.
- `tests/text/test_ci_is_dispatched_before_the_inspector.py`: it pins a sentence of the first of those.
- `tests/skills/test_broad_gate.py`: its "every leg runs it" is about a shell row, not about which legs a run holds.
- `.github/workflows/test.yml`, `.github/scripts/broad_gate_job.py`, `CONTRIBUTING.md` and `tests/text/test_ci_gives_the_checks_what_they_need.py`, the dispatch lines: each is a sentence or a case this work wrote on the new fact.

Seen red against the line before the change:

```
agentic red --from HEAD~1 --tests "bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -x -p no:xdist -k hands_the_split" .github/workflows/test.yml
agentic red: red (exit 1 with the paths as 8724aaee1 holds them, exit 0 at HEAD 3af3ef6e9; 0 of 1 paths did not stand at 8724aaee1, and 0 files of HEAD's were taken out; 1.2s)
```

Mutation claim, one break each: the condition on `matrix.split` taken out, `worksteal` changed to `load`, a `--dist` added to group 1's `split`, and a job with its own pytest line naming `--dist`. `<scratch>` is this phase's scratch directory:

```
agentic mutate .github/workflows/test.yml --replace "\${{ matrix.split && '--dist worksteal' }} " "--dist worksteal " --replace "--dist worksteal' }}" "--dist load' }}" --replace '"--splits 4 --group 1"' '"--splits 4 --group 1 --dist load"' --replace "  pytest-wide:
" "  pytest-own:
    runs-on: ubuntu-latest
    steps:
      - run: pytest tests/ -q --dist worksteal
  pytest-wide:
" --tests "bin/test tests/behaviour/test_the_windows_leg_runs_in_shards_that_make_the_whole.py -q -x -p no:xdist -k hands_the_split" --out "<scratch>/mutants"
agentic mutate: 4 mutants, 4 red, 0 SURVIVED, 0 with no verdict (1.1s)
```

The measured dispatch 51785955854, at `6607ca5e1`, failed one case in Windows group 3: `tests/skills/test_pr_body.py::Test__leaks::test_names_a_home_directory_it_does_not_read_and_reads_the_worktrees`. Its `git init`, run with the home directory at `/`, ended with exit 128 and `fatal: unable to access '//.config/git/config': Invalid argument`. Whether `--dist worksteal` brought it out is not known. The orchestrator searched the failed Windows shards since 2026-12-13 and found the error in no other. Per `frame/plan.md` *Alternatives considered* D5 the case was repaired and the option kept: it sets `GIT_CONFIG_GLOBAL` to `os.devnull`, which the git calls of `item_of` and of `PR.main` inherit. In `tests/`, it is the one case found that runs git with the home directory at a root, by a search for the lines that set `HOME` or `USERPROFILE`.

Mutation claim, the refusal of a filesystem's root taken out of `lib/machine_paths.py`, so the home directory `/` is read. `<scratch>` is the repair's scratch directory:

```
agentic mutate lib/machine_paths.py --replace '    if path.dirname(normal) == normal:
        return []
    separators' '    separators' --tests "bin/test tests/skills/test_pr_body.py -q -x -p no:xdist -k home_directory_it_does_not_read_and_reads_the_worktrees" --out "<scratch>/mutants"
red: the cases failed against the mutation (exit 1) (1.6s)
```
