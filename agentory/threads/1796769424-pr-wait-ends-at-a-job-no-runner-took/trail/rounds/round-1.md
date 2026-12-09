# Review round 1: 1796769424-pr-wait-ends-at-a-job-no-runner-took

```iadd
target: 7bc43ca91 against origin/release/next
```

This round reviews the whole branch, from `6b7947e95`, where it was cut from the release branch, to `7bc43ca91`. It is the first round, so no earlier round's coordinate or verdict is carried. Every fact below was read or run at `7bc43ca91` in a `git clone --no-local` of the worktree, and the clone was checked out at that commit. No `agentory/parity.json` is declared, so no parity comparison applies. `agentory/config.json` declares no `File length` key, so no file-length judgment applies.

The fold at `7bc43ca91` left two paragraphs of `trail/phases/phase-1.md` *What this phase found* describing the frame as it stood before the fold: "Departure from the frame" and "The read of the range". A phase record's account of the build is a record no later step acts on, so the round reads those paragraphs as history and opens no finding on them. The second row of `frame/plan.md` *Judgments of the run* records a decision as of its date, and the fold it asked for stands in the row *No key* of `frame/design.md` *User scenarios & acceptance* and in the rows of `frame/plan.md` *Alternatives considered* that open "Find the records root" and "Where git does not name the repository's root".

## Findings

### 1. The frame's rule changes leave the `agentic pr-merge` row of the policy document stating none of the new key's read or refusal

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took/frame/design.md:88`, `agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took/frame/design.md:10`
evidence: read `docs/running/what-a-script-gates.md:112`, `skills/code-review/scripts/pr_merge.py:349`, `skills/code-review/scripts/pr_wait.py:368`; executed `git grep -n -F 'the checks through `pr_wait.py#wait`' -- docs`, `git grep -n -F 'pr_merge.py' -- agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took/frame/design.md`
```

Why it matters: the settle writes `docs/running/what-a-script-gates.md` *The checks* from the operations of `## Rule changes`, and these operations change only the row of `agentic pr-wait`. The build also changed what `agentic pr-merge` reads and when it exits 2. `pr_merge.py:349` reads `Rerun wait` through `pr_wait.py#rerun_seconds` before its first read of the pull request. A key or a `config.json` that will not read then raises `Unanswered`, which is exit 2. The row of `agentic pr-merge` at `docs/running/what-a-script-gates.md:112` names "the checks through `pr_wait.py#wait`" as its read of the checks. Its failure cell names exit 2 only for "a `gh` or `git` call that fails, a value `gh` does not name and a base git cannot resolve". After the settle, a reader of that row looking for why the merge stopped at exit 2 finds no key named. The Grounding row at `frame/design.md:10` says that the work adds reads, so `## Rule changes` changes the row of `agentic pr-wait`. It names no other row, which is where the omission starts. The first command listed `docs/running/what-a-script-gates.md:112` alone, so the row stands in one place under `docs/`. The second command lists `frame/design.md:17` (G2) and `frame/design.md:41` (*Scope* item 4), and neither of them names the policy row. The search covers two spellings and is a sample: a sentence that states the merge's reads in other words is not in it. `gaps.md:14` counts "the two operations" of `## Rule changes`. That line is no record a later step acts on, but the fix makes its count false, so the fix pass owes it too (contract rule 19).

```markdown
| `docs/running/what-a-script-gates.md` *The checks* | The row of `agentic pr-wait` states what the command reads and what it does with what it did not read, and the row of `agentic pr-merge` states the same of the merge. The work adds reads to both, so `## Rule changes` changes both rows. |

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the checks through `pr_wait.py#wait`; the `status` of GitHub's compare of the base with HEAD
  to: the checks through `pr_wait.py#wait`, with the seconds `Rerun wait` declares read through `pr_wait.py#rerun_seconds` before the first read of the pull request; the `status` of GitHub's compare of the base with HEAD
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a `gh` or `git` call that fails, a value `gh` does not name and a base git cannot resolve are exit 2, never a merge
  to: a `gh` or `git` call that fails, a value `gh` does not name, a base git cannot resolve, and a `Rerun wait` or a `config.json` that will not read are exit 2, never a merge
```

```iadd
verdict: fixed 0bab451d9
answer: Closed by the framer's fold 0bab451d9, which adds the two operations for the `agentic pr-merge` row of `docs/running/what-a-script-gates.md` to `frame/design.md` `## Rule changes` and states the row in the Grounding table (the fold touches `design.md:10` and `design.md:88`). The fix pass changed no frame file. It corrected the sentence the finding named in `gaps.md`, which counted "the two operations", to name the operations without a count, in `e77cbab80`. The evidence command `git grep -n -F 'the checks through `pr_wait.py#wait`' -- docs` still prints `docs/running/what-a-script-gates.md:112`, the row the settle writes from the new operations, so it stands as it is until the settle.
```

### 2. `frame/plan.md` *Operational impact* says the declared key never makes the wait answer differently, and a failed read of a job does

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took/frame/plan.md:59`
evidence: read `skills/code-review/scripts/pr_wait.py:355`, `skills/code-review/scripts/pr_wait.py:412`, `skills/code-review/scripts/pr_wait.py:251`, `skills/code-review/scripts/unstarted_job.py:71`; executed `bin/test tests/skills/test_pr_wait.py -q` (the cases `test_refuses_a_job_gh_prints_no_object_for` and `test_refuses_a_job_gh_cannot_ask_for_naming_what_gh_said` pass); `git grep -n -F -e "never differently" -e "gets the wait it ha" -- .`
```

Why it matters: the claim is "Where the key is declared, the change makes the wait answer later and never differently". The target makes the wait answer differently. With the key declared, each deciding read that holds a cancelled check whose `link` names a job calls `gh api repos/{owner}/{repo}/actions/jobs/<id>` through `pr_wait.py#_unstarted` (`pr_wait.py:412`, `pr_wait.py:355`), and `_answer` raises `Unanswered` where that call exits non-zero or prints no JSON object (`pr_wait.py:251`). So a read of a job that fails, a transient 5xx or a 404 among them, ends the wait at exit 2 where the same pull request ended at exit 1 before the key. The frame's own row *The job cannot be read* asks for that exit 2, so the code is right and the sentence is wrong. `agentic pr-body` copies *Operational impact* into the pull request body, where a person weighs the failure direction by this sentence. The inspector withholds the inspection on a frame sentence that says what the work does and that HEAD contradicts. The search on the fact's words found this sentence and `changelog.md:4` ("A repository that declares no `Rerun wait` gets the wait it had"). The changelog line holds for a repository with no key, since no job is read there, so the fix leaves it. The search is a sample: a sentence that states the same fact in other words is not in it.

```markdown
- **Failure direction.** Where the key is declared, the change makes the wait answer later, and differently only where a read of a job fails: a hold that no rerun follows ends at the exit 1 it gives today, S seconds on, and a `gh api` call for a job that exits non-zero or prints no JSON object ends the wait at exit 2, as every other failed call of `gh` does (`frame/design.md` *User scenarios & acceptance*, the row *The job cannot be read*). That is the cheaper mistake, because the other one is today's, a wait that ends while the repository's rerun is on its way. A key that will not read stops each wait and each merge of that repository at exit 2 until a person corrects it, as the config's other keys do. A git that does not name the repository's root turns a declared hold off with no line saying so, and the wait then gives today's answer (`frame/design.md` *User scenarios & acceptance*, the row *The root cannot be named*).
```

```iadd
verdict: fixed 0bab451d9
answer: Closed by the framer's fold 0bab451d9, which rewrites the *Failure direction* bullet of `frame/plan.md` *Operational impact* to say that the wait answers differently where a read of a job fails, at exit 2 (the fold touches `plan.md:59`). The fix pass changed no frame file. The evidence command `git grep -n -F -e "never differently" -e "gets the wait it ha" -- .` still prints `changelog.md:4`, which holds for a repository with no key, where no job is read, `frame/plan.md:62`, which says a repository that writes no key gets today's wait, true as it stands, and `frame/plan.md:77`, the orchestrator's row quoting the finding. The changelog names the exit 2 of a failed read of a job in its second item.
```

### 3. A `Rerun wait` of H1's grammar with more than 4300 digits ends both commands in a traceback at exit 1

```iadd
severity: should
kind: handover mismatch
location: `lib/rerun_wait.py:59`
evidence: executed `.venv/bin/python -m pytest -q -s -p no:xdist -p no:cacheprovider test_tmp_rerun_probe.py` (see `## Probes`)
```

Why it matters: H1 states that the value is "a JSON string of one or more of the digits `0` to `9` and no other character, naming a whole number of seconds of 1 or more", and that "It has no upper bound". The case `("007", 7)` in `tests/lib/test_rerun_wait.py#Test_declared` shows that leading zeros are part of the grammar. `rerun_wait.py:59` converts the value with `int(value)`. Python refuses to convert a string of more than 4300 digits to an integer by default (3.11 and later, and the security releases 3.10.7, 3.9.14 and 3.8.14). The probe wrote `"0" * 5000 + "1"`, a value of the grammar that names 1 second. `declared` raised `ValueError: Exceeds the limit (4300 digits)`, and `agentic pr-wait 12` run as a process exited 1 with a traceback on stderr. Exit 1 is the wait's "a check failed or was cancelled", and for `agentic pr-merge` exit 1 is "a read did not hold", so the exit code tells the orchestrator something false about the pull request. Nobody writes such a value on purpose, so the cost is low. But the handover is a stated grammar, and the code does not keep it.

The snippet keeps every value whose number has 4300 significant digits or fewer, leading zeros included. A number of more significant digits cannot be converted without changing the interpreter's limit for the whole process, so the snippet refuses it at exit 2 in place of a traceback. That refusal contradicts "It has no upper bound", so the same fix owes that sentence in H1 (`frame/design.md:85`, which a fold changes), in `templates/setup/config.md:844` and in the docstring at `lib/rerun_wait.py:12`. Each of those would then state the bound. The orchestrator can choose to keep H1 as it stands and accept the traceback as a case nobody meets. Either way, the choice belongs in the frame and not in the code alone.

```python
# Past this many significant digits `int` refuses the string by default
# (`sys.get_int_max_str_digits`), and no wait lasts that many seconds.
MOST_DIGITS = 4300


def declared(home):
    # ... the docstring as it stands, its "no upper bound" sentence amended
    value, refusal = config.declared_value(home, KEY)
    if refusal is not None:
        return None, refusal
    if not value:
        return None, None
    digits = value.lstrip("0") if GRAMMAR.fullmatch(value) else ""
    if not digits or len(digits) > MOST_DIGITS:
        return None, WILL_NOT_READ.format(key=KEY, said=repr(value))
    return int(digits), None
```

The snippet's precondition: `value` is a `str`, which `config.declared_value` guarantees for a value it does not refuse. The refusal for a value past the bound prints `repr(value)` whole, as the refusal of every other value does. A case for it belongs in `tests/lib/test_rerun_wait.py#Test_declared`, with one value of leading zeros that reads as its number and one value past the bound that is refused.

```iadd
verdict: fixed e77cbab80
answer: `lib/rerun_wait.py#declared` converts a value that matches `[0-9]+` whole with `int` and takes a `ValueError` as a value that will not read, so its refusal line is the one of every other bad value and `pr_wait.py#rerun_seconds` raises `Unanswered`, exit 2 for `agentic pr-wait` and `agentic pr-merge`, with no traceback. No number is hard-coded: the bound is whatever limit the interpreter holds, leading zeros counted, as the fold's H1 and row *A value past the reader's limit* say. The class of the unit's entries, read from `declared` at HEAD: no root, no file, no key and an empty value answer (None, None), held by `Test_declared.test_accepts_nothing_declared_where_no_root_file_key_or_value_is`; a refused config, a doubled key and a non-string answer `config`'s refusal, held by the cases of the same class; a value outside the grammar answers the grammar's refusal, held by `test_refuses_a_value_outside_the_grammar_naming_the_key`; a value of the grammar that converts answers its seconds, held by `test_accepts_a_string_of_digits_naming_one_second_or_more` and `test_accepts_a_value_at_the_conversion_limit`; a value past the limit, by significant digits or by leading zeros, is refused, held by `test_refuses_a_value_past_the_conversion_limit_and_never_raises` and, through `rerun_seconds`, by `Test_rerun_seconds.test_refuses_a_value_past_the_conversion_limit_without_a_traceback`. The cases set the interpreter's limit to 700 digits and put it back, and are skipped on an interpreter with no such limit. Shown red as contract rule 22 states, with `lib/rerun_wait.py` and `templates/setup/config.md` restored from `0bab451d9` in the worktree with a scratch index: the two cases of `Test_declared` and the case of `Test_rerun_seconds` failed with `ValueError: Exceeds the limit (700 digits)`, and the pinned fact in `tests/text/test_the_settings_have_a_front_door.py` failed on `No number is its upper bound`. `test_accepts_a_value_at_the_conversion_limit` passes at the old code too, since a value `int` converts always read, and so pins what stays. A mutation run of `lib/rerun_wait.py` (`except ValueError` to `except KeyError`; the `seconds < 1` test removed) gave 2 mutants, 2 red, 0 survived. The statements the fold made false are corrected: `gaps.md`, the `templates/setup/config.md` sentence and its paragraph on a key that will not read, the docstring of `lib/rerun_wait.py`, the pinned fact string and the docstring of `tests/lib/test_rerun_wait.py`. `changelog.md` names the new refusal in its second item, my judgment since the exit 2 is a new behaviour a user sees. Sentences of `trail/phases/phase-1.md` that the fold made false of HEAD stay as they read, as the fix pass states: its paragraph "Departure from the frame: a wait with no key makes one more `git` call than today", whose row *No key* the fold at `7bc43ca91` rewrote, and its paragraph on a git that cannot say where the root is, which the fold made a row of the frame. The narrow set for the pass: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_agentic.py tests/skills/test_pr_wait.py tests/skills/test_pr_merge.py tests/skills/test_unstarted_job.py -q` gave one failure, `test_docs_line_wrap.py` on two lines of `templates/setup/config.md` over 88 columns, repaired in `d1ec63029`, and then the files `test_docs_line_wrap.py` and `test_the_settings_have_a_front_door.py` passed; the remaining files of the set passed in that run (3312 passed). The Linux and Windows legs, and the broad gate, are the orchestrator's and stay `unverified` in `gaps.md`. The account of the read of the range: `agentic range agentory/threads/1796769424-pr-wait-ends-at-a-job-no-runner-took --from 7bc43ca91 --out <scratch>/range.txt --fix-pass`, run at `d1ec63029`, wrote 587 lines, and the crafter read lines 1 to 587 in two reads with the Read tool, to its last line; the file names `routing.md`, `frame/design.md`, `frame/plan.md` and `frame/questions.md` as not printed whole, and each was read by its hunks in the range. That read found two statements of the pass's own to correct, a case's docstring that named 640 digits where it sets 700 and a changelog clause that named Python's default of 4300, both repaired in `62c2556ec`. After `62c2556ec` the crafter ran no second range. The statement of `frame/design.md` G16 that the worktree's interpreter answered 4300 is a dated fact and stands. Left unsearched: no `git grep` of the sample was run beyond `git grep -n "no upper bound\|upper bound"` over `templates skills lib tests`, which printed only the lines changed here; a sentence stating the bound in other words is not in it.
```

### 4. The new `agentic pr-merge` case through `main` covers nothing its group does not already cover

```iadd
severity: should
kind: unforeseen defect
location: `tests/skills/test_pr_merge.py:719`
evidence: read `tests/skills/test_pr_merge.py:707`, `tests/skills/test_pr_merge.py:862`, `skills/code-review/scripts/pr_merge.py:435`; executed `bin/agentic layout --pairs`
```

Why it matters: `test_answers_exit_2_and_merges_nothing_through_main` stands in `Test_reads` and runs `MERGE.main(["12"])` with `Rerun wait` set to `"0"`. It asserts exit 2, the refusal's opening words and no call of `gh`. Each of those is already held. `test_refuses_a_key_that_will_not_read_before_any_call_is_made` at `test_pr_merge.py:707` holds that `reads` raises `Unanswered` naming the key before any call of `gh`. `Test_main.test_refuses_where_gh_fails_and_merges_nothing` at `test_pr_merge.py:862` holds that `main` (`pr_merge.py:435`) turns an `Unanswered` from `reads` into exit 2 and prints its line. The value `"0"` adds no path: `lib/rerun_wait.py#declared` refuses it, and `tests/lib/test_rerun_wait.py#Test_declared` and `tests/skills/test_pr_wait.py#Test_rerun_seconds` both hold that refusal. `agentic layout --pairs` names no pair for this case, because it calls `main` from a class named for `reads`. A copy of a covered case is a cost each later edit of `main` or of the key's refusal pays.

```python
# tests/skills/test_pr_merge.py, Test_reads: delete the case
#     def test_answers_exit_2_and_merges_nothing_through_main(self, tmp_path, monkeypatch, capsys):
#         ...
# and nothing in its place; the acceptance row *A key that will not read*, for
# `agentic pr-merge`, stays held by
# `Test_reads.test_refuses_a_key_that_will_not_read_before_any_call_is_made`
# together with `Test_main.test_refuses_where_gh_fails_and_merges_nothing`.
```

```iadd
verdict: fixed e77cbab80
answer: Deleted `tests/skills/test_pr_merge.py` `Test_reads.test_answers_exit_2_and_merges_nothing_through_main`, as the finding asks, since `test_refuses_a_key_that_will_not_read_before_any_call_is_made` and `Test_main.test_refuses_where_gh_fails_and_merges_nothing` hold what it checked. `agentic layout --check` over `tests` still passes with no refusal after the deletion.
```

## Confirmations

What matched: H2 word for word. `pr_wait.py:389` adds `link` to the fields of every read of `gh pr checks` only where `Rerun wait` is declared. `unstarted_job.py:44` reads a job only for a link whose path, by `fullmatch` after `urlsplit`, ends `/actions/runs/<digits>/job/<digits>`. `unstarted_job.py:71` builds the one call `gh api repos/{owner}/{repo}/actions/jobs/<id>`. `took_no_runner` reads `conclusion`, `steps` and `runner_id` alone, and takes `runner_id` as the JSON integer 0, not `False` and not `0.0`. Read, and executed through the narrow run below.

What matched: H1, apart from finding 3. `rerun_wait.py:34` holds the grammar as `[0-9]+` by `fullmatch`. `declared` answers `(None, None)` for no root, no file, no key and an empty value, and answers the refusal of `lib/config.py#declared_value` for a key written twice, a value that is no string and a file that will not read. Read, and executed through `tests/lib/test_rerun_wait.py`.

What matched: the series of *User scenarios & acceptance*. In `pr_wait.py#wait`, `series` is set at the first deciding read that holds a check whose job no runner took. It is cleared at each poll that reaches no deciding read or whose deciding read holds none, and the wait decides once `clock() - series >= rerun`. The claim in `trail/phases/phase-1.md` that a run not completed, a pending check and a deciding read with no held check each clear the series holds at `pr_wait.py:405-418`. Read.

What matched: the row *No key*, in its folded wording. With `rerun` None the fields stay `name,workflow,event,bucket` and `_unstarted` is not called. `optin.home` adds `git rev-parse --show-toplevel`, and `git rev-parse --git-common-dir` only where `<root>/.git` is no directory (`lib/optin.py#git_common_dir`). `main` reads the key after `head()` and before `wait`. Read, and executed through `test_accepts_a_wait_with_no_key_and_asks_what_it_asked_before`.

What matched: the row *The root cannot be named*. `lib/optin.py#repo_root` answers "" for a `gitcmd.Failed`, so `rerun_seconds` answers None and the wait holds nothing. The build claims the case `Test_rerun_seconds.test_accepts_no_key_where_git_cannot_say_where_the_root_is` was shown red only by a mutant that survived. This round settled whether the case can fail with a probe in the clone. With `rerun_seconds` changed to read the root through `optin.toplevel`, which raises, the case failed. Executed; see `## Probes`.

What matched: the row *The merge*, and the `left to the build` row on how the seconds reach the wait. `pr_merge.py:349` reads the seconds before read 1, and `_checks` passes them to `WAIT.wait`. Read, and executed through `tests/skills/test_pr_merge.py`.

What matched: the row *Started again, or two at once*. The diff adds no file the wait writes. `series` is a local of `wait`. Read.

What matched: the row *An older build*, G12. `lib/config.py` at `6b7947e95` answers the key it is asked for and refuses no key it does not know. Executed `git show 6b7947e95:lib/config.py`, read.

What matched: *Scope* items 2 and 3 place the key's grammar in `lib/rerun_wait.py` and the judgment of a job in `skills/code-review/scripts/unstarted_job.py`, and the diff put that logic there. `pr_wait.py#rerun_seconds` resolves the root, calls `rerun_wait.declared` and turns its refusal into `Unanswered`. `pr_wait.py#_unstarted` hands `unstarted_job.unstarted` the call of `gh`. Both are wiring, and no subject's logic stands in `pr_wait.py` outside the series, which the `chosen` row places there. Read.

What matched: the texts of *Scope* items 5 to 7. `templates/setup/config.md` *Rerun wait* states H1 and H2. The refusal sentence of that file names `agentic pr-wait <N>` and `agentic pr-merge`. `skills/config/SKILL.md` holds the key's row and how a person changes it. `skills/code-review/gate-to-pull-request.md` holds the hold at the wait's limits and the exit 1 step Scope item 7 gives, and keeps the row's opening `| 1 |`. Read, and executed through `tests/text/test_the_settings_have_a_front_door.py`.

What matched: the records a later step acts on, apart from findings 1 and 2. `routing.md`. `changelog.md`, each statement of which the code keeps. The rows of `gaps.md` `## Not verified`, which name the parties the phase's *Verified by* cell gives: a person through Q1 for the first promise on the real path, and the orchestrator for the second promise and for the broad run. The row of `frame/questions.md`. Read.

What matched: the label of the suite is honest. `gaps.md:9` labels the suite, the repository-wide lint and the format check as not run and names the orchestrator as the one who runs them. Read.

The new cases of `tests/skills/test_pr_wait.py#Test_wait` and `Test_main`, `tests/skills/test_unstarted_job.py` and `tests/lib/test_rerun_wait.py` were read against their groups and against the pairs `agentic layout --pairs` prints. Each pair it names among them calls `wait`, `main` or `unstarted` with the same arguments but serves a different answer of `gh`, so none is a duplicate. `Test_rerun_seconds.test_refuses_a_key_that_will_not_read` runs seven values that `tests/lib/test_rerun_wait.py#Test_declared` already refuses. Only one of them is needed to hold `rerun_seconds`'s raise, which is the case's own fact.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The hold and the answer from a rerun on the real path, a pull request whose HEAD holds a job GitHub cancelled for want of a runner, in a repository that reruns it | `frame/questions.md` Q1; `gaps.md:7` | a person, who answers Q1 |
| Today's answer on the real path, `bin/agentic pr-wait <N>` on this work item's own pull request in this repository, which declares no key | `gaps.md:8` | the orchestrator, once the pull request opens |
| The suite, the repository-wide lint and the format check; this round ran only the modules the diff touches | `gaps.md:9` | the orchestrator, by `agentic gate` |
| Whether a check of a GitHub App whose `link` is on another host but whose path ends `/actions/runs/<digits>/job/<digits>` can reach the `cancel` bucket. H2 reads the path alone, so such a check would make the wait read a job of this repository by that id, and a 404 there is exit 2 | `skills/code-review/scripts/unstarted_job.py:44` | the orchestrator, which decides whether H2 should also name the host |

Nothing in this round leaves the record open apart from the four findings above. Once the fix pass closes them and a verifying round reads the fixes, the orchestrator's runs on the real path come next, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and then the inspector's spawn.

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_pr_wait.py tests/skills/test_pr_merge.py tests/skills/test_unstarted_job.py tests/lib/test_rerun_wait.py tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:xdist`, in the clone at `7bc43ca91` | `192 passed in 53.85s` |
| `.venv/bin/python -m pytest -q -s -p no:xdist -p no:cacheprovider test_tmp_rerun_probe.py`, a probe under the round's scratch directory that writes `"Rerun wait": "0" * 5000 + "1"` into a marked root, calls `lib/rerun_wait.py#declared` on it, and runs `skills/code-review/scripts/pr_wait.py 12` as a process in a git repository holding that root | `declared` raised `ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 5001 digits`; the process exited 1, with stdout empty and that traceback on stderr, under Python 3.13.9 |
| In the clone, `pr_wait.py#rerun_seconds` changed to read `optin.home_at(optin.toplevel(os.curdir))`, then `bin/test tests/skills/test_pr_wait.py -q -p no:xdist -k git_cannot_say`, then `git checkout -- skills/code-review/scripts/pr_wait.py` | `1 failed`, `test_accepts_no_key_where_git_cannot_say_where_the_root_is`, at `lib/gitcmd.py:253: Unrun`; the clone's status was empty after the restore |
| `bin/agentic layout --pairs`, in the clone | 217 lines; the pairs that name the new cases are listed above, and none names `test_answers_exit_2_and_merges_nothing_through_main` |
