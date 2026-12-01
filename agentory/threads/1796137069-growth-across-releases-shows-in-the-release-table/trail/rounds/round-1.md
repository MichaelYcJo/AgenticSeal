# Review round 1: 1796137069-growth-across-releases-shows-in-the-release-table

```iadd
target: f198602cb against 5ab5cea6c
```

The round read the branch at `f198602cb` against `origin/release/next` at `5ab5cea6c`, the range `e1ded605a` to `f198602cb`, and ran its commands in a `git clone --no-local` under the round's scratch directory, checked out at `f198602cb`. It is the first round, so no earlier round's coordinate is carried. Two facts of the frame were re-established rather than carried: G4, that the script reads the tree at `v0.43.0` at exit 0, and G3, that the `v` tags `origin/main` holds put `v0.43.0` four places after `v0.45.1` (*Probes*). One claim of the build is carried as a claim and not re-run: the step's whole `run:` text under `bash -eo pipefail` with `gh` unauthenticated, which `trail/phases/phase-1.md` reports at exit 0 with the header `| What | v0.45.1 | Now | Change | Change since v0.43.0 |`. This round ran the two parts of it that decide the column, the tag pick and the script over the two tags' trees, and both agree with that account.

## Findings

### 1. No case holds the step's pick of the older tag, so a broken pick passes every case

```iadd
severity: should
kind: promise not shown
location: `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py:66-82`, `.github/workflows/test.yml:287-289`
evidence: executed `bin/test tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py tests/test_workflows.py -q -p no:xdist` in the clone with `.github/workflows/test.yml:287-289` patched to `back=1` and the awk program `'NR == 1 + back'` (17 passed); read `frame/design.md:31`, `frame/design.md:51`, `frame/design.md:58`, `trail/phases/phase-1.md:38`
```

Why it matters: *Scope* item 4 (`frame/design.md:31`) promises that `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py` "holds that the step resolves the older tag", and H2 (`frame/design.md:58`) fixes which tag that is: the one `back` places after the last tag in the descending list. The case the build added, `test_the_table_reads_an_older_tag_s_whole_tree_a_count_of_releases_back`, pins the command that lists the tags, the `if`, the worktree and the hand-off. It pins neither the awk program that picks the tag nor the count. Its docstring says it holds that the step "takes the tag its count of releases after the last tag", which it does not pin. The phase record says as much: "The step's `awk` line has no case that would go red under a break" (`trail/phases/phase-1.md:38`), and leans on the one run on the real path. That run shows the pick held at `e73f65dbf`. It does not stop the next edit from breaking it.

The probe replaced the pick with one that ignores the last tag and counts one place from the list's head. A tree where the last tag is not the first line of the list, and any count but the one H2 states, would then print a column against the wrong tag. The case and `tests/test_workflows.py` passed, 17 of 17. So H2's tag rests on no case that can fail, and the person reading the column's header would weigh growth against a tag H2 did not name.

The file's own pattern pins the step's lines word for word, and the fix follows it. Pinning the awk line and the count turns the probe's break red. Pinning `back=4` means an answer to `frame/questions.md` Q1 that changes the count edits this case too, which is where the count's other statement, `changelog.md`'s "as `back=4`", is read as well. A behaviour case that runs the awk program over a list would hold the pick and not its spelling, but it needs `awk` on every leg, the Windows shards among them, and the fix pass weighs that instead if it prefers it.

```python
    # The pick H2 states: the tag `back` lines after the last tag in that
    # list, and nothing where the list ends sooner. The count is H2's, and
    # `frame/questions.md` Q1 is what may move it.
    assert "back=4" in script, script
    assert (
        "| awk -v tag=\"$tag\" -v back=\"$back\" "
        "'$0 == tag { at = NR } at && NR == at + back')"
    ) in script, script
```

```iadd
verdict: fixed 0c61d41f8
answer: The finding holds, and the fix is written in the pass's own words, because the paste-ready fix pins the awk line's spelling and not the tag it picks. The new case `test_the_step_picks_the_tag_its_count_of_releases_after_the_last_one` in `tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py` pins two things as text: `back=4` as the step's one count, and the pipeline from `git tag --merged origin/main --list 'v*' --sort=-v:refname` into `awk -v tag="$tag" -v back="$back" '<program>'`. Where `awk` is on PATH, it then runs the step's own program over a made descending tag list, and checks that the program prints the tag 4 lines after the last tag, also where the last tag is not the list's first line, and nothing where the list ends sooner or lacks the last tag. A leg with no `awk` holds the text alone and skips the run. The S6 case's docstring no longer claims the pick, and names the new case for it. The case passed against the step as it stands, so it was shown red by breaking the step with `agentic mutate .github/workflows/test.yml`, `-k picks_the_tag`, one break at a time: the round's own break `'NR == 1 + back'` failed at `pick("v0.4.1") == "v0.1.0\n"`; `back=1` failed at `counts == ["4"]`; dropping the `at &&` anchor failed at `pick("v0.2.0") == ""`; and an ascending sort failed at `assert program`. All four read red and none survived. Narrow set: `uv run --no-project tests/run_tests.py -q tests/text tests/behaviour` passed (990 passed, 11 skipped), and those directories hold the changed file and the tree-wide files. The fix changed no path that the run on the real path covers, so that run was not owed again.
```

### 2. The pull request body answers none of what the contribution guide asks of a change under `.github/workflows/`

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table/pr.md:3-8`, `agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table/frame/plan.md:47-52`
evidence: executed `bin/agentic pr-body --body <scratch>/body.md --base 5ab5cea6c agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table` in the clone and read the body it wrote; read `CONTRIBUTING.md:40-44`, `CONTRIBUTING.md:370-430`, `.github/PULL_REQUEST_TEMPLATE.md:29-32`, `tests/skills/test_pr_wait.py:371-385`, `frame/design.md:80-83`
```

Why it matters: the change edits `.github/workflows/test.yml`, and `CONTRIBUTING.md:40-44` and `.github/PULL_REQUEST_TEMPLATE.md:29-32` put anything under `.github/workflows/` under *What a change to a gate must carry*. That section asks the body for a stated failure direction, a prompt budget, platform honesty and what the change removes, and says of the budget and the removal that "Both are answered in the pull request body or they are not answered" (`CONTRIBUTING.md:425`). The body `agentic pr-body` composes at the target quotes the title's prefix and Q1 and Q2, and its records part carries the changelog, the phase, `gaps.md` and the questions. It carries no failure direction, no prompt budget and no `## Removes`. A reviewer of the pull request reads the body for these and finds none, and the merge goes ahead on a gate change whose direction nobody stated.

The direction is real here. The step gains two ways to fail: `git worktree add` of the older tag under `-e`, and the script's exit 2 where it cannot read the older tree, which S5 (`frame/design.md:50`) decided. Either turns the `release-report` job red on the release pull request, and `agentic pr-wait` then reports "a check failed or was cancelled" for it (`tests/skills/test_pr_wait.py:371-385`). `frame/design.md` `## Removes` (`frame/design.md:80-83`) already holds the answer to the removal, and no record yet states the direction or the budget, so the orchestrator writes them as a judgment and `pr.md` quotes both, as earlier work items' `pr.md` did for a gate change. The row below is the orchestrator's to reword; the facts in it are this round's reading.

```markdown
| 2026-12-02 | What the pull request states for `CONTRIBUTING.md` *What a change to a gate must carry*, since the change edits `.github/workflows/test.yml`: the change fails more and allows nothing more. The `release-report` step now also fails where `git worktree add` of the older tag fails, and where the script cannot read the older tree, at exit 2 (`frame/design.md` S5), and the job then reads red on the release pull request; the table itself still holds no row to a number. The prompt budget is 0: the step and the script ask no one anything. The step reads the `v` tags `origin/main` holds through `git tag --merged`, and a last tag that list lacks, or a list that ends before the count, gives no older tree, which the four-column table shows. The step ran in a clone on the build's machine and never on GitHub's runner (`frame/questions.md` Q2). | A red report stops `agentic pr-wait` at a failed check until someone reads it, which costs one read of the job's log; a column read from a tree the script could not read would mislead the weighing in the release pull request's body, which nothing then catches. | `CONTRIBUTING.md` *What a change to a gate must carry* |
```

And in `pr.md`, below the Q2 lines:

```markdown
- "<the row's judgment cell above, quoted whole>" (`frame/plan.md` *Judgments of the run*)
- "The work extends a report that fails nothing, with one column and the step's read of one more tag. Nothing in the tree reads growth across releases today, so nothing does what the column does and nothing can go in return (G9). The sentences that state what the table holds are rewritten where they stand (*Scope* item 5, `## Rule changes`)." (`frame/design.md` *Removes*)
```

The first quote is the judgment cell of the row above, copied whole once the orchestrator has settled its words.

```iadd
verdict: fixed 1bc6210c6
location: `agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table/pr.md`, `agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table/frame/plan.md`
answer: The orchestrator repaired this in `1bc6210c6`, and the fix pass read that commit with `git show 1bc6210c6`. The commit adds a row to `frame/plan.md` *Judgments of the run*, judged against `CONTRIBUTING.md` *What a change to a gate must carry*. Its judgment cell states that the change blocks more and allows nothing more, that its prompt budget is 0, and that it ran on macOS alone. Its grounds cell gives the step's two new ways to fail, `git worktree add` of the older tag and the script's exit 2 on an older tree it cannot read (S5), with what a wrong deny costs, and names GitHub's `ubuntu-latest` runner as untried (Q2). The commit also adds three quote lines to `pr.md`: the row's judgment cell, its grounds cell, and the first two sentences of `frame/design.md` *Removes*, each quoted word for word. `agentic pr-body --body <scratch>/body.md --base 5ab5cea6c agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table`, run at `0c61d41f8`, exited 0, and the body it wrote holds both the gate quote and the *Removes* quote.
```

## Confirmations

What matched: H1's header and delimiter rows. Given an older tree, `table` appends `Change since <OLDER>` and writes one `|---` per column (`.github/scripts/release_report.py:390-400`); given none, the columns, the delimiter and the header sentence are the four-column ones the base printed. Executed: the script over the trees of `v0.45.1` and `v0.43.0` printed `| What | v0.45.1 | Now | Change | Change since v0.43.0 |` and `|---|---|---|---|---|` (*Probes*), and `Test_main::test_no_older_tree_prints_the_four_column_table` pins the four-column side.

What matched: H1's fifth cells. Each preload and each document row takes `change(since[...].get(...), new)` (`.github/scripts/release_report.py:359`, `:388`), the function the `Change` cell uses, so `new`, `gone` and `—` keep one spelling. The suite's and each leg's rows take `ABSENT` (`:380-383`). The rows stay the union of the last tag's and now's, and the older tree adds none. Read, and held by the S1, S2 and S3 cases of `tests/github/test_release_report.py:511-574`, executed with the file in *Probes*.

What matched: H1's header sentence. `SINCE_HEADER` (`.github/scripts/release_report.py:104-109`) follows `HEADER` only where an older tree is given and says the column "compares the two trees' readings alone". Read, and pinned verbatim by the S1 case.

What matched: S5 and the options. The older tree is read inside the same `try` as the other two (`.github/scripts/release_report.py:434-441`), so an older tree that is no directory, or whose index is not UTF-8, ends at exit 2 with nothing on stdout. One of `--older` and `--older-at` without the other is `parser.error` at exit 2 before anything is read (`:431-432`). Read, and executed with the test file.

What matched: H2's pick. The awk program at `.github/workflows/test.yml:289` returned the tag `back` places after the last tag, nothing where the list ends sooner or lacks the last tag, and the same tag where the last tag is not the list's first line. Over this repository's `v` tags on `origin/main` (`b2e498a90`) it picked `v0.43.0` for `v0.45.1`. Under `pipefail`, a list of 200,000 tags through the pipe exited 0, since awk reads its whole input and never closes the pipe early, as `trail/phases/phase-1.md` gives for its choice. Executed (*Probes*). An empty `since` array expands to no word in `"${since[@]}"` under the `shell: bash` the step declares (`.github/workflows/test.yml:278`), which runs without `-u`. Read.

What matched: *Scope* item 5's texts, each rewritten in place to state the fifth column: the script's module docstring and exit codes (`.github/scripts/release_report.py:17-24`, `:60-64`), the comment above the job (`.github/workflows/test.yml:236-246`), `CONTRIBUTING.md:151-155` and `evals/README.md:42-47`. `git grep -n -i 'release table\|release_report\|release-report'` at the target found no other sentence that states what the table holds outside the checklist, which `## Rule changes` carries. That search is a sample on its words. Executed.

What matched: the `from:` of `frame/design.md` `## Rule changes` is the text of `docs/releasing/release-checklist.md:185-190`, from "each leg's minutes" to "is a row for the judgment", word for word, so the settle finds it. Read.

What matched: the records a later step acts on, read for what their reader will do. `routing.md`, `frame/plan.md` *Phases*, *Overlap with the release* and *Operational impact*, `frame/questions.md`, `gaps.md` and `changelog.md` say nothing the target contradicts. `changelog.md`'s count, "as `back=4`", is the value `.github/workflows/test.yml:287` holds. Its "14.5% in all" is G1's reading from `v0.44.0` to `v0.45.0`, not the column's `+15.0%` from `v0.43.0`, and it says which two steps it adds. `gaps.md` `## Not verified` names the person preparing the release for the job's own run on GitHub, as the *Verified by* cell gives it to Q2, so that open row is no finding. The broad gate's row names the orchestrator and labels the suite unverified, which is honest. Read. `pr.md`'s gap is finding 2.

What matched: the build's `seen red` and mutation claims, read as claims against the code. Each mutation `trail/phases/phase-1.md:26-36` lists breaks a line the named case asserts on, and the S4 case's guard, the run rows' `if since is not None:`, is the one guard whose removal widens a row to five cells while the code still runs. Read, not re-run. The round's own mutant of finding 1 is the one break it ran.

What matched: the new cases against their group. `agentic layout --pairs` names no pair in `tests/github/test_release_report.py` or in the text test. The S4 case adds `widths == {4}` and the header sentence alone, which `test_the_release_table_reads_two_trees_and_fails_nothing` does not hold, since its `rows_of(out)` reads rows of four cells only. The S5 case reads the older tree's `try`, which the last tag's exit 2 case does not reach. Executed and read.

A new failure path, counted under *Error paths*: an older tree that the current tree's readers refuse, such as a policy index a later `fold_check.py` cannot read, ends the step at exit 2 and turns the job red. The span of four releases makes such drift likelier than the last tag alone did. `frame/design.md` S5 decided that a tree that cannot be read is exit 2, as for the last tag's tree, so it is the frame's classification and no finding. Its failure direction is finding 2's to state.

A name that claims less than it now holds: the text test's file name, `test_the_release_table_reads_two_trees_and_fails_nothing.py`, still says two trees where the step reads three when it finds an older tag. Its module docstring was rewritten (`tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py:1-2`), and the checklist's `check:` line names the file. Only whoever next edits the file reads the name, so it is no finding.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The `release-report` job's own run on GitHub's runner, the step's `gh` calls with a token among it | `.github/workflows/test.yml:276-310` | the person preparing the release, by `gaps.md` `## Not verified` and `frame/questions.md` Q2 |
| The broad gate, which this round did not run (contract rule 2) | the whole tree | the orchestrator, once the rounds settle |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/github/test_release_report.py tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py tests/behaviour/test_every_shipped_agent_and_document_is_measured.py -q` in the clone at `f198602cb` | exit 0, 45 passed |
| `bash --noprofile --norc test_tmp_awk.sh <clone>`, which runs the awk program taken from `.github/workflows/test.yml` under `set -eo pipefail` over eight made lists and over `git tag --merged origin/main --list 'v*' --sort=-v:refname` of the main checkout | the tag 4 places after the last one, nothing for a list too short, a last tag absent, or an empty list; `v0.43.0` for `v0.45.1` on the real list; exit 0 for 200,000 tags |
| `git worktree add --detach` of `v0.45.1` and `v0.43.0` in the clone, then `python3 .github/scripts/release_report.py --against v0.45.1 --at <at> --older v0.43.0 --older-at <older>` | exit 0; a header of five cells whose last is `Change since v0.43.0`; the proofer's preload row `+5,313 (+15.0%)` and the framer's `+8,153 (+20.4%)` in the fifth column; the suite's and legs' rows `—` there |
| `.github/workflows/test.yml:287-289` patched in the clone to `back=1` and `'NR == 1 + back'`, then `bin/test tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py tests/test_workflows.py -q -p no:xdist`; the patch reverted after | exit 0, 17 passed: no case holds the pick (finding 1) |
| `bin/agentic pr-body --body <scratch>/body.md --base 5ab5cea6c agentory/threads/1796137069-growth-across-releases-shows-in-the-release-table` in the clone | exit 0; the body carries no failure direction, prompt budget or `## Removes` (finding 2) |
