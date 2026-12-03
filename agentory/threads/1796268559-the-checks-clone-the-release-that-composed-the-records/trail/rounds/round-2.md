# Review round 2: 1796268559-the-checks-clone-the-release-that-composed-the-records

```iadd
target: 6ff3d588d, fixes c2ec0787f..6ff3d588d
```

This is a verifying round over the fix range `c2ec0787f..6ff3d588d`, read in a `git clone --no-local` of the repository at `6ff3d588d` under the round's scratch directory. The range holds the round 1 record (`2db1ed874`), the orchestrator's fold of finding 6 (`4baba6d52`), one fix commit for each of findings 1 to 5, and the close blocks (`6ff3d588d`). It holds no merge of the base. The records read whole at the target are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md`, and `trail/rounds/round-1.md`. The phase records are outside the range, and the round did not read them again. No `agentory/parity.json` stands, and `agentory/config.json` holds no `Pact` key and no `File length` key.

Round 1 settled some facts about code outside the range, and this round carries them without re-deriving them. They are where H1 to H5 are built (`lib/fields.py`, `skills/code-review/scripts/checks_release.py`, `skills/verify/scripts/gate_copy.py`, `templates/setup/hygiene.yml`), and the closed `gaps.md` row on row S19. Every verdict below is this round's own.

The chain check, `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, run from the branch's tree before this record was written, printed six things. Five were notices that each closed finding of round 1 and the last target are owed a verifying round. The last was the refusals a work item owes before its gate run and its inspection. It printed no notice at a line of `frame/design.md` naming a test pin or a copy. It printed no line for the `File length` key, which the config does not hold.

## Findings

This round opens no finding. The range's only new code unit is the body of `Test_main::test_refuses_an_origin_that_does_not_answer`, and the round reviewed it as code under the confirmation of finding 1 below. The rest of the range is prose in shipped texts and one cell of the frame. Each piece was read against the code it describes and against the other statements of the same fact.

## Confirmations

```iadd
confirms: round-1#1
```
What holds: `tests/skills/test_checks_release.py:547-560` now repoints the pin's `origin` at `checks.tmp / "gone"` with `git remote set-url` and deletes nothing. The refusal's expected address is that path. The script reads the address from `git remote get-url origin` of its own clone (`skills/code-review/scripts/checks_release.py:311-322`), and the case runs the script from the pin (`tests/skills/test_checks_release.py:140`). So the case checks the refusal it names. The fixture creates no `gone` path, so the precondition holds. The close says the case was shown red. The round checked that claim by removing only the `set-url` line in its clone. The case then failed at `assert done.returncode == 1` with `0 == 1`, because the clone succeeds against the real origin. After the line was restored, the case passed in the narrow run. The close says the class is every case of the range that removes a git repository or part of one. The round ran `git diff 4325dafae..6ff3d588d -- tests` filtered on `rmtree`, `unlink`, `rmdir`, `os.remove`, `onerror` and `chmod`. It printed `os.remove(stop)`, which removes a copied wrapper file that is no part of a repository, and the new comment's word "unlink". So the case was the only site. `shutil` is still imported for `copytree` and `copy2` (`tests/skills/test_checks_release.py:58-69`), so the change leaves no unused import. The fix replaced how a test makes an origin that does not answer, not how code reaches a decision, so it owes no list of what the replaced lines handled. The Windows leg is not shown: it is the new `gaps.md` row, and run 47037171208 answers it (see `## Not judged`). Executed and read.

```iadd
confirms: round-1#2
```
What holds: `README.md:105-114` and `README.ko.md:109-118` now name the step before they refer back to it ("A step of the workflow, run before the checks, reads that record", "검사보다 먼저 도는 workflow 의 한 단계가 그 기록을 읽고"). They date the older workflow by role ("before the release that added that step", "그 단계를 더한 릴리스보다 먼저 쓴"), and they end on "whether your file holds the step". The round reran the finding's search, `git grep -n -F "before this one" -- README.md README.ko.md templates skills docs CONTRIBUTING.md`. It printed `skills/commit-pr-convention/SKILL.md:146`, `skills/implement/scripts/agentic.py:1760` and `skills/verify/scripts/pytest_record/agentic_pytest_record.py:74`, which matches the close. The round read each line: none states this fact, and `agentic.py:1760` is a message that `agentic pr-checks` prints at its own release. "이제 쓰는" no longer appears in `README.ko.md`. One code span, `agentic pr-checks remove`, now breaks across a line at `README.md:111-112`. CommonMark renders a line ending inside a code span as a space, and the readers of the READMEs in the narrow run passed. Executed and read.

```iadd
confirms: round-1#3
```
What holds: `CONTRIBUTING.md:203-214` now says that the template runs both shipped checks from the release the gate record names, that `skills/code-review/scripts/checks_release.py` reads and clones it, and that the installed release decides only where no record names one. The round reran the finding's search, `git grep -n -F "release the user installed" -- . ':!agentory'`. It printed only `CONTRIBUTING.md:208`, which is that fallback clause. `tests/text/test_no_passage_is_pasted_into_a_second_file.py` and `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`, which read `CONTRIBUTING.md` and the script it names, passed in the narrow run. Executed and read.

```iadd
confirms: round-1#4
```
What holds: `templates/setup/hygiene.yml:24-29` now sends a workflow that follows no record to `agentic pr-checks remove` and then `agentic pr-checks install`, once. That is the act `templates/setup/config.md:755-762` gives. `git grep -n -i "move its pin\|moves its pin\|moves the pin\|move the pin" -- . ':!agentory'` printed nothing. `git grep -n "follows no record"` printed the header, `templates/setup/config.md:818`, `skills/config/SKILL.md:139` and a case comment at `tests/text/test_the_settings_have_a_front_door.py:76`. The round read each one, and they give the same act. The header now states the act at lines 22-23 and again at lines 26-28. The second statement says it comes before the key is set, and the two do not differ. Executed and read.

```iadd
confirms: round-1#5
```
What holds: `lib/fields.py:46-49` now lists `chain_check.py`, `gate_file.py`, `gate_copy.py` and `checks_release.py` as loading the reader through `lib/sibling.py`, `lib/gaps.py` by import, and `stamp.py` and `pr_body.py` through `chain_check.FIELDS`. The round reran the finding's search, `git grep -n -E 'load\("lib/fields.py"\)|FIELDS_READER =' -- skills lib hooks`. It printed `chain_check.py:214`, `checks_release.py:88`, `gate_copy.py:117` and `gate_file.py:45`, and `lib/gaps.py:35` imports `fields`. Each loader stands in the list. Executed and read.

```iadd
confirms: round-1#6
```
What holds: `frame/plan.md:95` holds round 1's replacement text word for word, so the *Failure direction* bullet that `agentic pr-body` copies now names the one place the change allows more. The commit that made the change, `4baba6d52`, touches only that file. The round reran the finding's search, `git grep -n "PLUGIN\b\|plugin:" -- skills/code-review/scripts/chain_check.py skills/verify/scripts/stamp.py`. It still prints nothing, so the ground the bullet states still holds at the target. `git grep -n -i -F "allow more"` over the work item finds that bullet and round 1's quotations of it, and no other statement in the frame says the change allows more nowhere. `frame/design.md` `## Removes` says the new line "replace[s] no check", which agrees with the bullet. The bullet answers the failure-direction item of `CONTRIBUTING.md:384-389`. The pull request template defers to that section and asks nothing more of it. Executed and read.

What matched: the `gaps.md` row the fix pass added (`gaps.md:17`) says what was run, what was not, and who answers: the orchestrator, from the next dispatched `tests` run. No row of `## Not verified` left the memo in the range. `git diff c2ec0787f..6ff3d588d` of `gaps.md` adds one line and removes none. Executed.

What matched: the suite label is honest after the fix pass. The pass ran narrow files and named the Windows leg as not run. Each phase's row still names the full suite and both ruff runs over the whole repository for the orchestrator. Read.

No open finding remains after this round. What comes due next, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives: the orchestrator's runs on the real path, then its broad run, then the inspector's spawn.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The Windows legs of the dispatched `tests` run 47037171208 at `6ff3d588d`, which answer the `gaps.md` row for finding 1's case. At the time of this round, `lint` and both `ubuntu-latest` legs had passed, and the four `windows-latest` legs and the `macos-latest` leg were still running | `gaps.md:17`, the dispatched `tests` run | the orchestrator |
| The template's steps on GitHub's runner, with the clone step's own `--depth 1` clone and a release tag that holds this work | `frame/questions.md` Q2 | a person, after the release's tag exists |
| Whether a record this release writes may fail the checks of a workflow an earlier release wrote | `frame/questions.md` Q1 | a person; it stands on its default |
| The full suite and ruff over the whole repository at the target | `gaps.md` `## Not verified` | the orchestrator, at the broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/skills/test_checks_release.py tests/lib/test_fields.py tests/e2e/teammate $(cat ../readers.txt) -q`, in the round's clone at 6ff3d588d on macOS; `readers.txt` lists the 32 files of `tests/text` and `tests/behaviour` that name `CONTRIBUTING.md`, `hygiene.yml` or a README | 811 passed, 17 skipped |
| `bin/test "tests/skills/test_checks_release.py::Test_main::test_refuses_an_origin_that_does_not_answer" -q -p no:xdist`, in the round's clone with only the `set-url` line removed, then restored | 1 failed, at `assert done.returncode == 1` with `0 == 1` |
| `git diff 4325dafae..6ff3d588d -- tests`, filtered on `rmtree`, `unlink`, `rmdir`, `os.remove`, `onerror` and `chmod` | `os.remove(stop)` and the new comment's word "unlink"; no other removal of a repository |
| `gh run view 47037171208 --json status,conclusion,headSha,jobs` | head `6ff3d588d`; `lint` and both `ubuntu-latest` legs succeeded; the four `windows-latest` legs and the `macos-latest` leg were in progress |
