# Review round 1: 1796268559-the-checks-clone-the-release-that-composed-the-records

```iadd
target: c2ec0787f against release/next
```

A finding round over the whole branch, `4325dafae..c2ec0787f`, read in a `git clone --no-local` of the repository at `c2ec0787f` under the round's scratch directory. No earlier round exists, so no verdict is carried and every verdict below is this round's own. The records read whole at the target are `routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`, `gaps.md`, `changelog.md` and the four phase records. No `agentory/parity.json` stands, and `agentory/config.json` holds no `Pact` key and no `File length` key. One fact is carried and not re-derived: the closed `gaps.md` row on row S19, the orchestrator's account of the v0.49.0 check refusing the `plugin:` line. The Windows failure the orchestrator handed over was read in the job's own log, not taken from the hand-off.

The chain check, `chain_check.py --baseline origin/release/next --root <the branch worktree> --worktree`, printed before this record was written only the refusals a work item owes before its first round, its gate run and its inspection. It printed no notice at a line of `frame/design.md` naming a test pin or a copy, and no line for the `File length` key, which the config does not hold.

## Findings

### 1. The S12 case for an origin that does not answer fails on Windows, because it deletes a git repository whose object files are read-only

```iadd
severity: must
kind: unforeseen defect
location: `tests/skills/test_checks_release.py:547-557`
evidence: executed `gh run view --job 144007509241 --log`; executed `bin/test tests/skills/test_tmp_origin_probe.py -q -p no:xdist` in the round's clone at c2ec0787f; read `tests/skills/test_checks_release.py:93-104`, `tests/skills/test_checks_release.py:547-557`
```

Why it matters: the dispatched `tests` run 47034593138 is red on the leg `windows-latest, 3.12, --splits 4 --group 3`, so the branch cannot merge as it stands. The job's log shows the case failing at its own line 550, `shutil.rmtree(checks.origin)`, with `PermissionError: [WinError 5] Access is denied` on a file under `origin/.git/objects/00/`. Git writes its loose object files without a write bit. On Windows, `os.unlink` refuses such a file, and `shutil.rmtree` in Python 3.12 does not clear the bit first. The probe's second case read the mode of each loose object file the fixture's origin holds (`make_origin`, `tests/skills/test_checks_release.py:93-104`), and none carries the owner's write bit. So the case cannot pass on any Windows leg. The code under test is not at fault.

The class: every case of the diff that removes a git repository or a part of one. `git grep -n "rmtree(" -- tests/skills/test_checks_release.py` prints line 550 alone, and the other new test files remove no repository. `gaps.md` row 11 handed the Windows legs of this file to the orchestrator's dispatched run, and that run answered red.

The case needs an origin that does not answer, not a deleted directory. Pointing the pin's `origin` at a path that holds no repository gives git the same refusal on every platform. The probe's first case ran the snippet below, and it held: exit 1, the message prefix with the new address, and nothing appended. Precondition: `checks.tmp / "gone"` does not exist, and nothing in the fixture creates it.

```python
    def test_refuses_an_origin_that_does_not_answer(self, checks):
        # Row S12. The pin's `origin` names a path that holds no repository.
        # Deleting the origin itself would meet git's read-only object
        # files, which Windows does not unlink.
        checks.declare(gate(run_block(f"plugin: {NAMED}")))
        gone = str(checks.tmp / "gone")
        git_out(checks.pin, "remote", "set-url", "origin", gone)
        done = checks.run()
        assert done.returncode == 1
        assert done.stderr.startswith(
            f"checks-release: `{RECORD}` names release {NAMED}; cloning `v{NAMED}` "
            f"from {gone} into {checks.into} failed ("
        )
        assert checks.appended() == ""
```

```iadd
verdict: fixed e364f5acc
answer: The case repoints the pin's `origin` at `checks.tmp / "gone"`, which holds no repository, with `git remote set-url`, and deletes nothing; the expected address in the refusal is that path. The class is every case of the range that removes a git repository or a part of one, listed by `git diff 4325dafae..HEAD -- tests` filtered on `rmtree`, `unlink`, `rmdir`, `os.remove` and `onerror`: it printed `shutil.rmtree(checks.origin)` and `os.remove(stop)`, the second of which removes a file that is no part of a repository, so the one site is this case. Shown red on macOS with only the `set-url` line deleted: the clone then succeeds and the case fails at `assert done.returncode == 1` with 0. The Windows leg is not run on this machine, so the pass added a row to `gaps.md` `## Not verified` that the orchestrator answers from the next dispatched `tests` run. No mutation run: the change is a test body and adds no behaviour.
```

### 2. The README paragraph on updating names "such step" without saying which step, and dates the older workflows by "this one", which the next release makes false

```iadd
severity: should
kind: unforeseen defect
location: `README.md:104-113`, `README.ko.md:108-117`
evidence: executed `git grep -n -F "before this one" -- README.md README.ko.md templates skills docs` in the round's clone at c2ec0787f; read `README.md:104-113`, `README.ko.md:108-117`, `templates/setup/hygiene.yml:20-23`, `templates/setup/config.md:755-762`
```

Why it matters: a person reads this paragraph at an update to learn whether their workflow needs an act. `README.md:109` says "A workflow written by a release from before this one has no such step". The paragraph has named no step before that sentence: it says the checks run from the release the record names, and never says that a step of the workflow does that reading. `README.ko.md:113` has the same gap, "그 단계가 없어서". The closing "which of the two your file is" (`README.md:113`) has the same problem, because the paragraph never named two kinds of file.

"From before this one" holds at the release that carries #1584 and at no later one. Read with the release after it, a workflow that release's predecessor wrote is "from before this one", and it holds the step. A reader of a later README with a workflow from 0.50.0 would then rewrite a workflow that needs nothing. "The gate now writes" (`README.md:111`) and "gate 가 이제 쓰는" (`README.ko.md:114`) date the sentence the same way. Contract rule 19 asks a sentence to name the thing by its role instead. `templates/setup/hygiene.yml:20` and `templates/setup/config.md:758` already do so: "a workflow written before the release that added that step". *Scope* item 9 promises the same role. The search above prints `README.md:109` alone among the shipped texts, so the other statements of this fact are already worded by role. The search runs on one wording and is a sample. The Korean paragraph is read by hand.

```markdown
The pull-request checks `agentic pr-checks install` wrote run from the release
the gate record of the pull request's work item names, so an update moves
nothing you maintain. A step of the workflow, run before the checks, reads
that record and clones the release it names. The release the file was
written against, its pin, decides only where no record names one, such as a
pull request with no work item. A workflow written before the release that
added that step has none: it runs its pin whatever a record names, and its
check refuses the `plugin:` line the gate writes. Run `agentic pr-checks
remove` and then `agentic pr-checks install`, and commit the file, once;
`agentic pr-checks` says whether your file holds the step.
```

```markdown
`agentic pr-checks install` 이 쓴 pull request 검사는 그 pull request 의 작업
항목의 gate 기록이 이름 붙인 릴리스에서 돕니다. 검사보다 먼저 도는 workflow 의
한 단계가 그 기록을 읽고, 기록이 이름 붙인 릴리스를 받습니다. 그래서
업데이트해도 사람이 옮길 줄이 없습니다. 파일을 쓸 때의 릴리스, 곧 고정은
기록이 릴리스를 이름 붙이지 않은 경우, 이를테면 작업 항목이 없는 pull request
에서만 정합니다. 그 단계를 더한 릴리스보다 먼저 쓴 workflow 에는 그 단계가
없어서, 기록이 무엇을 이름 붙이든 고정된 릴리스로 돌고, 그 검사는 gate 가 쓰는
`plugin:` 줄을 거부합니다. `agentic pr-checks remove` 를 실행한 뒤
`agentic pr-checks install` 을 실행하고 그 파일을 커밋하는 일을 한 번 합니다.
내 파일에 그 단계가 있는지는 `agentic pr-checks` 가 알려 줍니다.
```

The fix pass also owes any case that pins either paragraph's wording, and the step of `hygiene.yml` that holds the two READMEs to each other, where it reads these lines.

```iadd
verdict: fixed e8e009893
answer: Both paragraphs are the proofer's text, read against the step the template adds and against `templates/setup/hygiene.yml` and `templates/setup/config.md` *File length*, which word the same fact by role; the Korean one keeps the English one's order. The command of the evidence line, run again after the fix, prints three lines, `skills/commit-pr-convention/SKILL.md:146`, `skills/implement/scripts/agentic.py:1760` and `skills/verify/scripts/pytest_record/agentic_pytest_record.py:74`, none of which states this fact: the first and the third are prose about a paragraph and an exit status, and the second is the runtime message of `agentic pr-checks`, which says a release before the running one fails a repository with no records root and is read at the release that prints it. The two READMEs hold no case on their wording; `bin/test tests/text tests/behaviour -q` and the files that read the READMEs passed, so the step of `hygiene.yml` that holds the READMEs to each other was not hit.
```

### 3. `CONTRIBUTING.md` still says the shipped checks run from the release the user installed

```iadd
severity: should
kind: unforeseen defect
location: `CONTRIBUTING.md:203-210`
evidence: executed `git grep -n -F "release the user installed" -- .` in the round's clone at c2ec0787f; read `CONTRIBUTING.md:203-210`, `templates/setup/hygiene.yml:106-127`
```

Why it matters: `CONTRIBUTING.md:204-207` tells a contributor that the template's two check steps run "from a clone of this repository at the release the user installed", and that a change to either of them "reaches a user at their next install". At the target, the steps run from `$AGENTIC_CHECKS` (`templates/setup/hygiene.yml:125-126`, `:138-139`), the release the gate record names. The pin decides only where no record names one. A contributor who changes the chain check reads from this sentence that the change waits for each user to write the workflow again. In fact it reaches a user's pull requests once their session gates with the release that carries it. So the contributor misjudges when an older record meets the new check. The frame's own search ran `git grep -n` on `pr-checks`, which prints `CONTRIBUTING.md:205`, but the frame's list of other places omits it. The searches of phases 3 and 4 used other words. The command above prints `CONTRIBUTING.md:205` alone. It is a sample on one wording.

```markdown
Two steps of the hygiene workflow ship to user repositories as well, as
`templates/setup/hygiene.yml`: the chain check and the mode check. The
template runs them from a clone of this repository at the release the gate
record of the pull request's work item names, which a step of the template
alone, `skills/code-review/scripts/checks_release.py`, reads and clones; where
no record names one, they run from the release the user installed when
`agentic pr-checks install` wrote the file. So a change to either of them
here reaches a user's pull requests once their session gates its work with
a release that carries it, and the template has to keep telling the same
story as the workflow. Every step
passes a pull request that declares nothing, and
`tests/e2e/teammate/test_teammate_flow.py` runs each one to hold that.
```

```iadd
verdict: fixed 84f48e42f
answer: The paragraph is the proofer's text, read against `templates/setup/hygiene.yml` and `skills/code-review/scripts/checks_release.py`. The command of the evidence line, run again after the fix, prints `CONTRIBUTING.md:208`, which is the sentence's own fallback clause (the release the user installed decides where no record names one), and this record's own quotations of the finding.
```

### 4. The template's header gives a workflow that follows no record a different act from the one `config.md` *File length* gives it

```iadd
severity: should
kind: promise not shown
location: `templates/setup/hygiene.yml:24-28`
evidence: read `templates/setup/hygiene.yml:13-28`, `templates/setup/config.md:755-762`, `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/design.md:75`
```

Why it matters: *Scope* item 6 promises that the header's sentence on the `File length` key "says what item 9 has `templates/setup/config.md` *File length* say". `config.md:758-762` has a repository whose workflow follows no record run `agentic pr-checks remove` and then `agentic pr-checks install` and commit the file, once. `hygiene.yml:26` says "A workflow that follows no record moves its pin first". A person who moves the pin by hand gets a newer check, but the workflow still holds no step that reads the record. That is the per-release act the work removes ("So nobody moves the line at a release", `hygiene.yml:19-20`). So the two files state two acts for one fact, and the header's act brings the issue back at the next release.

```yaml
# A repository that sets the `File length` key writes its records with a
# release that carries the key, and a workflow that follows the record runs
# that release. A workflow that follows no record is written again first,
# once, with `agentic pr-checks remove` and then `agentic pr-checks install`:
# a check from an earlier release reads no limit, and refuses a
# `trail/gate.md` whose run block holds a `grew:` line.
```

```iadd
verdict: fixed b53b0156e
answer: The header sentence is the proofer's text: a workflow that follows no record is written again with `agentic pr-checks remove` and then `agentic pr-checks install`, as `templates/setup/config.md` *File length* says. `git grep -n -i "move its pin\|moves its pin"` over the tree outside `agentory/` prints nothing after the fix, so no other text tells that act. The evidence line names reads only and no listing command.
```

### 5. The docstring of `lib/fields.py` lists its loaders and omits the two this change adds

```iadd
severity: should
kind: unforeseen defect
location: `lib/fields.py:46-49`
evidence: executed `git grep -n -E 'load\("lib/fields.py"\)|FIELDS_READER =' -- skills lib hooks` in the round's clone at c2ec0787f; read `lib/fields.py:46-49`, `skills/code-review/scripts/checks_release.py:88`, `skills/verify/scripts/gate_copy.py:117`
```

Why it matters: the module docstring names who loads the reader. `chain_check.py` and `gate_file.py` load it through `lib/sibling.py`, `lib/gaps.py` imports it, and `stamp.py` and `pr_body.py` reach it through `chain_check.FIELDS`. The search above prints two more loaders that the diff adds: `checks_release.py:88` and `gate_copy.py:117`. The list is the place a later editor of the reader looks for the readers a change affects. `checks_release.py` is the reader that matters most there, because it runs from an older pinned release against records later releases write (`frame/design.md` H5). The comment above the run block's kind names the script (`lib/fields.py:267-275`), but the loader list now says something false. Contract rule 19 asks for the list to be corrected in the commit that makes it false.

```python
Standard library only; it imports `blocks` beside it. `chain_check.py`,
`gate_file.py`, `gate_copy.py` and `checks_release.py` load it through
`lib/sibling.py`; `lib/gaps.py` imports it beside it; `stamp.py`, which
`agentic stamp` runs, and `pr_body.py` reach it through `chain_check.FIELDS`.
```

```iadd
verdict: fixed 72a00a3bc
answer: The loader list is the proofer's text. The command of the evidence line, run again after the fix, prints four lines: `chain_check.py:214` and `gate_file.py:45` through `FIELDS_READER`, `checks_release.py:88` and `gate_copy.py:117` through `sibling.load`, and the docstring now names all four scripts, `lib/gaps.py` by its import, and `stamp.py` and `pr_body.py` through `chain_check.FIELDS`.
```

### 6. *Operational impact* says the change allows more in no place, while a line of a committed record now chooses which release's checks run

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/plan.md:95`
evidence: executed `git grep -n "PLUGIN\b\|plugin:" -- skills/code-review/scripts/chain_check.py skills/verify/scripts/stamp.py` in the round's clone at c2ec0787f, which printed nothing; read `skills/code-review/scripts/checks_release.py:240-302`, `skills/code-review/scripts/checks_release.py:359-381`, `templates/setup/hygiene.yml:47-60`, `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/design.md:106`
```

Why it matters: `agentic pr-body` copies *Operational impact* into the pull request body, and `CONTRIBUTING.md` *What a change to a gate must carry* asks that bullet to state where a gate change blocks more and where it allows more. Line 95 reads "The change makes the workflow block more in three places and allow more in none". Before the change, the workflow file alone chose the release the checks ran from. At the target, `checks_release.py` takes the release from the `plugin:` line of the last run block of `trail/gate.md` (`checks_release.py:240-302`). It clones whatever tag of the plugin that line names, provided the tag holds `lib/stop_commands.py` (`checks_release.py:359-381`). Row S13 itself expects a line written by hand: "so the line was written by hand". No check reads the line against anything. The search above finds no reader of `plugin:` in the check or the stamp, and the broad gate arm compares only the `run:` commit with HEAD. So a pull request's own commits can name an older release that carries the wrapper and get that release's checks, without the newer refusals the pin's release holds. Under the `pull_request` trigger (`hygiene.yml:47-60`) a pull request could already edit the workflow file. A repository that guards `.github/` with review rules does not guard the record, so this path is new for it. An owner who reads "allow more in none" would merge without weighing that.

```markdown
- **Failure direction.** The change makes the workflow block more in three places and allow more in one. A named release that cannot be cloned, or that holds no wrapper, fails the job (`frame/design.md` rows S12 and S13). That is the cheaper mistake: the other direction runs a check from a release that did not compose the body, and its refusal then reads as a defect of the pull request. The third place is the compatibility break above, which fires on every ready pull request of a gated work item in a repository with an older workflow, until the workflow is written again. It allows more in one place: the release the checks run from is now named by the `plugin:` line of a committed record, which the pull request's own commits can write, so a pull request can name an older release that holds the wrapper and be checked by it. Under the `pull_request` trigger such a pull request could already edit the workflow file, and a repository that guards `.github/` with review rules does not guard `trail/gate.md`.
```

```iadd
verdict: fixed 4baba6d52
answer: The orchestrator folded the round's replacement text into `frame/plan.md` *Operational impact* in commit `4baba6d52`; this pass changed nothing for the finding, and the range read below shows that hunk at `frame/plan.md:95`. The account of the closing read, with `agentic range agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records --from c2ec0787f --out <file> --fix-pass` run at `72a00a3bc`, which printed 517 lines and one hunk cut at the bound, the first hunk of `tests/skills/test_checks_release.py`, whose lines around the one changed case were read in full from the file: every hunk of the six changed files, the test file's hunk, `gaps.md` and `changelog.md` were read to their last line. `changelog.md` needs no change: its *Changed* bullet names the READMEs and the header comment of `hygiene.yml` by what they say, which stays true, and no fix of this pass changes what the work item ships.
```

## Confirmations

What matched: H1 is built as stated. `lib/fields.py:276-277` gives the version shape, and `lib/fields.py:294-300` makes `plugin:` a key of the run block held at most once. `gate_copy.release` (`skills/verify/scripts/gate_copy.py:99-121`) and `checks_release.py:259-267` hold the value to that one shape. Read, and executed through the narrow run in `## Probes`.

What matched: H2 is built word for word at `skills/code-review/scripts/checks_release.py:384-422`. The branch comes from `GITHUB_HEAD_REF`, the file from `GITHUB_ENV`, one `AGENTIC_CHECKS=` line is appended on exit 0 and nothing on any other exit, and the address is the `origin` of the script's own clone (`:311-322`). H3 matches `templates/setup/hygiene.yml:106-140` word for word. H4's path is the constant `skills/implement/scripts/agentic.py:1402`, which equals the template's step text. H5 is built as stated: `checks_release.py:240-302` reads the `Branch` rows, the path `trail/gate.md`, the last fence whose opener is `OPENER`, the block's first line and the `plugin:` line, and no other line of the block. Read.

What matched: the choice of A33, where the script reads the declarations itself, gives the check's answer. `checks_release.py:196-218` lists `routing.md` blobs at HEAD under the same directory that `chain_check.py:2106-2135` lists, and parses them through the same `lib/routing.py#parse`. It drops the check's regular-file filter. Phase 2 reports a mutant of that filter that stayed green and gives the reason: a link's blob and a submodule entry each read as no declaration. The round read that reasoning against the code and found it holds. Read.

What matched: rows S1 to S18 each have the case the frame's *Verifiable how* names. S5's refusal half holds through `tests/lib/test_fields.py`, since the check refuses with no arm of its own, and its accepting half holds through `chain.broad_gate` in `tests/skills/test_broad_gate.py`. S6's and S18's sentences are pinned whole. Every case except the Windows one of finding 1 passed in the narrow run in `## Probes`. Executed.

What matched: `Test_clone_release` and `Test_settle` hold cases that `Test_main` also covers through a child process. `CONTRIBUTING.md:229-233` asks for one class per public function, each with an accepting case and a refusing case, so their overlap is no finding. Read.

What matched: on the security axis, every value that reaches `git` or the file `GITHUB_ENV` names is bounded. The tag is `v` and a version of H1's shape. The address is the pin's own `origin`. `--into` is refused where it holds a line break (`checks_release.py:370-371`). The step runs through the pin's wrapper, so a record path the pull request chose cannot print a workflow command. Finding 6 is the one widening. Read.

What matched: phase 4's claim about the place the frame did not name holds. `skills/config/SKILL.md:135-140` now points at the act of a repository whose workflow follows no record, which `templates/setup/config.md:818-827` states. The case comment at `tests/text/test_the_settings_have_a_front_door.py:76` names the same fact, and its pinned string still stands in the section. The orchestrator reported that phase 4 read its hunks cut short, so the round read the long lines of both READMEs' rows and paragraphs, of the `config.md` paragraphs and of `changelog.md` whole. Finding 2 came from that read. Read, and executed for the case in `## Probes`.

What matched: the label of the broad gate is honest. Each phase's row of `gaps.md` `## Not verified` names the suite and both ruff runs over the whole repository as not run and names the orchestrator. The dispatched run is the orchestrator's answer to rows 8, 11 and 14, and finding 1 is the one part of it that came back red. Read.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The template's steps on GitHub's runner, with the clone step's own `--depth 1` clone and a release tag that holds this work | `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/questions.md` Q2 | a person, after the release's tag exists |
| Whether a record this release writes may fail the checks of a workflow an earlier release wrote | `agentory/threads/1796268559-the-checks-clone-the-release-that-composed-the-records/frame/questions.md` Q1 | a person; it stands on its default |
| The legs of run 47034593138 other than job 144007509241: the round opened only that job's log | the dispatched `tests` run | the orchestrator |
| The full suite and ruff over the whole repository at the target | `gaps.md` `## Not verified` | the orchestrator, at the broad run |

## Probes

| Command | Result |
|---|---|
| `gh run view --job 144007509241 --log` | one failure, `Test_main::test_refuses_an_origin_that_does_not_answer`, `PermissionError: [WinError 5]` raised from `shutil.rmtree` at `tests/skills/test_checks_release.py:550` on a file under `origin/.git/objects/00/` |
| `bin/test tests/skills/test_tmp_origin_probe.py -q -p no:xdist`, in the round's clone at c2ec0787f | 2 passed: with the pin's `origin` repointed at a missing path, the script exits 1, names that path in the clone's refusal and appends nothing; every loose object file of the fixture's origin lacks the owner's write bit |
| `bin/test tests/skills/test_checks_release.py tests/lib/test_fields.py tests/skills/test_gate_file.py tests/skills/test_gate_copy.py tests/skills/test_pr_body.py tests/skills/test_broad_gate.py tests/text/test_ci_gives_the_checks_what_they_need.py tests/e2e/teammate -q`, in the round's clone at c2ec0787f, on macOS | 498 passed |
| `bin/test tests/skills/test_agentic.py -k "Test_pr_checks or Test_pinned" -q`, in the round's clone | 31 passed |
| `bin/test tests/text/test_the_settings_have_a_front_door.py tests/behaviour/test_every_run_step_runs_through_the_stop.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py -q`, in the round's clone | 86 passed, 17 skipped |
