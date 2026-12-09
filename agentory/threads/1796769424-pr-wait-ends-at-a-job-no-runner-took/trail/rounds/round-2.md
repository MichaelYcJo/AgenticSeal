# Review round 2: 1796769424-pr-wait-ends-at-a-job-no-runner-took

```iadd
target: 025ff6659, fixes 7bc43ca91..025ff6659
```

This is the verifying round after round 1's fix pass. It reviews the diff from `7bc43ca91` to `025ff6659`: the framer's fold `0bab451d9`, the fix `e77cbab80`, the rewrap `d1ec63029`, the corrections `62c2556ec` and the record commit `025ff6659`. Every fact below was read or run at `025ff6659` in the branch's worktree, which no other party worked in during the round. The probe ran under the round's scratch directory. No `agentory/parity.json` is declared, so no parity comparison applies. `agentory/config.json` declares no `File length` key, so no file-length judgment applies.

Carried from round 1 and not re-established here, since the fix diff does not touch them: where the series lives (`pr_wait.py#wait`), where H2's judgment lives (`skills/code-review/scripts/unstarted_job.py`), and that `pr_wait.py#main` and `pr_merge.py#main` turn an `Unanswered` into exit 2. The last one was opened again at `tests/skills/test_pr_wait.py:1029`, because finding 2 below stands on it. Round 1's verdicts on H2, the series, the row *No key* and the row *The root cannot be named* are not carried as verdicts. This round did not re-judge them, because the fix diff changes none of their code.

## Findings

### 1. The template points to "the next paragraph" for the refusal of a value past the conversion limit, and the next paragraph does not say it

```iadd
severity: should
kind: unforeseen defect
location: `templates/setup/config.md:846`
evidence: read `templates/setup/config.md:844-846`, `templates/setup/config.md:852`, `templates/setup/config.md:871-876`; executed `git grep -n -F "next paragraph" -- templates/setup/config.md`
regression: round-1#3
```

Why it matters: the fix of round 1's finding 3 changed the *Rerun wait* section of `templates/setup/config.md` in `e77cbab80`, and `d1ec63029` only rewrapped it. The new sentence at `templates/setup/config.md:844-846` says that a value past Python's conversion limit "will not read, as the next paragraph says". The next paragraph, at `:852`, is **What the wait does with it.**, which says nothing about a refusal. The refusal is in the paragraph after that, **A key that will not read is refused.**, at `:871`. The pointer was already wrong at `e77cbab80`, so the fix pass introduced it. H1 in `frame/design.md` and the plan's `chosen` row, which opens "A value of H1's digits that Python's conversion to an integer refuses", say that such a value is a key that will not read. The fix stated that in the template, but it pointed to the wrong paragraph. This section is shipped. The person who writes a repository's `config.json` reads it, and so does `skills/config/SKILL.md` when it sends a reader to the section. Following the pointer, that reader finds no statement of the refusal. The search printed `:846` and also `:37` and `:40`, two older sentences of another section that the fix diff does not touch. A search on these words is a sample: a pointer worded differently is not in it.

```markdown
Its value is a JSON string of one or more of the digits `0` to `9` and no
other character, naming a whole number of seconds of 1 or more, as `"300"`
does. No number is its upper bound: a value of so many digits that Python
will not convert it to an integer, a limit the interpreter sets and which
counts leading zeros, will not read, as the paragraph *A key that will not
read is refused* below says. Write more seconds than the repository's rerun
takes to start after the run ends. The key declares that the repository
reruns, so an absent key, an empty value, no `config.json` and no records
root declare nothing, and the wait then holds nothing and reads no job.
```

The snippet replaces `templates/setup/config.md:842-850` whole. It keeps the two facts `tests/text/test_the_settings_have_a_front_door.py` pins from this paragraph, "No number is its upper bound" and "an absent key, an empty value, no `config.json` and no records root declare nothing". That test joins whitespace before it compares, so the rewrap does not break the pins. No line is longer than 80 columns.

```iadd
verdict: fixed c014bdd1d
answer: `templates/setup/config.md` *Rerun wait* now says a value past the conversion limit "will not read, as the paragraph *A key that will not read is refused* below says", the paragraph the record names, using the record's text. The two pinned facts of `tests/text/test_the_settings_have_a_front_door.py` ("No number is its upper bound" and "an absent key, an empty value, no `config.json` and no records root declare nothing") stay in the paragraph, and `bin/test tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_docs_line_wrap.py` passed. No new pin is added, so none is shown red. `git grep -n -F "next paragraph" -- templates/setup/config.md` now prints only `:37` and `:40`, two sentences of another section this pass does not touch, whose pointers were not in the finding.
```

### 2. The new `rerun_seconds` case for a value past the conversion limit covers nothing its group does not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_pr_wait.py:904-926`
evidence: read `tests/skills/test_pr_wait.py:882-902`, `tests/skills/test_pr_wait.py:1029-1046`, `tests/lib/test_rerun_wait.py:79-92`, `skills/code-review/scripts/pr_wait.py:368-377`; executed `bin/agentic layout --pairs`
regression: round-1#3
```

Why it matters: `e77cbab80` adds `Test_rerun_seconds.test_refuses_a_value_past_the_conversion_limit_without_a_traceback` as part of the fix of round 1's finding 3. `pr_wait.py#rerun_seconds` (`:368-377`) does not look at the value. It calls `rerun_wait.declared`, and turns any refusal into `Unanswered`. Three existing cases already hold every link of the chain this case runs:
- `tests/lib/test_rerun_wait.py#Test_declared.test_refuses_a_value_past_the_conversion_limit_and_never_raises`, at `:79-92`, holds that `declared` answers a refusal and raises no `ValueError` for both a value of significant digits and a value of leading zeros.
- `Test_rerun_seconds.test_refuses_a_key_that_will_not_read`, at `tests/skills/test_pr_wait.py:882-902`, uses the same set-up (a git repository, a marked root and `config.json`). It holds that each refusal of `declared` becomes `Unanswered`, naming the key.
- `Test_main.test_refuses_a_key_that_will_not_read_before_the_pull_request_is_read`, at `:1029-1046`, holds the exit 2 and the line.

A mutant of `rerun_seconds` that this case would fail on also fails the parametrised case at `:894`. The mutant that matters for finding 3 lets the `ValueError` out of `declared`, and it fails the `Test_declared` case. In round 1, the prose under `## Confirmations` already noted that the parametrised case at `:894` repeats seven values of `Test_declared`. This case adds an eighth. `agentic layout --pairs` names no pair for it, because it covers `rerun_seconds` from that function's own class. The frame's plan row placing the key's grammar in `lib/rerun_wait.py` puts this fact in `Test_declared`. The fix added a copy of it one level up, and each later edit of the refusal or of the interpreter-limit handling pays for that copy. The acceptance row *A value past the reader's limit* stays held without the case, by the three cases named above.

```python
# tests/skills/test_pr_wait.py, Test_rerun_seconds: delete the case
#     @pytest.mark.skipif(
#         not hasattr(sys, "set_int_max_str_digits"),
#         reason="this interpreter sets no limit on a string of digits",
#     )
#     def test_refuses_a_value_past_the_conversion_limit_without_a_traceback(
#         self, tmp_path, monkeypatch
#     ):
#         ...
# and nothing in its place. `import sys` stays: the stub `gh` at :184-195
# uses it.
```

The close owes one more change. Round 1's close of finding 3, in `trail/rounds/round-1.md`, names this case as the holder "through `rerun_seconds`". That record is history, and the fix pass does not rewrite it. The new close's `answer:` names the three cases above in its place.

```iadd
verdict: fixed c014bdd1d
answer: Deleted `Test_rerun_seconds.test_refuses_a_value_past_the_conversion_limit_without_a_traceback` from `tests/skills/test_pr_wait.py`. `import sys` stays, since `sys` is used elsewhere in the file (`grep -c "sys\." tests/skills/test_pr_wait.py` printed 12). The acceptance row *A value past the reader's limit* stays held by `Test_declared.test_refuses_a_value_past_the_conversion_limit_and_never_raises` (`tests/lib/test_rerun_wait.py`), by `Test_rerun_seconds.test_refuses_a_key_that_will_not_read` and by `Test_main.test_refuses_a_key_that_will_not_read_before_the_pull_request_is_read`, which are the three cases the finding names and which round 1's close of finding 3 did not name for it. A deletion adds no behaviour, so no mutation run applies. `bin/test tests/skills/test_pr_wait.py` with the two text files gave 154 passed, ruff check and format are clean, and `agentic layout --check tests` reports 0 refused.
```

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `frame/design.md` `## Rule changes` now holds two operations for the `agentic pr-merge` row of `docs/running/what-a-script-gates.md` *The checks*, and the Grounding row at `frame/design.md:10` names both rows. Each of the four `from` values appears exactly once under `docs/`, as `git grep -c -F` printed for each, so the settle finds each value where it stands. The merge row's new `to`, "that key read through `lib/config.py` before the first read of the pull request", matches the code. `pr_merge.py:349` calls `WAIT.rerun_seconds()`, which reads the key through `rerun_wait.declared` and `config.declared_value`, before `reads` makes its first call of `gh`. Executed, and read. The count in `gaps.md` `## Not done` is gone, as the close says.

```iadd
confirms: round-1#2
```
What holds: the *Failure direction* bullet of `frame/plan.md` *Operational impact* now says that, under a declared key, the wait answers differently only where a read of a job fails, at exit 2. It also says that a key that will not read stops the wait and the merge at exit 2, and that a git that cannot name the root turns the hold off. The code matches each of these, by round 1's coordinates `pr_wait.py:412`, `pr_wait.py:251` and `lib/optin.py#repo_root`, which the fix diff does not change. Read.

```iadd
confirms: round-1#3
```
What holds: `lib/rerun_wait.py:63-71` converts a value of the grammar with `int`, and takes a `ValueError` as the grammar's refusal. For a string of ASCII digits, `int` raises `ValueError` only at the interpreter's limit, so the handler catches nothing else. The probe ran round 1's evidence line again, at the interpreter's default limit of 4300, with `"Rerun wait": "0" * 5000 + "1"`. `declared` answered the refusal, and both `pr_wait.py 12` and `pr_merge.py 12`, run as processes, exited 2 with a `could not read: \`Rerun wait\` is '000...` line and no traceback. Executed. The fold's H1, its acceptance row *A value past the reader's limit*, and the plan's `chosen` and `rejected` rows on the bound are each kept. No number is named as the bound in the code or the template; the constant `LIMIT` exists only in the tests. The build counts leading zeros toward the limit, which the `left to the build` row allows. The `seen red` claims for the two `Test_declared` cases are settled by reading: at `0bab451d9`, `int("1" * 701)` and `int("0" * 1000 + "1")` raise under a limit of 700, so both cases fail there. `test_accepts_a_value_at_the_conversion_limit` holds the boundary, 700 digits at a limit of 700, and passes at both commits, as the close says. The fix adds a handler and replaces no mechanism, it is no race, and the finding holds no `recurs:` line. So the one list `skills/implement/fix-pass.md` asks of this close is the mutation run, and its `answer:` reports no surviving mutant. Read. The function docstring of `declared`, at `lib/rerun_wait.py:50-56`, lists the refusals and does not name a value past the limit. The module docstring at `:10-21` names it, and no party reads the function's list at a step. Findings 1 and 2 are defects in units this fix added, so they carry `regression: round-1#3` beside this confirmation.

```iadd
confirms: round-1#4
```
What holds: `e77cbab80` deletes `Test_reads.test_answers_exit_2_and_merges_nothing_through_main` from `tests/skills/test_pr_merge.py`. The refusal for `agentic pr-merge` stays held by `Test_reads.test_refuses_a_key_that_will_not_read_before_any_call_is_made` at `:707` together with `Test_main`. Read, and executed through the narrow run below.

What matched: `62c2556ec`. The changelog clause names no default limit of Python ("a limit the interpreter sets, leading zeros counted"), and the docstring of the `rerun_seconds` case names 700, the limit it sets. The crafter ran no second read of the range after `62c2556ec`. This round read that commit's diff whole: it touches `changelog.md` and one docstring, and each statement holds at the target. Read.

What matched: G16 of `frame/design.md`. The worktree's `.venv/bin/python` answered 4300 for `sys.get_int_max_str_digits()`, and the probe's refusal of a value of 5000 leading zeros shows that leading zeros count toward the limit. Executed.

What matched: the records a later step acts on, as the fix diff changes them. These are the `## Rule changes` operations and the Grounding row of `frame/design.md`, H1, the row *A value past the reader's limit*, the new rows of `frame/plan.md` *Alternatives considered* and its *Failure direction* bullet, `changelog.md`'s second item, and `gaps.md`. Each sentence that says what the work does holds at `025ff6659`, apart from the template sentence of finding 1, which is a shipped text and not a record. The rows of `gaps.md` `## Not verified` are unchanged. They still name a person through Q1, and the orchestrator for the second promise and for the broad run. The label of the suite there is honest: the crafter ran the narrow set and labelled the broad run as the orchestrator's. Read.

What matched: `tests/lib/test_rerun_wait.py#Test_declared.test_accepts_a_value_at_the_conversion_limit` and `test_refuses_a_value_past_the_conversion_limit_and_never_raises` were read against their group. The first holds the boundary and the second holds the refusal, each with a value no other case of `Test_declared` uses. `agentic layout --pairs` names no pair for either. The helper `limited` in that file and the inline set-and-restore in the `rerun_seconds` case of finding 2 do the same thing. Deleting that case leaves `limited` as the only copy.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The hold and the answer from a rerun on the real path, a pull request whose HEAD holds a job GitHub cancelled for want of a runner, in a repository that reruns it | `frame/questions.md` Q1; `gaps.md:7` | a person, who answers Q1 |
| Today's answer on the real path, `bin/agentic pr-wait <N>` on this work item's own pull request in this repository, which declares no key | `gaps.md:8` | the orchestrator, once the pull request opens |
| The suite, the repository-wide lint and the format check; this round ran only the modules the fix diff touches | `gaps.md:9` | the orchestrator, by `agentic gate` |
| Round 1's question whether a check of a GitHub App, whose `link` is on another host but whose path ends `/actions/runs/<digits>/job/<digits>`, can reach the `cancel` bucket. The fix diff does not touch `unstarted_job.py`, and no fold answered it | `skills/code-review/scripts/unstarted_job.py:44` | the orchestrator, which decides whether H2 should also name the host |

Findings 1 and 2 are open, and each is a small fix-pass edit: one rewrapped template paragraph, and one deleted case. After a verifying round reads the fixes, the orchestrator's runs on the real path come next, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_rerun_wait.py tests/skills/test_pr_wait.py tests/skills/test_pr_merge.py tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_docs_line_wrap.py -q -p no:xdist`, in the worktree at `025ff6659` | `221 passed in 33.69s` |
| `.venv/bin/python -m pytest -q -s -p no:xdist -p no:cacheprovider test_tmp_rerun_probe.py`, a probe under the round's scratch directory. It writes `"Rerun wait": "0" * 5000 + "1"` into a marked root of a committed git repository, calls `lib/rerun_wait.py#declared` on it, and runs `pr_wait.py 12` and `pr_merge.py 12` as processes in that repository | the limit read 4300. `declared` answered the refusal `` `Rerun wait` is '000... ``. `pr_wait.py` exited 2 and `pr_merge.py` exited 2, each printing `could not read: \`Rerun wait\` is '000...`, with no traceback on stderr |
| `bin/agentic layout --pairs`, in the worktree | 217 lines, and none names a case of `Test_rerun_seconds` or `tests/lib/test_rerun_wait.py` |
