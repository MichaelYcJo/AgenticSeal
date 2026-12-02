# Review round 1: 1796171341-every-workflow-command-is-escaped

```iadd
target: 56b8dd212 against origin/release/next
```

The round reviewed the branch `25c8efa25..56b8dd212` in a `git clone --no-local` of the worktree under the round's scratch directory, checked out at `56b8dd212`. This is the first round, so no earlier record carries a coordinate or a verdict, and every fact below was established at this target. `agentory/parity.json` is absent at the target (`ls` printed `No such file or directory`), so no original is compared. `agentory/config.json` holds no `File length` key, and `skills/code-review/scripts/chain_check.py --worktree` printed no notice at a line of `frame/design.md`.

## Findings

### 1. The class search the phase owes prints the new module's docstring line and exits 1, because `frame/keep-1.txt` does not hold that line

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt`, `.github/scripts/rules_notices.py:10`
evidence: executed, from the clone's top level at 56b8dd212, the search of `frame/design.md` Grounding G8 piped as the phase 1 Verified by cell gives it, `| LC_ALL=C sort | diff - agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt`, which printed `5d4` and the line `.github/scripts/rules_notices.py:on the pull request: ...` and exited 1; executed `git diff --stat c79bb9746 HEAD -- agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt .github/scripts/rules_notices.py`, which printed nothing
```

Why it matters: the phase 1 *Verified by* cell of `frame/plan.md` says the class search, diffed against `frame/keep-1.txt`, prints nothing and exits 0. The keep file is how a later reader tells a writer the work accounted for from a new raw writer. The inspector reruns the search, and so does the round after a merge of the base, which `frame/plan.md` *Overlap with the release* expects to bring #1769's lines into this search. Each of them reads every line of the diff as a writer that nobody accounted for. At the target the diff holds a line that is not a writer.

The claim and what the code does: `trail/phases/phase-1.md` says "The class search, piped as the cell gives it, printed nothing and exited 0 against the rewritten keep file." At `56b8dd212` the search prints `.github/scripts/rules_notices.py:on the pull request: ` followed by the notice form, from line 10 of the new module's docstring, and exits 1. Neither that docstring line nor the keep file changed after `c79bb9746`, so the search printed the line at every commit of the phase. The line is prose that names the notice the module prints, the kind *Prose that names a workflow command* of the kinds table under `frame/design.md` *Scope*, so the line stays and the keep file is what lacks it.

The search itself is the method that lists the class whole (contract rule 12), and it printed this one line beyond the keep file. The sentence of `trail/phases/phase-1.md` is a record no later step acts on, so the fix owes it nothing.

The fix inserts this line into `frame/keep-1.txt` after its line 4, the `.github/scripts/release_mark.py:refuses, ...` line, which is where `LC_ALL=C sort` places it:

```text
.github/scripts/rules_notices.py:on the pull request: `::notice file=<path>,line=<line>::not read: <heading>:
```

The same result comes from rewriting the keep file with the search's output, `git grep ... | LC_ALL=C sort > agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt`, run from the top level, after which `git diff` on the keep file shows this one line added and nothing removed.

```iadd
verdict: fixed 7b0d1ad11
answer: The proposal held against the tree: the one line the search printed is line 10 of the module docstring `.github/scripts/rules_notices.py`, prose naming the notice's form, so the keep file lacked it and the line stays. It is inserted after the keep file's line 4 (the fix touched `frame/keep-1.txt` and `trail/phases/phase-1.md`, both paths the `location:` names or the finding's record sentence). The phase record's sentence now says the search printed that one line and exited 1 against the keep file as `c79bb9746` wrote it, and printed nothing after the fix; its keep-file bullet names the line among the first kind. The command the finding's `evidence:` names, run again at `7b0d1ad11` from the top level as `git grep --no-color --no-line-number -P '::(error|warning|notice|debug|group|endgroup|add-mask|set-output|save-state|stop-commands|add-matcher|remove-matcher|echo)\b|"::\{' -- '*.py' '*.yml' '*.yaml' '*.sh' ':!tests' ':!agentory/threads/1796171341-every-workflow-command-is-escaped' | LC_ALL=C sort | diff - agentory/threads/1796171341-every-workflow-command-is-escaped/frame/keep-1.txt`, printed nothing and exited 0 (before the fix: `5d4` and that line, exit 1). The range read: `bin/agentic range agentory/threads/1796171341-every-workflow-command-is-escaped --from 56b8dd212 --out <scratch>/crafter-fix-1/range.txt` printed `56b8dd2124729d892a96283a849426f48b3e6b23..7b0d1ad112065dd17a8da3f7369ae4a60cce4df2`, `251 lines`, `printed hunks cut at it: 0`; read to its last line at 7b0d1ad11. It holds the keep file's one added line and the two phase-record sentences, and the records whole; no statement of `routing.md` or of a frame file that the range does not itself write is contradicted by HEAD. The part of that list a sample did not reach is writers built from parts with no `::` literal, as frame G8 states.
```

## Confirmations

What matched: *Scope* item 1 and S8. `lib/console.py:133` forms a workflow command from a kind, a message and an optional file and line, with the escape pairs in `BREAKS` at `lib/console.py:130`, and reads no environment variable. `annotate` forms its CI line through it at `lib/console.py:166`, passing `git_path(path)` where a path is given, as the replaced lines did. The diff of `tests/lib/test_console.py` adds `Test_workflow_command` and edits no existing case. The module docstring names the unit, the inline copy in `release_mark.py` and the reason for it (read). `bin/test` over the eight test files the phase changed passed with 242 cases (executed).

What matched: *Scope* item 2 and S1. `.github/scripts/issue_claims_check.py:267` forms the warning through the unit. Run on the real path with `GITHUB_ACTIONS=true` and the body `Fixes #12 and #13 at 100%0A::error::forged`, it printed one `::warning::` line quoting `100%250A::error::forged`, and exited 0 (executed).

What matched: *Scope* item 3 and S2. `.github/scripts/release_completeness_check.py:185` and `:263` form the label error and the head error through the unit, and `judge` and `judge_number` stay pure. The two new cases of `tests/github/test_release_completeness_check.py` pin `%250A` in each line (read, and green in the run above). The real-path run of the cell is the build's claim in `trail/phases/phase-1.md`, which this round did not repeat.

What matched: *Scope* item 4, S3, S4 and S9, with the crafter's account of a departure. The phase record claims the inline copy departs from *Scope* item 4, because `release_mark.py:408` returns the whole `::warning::<message>` line and the case of S9 compares whole lines. The departure is not one: the `left to the build` row of `frame/plan.md` *Alternatives considered* leaves "the name and shape of `release_mark.py`'s inline helper" to the build, both spellings prefix the same constant `::warning::`, so equal lines mean equal messages, and the message is escaped by H1's rule for a message as *Scope* item 4 asks. The helper's docstring names `lib/console.py#workflow_command` as the owner (read). With `TAG='v1%0A::x' REPO=o/r DRY_RUN=1` the mark printed `::warning::release mark skipped: 'v1%250A::x' is not a vX.Y.Z tag` and exited 0 (executed). The absent-module cases of `tests/github/test_release_mark.py` are unedited and green (executed).

What matched: *Scope* item 5, H2, S5 and S6. `.github/scripts/rules_notices.py:42` and `:43` take the fields from `rules.rule_files` and `rules.unread_lines`, the same readers `skills/settle/scripts/rules.py#unresolved` builds the printed `not read:` lines from, and print each through the unit and nothing else on stdout. The module takes the current directory as its root where `rules.py --check` took `optin.repo_root(cwd)`, and the step runs at the checkout's top level, so both name the same tree (read). The subject sits in a module of its own, as *Scope* item 5 places it; the step's call into it is wiring. The probe below shows that the S5 step case's assertion fails against the base step's `sed`, which printed only `file=docs/a,b.md,line=6`. That confirms the case's `seen red` claim, which the phase record itself rests on the command-count assertion alone.

What holds: the row of `gaps.md` `## Not verified` that names the proofer, on S6 where a module is absent. With `lib/console.py`, `lib/optin.py`, `skills/settle/scripts/fold_check.py` or `skills/settle/scripts/rules.py` absent, the module printed nothing on stdout, wrote `lib/sibling.py`'s sentence naming the absent file to stderr, and exited 2. With `lib/sibling.py` absent it printed nothing on stdout and exited 1 with a `ModuleNotFoundError` naming `sibling`, the same unguarded import `.github/scripts/issue_claims_check.py` makes. The step's `|| true` line exited 0 in each of the five (executed, the probe below).

What matched: *Scope* item 6 and S7. The refusal at `.github/workflows/hygiene.yml:113` holds no `$` and no backtick, names the base's version in words, and is followed by `exit 1`. The `version: $old -> $new` line before it stands, and `test_the_refusal_holds_no_value_the_step_reads` pins both (read).

What matched: `frame/design.md` *Removes*. The diff removes the `sed` and the `rules.py --check` call from the step, removes `$old` from the refusal, and removes the escape from `annotate`'s CI branch, each as its row states (read).

What matched: the label of the broad gate. The crafter reports one repository-wide `ruff` run outside contract rule 2. `gaps.md` keeps the broad gate `unverified` with the orchestrator as its answerer, so the label is honest. This round ran `uvx ruff check` and `uvx ruff format --check` over the thirteen `.py` files the range changes, and both passed (executed).

What matched: each new test against its group. `bin/agentic layout --pairs` names no pair among the new cases (executed). The new cases of `tests/github/test_rules_notices.py` and the two new step cases of `tests/behaviour/test_release_hygiene.py` stand where S5 and S6 name both files. Each new case in the other files holds an escape that no earlier case of its group held (read).

What matched: the records a later step acts on, read whole at the target. `routing.md`, the frame's sections, `frame/questions.md`, `gaps.md` `## Not verified`, `changelog.md` and `pr.md` agree with the code, apart from finding 1. `pr.md` answers the failure direction, the prompt budget, what the checks read and what the change removes, as `CONTRIBUTING.md` *What a change to a gate must carry* asks. The body `agentic pr-body` composes carries the Windows row of `gaps.md`, which answers the platform question. The *Overlap with the release* row orders #1769 first, and the orchestrator's row of *Judgments of the run* orders #1740 first in the plan of the item that merges out of the stated order, as `skills/implement/merge-order.md` places such a decision. The follow-up *Scope* item 8 gives the orchestrator exists as #1770, open (executed `gh issue view 1770`). One sentence of `changelog.md` says the `sed` ended the path at the first `:` or `,`. The `sed` ended it at `:` and the runner's property parse ended it at `,`. No reader of the release note acts otherwise on that difference, so it is no finding.

What matched: `docs/running/what-a-script-gates.md:99` still describes the step truly, since the module names the lines `agentic rules --check` names through the same readers. That agrees with `## Rule changes` writing `nothing` (read).

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate over `56b8dd212`: the full suite, the repository-wide lint and format check, on each leg of CI, the Windows leg where the new step cases are skipped among them | `gaps.md` `## Not verified`, rows 1 and 2 | the orchestrator, by the broad run (contract rule 2) |
| Whether GitHub's runner shows each escaped line as an annotation whose text is the original value | `gaps.md` `## Not verified`, row 3 | the orchestrator, at the pull request's first `hygiene` run |
| The release check's run on the real path, with a `feat: 100%0A` commit in a clone | `frame/plan.md` *Phases*, phase 1 | the build's claim in `trail/phases/phase-1.md`, carried and not repeated; the cases of S2 hold the line |

## Probes

| Command | Result |
|---|---|
| `bin/test` over `tests/lib/test_console.py`, `tests/github/test_issue_claims_check.py`, `tests/github/test_release_completeness_check.py`, `tests/github/test_release_mark.py`, `tests/github/test_rules_notices.py`, `tests/behaviour/test_the_mark_escapes_as_the_console_does.py`, `tests/behaviour/test_release_hygiene.py` and `tests/behaviour/test_the_release_check_watches_what_ships.py`, with `-q` | 242 passed, exit 0 |
| `test_tmp_round1_probe.py` under the scratch directory, `test_tmp_absent_modules`: copies of the clone with one module removed, the module run over a tree holding `docs/a,b.md` and `docs/c:d.md`, then the step's line under `bash -eo pipefail` | absent `lib/console.py`, `lib/optin.py`, `skills/settle/scripts/fold_check.py` or `skills/settle/scripts/rules.py`: stdout empty, the loader's sentence on stderr, exit 2; absent `lib/sibling.py`: stdout empty, `ModuleNotFoundError`, exit 1; the step exited 0 in all five |
| the same file, `test_tmp_s5_step_case_against_the_base_step`: the base `25c8efa25` step's `rules.py --check` and `sed` over the same two documents, with the S5 step case's assertion applied | the step exited 0 and printed one notice, `file=docs/a,b.md,line=6`, and nothing for `docs/c:d.md`; the assertion fails, so the case is red against the defect |
| the class search of G8 diffed against `frame/keep-1.txt`, from the clone's top level | printed `5d4` and the `rules_notices.py` docstring line, exit 1 (finding 1) |
| `GITHUB_ACTIONS=true python3 .github/scripts/issue_claims_check.py --body-file` with a body holding `100%0A::error::forged`; `TAG='v1%0A::x' REPO=o/r DRY_RUN=1 python3 .github/scripts/release_mark.py` | each printed one `::warning::` line with `%250A`, exit 0 |
| `uvx ruff check` and `uvx ruff format --check` over the thirteen changed `.py` files, through `xargs` | both exit 0 |
| `bin/agentic layout --pairs` | no pair names a case this range adds |
