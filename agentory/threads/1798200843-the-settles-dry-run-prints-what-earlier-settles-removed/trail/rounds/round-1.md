# Review round 1: 1798200843-the-settles-dry-run-prints-what-earlier-settles-removed

```aicd
target: ce65d4124ae0a988d5fa9be9b90591f806e6798c against 7d05d32adadfd18e4e5141c55e60ec5544fa40b1
```

## Findings

This round found no defect.

## Confirmations

What matched: the change does what the issue asks. For the first *Done when* item, the round read the counting for a cell that names one document, two documents, one document twice, or none, and for a row with no release tag; every such row adds to a line's figures and adds no text of its own (`skills/settle/scripts/earlier_counts.py:39-93`). For the second, `--earlier-rows` ran with one document, with a value no row names, with no value, and beside `--all-earlier`, and `skills/settle/SKILL.md` step 5 says when the session prints the rows, for a document, for a moved rule, for a cell that names no document and for older settles. For the third, the dry run printed 54,271 bytes at `7d05d32ad`.

What matched: what worked before still works. The 173 rows `--earlier-rows` prints are the rows the base prints, line for line and in the same order, and every other section of the dry run is the same text. The round compared each bullet of *What the dry run shows* at the base with the target: each fact that left the skill stands in the docstring of `skills/settle/scripts/settle.py`, in the docstring of one of its readers, or in the one of `skills/settle/scripts/no_item_commits.py`. The rewritten sentences of `docs/`, `skills/settle/SKILL.md` and `skills/settle/local-mode.md` agree with what the script printed.

What matched: the tests protect the change, in the counts, the rows of one document, of several and of all, the value no row names, the plan that cannot be read, the line of older commits, the two refusals and local mode. The build's mutation claims cover the calls from `skills/settle/scripts/settle.py` into the new module, and this round broke three further places, each of which a case failed on. One text has no case: the words `an empty cell` that stand for an empty `Judged against` cell (`skills/settle/scripts/settle.py#report_earlier_rows`). The diff moved that line from `report` with its behaviour unchanged, and no case at the base held it either.

## Nits

| What differs | Location |
|---|---|
| S11 has the session read *The judgments* "and then the counts". Step 5 of `skills/settle/SKILL.md` has it read the counts first and *The judgments* after them. The result is the same, since the rows are printed after both. | `agentory/threads/1798200843-the-settles-dry-run-prints-what-earlier-settles-removed/frame/design.md` *User scenarios & acceptance* |
| H1 orders the lines by the number of releases and does not say that `no release tag` counts as none. The build took that choice, and it is written only in `frame/plan.md` *Judgments of the run* and the phase record. | `agentory/threads/1798200843-the-settles-dry-run-prints-what-earlier-settles-removed/frame/design.md` *Data & interfaces* |
| The fragment says that before the change "a settling session read them all to find the kinds that came back". The issue says that in the settle of #2108 the session printed no row of the block. | `agentory/threads/1798200843-the-settles-dry-run-prints-what-earlier-settles-removed/changelog.md` *Changed* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the full suite, the repository-wide lint and the typecheck pass at the target | the pull request's checks at the target | the orchestrator |

## Probes

`<clone>` is this round's clone at the target, `<base>` a clone at `7d05d32ad`, and `<settled>` a clone at the target with `agentory/threads/` removed in a commit.

| Command | Result |
|---|---|
| `bin/agentic settle --released-at 7d05d32ad` in `<clone>` | exit 0, 54,271 bytes; the section holds 19 documents and the line `no document named`, and no row |
| `<base>/bin/agentic settle --root <clone> --released-at 7d05d32ad`, compared with the target's dry run and with `bin/agentic settle --released-at 7d05d32ad --earlier-rows` | 199,013 bytes at the base; `diff` found the rows and their `judged against` lines equal, and the text outside the section equal |
| `bin/agentic settle --released-at 7d05d32ad --earlier-rows` in `<clone>` | exit 0, 173 rows, 146,895 bytes, the section alone; four cells name no document, and their rows are printed |
| `bin/agentic settle --released-at 7d05d32ad --earlier-rows skills/core/SKILL.md` in `<clone>` | exit 0, 5 rows, as many as its line counts, and no other section |
| `bin/agentic settle --released-at 7d05d32ad --earlier-rows skills/implement/decisions-after-the-frame.md` in `<clone>` | 42 rows, as many as its line counts, 39,582 bytes |
| `bin/agentic settle --released-at 7d05d32ad --all-earlier`, alone and with `--earlier-rows`, in `<clone>` | alone 62,991 bytes, counts and no line of older commits; with the flag 1,295 rows |
| `bin/agentic settle --released-at 7d05d32ad --earlier-rows docs/none.md` in `<clone>` | exit 0; one line says no row read names it, then the line of 20 older commits |
| `bin/agentic settle --earlier-rows '' --apply` and `bin/agentic settle --earlier-rows --from docs` in `<clone>` | exit 2 and one sentence each |
| `bin/agentic settle --released-at HEAD --earlier-rows` in `<settled>`, and `<base>/bin/agentic settle --root <settled> --released-at HEAD --all-earlier` | exit 0 and the line that the root holds no work item, in both; the base prints no earlier row in that state either |
| `bin/agentic mutate skills/settle/scripts/settle.py` with four breaks, over `tests/skills/test_settle.py`: `--all-earlier` not passed to `survey`; the rows' heading not written; `an empty cell` taken out of `report_earlier_rows`; the counts' section printed only where it holds a row | red, red, SURVIVED, red; the third is the text named under `## Confirmations` |
