# Review round 2: 1796339293-every-committed-screenshot-has-its-link

```iadd
target: 193f36450, fixes ffba2ac6c..193f36450
```

This is a verifying round. It read the diff from round 1's target,
`ffba2ac6c`, to `193f36450` in a `git clone --no-local` of the branch
worktree. The range holds no merge of the base. The diff changes
`skills/code-review/scripts/pr_body.py`, `README.md`,
`skills/commit-pr-convention/SKILL.md`, `tests/skills/test_pr_body.py`,
`tests/lib/test_screenshots.py`, the work item's `frame/design.md` (the
framer's fold `87d4e805d`) and the round 1 record with its close blocks.
The round read `routing.md`, `frame/design.md`, `frame/plan.md`,
`frame/questions.md`, `gaps.md`, `changelog.md`, `trail/phases/phase-1.md`
and `trail/rounds/round-1.md` whole at the target, and issue #1730 with its
one comment.

Carried from round 1 rather than re-established: Owlery's link grammar
(G7), the fetch of a blob at a squashed commit (G15), and the #518 run of
the phase's *Verified by* cell. Re-established here: the build's body at
Owlery's #537 head, with this target's `pr_body.py`, and the refusal
wording for a changed link and a changed record line in that body.

The fix pass's account was read as claims. It claimed the class of finding
1 was listed by a search and each line read; the round's search, which
adds the Korean wording, printed one more statement of the same fact
(finding 1). It claimed that replacing `ls-tree -r -z HEAD` with
`ls-files -z` in `lib/screenshots.py#listed` fails
`test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing` after its
new `git add`, "where it passed before". The round ran that mutant against
round 1's case: it fails there too, with `[]` for `kept.png`, because
`ls-files -z` prints no mode or type for `listed` to read. So that mutant
does not show the `git add` guard. The round wrote a mutant that lists the
index instead (`ls-tree -r -z` of the tree `git write-tree` gives). Round
1's case passes against it, and the case at the target fails. The guard
holds, and the false sentence stands only in a close's `answer:`, which no
later step acts on, so it grounds no finding.

## Findings

### 1. The Korean README still says the inspector checks that the body is `pr.md` and the records' text alone

```iadd
severity: should
kind: unforeseen defect
location: `README.ko.md:316-317`
evidence: executed git grep -n -E "records give|records' text|records' own text|and records|기록의 원문|기록의 줄|기록 원문|records it copies" -- . ':!agentory/threads' ':!tests'; executed bin/test tests/behaviour/test_both_editions_carry_the_same_folds.py -q (passes at the target); read `README.md:313-317`, `README.ko.md:312-318`, `CONTRIBUTING.md:487-492`
reopens: round-1#1
```

Why it matters: the close of round 1's finding 1 does not hold for the
README. The fix rewrote `README.md:314-316` to say the inspector checks
that the body "is `pr.md`, the records' own text and a link to each
screenshot the work item committed". The Korean edition states the same
fact at `README.ko.md:316`: "`agentic pr-body` 가 쓴 pull request 본문이
`pr.md` 와 기록의 원문 그대로인지 확인한 뒤". That sentence tells a
Korean reader that the body is `pr.md` and the records' text and nothing
else, which a body with screenshots no longer is.
`CONTRIBUTING.md:487-492` asks that both READMEs move together and tell the
same story. Its check, `tests/behaviour/test_both_editions_carry_the_same_folds.py`,
reads only the heading outline, and it passes at the target with the line
unchanged. So no check catches the gap. The fix pass's search ran over
`skills README.md lib` and did not reach `README.ko.md`, and round 1's
paste-ready fix named only `README.md`. The search on the `evidence:` line
is a sample under contract rules 12 and 19, since a sentence that says the
same in other words escapes it. It printed one more line no fix reached,
`skills/implement/scripts/agentic.py:167`, the subcommand's one-line help,
"write a pull request body from a work item's pr.md and records". The round
weighed it and opens no finding on it: it names the command's inputs for a
person picking a subcommand, and no reader acts otherwise on it. The other
lines the search printed were read in their paragraphs and hold, as round 1
judged for `templates/setup/config.md:94`,
`skills/commit-pr-convention/SKILL.md:235` and
`docs/releasing/branch-and-release.md:373`.
`docs/forms/the-inspection.md:22` is reached by `## Rule changes`.

```markdown
`agentic pr-body` 가 쓴 pull request 본문이 `pr.md`, 기록의 원문, 그리고
작업 항목이 커밋한 스크린샷마다 하나씩 단 링크 그대로인지
확인한 뒤 판정을 씁니다.
```

The snippet replaces `README.ko.md` lines 316 and 317 up to "판정을
씁니다." and keeps the rest of line 317 as it stands.

```iadd
verdict: fixed 1f97edf70
answer: The orchestrator applied the record's snippet to `README.ko.md` as written. `tests/text/test_the_rules_have_one_owner.py#test_the_readmes_do_not_have_the_proofer_read_pr_md` pinned the old Korean words "`pr.md` 와 기록의 원문 그대로인지" and failed on the fix (1 failed, 451 passed over `tests/text`, the wrap case and the two-editions case); its third assertion now reads the new words "본문이 `pr.md`, 기록의 원문, 그리고", and the same run gave 452 passed. The class is the sentence that states what the inspector checks the body against in either README: `README.md:314-316` was fixed in 78de700cd and `README.ko.md:316-318` here; the record's search found no third. `skills/implement/scripts/agentic.py:167` stays, as the round judged.
```

## Confirmations

```iadd
confirms: round-1#2
```
What holds: `skills/commit-pr-convention/SKILL.md:226-229` lists "then the
screenshots' links where the work item has committed any" between
*Operational impact* and the fold, in the order `pr_body.py` composes. The
words are its own, so `tests/text/test_no_passage_is_pasted_into_a_second_file.py`
passes, executed. The sentence still opens the second part as "from the
work item's other records". A reader acts the same on it, so it is no
finding. Read and executed.

```iadd
confirms: round-1#3
```
What holds: the fold `87d4e805d` adds a `change` on
`docs/forms/the-inspection.md` *The inspection* whose `to` reads one way,
"or the part below it is not what the records and git's listing of the
work item's `screenshots/` at HEAD give.". It also adds a `change` on
`docs/checks/the-pull-request-check.md` for the refusal's wording and
rewords the first operation's `to`. A probe parsed every unsettled design's
`## Rule changes` in the clone and applied the other designs' operations
before this one's. This design's eleven operations parsed with no error and
no unread line, and each was placed. The resulting *The inspection* holds
the new sentence and no longer holds "or the part below it is not what the
records give.". The resulting *What the check reads at the pull request*
holds the new refusal wording. The probe applied the other designs in
directory order, not merge order, and some of their operations were not
placed in that order. None of them is this design's, and the settle orders
them by merge. No frame sentence contradicts the fold:
`frame/questions.md`'s line on rule changes, `gaps.md` `## Not verified`
row 3, which names the same four files, and *Phases* row 1 all still hold.
G11's "so they hold as they stand" of `README.md` is a *Grounding* row
dated to `9d0b33a2e`. It is not among the records a later step acts on.
Executed and read.

What holds of round 1's finding 1, beside the part finding 1 above reopens:
the three lines `pr_body.py` prints now name the screenshots' links where
the work item has any. The refusal of a changed link reads "git gives"
(`pr_body.py:1490`), `matches:` ends "and the records' text and the
screenshots' links below it" (`pr_body.py:1601-1605`), and `wrote:` ends
"and records and the screenshots git carries" (`pr_body.py:1631-1635`). At
Owlery's #537 head, this target's `pr_body.py` wrote 18 links and printed
that `wrote:` line, and `--check` printed that `matches:` line. Over the
same body with one link's commit changed and one record line edited,
`--check` refused the link with "git gives … the link of `<path>`" and the
record line with "the records give". The case
`Test_main.test_writes_each_committed_screenshots_link_and_refuses_a_body_without_it`
was shown red three times, once with each guard alone removed: the
`wrote:` pin failed against round 1's `pr_body.py`, the `matches:` pin
failed with `shots = ""`, and the "git gives" pin failed with `giver`
fixed to "the records give". Each failing line was read for its guard. The
body arm's cases (`tests/skills/test_chain_check.py -k Test_body`) pass,
and the pin of "the records give" for a record line at
`tests/skills/test_chain_check.py:4168` stands. `README.md:314-316` reads
as round 1 gave it. Executed.

What matched: the new units of the fix diff. `giver` reads the source of
the composition's line, `below[j1][1]`, which `_shots` sets to the file's
path for a link and `_fixed` sets to None for the section's heading and
opening line. So a changed `## Screenshots` heading or `SHOTS_FROM` line is
refused as "the records give `…`, a fixed line", the wording every fixed
line had before this work. The words "a fixed line" tell the reader no
record holds it, and the repair is the same run of `agentic pr-body`, so
this is no finding. The `matches:` line calls `SHOTS.links` a second time
only after `compared` passed, in the same checkout and with the same
arguments `_leads` used, so it answers as the composition did unless the
tree moved between the two calls. Read.

What matched: the frame against issue #1730 once more. Its *Done when*
asks that `agentic pr-body` or the chain check refuse a body and name each
file that has no link at a commit that holds it. The frame does both
through one composition (A1). A body lacking a link, or linking another
commit, is refused with the file's path (H5, S2, S3). The owner's comment
asks for the links to be composed from the tree, which H2 and H3 do. The
frame is stricter than the issue in one place: a link at an older commit
that also holds the file is refused, since only H3's commit composes. That
blocks more, and `frame/plan.md` *Operational impact* names the direction.
Read.

What matched: the `git add` the fix added to
`Test_listed.test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing`
holds H2's HEAD against the index, as the probe described above shows.
The deleted `first` variable and its assertion pinned nothing, as round 1
said. Executed.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check | `gaps.md` `## Not verified`, row 1 | the orchestrator, by `agentic gate` |
| The cases on Linux and Windows, among them a symbolic link checked out as a file and paths git gives in another encoding | `gaps.md` `## Not verified`, row 2 | the orchestrator, reading the pull request's `pytest (ubuntu-latest)` and `pytest (windows-latest)` legs |
| The #518 run of the phase's *Verified by* cell, Owlery's count over its body and the chain check with a payload: carried, not run again | `trail/phases/phase-1.md` *The run on the real path* | the orchestrator, on its runs on the real path |
| Whether GitHub renders each `../blob/<commit>/<path>?raw=true` link as an image in the pull request body | `lib/screenshots.py:45` | the person reading the pull request |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py -q` in the clone | 211 passed |
| `bin/test tests/skills/test_chain_check.py -q -k Test_body` in the clone | 22 passed |
| `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py tests/behaviour/test_both_editions_carry_the_same_folds.py -q` in the clone | 12 passed |
| `uvx ruff check` and `uvx ruff format --check` on `pr_body.py`, `tests/skills/test_pr_body.py` and `tests/lib/test_screenshots.py` | all checks passed; 3 files already formatted |
| the screenshots case of `Test_main` with `pr_body.py` taken from `ffba2ac6c` | 1 failed, at the `wrote:` pin, `tests/skills/test_pr_body.py:2621` |
| the same case with the `matches:` line's `shots` set to `""` | 1 failed, at the `matches:` pin, `tests/skills/test_pr_body.py:2635` |
| the same case with `giver` set to "the records give" | 1 failed, at the "git gives" pin, `tests/skills/test_pr_body.py:2652` |
| `test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing` against a `listed` that lists `git write-tree`'s tree (the index), at the target and with the case from `ffba2ac6c` | fails at the target; passes with round 1's case |
| the same case from `ffba2ac6c` against the fix pass's `ls-files -z` mutant | fails, `([], None)` for `kept.png` |
| `<scratch>/test_tmp_rule_changes.py <clone>`: `rule_changes.parse` of every design under `agentory/threads/`, then `apply_op` of the other designs' operations and then this design's | this design: 11 operations, no error, no unread line, each placed; the result holds the fold's two new wordings and not the old sentence |
| this target's `pr_body.py agentory/threads/1795925778-a-stage-on-the-approval-line-opens-its-record --body <scratch>/body537.md`, then with `--check`, at Owlery's #537 head `6a704ac90` in a clone of the crafter's Owlery clone | exit 0 with the `wrote:` line naming the screenshots; 18 `- ![` lines, the number `git ls-tree` lists; `--check` exit 0 with the `matches:` line naming the screenshots' links |
| `--check` over that body with one link's commit set to forty zeros and one record line edited | exit 1; the link refused with "git gives", the record line with "the records give" |
| `python3 skills/code-review/scripts/chain_check.py --baseline origin/release/next --root <worktree> --worktree`, before the record | exit 0; round 1's findings 1 and 2 and its target behind HEAD each read as owing a verifying round; no notice at a line of `frame/design.md` |
