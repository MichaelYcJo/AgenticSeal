# Release checklist

The sequence in `docs/releasing/branch-and-release.md`, as the list to work down on the
day. That document says why each step exists; this one says what to type and
what to look at before the next step.

`X.Y.Z` is the release. Nothing below names a real version, because
`tests/behaviour/test_release_hygiene.py` refuses a loaded document that names the one
running.

## Before starting

- [ ] Every work item of the release is squash-merged into `release/next`
      and no check of its pull request was red **at the commit that
      merged**. The rulesets hold the `lint`, `broad gate` and `release`
      jobs there (`docs/releasing/branch-and-release.md` *Work accumulates
      on a release branch*), so the look is for the checks no ruleset requires.
      A merge pressed while a later push was still on its way takes the
      earlier commit; the corrections then need a pull request of their
      own.
- [ ] Merge the release branch into a work item's branch only when the
      branch needs something the release branch holds; the squash discards
      the merge commit either way.
      **Never rewrite a work item's branch, for any reason: no rebase, no
      amend and no forced push.** `skills/implement/SKILL.md` *A work
      item's branch is never rewritten, and a correction is a new commit*
      states the rule and its reason.
- [ ] **`plugin.json` on `release/next` moves to the number the
      release's commit subjects read, in the last pull request into
      it**: the settle's below where the release settles, and otherwise
      one that moves the version alone
      (`docs/releasing/branch-and-release.md` *Cutting a release*). A
      release holds what merged when it is cut, and the milestone's title is
      the number the owner approved at the start of the run. After
      `git fetch origin`, this prints the number:

      ```bash
      HEAD_SHA=origin/release/next REPO=<owner>/<repo> \
        python3 .github/scripts/release_completeness_check.py
      ```

## Settle what earlier releases left behind

`skills/settle/SKILL.md` *When it runs* says when the settle runs. A release
whose owner has not called the settle skips this step.

```bash
agentic settle
agentic settle --apply
agentic fold
```

The first prints each group of released work items whose commits changed one section, in
merge order, and every open row of every released record.
`skills/settle/SKILL.md` *The settling session's procedure* states what the settling
session does between `agentic settle` and `agentic settle --apply`. A named directory is
read and never written (`docs/checks/the-fold.md` *The fold, and what tells it from a
deletion*). The second removes every released work item directory whose record holds no
open row and whose version's published note carries its entry where the repository's
notes are built from the fragments, and names any it keeps with why. The owner repairs
the note of a directory kept for its note before a later `--apply` removes it.
`agentic fold` then reads the documents the settle wrote, and names each one past its
ceiling as one to split (`skills/settle/SKILL.md` *A document past its ceiling is split,
never trimmed*). The owner reviews the settle's pull request.

**A settle is not a work item**:
it opens no directory under `agentory/threads/`, and each of its commits
carries the trailer `AICD-Routing: no work item`, the
recorded form of the routing question's `direct` answer
(`skills/commit-pr-convention/SKILL.md`). It owes an answer for every check
in this repository carrying a population floor over `agentory/threads/`.

**Before `agentic settle --apply`, the settling session counts, for each released work
item routed through the review chain, the findings, the findings that carry a
`regression:` or `reopens:` line, the findings whose finding block names only paths
under `agentory/threads/` on its `location:` line, and the rounds, and posts the four
numbers as a comment on the open `flow-baseline` issue.**
`python3 .github/scripts/finding_counts.py` prints the four as the table the
comment carries, one row per such work item. It reads each round record through
`skills/code-review/scripts/chain_check.py#record_findings`, the reader the
pull-request check holds a record to. So a finding is counted once: by
its `### <n>. <symptom>` section that holds a finding block, by that block's
`regression:` or `reopens:` line, and by that block's `location:` line alone. A close
block's `location:` names where the fix went, not where the defect shows, and the count
does not read it. A work item whose record the reader refuses a line of reads `not read`
in its finding cells, and the refusal is printed under the table, because a count that
skipped a refused finding is a wrong number. The four numbers measure records that
restate one another, and #1148 is the reason they are counted. A records-alone count
that does not fall is no verdict. The count is expected to fall, so a count
that holds level is read as one that rose: it is a row for the judgment
`docs/running/measuring-a-run.md` *A band flags a reading for judgment, and a judgment
decides whether it is worse* asks, because a release's mix of work moves the count as
well as stale copies do. A stale copy is a record that restates a fact another record
holds and was left as it stood when that source changed. The settling session's
comment names the work items whose records-alone findings kept the count up, and
says of each such finding whether it found a stale copy. The count is `worse` only
where stale copies are what kept it up. Where it is, the session files one issue that
names each such stale copy, the record it stood in, and the file the lesson belongs in.
An issue naming that file is where `skills/implement/reports-and-lessons.md`
*Orchestrator: where a decision or a lesson is written* writes a lesson whose home no
work item in progress changes. The step is this repository's and ships to no user:
the plugin's settle procedure (`skills/settle/SKILL.md` *The settling
session's procedure*) does not
take it, because the reader of the four numbers is this repository's owner and most
installed repositories keep no `flow-baseline` log.
check: tests/github/test_finding_counts.py

**What `agentic settle --apply` removed is committed before anything switches that
checkout to another branch.** `--apply` deletes each directory from the working tree
and stages nothing, and `git switch` exits 0 over an unstaged deletion while it
restores every deleted file that differs between the two branches, saying nothing
about it. A
comparison with another ref runs in a `git worktree` of that ref.

**Before `agentic settle --apply`, the settling session reads the dry
run's *The judgments* and the counts of *The judgments earlier settles
removed*, prints the earlier rows where step 5 of
`skills/settle/SKILL.md` *The settling session's procedure* says so, and
rewrites a section where the same kind of judgment came back, within
this release or over several, or cost rounds each time it was made.**
Step 5 also says where a kept correction of the person's goes.
*The judgments* holds the orchestrators' rows from every released
`frame/plan.md`, grouped by the document each row stands on. *The
judgments earlier settles removed* counts, for each document and
release, the rows of the plans the two newest removing commits deleted,
read from the history. `agentic settle --all-earlier` counts the older
ones too, and `agentic settle --earlier-rows` prints the rows
(`skills/settle/SKILL.md` *What the dry run shows*). The pull request body
names each kind that recurred across releases with the releases it
recurred in. The rows
leave the tree with their directories at `--apply`, and the history
keeps them for the next settle, so nothing is kept beside the tree to
carry them; `skills/core/SKILL.md` *A judgment stands on a source
document, and is written down with both* says the guidance improves from
that record and not from memory.

## The release pull request

```bash
gh pr create --base main --head release/next \
  --title "release: X.Y.Z symptoms: <the symptoms the release answers>" --body-file <file>
```

**The orchestrator opens the release pull request once the pull request that
moves the version has merged into `release/next`, and the owner's one
required act at a release is its merge.** The reads below and the boxes of
*After the merge* are reports that fail nothing. A release pull request
opened earlier takes each later squash merge into the branch as a push to
its head. Its `tests` run then reads a tree the merged pull request tested
on its own merge ref only where nothing else merged into the branch after
that test started, since `main` stays where `release/next` last merged into
it, and nothing else moves it. Where something did, the run is the first to
read the two together, and the one run after the last merge reads them
together as well. Opened after the last merge, it runs `tests` once, on the
tree the release ships, and what no pull request into `release/next` runs
answers once: the `tests` workflow's ubuntu 3.14 and macOS legs,
`release-report`, the `hygiene` workflow's version step and release check,
and every `pytest` leg on the moved version. A pull request into a release
branch that changes `.claude-plugin/plugin.json` and no other path runs no
`pytest` leg (`.github/scripts/version_only.py`), so the pull request that
moves the version runs none. A defect that only the ubuntu 3.14 leg
meets, or only the macOS leg meets where it reports before the merge, or
only the moved version meets, such as a loaded document that
`tests/behaviour/test_release_hygiene.py` refuses for naming a version
at or above the running one, is fixed by a pull request into
`release/next`, which the release pull request's next run reads, and at
whose push the number is read again. A defect the macOS leg reports
after the merge is an issue for the next release (*After the merge*). A
dispatch of `tests` runs neither the ubuntu 3.14 nor the macOS leg
unless it is given `-f wide=true` or its branch is under `release/`, so
the release pull request is where those legs first read a release's
code. The orchestrator reads that moment from two commands after `git
fetch origin`. `gh pr list --base release/next --state open` lists no
pull request; a settle's pull request closes no issue, so only this
command sees it. And the release check exits 0 and prints the number its
subjects read beside the
version `plugin.json` holds, run as
`python3 .github/scripts/release_completeness_check.py` with
`HEAD_SHA=origin/release/next` and `REPO` set to what
`gh repo view --json nameWithOwner --jq .nameWithOwner` prints. Where it
fails, its `::error::` line names the repair: a `plugin.json` moved to a
number the subjects do not read, or a `merged: next` label on an issue the
branch does not carry. The same run prints one line about the open
release milestone, which opens with `milestone agrees:`,
`milestone mismatch:`, `milestone absent:` or `milestone not read:` and
changes no exit code. The orchestrator acts on `milestone mismatch:` at
this moment alone, with no pull request into `release/next` open, because
the number read and the title differ through most of a release's life: it
names the mismatch at the top of the release pull request's body with the
number the release ships at, and after the owner's merge renames the
milestone to that number, with the reason in its description, before it
closes it. `milestone absent:` and `milestone not read:` are named in the
body as well, since nothing was compared. A pull request squashed into
`release/next` while the release pull request is open ships with it.
check: tests/github/test_release_completeness_check.py

Press ***Create a merge commit***, never squash: the review records name the
release branch's commits on their `target:` lines, and a squash discards
them.

**The release pull request is waited on by its required checks, and never
on the macOS leg.** The macOS leg runs in `pytest-macos`, a job no other job
needs, so `broad gate` passes without it. `agentic pr-wait <N>`, and
`gh pr checks <N> --watch` without `--required`, read every check and so
wait for macOS; neither is used at this pull request. The wait is these
four commands, `<N>` being the pull request:

```bash
gh pr view <N> --json headRefOid,mergeable
until gh pr checks <N> --required --json name --jq '.[].name' | grep -qx 'broad gate'; do sleep 20; done
gh pr checks <N> --required --watch
gh pr checks <N> --required --json name,bucket --jq '.[] | select(.bucket != "pass") | [.name, .bucket] | @tsv'
```

Read what the first prints before the others run: `headRefOid` is the commit
`origin/release/next` holds, and `mergeable` reads `MERGEABLE`. Where it
reads `UNKNOWN`, GitHub has not computed it yet, and the first command is run
again. GitHub starts no run for a pull request that conflicts with `main`, so
`broad gate` is never listed there, and the conflict is resolved first. The
loop stands before the watch because GitHub lists `broad gate` only once the
jobs it needs have ended, so a watch started earlier can end with `lint` and
`release` alone. The required checks have passed where the last command exits
0 and prints nothing. It names each required check that did not pass. The
watch's own exit code is not that answer, because it is 0 on a check that was
cancelled, as GitHub cancels a job no runner took. A cancelled check is
answered by a rerun of the failed jobs of its run, and the commands are run
again. A push to the open release pull request cancels the run of the older
head, macOS among it, so the commands are run again once the pull request's
head is the pushed commit.
check: tests/text/test_ci_gives_the_checks_what_they_need.py

**Once the required checks have passed, the orchestrator reads the macOS leg
and tells the owner its state when it hands the pull request over.** This
prints the leg's status, conclusion and address at a commit, `<commit>`
being the pull request's head:

```bash
gh api 'repos/{owner}/{repo}/commits/<commit>/check-runs?per_page=100' --jq '.check_runs[]
  | select(.name | startswith("pytest (macos"))
  | [.status, .conclusion, .html_url] | @tsv'
```

`completed` with `success` is a pass. `completed` with `failure` is a leg
that ran and failed. `completed` with any other conclusion, `cancelled` and
`timed_out` among them, gives no result of the suite. Any other status is a
leg that has not reported. A rerun is `gh run rerun <run> --failed`, `<run>`
being the number after `runs/` in the address, and GitHub takes it only once
the run has ended. What follows from each state:

- **The leg passed.** The orchestrator tells the owner that macOS passed.
- **The leg waits or runs.** The orchestrator hands the pull request over,
  says that macOS has not reported, and waits for nothing.
- **The leg failed.** The orchestrator reads the log. A failing case the
  release's code caused is named to the owner at once and is fixed by a pull
  request into `release/next`, as a defect of ubuntu 3.14 is. No check holds
  the merge, which stays the owner's. A failure the code did not cause is
  rerun once.
- **The leg ended with no result**, not taken by a runner or past its time.
  The orchestrator reruns it once, does not wait for the rerun, and says at
  the hand-over that macOS has not reported.

check: tests/text/test_ci_gives_the_checks_what_they_need.py

**Read the release table before the merge.** The pull request's
`tests` run carries it in the `release-report` job's summary, under
*Against vA.B.C*: each agent's preload bytes, the suite's seconds,
each leg's minutes and each document's bytes, beside the same reading
at the last release tag. Each preload and each document also carries
its change since an older release tag, a fixed number of releases
before the last one, which the job's step sets and the column's header
names. So growth split across releases in small steps shows as one
total. Under the table stand each test file's priced cases and seconds
at the tag and now. It fails nothing, and no row of it is a verdict.
The table has no band, so a preload or a document that grew since
either tag is a row for the judgment `docs/running/measuring-a-run.md`
*A band flags a reading for judgment, and a judgment decides whether it
is worse* asks. The orchestrator writes that weighing in the pull request's
body, and opens an issue only for a row the weighing judges `worse`. A
leg's minutes compare one run with one run and swing on the same code,
so they are read and never acted on alone. The table waits for no macOS
leg: where the leg had not ended when the table was drawn, the macOS row's
*Now* cell reads `no run found`, and the leg's minutes stand on its own
check.
check: tests/github/test_release_report.py tests/text/test_the_release_table_reads_two_trees_and_fails_nothing.py

**Each release clears what grew.** The test file rows are a report and never
a ceiling: a heavily exercised module needs the cases it needs. The owner
reads the rows whose seconds or cases grew most since the tag and sweeps each
such module with one `bin/agentic mutate` call carrying a mutant per class,
for cases that kill nothing another case does not. The sweep's cuts land in
a work item of the next release with one line per cut case, the shape
`CONTRIBUTING.md` *The test layout* gives.

**Before the owner merges the release pull request, the orchestrator posts
the segment readings no run posted, one command per work item the release
ships.** It lists the work items as the `routing.md` files the release
branch adds after the newest tag `main` holds:

```bash
git diff --name-only --diff-filter=A \
  "$(git describe --tags --abbrev=0 origin/main)..origin/release/next" \
  -- 'agentory/threads/*/routing.md'
```

For each directory listed, it runs
`agentic cost --work-item <that directory> --post --says <file>`. The file
holds its sentence on what that work item's readings say, read against the
work item's records. The command posts on the work item's pull request,
leaves out each segment a comment there already names, the run's own
comment among them, posts the rest, and posts nothing where no segment is
left. Where no segment transcript on this machine names the work item, the
comment says so. It runs before the merge because the merge's push
publishes the release note, which gathers the readings the release's pull
requests hold at that moment and is never published again. It runs at the
release and not at the settle, because a settle can cover several releases
whose notes are already published. No CI step can run it, because the
transcripts are on the machine that ran the work and on no runner.
check: tests/skills/test_session_cost.py tests/skills/test_reading_pull.py

**Where the release carries settles alone, the release pull
request's body is its release note.** A settle writes no changelog
fragment, so the publish workflow puts the body of the release pull
request whose merge commit the tag names where any other note carries
the fragments (`docs/releasing/branch-and-release.md` *Cutting a
release*). The orchestrator writes that body for a user reading the
note: what the release changed, and what it costs an installed
repository. A sentence in it saying that the note is still to be
written would be published with it.
check: tests/github/test_publish_release_note.py

### What a release pull request is held to

**A loaded file naming a version at or above the running one is a timer.** A
document that names a version which does not exist yet goes red on the commit
that writes it rather than on the release that ships it, so the refusal covers
every version at or above the running one rather than the running one alone,
less the versions this repository has tagged: on `release/next`, until the
release's last pull request moves the version, the running version is one that
has already shipped, and a tag is what says so. Three exemptions, each
argued where the rule is: the illustrative version, records of a moment
under `docs/experiments/`, and a version belonging to another product.
**The illustrative version is `1.2.3`, and a document that needs a version
as an example writes it**, saying beside it that the number is not real.
`1.2.3` is a version this repository has neither shipped nor is shipping,
so it names no release and is exempt in every loaded file. **A version
below the running one, or one this repository has tagged, is history and
is kept**, which is what lets a document say which release an issue
shipped in. The tag decides, never `plugin.json`, for the reason above.
check: tests/behaviour/test_release_hygiene.py

**A contributor whose base is wrong is told the base is wrong.** The
procedure a contributor needs is the first thing in the contributing guide,
not the fourth: which branch to base on and how to find it, what they do, and
what they are not asked to do. A pull request template carries the
base-branch fact itself rather than only a link, because its whole advantage
is that it reaches somebody who opened no document, and the refusal message
of the check that fires on a wrong base says which fact is wrong.
check: tests/behaviour/test_the_release_check_watches_what_ships.py tests/behaviour/test_the_contributor_has_a_procedure.py

## After the merge

```bash
git fetch origin --tags
git describe --tags origin/main   # names the release, not "<tag>-N-g<sha>"
```

`docs/releasing/branch-and-release.md` *Cutting a release* says why the tag has to
name the release.

Two acts come after the tag: publishing the release note, and telling the
plugin directory. The first box carries the command that answers it; the
second carries the command that reads what a script can and names the page
that answers the rest, because a box a reader cannot act on is the same
defect one layer up.

```bash
gh release view vX.Y.Z                              # did the note publish
python3 .github/scripts/plugin_directory_check.py   # what the marketplace files hold
```

- [ ] **A GitHub Release exists at `vX.Y.Z`**, by `gh release view vX.Y.Z`.
      The merge's push to `main` fires
      `.github/workflows/publish-release.yml`, which tags the merge commit
      `vX.Y.Z` and publishes the note in the same run. What a published
      note holds, and where its title comes from, is
      `docs/releasing/branch-and-release.md` *Cutting a release*. **This
      box confirms the workflow fired; it is not where the note gets
      written.** Nothing there means the job went red or never ran, and
      `gh run list --workflow publish-release.yml` says which. A run that
      created no tag says why on its tag step's `no tag:` line: the push
      did not move `plugin.json`'s version, which the release's last pull
      request into `release/next` owed, or `vX.Y.Z` already names another
      commit. The job fails where GitHub refuses the tag; for a tag whose
      range added no changelog fragment the previous version tag does not
      already hold and carries more than settles, as
      `docs/releasing/branch-and-release.md` *Cutting a release* reads a
      range; for a range of settles alone whose release pull request
      cannot be read or has an empty body; for a `v*` tag that is not
      `vX.Y.Z`; and when a `gh` call it makes fails. A
      title that is the bare tag name is not one of them: the tagged commit
      held no `release:` line the job could read, and its log gives the
      shape it expected and the line it found. Where the job log says one
      of the release's pull requests could not be read, the note went out
      with no summary of the pull requests: the theme line and the
      fragments, or for a range of settles alone the release pull
      request's body with no theme line. One `gh release edit` repairs
      either. After
      the note, the same workflow's `mark` job attaches `mark.png` and
      rewrites the header, as `docs/releasing/branch-and-release.md`
      *Cutting a release* says. Where the header still
      shows the counts as text, the `mark` job's log says why on a
      `::warning::` line: the suite at the tag did not pass or its counts
      could not be read, the icon could not be copied, a `gh` call failed,
      or the header was not in the note as generated: edited before the job
      reached it, already replaced by an earlier run of the job, published
      without one, or the pull requests moved between the two lists. A
      value of `agentory/config.json`'s `Release note inspection mark` key other than
      `yes` is named on a `::warning::` line of its own, and the results go
      in without the image. That job never fails the release. To mark one
      by hand, from a checkout at the tag,
      run the suite with the broad gate's recorder loaded
      (`PYTHONPATH="$PWD/skills/verify/scripts/pytest_record"`,
      `PYTEST_ADDOPTS='-p agentic_pytest_record'`, and
      `AGENTIC_RECORD_DIR` and `AGENTIC_RECORD_KEY` naming a directory
      that exists and a key you choose), then run
      `DRY_RUN=1 python3 .github/scripts/release_mark.py` with `TAG`,
      `REPO`, `SUITE_RECORDS` (that directory) and `SUITE_KEY` (that key)
      set; attach the PNG it names, where it names one, with
      `gh release upload`, then apply the note it prints with
      `gh release edit --notes-file`.
- [ ] **A macOS leg that had not passed by the merge has been read.** The
      orchestrator runs the macOS command of *The release pull request* at
      the release pull request's head. Where that leg neither passed nor
      failed on a case the release's code caused, it runs the command at the
      merge commit, which
      `gh pr view <N> --json mergeCommit --jq .mergeCommit.oid` prints: the
      push to `main` runs the same tree. Where the leg of the push waits or
      runs, this box stays open and the leg is read again once its run has
      ended, and nothing is held by it. A leg that passed, at either commit,
      ends the read. A failing case the release's code caused, at either
      commit, is an issue for the next release, and the owner is told. Where
      the leg of the push ended with no reading of the release, not taken,
      past its time or failed for a reason the code did not cause, it is
      rerun once and read once that run has ended. Where the rerun gives no
      reading either, the owner is told that no macOS run read the release.
      check: tests/text/test_ci_gives_the_checks_what_they_need.py
- [ ] **The marketplace files and the directory's page have been read**, by
      `python3 .github/scripts/plugin_directory_check.py`. It reads the two marketplace
      files on GitHub and says, per file, whether this plugin has an entry, which commit
      the entry pins, and whether that commit is an ancestor of `main` or of `dist`,
      naming the one that holds it. **It reports and never fails**, for the reason
      `docs/releasing/branch-and-release.md` *Cutting a release* gives. Those files
      are not the directory,
      the catalog people browse inside Claude, and the directory is readable from
      nowhere a script can reach, so the command ends by saying it was not read and
      printing the address of the page that answers for each kind of listing: the
      portal's Submissions page, and the Console page. The
      Submissions page sits behind the owner's login, and neither page is open to a
      script or a case here: their answer is the owner's reading. The listing is on
      hold, and the box runs all the same, as
      `docs/releasing/branch-and-release.md` *Cutting a release* says. Once the
      publish workflow's `dist` job has run, `git log -1 --format=%s origin/dist`
      names the release as `dist: vX.Y.Z`. A red `dist` job added no commit, and a
      re-run of the workflow adds it.

**A notice telling somebody an update landed names the move it costs them.**
An installed copy is what a session loads, so an update that has landed on
disk is not an update that is in force until the session reloads, and
reloading is the expensive part, not the install. Every place this repository
tells a user what to do after an update names the reload command, says what a
reload was measured to do, and says what nobody has measured about it.
`/agentic:update` runs inside the session it updates and cannot type into
it, so it prints the reload for the user to type, and a notice that leaves
the cost out reads as though there were none.
check: tests/behaviour/test_release_hygiene.py

The close-issues workflow has already run by now. It fires when `main` moves,
which is the merge above rather than anything you do here, and it reads the
**pull request bodies** the release carries: every `Closes #N` a feature
pull request wrote, acted on at last, because GitHub reads a closing keyword
only for a pull request whose base is the default branch. It does not read
the changelog fragments.

- [ ] **Every issue the run named is closed**, by `gh run list --workflow
      close-issues-on-release.yml --limit 1`, then the job log. The run
      attempts every issue and falls back to the REST route where `gh issue
      close` is refused; a red job is one where both routes refused an
      issue, and its last lines name each one with both errors. Repair it
      from a clone that has both commits, with the run's own inputs:

      ```bash
      BEFORE=<github.event.before> AFTER=<github.event.after> REPO=<owner>/<repo> \
        python3 .github/scripts/close_issues_on_release.py
      ```

      It skips what is already closed and reaches the rest; `DRY_RUN=1` in
      front of it prints the plan and writes nothing.

The close-issues run takes `merged: next` off each issue it closes.
Leave the `merged: X.Y.Z` labels of the releases before #1671 where
they are: deleting a label deletes it from every issue that ever
carried it, which falsifies the record the label was created to leave.

- [ ] Local `release/next` and `main` fast-forwarded.

**The release's milestone is closed, and with it each goal milestone
the close-issues run left with no open issue, by
`gh api -X PATCH repos/<owner>/<repo>/milestones/<number> -f state=closed`.**
Nothing else closes them: `.github/scripts/close_issues_on_release.py`
closes each issue and leaves the milestone open with none in it,
which reads as a goal still in progress, and an open release milestone
that stays is printed beside the next release's own by the release check.
A goal milestone is not closed at the move into the release milestone,
only here, where it holds no open issue.
