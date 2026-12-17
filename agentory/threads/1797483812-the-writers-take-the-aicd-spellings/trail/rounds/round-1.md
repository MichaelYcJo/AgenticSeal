# Review round 1: 1797483812-the-writers-take-the-aicd-spellings

```aicd
target: 972d1176 against origin/release/next
```

This round carried four facts from the frame and did not establish them again: that v0.62.0 is published (`frame/design.md` G1), that no other repository of the owner that GitHub's code search indexes reads the marker or the header (G6), that the specification's section 8 names the old document path as text and not as a link (G10), and that the specification had not moved on 2026-12-17 (G13). Every verdict below was reached at the target.

## Findings

### 1. The README and the pull-request check's document tell a person that an update moves nothing in a workflow pinned before v0.62.0, and this release breaks that workflow

```aicd
severity: should
kind: unforeseen defect
location: `README.md:109-118`, `README.ko.md:114-123`, `docs/checks/the-pull-request-check.md:310-316`, `templates/setup/hygiene.yml:13-23`
evidence: executed `python3 test_tmp_pinned_reader.py` in the clone, with the 0.61.1 tree extracted beside it by `git archive 76b971d2 lib skills/code-review/scripts`; executed `git grep -n -e 'nothing you maintain' -e 'nobody$' -e 'keeps what that$' -- README.md README.ko.md templates docs skills`; read `76b971d2:skills/code-review/scripts/checks_release.py:226`, `lib/fields.py:77`, `README.md:109-118`, `README.ko.md:114-123`, `docs/checks/the-pull-request-check.md:310-316`, `templates/setup/hygiene.yml:13-23`, `skills/implement/scripts/agentic.py:1731-1741`
```

Why it matters: `lib/fields.py:77` makes `agentic gate --record` write the run block of `trail/gate.md` opened with three backticks and `aicd`. A workflow that `agentic pr-checks install` wrote under a release before v0.62.0 holds the step that reads that record (`checks_release.py`), but its copy of the step keeps only a fence whose line is exactly three backticks and `iadd` (`76b971d2:skills/code-review/scripts/checks_release.py:226`, `lines[i] == FIELDS.OPENER`). So it finds no run block, names no release, and the checks run from the pin. This round's probe ran the 0.61.1 `chain_check.py#round_read` over the target's `templates/records/sdd-round.md` and got "no round block: since #1198 a round record's fields stand in `iadd` blocks ... a record written before then is rewritten into blocks with its verdicts unchanged". A ready pull request fails there. That refusal also tells its reader to rewrite the record, which is the wrong repair.

The frame states the break (`frame/design.md` G11 and S15, `frame/plan.md` *Operational impact*), and `changelog.md` carries it into the release note. The texts a person reads at the update, and the document that says what the pinned script reads, still say the opposite:

- `README.md:110-112` says the checks run from the release the gate record names, "so an update moves nothing you maintain". The paragraph names one exception, a workflow with no such step. `README.ko.md:116-117` says the same ("업데이트해도 사람이 옮길 줄이 없습니다").
- `docs/checks/the-pull-request-check.md:311-313` says "a release keeps what that script reads: ... the `aicd` fence and the `iadd` fence". No release writes both fences, and the release under review stops writing the one fence a pinned script before v0.62.0 reads. `frame/design.md` *Scope* item 2 told the build to write this sentence ("says a release keeps both fences for the pinned script"), so the orchestrator's correction row follows the fix.
- `templates/setup/hygiene.yml:19-20` says "So nobody moves the line at a release", beside the two earlier breaks it names.

`frame/design.md` G11 claims that "`README.md` gives the repair for a pin that refuses a newer record". `README.md:115-118` gives it only for a workflow written before the release that added the step. The `gaps.md` row on S15 says the break is "read from `README.md`", and nothing there reads it. `agentic pr-checks` reports such a workflow as installed and names its pin with no further sentence (`skills/implement/scripts/agentic.py:1731-1741` covers only a workflow with no step), so the person meets the break first as a failed check.

The `git grep` above is a sample of the words that state the fact. It found the English README sentence, the hygiene header and the check document's sentence. The Korean sentence was found by reading the paragraph. A sentence that states the same thing in other words escapes the search. The fix below covers the four places. Whether `agentic pr-checks` should also name such a pin is not part of it and stands under `## Not judged`.

```markdown
README.md, the paragraph opening "The pull-request checks `agentic pr-checks install` wrote", whole:

The pull-request checks `agentic pr-checks install` wrote run from the release
the gate record of the pull request's work item names, so an update moves
nothing you maintain, except in the two workflows this paragraph ends with.
A step of the workflow, run before the checks, reads that record and clones
the release it names. The release the file was written against, its pin,
decides only where no record names one, such as a pull request with no work
item. A workflow written before the release that added that step has none:
it runs its pin whatever a record names, and its check refuses the `plugin:`
line the gate writes. A workflow pinned to a release before v0.62.0 holds the
step, but the step reads only a block opened with `iadd`, and the gate writes
its record's block opened with `aicd`. So the step reads no release there,
the checks run from the pin, and the pin's check refuses each round record
whose blocks open with `aicd` as holding no round block. For either one, run
`agentic pr-checks remove` and then `agentic pr-checks install`, and commit
the file, once; `agentic pr-checks` says whether your file holds the step.

README.ko.md, the same paragraph, whole:

`agentic pr-checks install` 이 쓴 pull request 검사는 그 pull request 의 작업
항목의 gate 기록이 이름 붙인 릴리스에서 돕니다. 검사보다 먼저 도는 workflow 의
한 단계가 그 기록을 읽고, 기록이 이름 붙인 릴리스를 받습니다. 그래서
업데이트해도 사람이 옮길 줄이 없고, 이 문단 끝의 두 workflow 만 예외입니다.
파일을 쓸 때의 릴리스, 곧 고정은 기록이 릴리스를 이름 붙이지 않은 경우,
이를테면 작업 항목이 없는 pull request 에서만 정합니다. 그 단계를 더한
릴리스보다 먼저 쓴 workflow 에는 그 단계가 없어서, 기록이 무엇을 이름 붙이든
고정된 릴리스로 돌고, 그 검사는 gate 가 쓰는 `plugin:` 줄을 거부합니다.
v0.62.0 보다 앞선 릴리스로 고정된 workflow 에는 그 단계가 있지만, 그 단계는
`iadd` 로 연 블록만 읽고 gate 는 기록의 블록을 `aicd` 로 열어 씁니다. 그래서
그 단계는 기록에서 릴리스를 읽지 못하고 검사는 고정된 릴리스로 돌며, 그 검사는
블록을 `aicd` 로 연 회차 기록을 round block 이 없다고 거부합니다. 어느 경우든
`agentic pr-checks remove` 를 실행한 뒤 `agentic pr-checks install` 을 실행하고
그 파일을 커밋하는 일을 한 번 합니다. 내 파일에 그 단계가 있는지는
`agentic pr-checks` 가 알려 줍니다.

docs/checks/the-pull-request-check.md, from "The pinned script" to the end of
the paragraph's prose, above its `check:` line:

The pinned script reads a record that a later release wrote, so a release
keeps what that script reads: the `Branch` row of `routing.md`, the path
`trail/gate.md`, a run block's first line `run:`, and the `plugin:` line in
its one spelling. The run block's fence is the exception. A pinned script of
v0.62.0 or later reads a block opened with `aicd` or with `iadd`, one of a
release before v0.62.0 reads `iadd` alone, and `agentic gate --record` writes
`aicd`. So a workflow pinned to a release before v0.62.0 reads no release
from such a record, its checks run from the pin, and the pin's check refuses
each round record whose blocks open with `aicd` as holding no round block,
until `agentic pr-checks remove` and then `agentic pr-checks install` write
the workflow again. A workflow file that holds no such step runs its pinned
check on every pull request, and a pinned check whose reader does not know
the `plugin:` line refuses it.

templates/setup/hygiene.yml, the header, after the sentence ending
"write it again, once.":

# A workflow pinned to a release before v0.62.0 holds the step, but reads
# only a run block opened with `iadd`, and the gate writes it opened with
# `aicd`; it then runs its pin, whose check refuses each round record whose
# blocks open with `aicd` as holding no round block. The same two commands
# write it again, once.
```

```aicd
verdict: fixed b68caf5e
answer: read the paste-ready fix as a claim against `76b971d2:skills/code-review/scripts/checks_release.py` and `lib/fields.py`, and applied it in my own words in three places. Two changes to it: the README's block copied 22 words of the check document's, which `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refused (8 runs of 15 words, seen before the rewrite), so `README.md` states the break in one sentence and links `docs/checks/the-pull-request-check.md`, which keeps the full account; and "a workflow pinned to a release before v0.62.0 holds the step" became "a workflow that holds the step and is pinned to a release before v0.62.0", since a pin before the step's release holds none and the paragraph already covers that one. The sentence on `agentic pr-checks` now says it names the pin too, as `skills/implement/scripts/agentic.py:1731-1741` shows it reports the pin. `README.ko.md` takes the same two changes. The fix adds no unit and writes no count or universal. `frame/keep-4.txt` is regenerated from the G15 search (its `diff` against the file printed only the five lines these four places change, and none after the copy). `gaps.md`'s S15 row names the paragraphs that state the break, and `changelog.md`'s break item names the four places. The correction row of `frame/plan.md` is read as written: the second exception stands in the README, its Korean edition and the template's header, and the fence exception in the check document. Evidence search `git grep -n -e 'nothing you maintain' -e 'nobody$' -e 'keeps what that$' -- README.md README.ko.md templates docs skills` after the last fix commit b68caf5e prints `README.md:112` (now "except in the two workflows this paragraph ends with"), `docs/checks/the-pull-request-check.md:311` (the sentence that opens the exception it now states), `templates/setup/hygiene.yml:19` ("So nobody moves the line at a release", followed in the header by both exceptions), and lines of other subjects; the Korean sentence by `git grep -n -e '옮길 줄' -- README.ko.md` prints `README.ko.md:117`, now ending in the two exceptions. Whether `agentic pr-checks` names such a pin stays under the round's `## Not judged`. Runs at b68caf5e: `bin/test tests/behaviour/test_docs_line_wrap.py tests/text/test_no_passage_is_pasted_into_a_second_file.py -q` gave 59 passed after the rewrite; `bin/test` over each test file `git grep -l -F` lists for the four changed paths, with `tests/text/test_the_plugin_names_the_method_aicd.py` and `tests/skills/test_checks_release.py`, gave 3098 passed, 23 skipped; the `Fast checks` command exited 0. No phase record sentence is made false of HEAD by this fix. No mutation run: the fix changes documents and a template's comment, and adds no behaviour.
location: `README.md:110-125`, `README.ko.md:114-128`, `docs/checks/the-pull-request-check.md:310-324`, `templates/setup/hygiene.yml:13-28`
```

## Confirmations

What matched: the change does what the issue's step 2 asks, as the batch of 2026-12-17 narrowed it. `lib/fields.py:77` makes every block a command writes open with `aicd`, the two record templates open each block so, `skills/commit-pr-convention/SKILL.md` has a session end its commit with `AICD-Routing:`, the skills, agents, templates and READMEs name the method AICD, AI-Certified Development, `README.md:13-15` quotes the line and the tagline in the batch's words, and `docs/method/aicd.md` stands at the new path. Every link to `spec/iadd.md` stays, as the batch answered. Read at those coordinates; both searches of `frame/design.md` G15 printed nothing at the target (executed).

What matched: a record or a commit written before this release still reads. Every reader keeps both openers (`lib/fields.py:83-84`) and both trailer keys (`skills/code-review/scripts/chain_check.py:2414`, `skills/settle/scripts/no_item_commits.py:51`), and `tests/skills/test_chain_check.py:758` reads a record whose finding block opens with `iadd` under a close block opened with `aicd`. Read.

What matched: the tests protect the change, and the seams the diff touches are each held by a break the build ran. The seams this round listed from the diff are `lib/fields.py#INFO` to the readers and the writers' cases, `chain_check.py#TRAILER` and `KEYS` to the texts and the routing cases, the round template to `chain_check.py#round_read`, `evals/scripts/rule_cases.py` to the graders it writes, `lib/optin.py#MARKERS` to `hooks/core-start.py`, and `lib/core.py#HEADER` to its pins, plus the one case the diff replaced, the rehearsal of the move of `TRAILER`, whose replacement asserts `KEYS` holds both keys (`tests/skills/test_chain_check.py:5095-5101`). Each break stands in the phase records' `agentic mutate` lines as a claim, read; the runs printed `exit 2` are a failure stopped by `-x` under the runner's parallel workers, as `_pytest/main.py` raises `Interrupted` on `shouldstop`. No seam was left without a claimed break, so this round ran none.

What matched: the hook's output keeps its length. `skills/core/SKILL.md` is 9,697 characters at `43f758e6` and at the target (`wc -m`, executed), and `HEADER`, `MISSING` and the cap's line swap a four-letter word for another. The two sentences of the opening paragraph that changed add two characters and take two away.

What matched: the merge of the base at `9d5b1147` holds no resolution of its own (`git show --remerge-diff 9d5b1147` printed its header alone, executed), and the text it brought in names no spelling this work moves, as the G15 search at the target shows.

## Nits

| What differs | Location |
|---|---|

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether `agentic pr-checks` should name a workflow pinned to a release before v0.62.0, as `follows_no_record` names one with no record step. The frame neither decides nor leaves this, and no reader breaks on the silence once the texts of finding 1 state the break | `skills/implement/scripts/agentic.py:1731-1741` | the orchestrator |
| Whether Owlery reads a spelling this release moves, the hook's header `IADD core from` or the routing trailer, in its own repository | MichaelYcJo/owlery#1405 | the orchestrator |
| The broad gate over the target, the full suite and the repository-wide lint, labelled `unverified` by the build | `gaps.md` *Not verified* | the orchestrator |
| The cases on the platforms of `.github/workflows/test.yml` other than macOS | `.github/workflows/test.yml` | CI, read by the orchestrator |
| The behaviour suites with the changed graders, and their new baseline | `evals/behaviour/proofer/`, `evals/behaviour/inspector/` | the owner |

## Probes

| Command | Result |
|---|---|
| `python3 test_tmp_pinned_reader.py` in the clone at the target, first form, loading the target's `lib/fields.py` and the 0.61.1 scripts in one process | stopped at load: `lib/sibling.py` refused a second module named `blocks` in the process; nothing was read |
| `python3 test_tmp_pinned_reader.py`, second form, the target's writer in one process and the 0.61.1 readers in a child process | the target's `assemble` wrote a run block opened with `aicd`; the 0.61.1 `round_read` over the target's `templates/records/sdd-round.md` returned the one error "no round block: since #1198 a round record's fields stand in `iadd` blocks"; the 0.61.1 `checks_release.py` line printed the reading's object and not its fields, so its result is not taken from this run |
| `git grep --no-color --no-line-number -P '(?i)iadd' -- . ':!agentory/threads' ':!docs/experiments' ':!tests' ':!agentory/threads/1797483812-the-writers-take-the-aicd-spellings' \| LC_ALL=C sort \| diff - agentory/threads/1797483812-the-writers-take-the-aicd-spellings/frame/keep-4.txt` and `git ls-files -- ':(icase)*iadd*' ':!docs/experiments' ':!agentory/threads'` | both printed nothing and exited 0 |
| `python3 skills/code-review/scripts/chain_check.py --baseline 43f758e6 --root <clone> --worktree`, before this record was written | exit 0, six lines: no round record yet, no gate record, no inspection, the body not read; no notice at `frame/design.md` |
