# Review round 1: 1796339293-every-committed-screenshot-has-its-link

```iadd
target: ffba2ac6c against release/next
```

The round reviewed the branch at `ffba2ac6c` against its merge base with
the release branch, `f8d890656`, in a `git clone --no-local` of the branch
worktree. The range holds no merge of the base. The round read
`routing.md`, `frame/design.md`, `frame/plan.md`, `frame/questions.md`,
`gaps.md`, `changelog.md` and `trail/phases/phase-1.md` whole at the
target, the issue (#1730) and its one comment, and the diff of every file
the range changes outside the work item's directory. No earlier round
exists, so no verdict was carried from one.

Carried rather than re-established: Owlery's link grammar (G7) and its
count's result over the #518 body, the fetch of GitHub's blob at a
squashed commit (G15), and the #518 run of the phase's *Verified by* cell
(the phase record labels it `executed`). Re-established here: the git
behaviour G5 states, through the cases of `Test_newest` the round ran; the
build's links at Owlery's #537 head, by a run of this branch's
`pr_body.py` in the crafter's clone, read only; and the body arm's cases.

The crafter's account was read as claims. It claimed the frame's
handovers were built as stated; the round compared H1 to H5 with
`lib/screenshots.py` and `pr_body.py` word for word and found them kept
(see *Confirmations*). It claimed the further places that state the body's
layout were found by two searches and that the list is a sample; the
round found one more such place in a shipped skill (finding 2) and one
sentence of the policy root that `## Rule changes` does not reach
(finding 3). It flagged that the `--check` line `matches:` still says
"the records' text"; the round judges that line, and two more lines of the
same command, a defect (finding 1).

## Findings

### 1. `agentic pr-body` tells a person the part below the heading is the records' text when it holds the screenshots' links

```iadd
severity: should
kind: unforeseen defect
location: `skills/code-review/scripts/pr_body.py:1600-1603`, `skills/code-review/scripts/pr_body.py:1629`, `skills/code-review/scripts/pr_body.py:1490`, `tests/skills/test_pr_body.py:2648`, `tests/skills/test_pr_body.py:2601`, `README.md:314-315`
evidence: executed `python3 <clone>/skills/code-review/scripts/pr_body.py agentory/threads/1795925778-a-stage-on-the-approval-line-opens-its-record --body <scratch>/body537.md --check` at Owlery's #537 head; executed git grep -n -E "records give|records' own text|records' text|copy of the records|the records' copy|기록의 줄|records it copies" -- . ':!agentory/threads' ':!tests'; read `skills/code-review/scripts/pr_body.py:45`, `skills/code-review/scripts/pr_body.py:1569-1573`, `skills/code-review/scripts/pr_body.py:1484-1495`
```

Why it matters: the module docstring now says "The screenshots' links are
the one section no record holds" (`pr_body.py:45`), and the build rewrote
the `--check` help to "the records' and the screenshots' links"
(`pr_body.py:1572`). Three lines the command prints were left stating the
old fact. The `matches:` line at `pr_body.py:1600-1603` prints "and the
records' text below it" for every body. Run at Owlery's #537 head, over a
body whose `## Screenshots` section holds 18 links, it printed that line
ending in "and the records' text below it". The `wrote:` line at
`pr_body.py:1629` says the body was written from "`pr.md` and records". The refusal of a changed line at `pr_body.py:1490`
reads "the records give `- ![one.png](../blob/<commit>/...)`, the link of
`<path>`" for a retaken screenshot, which `tests/skills/test_pr_body.py:2648`
pins. A person who repairs from that refusal looks in the records for a
line that no record holds. `README.md:314-315` says the inspector checks
that the body "is `pr.md` and the records' own text", which a body with
screenshots no longer is. The search on the `evidence:` line is a sample
under contract rules 12 and 19: a sentence that says the same in other
words escapes it. It also printed `templates/setup/config.md:94`,
`skills/commit-pr-convention/SKILL.md:234`,
`docs/releasing/branch-and-release.md:373` and `agents/inspector.md:73-80`.
The round read each and judges that they hold: the first two speak of the
records' language, and the links carry none; the third says the body
holds the records' text, which stays true; the fourth calls the part the
copy the command checked. The `delete` branch's "which the records do not
give" at `pr_body.py:1493` names a line the body has and the composition
lacks, which stays true of a stale link; the fix leaves it.

```python
# skills/code-review/scripts/pr_body.py, _check, the `replace` branch:
        if tag == "replace":
            giver = (
                "git gives" if isinstance(below[j1][1], str) else "the records give"
            )
            why = f"reads `{said[i1]}`; {giver} {_source(below[j1])}"

# main, under --check, the line that says the body matches:
        said = f"agentic pr-body: {note}\n" if note else ""
        shots = " and the screenshots' links" if SHOTS.links(args.item, root)[0] else ""
        print(
            f"{said}matches: {args.body} is {_names(parts)} above `{HEADING}` "
            f"and the records' text{shots} below it"
        )

# main, the write form's last line:
    shots = " and the screenshots git carries" if links else ""
    print(
        f"{said}wrote: {args.body} from {args.item}'s {_names(parts)} "
        f"and records{shots}"
    )
```

Both printed lines keep their text where the work item has no screenshot,
so the pins `git grep -n -F "and records" -- tests/skills/test_pr_body.py`
lists, and the `matches:` pins at `tests/skills/test_pr_body.py:2536` and
`tests/skills/test_pr_body.py:2683`, stand as they are. The pin at
`tests/skills/test_pr_body.py:2648` reads "git gives" after the fix, and
the case at `tests/skills/test_pr_body.py:2601` gains an assertion on the
`wrote:` and `matches:` lines of the body that holds the links (contract
rule 14).
`README.md:314-315` reads: "checks that the pull request body `agentic
pr-body` wrote is `pr.md`, the records' own text and a link to each
screenshot the work item committed,".


```iadd
verdict: fixed 78de700cd
answer: the paste-ready fix applied, and its class read as the finding asks. The three printed lines now name what the body holds: the refusal of a changed line says "git gives" where the line is a screenshot's link and "the records give" where it is a record's; `matches:` ends "the records' text and the screenshots' links below it" and `wrote:` ends "and records and the screenshots git carries" where the work item has files git carries, and both keep their text where it has none, so the pins at `tests/skills/test_pr_body.py` 2536 and 2683 and the `and records` pins stand. `README.md` 314-316 reads as the record gives it. The class was listed by `git grep -n -E "records give|records' text|records' own text|and records" -- skills README.md lib`, each line read in its paragraph; it is a sample under contract rule 12. The `delete` branch's "which the records do not give" stays, as the round judged. `--check`'s help text already says "the records' and the screenshots' links". Cases: `Test_main.test_writes_each_committed_screenshots_link_and_refuses_a_body_without_it` now pins the `wrote:` and `matches:` lines of a body with links whole and the "git gives" refusal, and its `first` variable and `assert first != added` are gone; seen red at the base `pr_body.py`, where it failed. The no-screenshot lines of `test_names_a_local_mode_work_items_screenshots_it_cannot_link` pass unchanged. The `matches:` line reads `SHOTS.links` a second time (one `git ls-tree` and one `git log` for each file); the check already reads it in `compared`, and the line prints only after a pass, so the cost stands. Mutant: replacing `ls-tree -r -z HEAD` in `lib/screenshots.py` `listed` with `ls-files -z` fails `test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing` after its `git add`, where it passed before; restored from git with `git checkout lib/screenshots.py`. No sentence of `trail/phases/phase-1.md` or `gaps.md` states the old lines. The narrow set `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py tests/text tests/behaviour -q` gave 1636 passed, 19 skipped; `bin/agentic layout --check tests/lib/test_screenshots.py` read 1 file, 0 refused; `uvx ruff check` and `uvx ruff format --check` on the three Python files passed. Range read: `bin/agentic range agentory/threads/1796339293-every-committed-screenshot-has-its-link --from 0997b5e83 --out <scratch>/fix-1/range.txt --fix-pass` printed 436 lines, read to its last line, `| 2026-12-04 | The orchestrator no longer writes a screenshot's link into `pr.md`...` of `changelog.md`.
```

### 2. The commit and pull request skill still states the body's second part with no screenshots' section

```iadd
severity: should
kind: unforeseen defect
location: `skills/commit-pr-convention/SKILL.md:224-228`
evidence: executed git grep -n -E "pr-body|pr_body" -- skills agents templates hooks lib CONTRIBUTING.md evals/README.md, each line read in its paragraph; read `skills/commit-pr-convention/SKILL.md:219-235`, `skills/code-review/gate-to-pull-request.md:135-142`
```

Why it matters: `skills/commit-pr-convention/SKILL.md` *A work item has a
body in two parts* lists what `agentic pr-body` writes under the heading
in order: "the changelog fragment first, then `## Removes` of
`frame/design.md` and *Operational impact* of `frame/plan.md`, and the rest
inside one `<details>` fold." That is the same statement of the layout the
build rewrote in `skills/code-review/gate-to-pull-request.md:137-141`, and
after the build it is false for a work item with screenshots. The
orchestrator opens this skill before it writes a pull request. Reading
this sentence, it is told that a `## Screenshots` section in the body is
no part of what the command writes. Its wording breaks across lines, so the crafter's
`changelog.{0,120}fold` search, which reads one line at a time, did not
print it, and its `pr-body` search printed line 224 without the layout
being read as one (`trail/phases/phase-1.md` A26). `frame/plan.md` A26
leaves such a place to the build, so the ground is contract rule 19, not
a frame sentence. The search on the `evidence:` line is a sample under
contract rule 12. The round read every other line it printed and found
no other sentence that lists the second part's sections in order.
`skills/writing-style/outside-the-review.md:80` lists the records the second
part copies, and the links are no copy, so it holds.

```markdown
under that line from the work item's other records: the changelog fragment
first, then `## Removes` of `frame/design.md` and *Operational impact* of
`frame/plan.md`, then, where git carries files under the work item's
`screenshots/` at HEAD, a link to each, and the rest inside one `<details>`
fold. What `pr.md` and
```


```iadd
verdict: fixed 78de700cd
answer: `skills/commit-pr-convention/SKILL.md` 226-229 now lists "then the screenshots' links where the work item has committed any" between *Operational impact* and the fold, in place. The first wording copied `gate-to-pull-request.md`'s sentence for 25 words and `tests/text/test_no_passage_is_pasted_into_a_second_file.py` failed on it, so the sentence names the section in its own words and the layout stays stated at its home. The class was listed by `git grep -n -E "pr-body|pr_body|changelog fragment" -- skills agents templates hooks lib README.md`, each hit read in its paragraph; no other sentence lists the second part's order. The text suite passes in the set above.
```

### 3. `## Rule changes` leaves the policy saying the inspector withholds only where the part below the heading is not what the records give

```iadd
severity: should
kind: acted-on record
location: `agentory/threads/1796339293-every-committed-screenshot-has-its-link/frame/design.md:82-127`, `docs/forms/the-inspection.md:22`
evidence: executed git grep -n -F "or the part below it is not what the records give" -- docs agentory/threads; read `docs/forms/the-inspection.md:22`, `agentory/threads/1796181342-the-pr-body-copies-what-the-thread-holds/frame/design.md` `## Rule changes`
```

Why it matters: `docs/forms/the-inspection.md` *The inspection* ends its
first paragraph with the inspector's `agentic pr-body --check`, which
"withholds where the part above the line is not what `pr.md` and, where
the keys differ, `pr.<lang>.md` give, or the part below it is not what the
records give." After the build `--check` also exits 1 on a body that lacks
a screenshot's link (`pr_body.py#compared`, `tests/skills/test_pr_body.py:2601`),
and the links come from git's listing, not from a record. No operation of
this design's `## Rule changes` takes that sentence, and the one other
unsettled design that changes the section, `1796181342`, changes other
sentences of it (G12). The settle writes the section from `## Rule
changes`, so it would leave that sentence beside this design's `add`, which
says the links come from the tree, and a framer reading the policy is told
both that the inspector's check holds only the records' text and that the
pull request's check holds the links. `frame/plan.md` A26 sends a further
place inside the policy root to the framer, so the finding is located in
the frame. The search is on the sentence's own words and is a sample under
contract rule 19; the round read the rest of *The inspection*, and the
`add` and the `change` operations already reach its other sentences on the
body's layout.

```markdown
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: or the part below it is not what the records give.
  to: or the part below it is not what the records give and a link to each file git carries under the work item's `screenshots/` at HEAD.
```

```iadd
verdict: fixed 87d4e805d
answer: the framer's fold at `87d4e805d` adds to `frame/design.md` `## Rule changes` a `change` on `docs/forms/the-inspection.md` *The inspection* with the paste-ready `from`, and a `to` reworded so it reads one way: "or the part below it is not what the records and git's listing of the work item's `screenshots/` at HEAD give." The paste-ready `to` could be read as the part below being "not (what the records give and a link)" or as "not what the records give, and a link". The fold took two more sentences of the same class, each a policy sentence that the rule changes left saying the part below the heading comes from the records alone. The first is the bold sentence of *The inspection*: the `to` of the design's first operation on it now says the screenshots' links are those "which git's listing gives and no record holds". The second is in `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*: a new `change` makes the refusal name "the record's line, the fixed line or the screenshot's link the composition gives there". The class was listed by `git grep -n -i -E "pr-body --check|records give|records' copy|records' own text|records' text|what the records" -- docs`, and each line it printed was read in its paragraph. It is a sample under contract rule 12. `docs/forms/the-inspection.md` lines 56 to 58 and 68, `docs/running/what-a-script-gates.md` line 105 and `docs/checks/the-pull-request-check.md` lines 180 to 181 are already reached by the design's other operations or stay true. `docs/releasing/branch-and-release.md:373` and `docs/checks/the-stamp.md:54` speak of the records' text and the stamp, and stay true. A probe in a `git clone --no-local` of the branch, with the folded design copied in, parsed `## Rule changes` of `1796181342-the-pr-body-copies-what-the-thread-holds` and of this design with no error and no unread line. It then applied each operation of that design and then each of this one through `rule_changes.apply_op`, and every one was placed. Run again after the fold, the finding's search prints `frame/design.md:97`, the new operation's `from`. It prints this record's lines 151, 178 and 179, which quote the old words, and `docs/forms/the-inspection.md:22`, the sentence the settle rewrites from that operation. No other line of `frame/design.md`, `frame/plan.md` or `frame/questions.md` states the part below the heading as the records' alone. `frame/plan.md` A26 and the phase row of *Phases* stand: the rule changes are design text that the settle applies, and phase 1 builds nothing for them.
```

## Confirmations

What matched: H1 at `lib/screenshots.py:45` and `lib/screenshots.py:56-61`.
The line is `- ![{alt}](../blob/{commit}/{path}?raw=true)`. `encoded` keeps
the ASCII letters, the digits and `-._~/` and writes every other byte of the
UTF-8 encoding as `%` and two uppercase digits (`urllib.parse.quote_from_bytes`
with `safe="-._~/"`). The alt text is the path under `screenshots/`
(`lib/screenshots.py:138`). Read, and executed through
`tests/lib/test_screenshots.py` `Test_encoded` and `Test_links`.

What matched: H2 at `lib/screenshots.py:95-108`:
`ls-tree -r -z HEAD -- <item>/screenshots/` run with `-C <root>`, blobs
only, in git's order,
paths decoded with `surrogateescape` so `encoded` recovers the bytes. A
gitlink, a file on disk HEAD does not carry and a directory whose name
holds a glob character are each held by a case. Read and executed.

What matched: H3 at `lib/screenshots.py:117-120`:
`git --literal-pathspecs log -1 --format=%H HEAD -- <path>`, with
`lib/gitcmd.py#argv`'s `-c log.follow=false` and the other keys it fixes.
The commit after a commit of the records alone, after a merge of the base
and at a CI-style merge commit is the branch's, and G5's other shape names
the base's; `Test_newest` holds each, executed.

What matched: H4 at `skills/code-review/scripts/pr_body.py:1123-1137` and
`pr_body.py:1329-1333`: the section stands after the sections above the
fold and before `FOLD`, its heading `## Screenshots` at the other
sections' level, is never in `chosen`, and counts in `length`
(`pr_body.py:1304`). With no link, `_shots` gives no line, so the body is
the one composed before (`Test_module.test_accepts_the_section_after_the_operational_impact_above_the_fold`
asserts `compose(..., links=[]) == EXPECTED`). Executed.

What matched: H5. A changed or missing link is refused with the file's path
as git gives it (`pr_body.py:1409-1418`), at `--check` and in the body arm,
which calls the same `compared` (`skills/code-review/scripts/chain_check.py:2081`);
the refusal past the limit names `## Screenshots` and its length
(`pr_body.py:1322-1323`); `NOT_LISTED` joins the mark's note on the
`agentic pr-body:` line and changes no exit code (`pr_body.py:862-869`).
Executed through `tests/skills/test_pr_body.py` and the `Test_body` cases of
`tests/skills/test_chain_check.py`.

What matched: the `chosen` rows A1, A5, A10, A13, A15, A17, A18, A21 and A22
are built as they state. The reader of git's listing and history stands in
`lib/screenshots.py` alone. `pr_body.py` adds only the section's layout
(`_shots`), the note's joining (`_leads`) and the refusal's wording, which
are the body's own subject, and loads the module through `sibling.load`.
Read.

What matched: the gap the build filled, a file `ls-tree` lists for which
`git log` names no commit, is the builder's choice and no frame gap. No
reader breaks on it. A path-limited `git log` from HEAD names the commit
that brought any path HEAD's tree holds, a shallow clone's boundary commit
among them, so the flow makes no such state. The choice, no section and a
`NO_COMMIT` sentence with the exit code kept, matches what H5 does where
git cannot list. Read; the stand-in case
`Test_links.test_refuses_a_file_git_names_no_commit_for_writing_no_line`
was executed.

What matched: the two mutants `gaps.md` *Not done* names are equivalent.
Without the `inside(here, top)` guard of `_top`, `ls-tree` is handed a path
outside the repository and exits non-zero, which reads as `NOT_LISTED`, as
the guard's `None` does on POSIX. `HEAD` is `git log`'s default revision.
Read.

What matched: the departure from test-first order is disclosed in
`trail/phases/phase-1.md`, and each case the round read can fail against
the alternatives the frame rejected. `Test_newest`'s cases fail against a
link at HEAD (A6). The listing cases fail against a listing from disk. The
`Test_module` cases fail with the section's length left out, as the phase
record's mutants show. Read.

What matched: the single `refused:` line that names every file, 16,156
bytes at #518 by the phase record and 6,049 bytes at #537 in this round's
run, is the arm's existing reading of a run of inserted lines
(`pr_body.py#_run`), and S2 asks only that each file be named. The line is
long, and an inspector that copies it into its `Verdict:` line writes a long
line. That happens only where the body is stale at the inspector's spawn.
No finding.

What matched: security. A file name reaches git as an argument after `--`
under `--literal-pathspecs`, with no shell. On the body's line it is
percent-encoded, so no name puts a bracket, a `#`, a `<` or a line break
there. The body arm prints its refusals through `lib/console.py#annotate`,
whose `workflow_command` escapes `%`, `\r` and `\n`, so a name holding a
line break writes no workflow command in CI. Read.

What matched: at Owlery's #537 head `6a704ac90`, this branch's `pr_body.py`
wrote a body holding 18 links in one `## Screenshots` section, the number
`git ls-tree -r --name-only HEAD -- <item>/screenshots/` lists, and `--check`
over the body with the links taken out exited 1 on one line naming 18 files
by their paths. Executed, in the crafter's clone, which the run left
unchanged (`git status --short` printed nothing).

One sentence on the cases: in
`tests/skills/test_pr_body.py:2601`, the variable `first` and
`assert first != added` pin nothing, since `first` is the commit before the
shots were committed. `Test_listed.test_refuses_a_file_git_does_not_carry_at_head_and_says_nothing`
never stages its file, so a listing from git's index would pass it as one
from HEAD does. A `git add` before its assertion would hold H2's HEAD
against the index too.

## Not judged

| What | Location | Who answers |
|---|---|---|
| The broad gate at HEAD: the full suite, the repository-wide lint and the format check | `gaps.md` `## Not verified`, row 1 | the orchestrator, by `agentic gate` |
| The cases on Linux and Windows, among them a symbolic link checked out as a file and paths git gives in another encoding | `gaps.md` `## Not verified`, row 2 | the orchestrator, reading the pull request's `pytest (ubuntu-latest)` and `pytest (windows-latest)` legs |
| The #518 run of the phase's *Verified by* cell, Owlery's count over its body and the chain check with a payload: carried as the phase record labels it, not run again | `trail/phases/phase-1.md` *The run on the real path* | the orchestrator, on its runs on the real path |
| Whether GitHub renders each `../blob/<commit>/<path>?raw=true` link as an image in the pull request body | `lib/screenshots.py:45` | the person reading the pull request |
| A `--root` given to the chain check that is a subdirectory of the checkout, where `ls-tree` and `git log` read paths from that directory and not from the repository's top; the workflows pass the checkout's top | `lib/screenshots.py:71-78` | the orchestrator, if a repository's workflow ever passes another `--root` |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/lib/test_screenshots.py tests/skills/test_pr_body.py -q` in the clone | 211 passed |
| `bin/test tests/skills/test_chain_check.py -q -k Test_body` in the clone | 22 passed |
| `bin/agentic layout --check tests/lib/test_screenshots.py` | 1 file read, 0 refused, 0 declare no TARGET |
| `bin/agentic layout --pairs tests/lib/test_screenshots.py tests/skills/test_pr_body.py` | 2 files read, 0 pairs |
| `uvx ruff check` and `uvx ruff format --check` on `lib/screenshots.py`, `tests/lib/test_screenshots.py`, `pr_body.py`, `chain_check.py`, `tests/skills/test_pr_body.py`, `tests/skills/test_chain_check.py` | all checks passed; 6 files already formatted |
| this branch's `pr_body.py agentory/threads/1795925778-a-stage-on-the-approval-line-opens-its-record --body <scratch>/body537.md`, at Owlery's #537 head in the crafter's clone | exit 0; 18 lines opening `- ![`, as `ls-tree` lists 18 files |
| the same with `--check` over that body with its `- ![` lines taken out | exit 1; one `refused:` line of 6,049 bytes naming 18 files as `the link of <path>` |
| the same with `--check` over the written body | exit 0; the `matches:` line ends "and the records' text below it" |
| `python3 skills/code-review/scripts/chain_check.py --baseline f8d890656 --root <worktree> --worktree`, before the record | exit 0; no notice at a line of `frame/design.md` |
