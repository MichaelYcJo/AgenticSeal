# Phase 1: 1797303095-pr-merge-refuses-the-version-pull-request

## What this phase found

The frame held as built to: no correction row stands, and each `chosen` row and handover H1 and H2 was kept as stated. Judged against `frame/design.md` and `frame/plan.md` as the frame's commit holds them.

Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*:

- The `gh` fields that give the pull request's files: a call of its own, `gh pr view <N> --json files`, made only where read 4 holds and `own_declarations` names no declaration, so a work item's pull request and a local root ask for no file list. Grounds: no other program reads the call, and a separate call keeps read 1's view unchanged for the existing cases. Judged against `frame/plan.md` *Alternatives considered*, the row on the `gh` fields.
- Places beyond `frame/design.md` G8 that state what the command reads: none found by the build. `git grep -n -e 'pr-merge' -e 'pr_merge'` over the tree printed only the places G8 lists and `tests/skills/test_agentic.py`, which maps the subcommand to its script. This is a sample of the class, since a sentence can state the delegated merge in other words.

Departures and gaps: none of the frame's statements was contradicted by HEAD. Where the delegation read finds a `routing.md` that parses as no declaration, the refusal line is `not read: <path> holds no declaration as HEAD carries it, so the person did not delegate the merge`, the spelling of read 5's own line for a declaration HEAD does not carry. H1 names only that the path is named as not read, so the wording is the build's, read by the orchestrator in its report.

`_delegation` takes the declarations `own_declarations` gave as an argument, and its refusal for none moved out of it into `reads`, which now chooses between reads 5 and 6 and the release's delegation. The one declaration and the two-declaration cases keep their lines.

Censuses and runs:

- Narrow set: `bin/test tests/skills/test_pr_merge.py -q`, 59 passed; with `tests/behaviour/test_waiver_decided_at_start.py`, `tests/behaviour/test_docs_line_wrap.py`, `tests/skills/test_agentic.py` and `tests/lib/test_routing.py`, 646 passed (before the two text cases were added). The 48 test files that name a changed document, script or `pr-merge`, listed by `grep -rlE` over `tests`, 2313 passed, run with `xargs bin/test -q`. `uvx ruff format` and `uvx ruff check` on the four changed code files passed. Not run: the whole suite, the repository-wide lint and the typecheck, which are the orchestrator's broad run.
- The version's pull request on the real path is not run here; `gaps.md` names the later act.

Each new case seen red against the code before the change, with `agentic red`; the two cases that stayed green (the local root and a work item's branch) pin behaviour that stood and are no new behaviour:

```
bin/agentic red --from 87e3fb2a --tests "bin/test tests/skills/test_pr_merge.py -q -p no:xdist -k 'Test_the_texts or version_pull or narrows or bound_fails'" skills/code-review/scripts/pr_merge.py skills/implement/routing-question.md skills/code-review/gate-to-pull-request.md skills/implement/merge-order.md
agentic red: red (exit 1 with the paths as 87e3fb2a holds them, exit 0 at HEAD 84466085; 0 of 4 paths did not stand at 87e3fb2a, and 0 files of HEAD's were taken out; 9.9s)
```

Mutation claim: the batch broke `skills/code-review/scripts/pr_merge.py#_bound` (the count and the records-root clause), `#_declared` (the depth and the file name), `#_files` (the validation of the list), `#_release_delegation` (the subtraction of the merge base's declarations, the refusal for none, the unparsed declaration, the `Merge` row refusal, the unresolved default branch and the missing merge base) and `#reads` (the bound call), 12 mutants, each run under `tests/skills/test_pr_merge.py`, none survived:

```
bin/agentic mutate skills/code-review/scripts/pr_merge.py --replace <12 pairs> --tests "bin/test tests/skills/test_pr_merge.py -x -p no:xdist" --out <scratch>/mutants
agentic mutate: 12 mutants, 12 red, 0 SURVIVED, 0 with no verdict (152.9s)
```

The seams the change touches, `pr_merge.py` into `lib/routing.py#own_declarations` and `chain_check.py#merge_base`, `#resolves`, `#read_record` and `#git`, are broken by mutants 3, 5, 8 and 9 of that batch (the merge base's subtraction, the parse, the missing merge base and the unresolved ref); the call into `own_declarations` is held by the case that a work item's branch asks for no file list and by the cases of S2 to S9.
