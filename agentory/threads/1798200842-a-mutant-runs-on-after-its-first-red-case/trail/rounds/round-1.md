# Review round 1: 1798200842-a-mutant-runs-on-after-its-first-red-case

```aicd
target: 85f66626e023453b4ee801d81c1d875539f6e267 against release/next
```

## Findings

### 1. One fact that left the command's file stands in no docstring: blank space at the ends of `--tests` is not read as an operator

```aicd
severity: must
kind: handover mismatch
location: `skills/verify/scripts/mutation_check.py:325`, `skills/verify/scripts/mutation_check.py:310`, `tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py:163`, `agentory/threads/1798200842-a-mutant-runs-on-after-its-first-red-case/frame/design.md`
evidence: executed a search of every docstring of `skills/verify/scripts/mutation_*.py` (`## Probes`, row 1); `git grep -n -i -E 'either end|blank space|final newline|trailing newline' -- skills/verify tests/skills/test_mutation_check.py`
```

Why it matters: the issue's third *Done when* item says that what left `skills/verify/agentic-mutate.md` "stands in the docstring". The base's file said that blank space at either end of the `--tests` line, a final newline among it, separates no two commands and is not read. The diff removes that sentence. `frame/design.md` `## Removes` sends it to the docstrings of `command_words` and `shell_operators`, and H5 says that every removed fact but two already stood in a docstring whole. Neither docstring holds this one. The search printed it in a comment inside `shell_operators` and in a comment of `tests/skills/test_mutation_check.py`, and nowhere else under `skills/verify`.

The severity comes from the *Done when* item. The harm is small: the behaviour is unchanged, and a person who reads the body of `shell_operators` still finds the fact.

The fix moves the comment's text into the docstring, so the fact keeps one home. The statements that count the missing facts change with it: H5's "Two are not stated whole today", which the orchestrator corrects, and the test docstring's "The one fact that left the verify file and no docstring stated", which was already false of `_report_batch`'s added sentence. The search on the fact's words is a sample.

```python
# skills/verify/scripts/mutation_check.py, the end of shell_operators' docstring
    outside single quotes. On Windows a backslash is a path's separator, as
    `command_words` reads it. Blank space at either end of `text`, a final
    newline among it, separates no two commands and is not read:
    `command_words` drops it, so a line a YAML block leaves ending in a
    newline runs as one. `windows` defaults to this machine's.
    """
    if windows is None:
        windows = os.name == "nt"
    text = text.strip(" \t\r\n")

# tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py,
# the docstring of test_the_scripts_docstring_says_whose_grammar_compiles_a_mutant
    """#2157, H5. A fact that left the verify file and that no docstring
    stated before."""
```

```aicd
verdict: fixed 4038288cc
answer: The blank space rule stands in the docstring of `shell_operators` and the comment that said it is gone, and a new case reads that docstring, seen red with `agentic red --from f5903ef05`. The evidence search prints that docstring, the new case, the comment in `tests/skills/test_mutation_check.py`, which explains that case's input and stands, and `skills/verify/scripts/session_cost.py`, whose "either end" is about a range of numbers.
```

### 2. An inspector that makes a break by hand is not told to stop at the first failing case

```aicd
severity: should
kind: unforeseen defect
location: `agents/inspector.md:109`, `tests/behaviour/test_the_inspector_inspects.py`, `agentory/threads/1798200842-a-mutant-runs-on-after-its-first-red-case/frame/design.md`
evidence: read `agents/inspector.md:102`, `skills/code-review/SKILL.md:319`; executed `git grep -n -F 'break and under it' -- agents skills tests agentory/threads/1798200842-a-mutant-runs-on-after-its-first-red-case`
```

Why it matters: the issue's harm is a mutant that runs on after its first red case, and its direction is that what the proofer and the inspector follow stops there. Step 3 ties the runner's flag to the `agentic mutate` re-run. For a break the command cannot write, such as one across two files, it has the inspector use the `Edit` tool and "run the claim's cases", with no word on the flag. An inspector that takes the claim's command as written then runs every case after the first red one. The proofer's rule for the same situation does name the flag, at `skills/code-review/SKILL.md:319`.

Such breaks are the exception, and the verdict is right either way, so this is a `should`. The gap comes from the frame: H4 leaves the flag out of this clause, where H3 has "with the same flag in the cases' command". H4 changes with the fix, and so does the phrase the case pins.

```markdown
   run again, or, where the command cannot write the break, make it through
   the `Edit` tool and run the claim's cases before the break and under it,
   with the same flag.
```

```python
# tests/behaviour/test_the_inspector_inspects.py, the last phrase of
# test_step_3_reruns_the_claims_of_one_file_and_cases_in_one_call
            "make it through the `Edit` tool and run the claim's cases before the "
            "break and under it, with the same flag.",
```

```aicd
verdict: fixed 4038288cc
answer: Step 3 of `agents/inspector.md` now gives the break made through the `Edit` tool the same flag, and the case pins that phrase, seen red with `agentic red --from f5903ef05`. The evidence search prints that sentence alone outside the work item's records and the cases.
```

## Confirmations

What matched: the change does what the issue asks, findings 1 and 2 excepted. Read in these cases: the fenced examples in `skills/verify/agentic-mutate.md` and `skills/implement/SKILL.md`, the batch form in the script's docstring and the `--tests` help all hold `-x`; a runner with another flag and a runner with none are answered in the command's file; the proofer reaches the batch through `skills/code-review/SKILL.md:315` and the inspector through `agents/inspector.md:103`. Each other passage the diff takes out of the command's file was read against the docstrings of the three scripts.

What matched: what worked before still works. The script's diff touches docstrings and help strings alone, so its verdicts and exit codes are unchanged. The text on a left copy and on `not restored` agrees with `skills/verify/scripts/mutation_copy.py` and with `main`. Read.

What matched: the tests protect the change. The build's mutation claims hold the four examples and the copy's path. This round broke the signal assertions the build had not seen red, the inspector's two sentences and the proofer's two, and a case failed on each (`## Probes`).

## Nits

| What differs | Location |
|---|---|
| The *Process changes* row says the inspector breaks the units of one file in one call. `agents/inspector.md` step 3 joins only the claims on one file that name the same cases | `agentory/threads/1798200842-a-mutant-runs-on-after-its-first-red-case/changelog.md` *Process changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| The full suite, the repository-wide lint and the typecheck: unverified | `gaps.md` row 1 | the orchestrator, from the CI run at the target |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_docstrings.py skills/verify/scripts/mutation_*.py`, which prints each module, class and function docstring that holds "either end", "lank space", "whitespace", "newline", "trailing", "strip", "expansion" or "redirect" | one line, `mutation_copy.py`'s "no newline inside it", on the copy's first line. Nothing on `--tests` |
| `SIGHUP` replaced throughout `mutation_check.py` through the `Edit` tool, then `bin/test tests/behaviour/test_a_mutation_clears_one_files_bytecode_and_ends_at_a_timeout.py -x -q -k two_signals -p no:xdist` | failed: `test_the_texts_state_the_copy_the_next_start_and_the_two_signals`. `SIGTERM` is read by the same loop and was not broken |
| `bin/agentic mutate agents/inspector.md` with two pairs, the sentence on claims of one file taken out and the flag's clause taken out, `--tests "bin/test tests/behaviour/test_the_inspector_inspects.py -x -q -k step_3 -p no:xdist"` | 2 red, each at `test_step_3_reruns_the_claims_of_one_file_and_cases_in_one_call` |
| `bin/agentic mutate skills/code-review/SKILL.md` with two pairs, the batch replaced by a call for each break and the flag's clause taken out, `--tests "bin/test tests/text/test_review_axes.py -x -q -k breaks -p no:xdist"` | 2 red, each at `test_a_round_batches_the_breaks_of_one_file` |
