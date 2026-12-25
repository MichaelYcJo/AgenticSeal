# Branching and releasing

Where a branch is cut from, how it merges back, and what carries the
version. It is read before a merge, which is why it is not a section of
`CONTRIBUTING.md`.

## Cutting a release

The day-of list, in the order the steps run, is `docs/releasing/release-checklist.md`.
This section is the why.

Two things carry the version, and different code reads each. A release
needs both, or the people already running the plugin are never told of it.

1. `.claude-plugin/plugin.json`: the version a session reports as loaded, and
   what `claude plugin update` installs from the marketplace clone.
2. **A `vX.Y.Z` git tag on the release commit**, which
   `.github/workflows/publish-release.yml` creates when the release reaches
   `main`. `/agentic:update` reads the GitHub Releases, each published at
   its tag (`skills/update/SKILL.md` step 3), so an untagged release carries
   no note there, and a user who updates is told nothing of what it brings.

Check both agree before announcing anything:

```
git fetch origin --tags
git describe --tags origin/main   # must name the release, not "<tag>-N-g<sha>"
```

**The version moves at the end of a release, in the last pull
request into `release/next` before the release pull request opens, to
the number the release's commit subjects read.** The release's
milestone names the number the owner approved when the run started
(`docs/releasing/issues-and-milestones.md` *A release milestone names the
release while it is built*), and the version moves to the number read
when the release is cut (*Work accumulates on a release branch* below),
so the two can differ. The `release` ruleset takes no direct push and has no bypass
actor, so the move is a pull request: the settle's, where the release
settles, and otherwise one the orchestrator opens that moves the
version alone, titled `chore:`, whose commit carries
`AICD-Routing: no work item`. Where each work item of the release reads
`Merge` `the orchestrator`, the orchestrator merges that pull request
through `agentic pr-merge`, which reads its base, its head and its
checks, and otherwise the owner merges it (`docs/running/the-run.md`
*The run*). A work item's pull request leaves the
version alone. Nobody installs from `release/next`, because the
marketplace clone tracks `main`. What holds a release whose last pull
request did not move it is
the `hygiene` workflow, which fails a release pull request, one whose base
is `main`, that changes a file under a top-level directory `dist` holds and
an installed copy reads, without moving the version. What `dist` holds is
the paragraph on `dist` below, and a case holds the workflow's list of
directories to it. What `dist` holds and nothing installed reads moves no
version: a top-level file such as `README.md`, and the drawings under
`assets/`, which stay in `dist` for the images the README shows.
check: tests/behaviour/test_the_release_check_watches_what_ships.py .github/workflows/hygiene.yml

**Every act the release performs once it reaches `main` belongs to a machine or
to a command that answers it, and none of them waits on somebody remembering.**
A step a person can skip is a step that gets skipped. One push fires them.
The merge to `main` fires the close-issues workflow, so the label is created
and spent, and the publish workflow, which creates the tag and then publishes
the note in the same run: a note has to name a tag, and a tag a workflow
creates with its own token starts no workflow of its own. A tag pushed by
hand fires the publish workflow too.

- **The release note publishes itself.** `.github/workflows/publish-release.yml`
  fires on the push to `main`, and on a `v*` tag pushed by hand. On the push
  to `main` it publishes only where that push moved `plugin.json`'s version:
  it creates the `vX.Y.Z` tag on the pushed commit through the GitHub API
  where no such tag exists, and takes the tag where it already names that
  commit, which is a re-run. It publishes a note built from the release's
  changelog fragments, titled from the tagged commit's
  `release: X.Y.Z symptoms: <symptoms>` line (`docs/releasing/release-checklist.md`
  *The release pull request*), read whole and exactly so. It never
  republishes a release that exists, and falls back to the tag name when no
  line reads so, logging the shape it expected and the `release:` line it
  found. Which fragments it reads is `docs/layout/the-record-layout.md` *A change
  writes fragments, never a shared file*, each read at the newest commit of
  the range that holds it, so a work item a settle removed before the tag
  still has its entry. It goes red on a tag whose range added no fragment the previous tag
  does not already hold, which is the release shipping unexplained,
  unless the range carries settles alone. A range carries settles alone
  where every commit in it other than a merge removes whole a work item
  directory that stood at its parent, which `chain_check.py#settled`
  reads as `docs/checks/the-fold.md` *The fold, and what tells it from a
  deletion* states. A settle writes no fragment (`skills/settle/SKILL.md`
  *A settle is not a work item*), so such a release's note carries the
  body of the release pull request whose merge commit is the tagged
  commit where any other note carries the fragments, and the job goes
  red where that body cannot be read or is empty. The run that publishes
  it created the release, so the mark runs on it as on any other. The note opens with a header, one HTML paragraph
  holding the release's counts as text, one per line: the pull requests
  merged, the issues they closed, and the outside contributors where there
  are any. The paragraph's opening and closing tags keep the mark from
  matching a longer line of counts, so the mark finds only the whole header.
  The release's theme follows it, the first sentence of the body of
  the release pull request whose merge commit the tag names. For a note
  of fragments, a body that cannot be read leaves the note without one
  and never fails the job; a note of settles alone, whose changes are
  that body, carries none. A summary read from the pull requests whose squash commits the
  tag's range holds, each named by the `(#N)` its subject ends with,
  follows: one fold per conventional-commit type, its
  summary the type's name and the number of pull requests under it, and in
  it one line per pull request with the issues it closed, a
  `### 🙌 Thanks to` line for every author other than the repository owner
  and bots, and how to update. The fragments follow, folded, each under a
  link to the pull request that added it. The run readings come last, in
  one fold: each comment on the release's pull requests whose first line
  is `<!-- agentic-cost-reading -->` and whose author is the repository's
  owner, a member or a collaborator, each under a link to the comment.
  Where no pull request of the release carries one, one line says so, and
  a pull request whose comments cannot be read is named in a line after
  the fold and fails nothing (`docs/running/measuring-a-run.md` *Where a
  reading goes*). A pull request title is therefore a line of the release
  note: write it as one. **Then the release's mark is
  attached.** A second job in the same workflow runs only when this run
  created the release. It runs the suite at the tag and replaces the note's
  header with a paragraph holding the results the stamp states, as badges,
  one or two to a line. They are the cleared version and commit, the pull
  requests merged, the issues closed, the outside contributors where there
  are any, the suite's counts, the work items and their review rounds, how
  many were capped, and the issues deferred. The header holds no table:
  GitHub draws a border around every table cell whatever the note's HTML
  asks, and in dark mode that border frames the mark in grey. A badge is a
  static image from the Shields badge service showing a label and a value in
  colours read by its label from one table, so that a passing result does
  not read like a failure. Every label is grey except `CLEARED`'s, which
  keeps the wax seal's dark red beside the wax seal's bright red value. The suite's
  passed count is green, the skipped, capped and deferred counts are grey,
  and every other value is blue. A badge's alt text is that label and value
  in words. So a reader whose client draws no image, or who opens the note
  while the service does not answer, still has every result. Where
  `agentory/config.json`'s `Release note inspection mark` key reads `yes` at the tag,
  the job first attaches the page form of the stamp's mark, the PNG that
  `.claude-plugin/plugin.json` names as its `icon`, as `mark.png`, and the
  header opens with that image at its display width, floated left so that
  the badges stand beside it, and ends with a line break that clears the
  float. The image's alt text names the image alone, because the badges' alt
  text carries every number. Under any other value nothing is attached and
  the badges stand alone, with no float; `templates/setup/config.md` *The
  inspection mark* states the key's values and who reads it. The PNG is drawn from
  `assets/seals/owl.svg` by the command `assets/seals/README.md` gives, and
  the job installs no imaging library to attach it. That edit is the only
  change it makes to a note, and only to one whose header is still exactly
  as it was generated, so a run of the job after the first finds no such
  header and uploads and edits nothing. Any
  failure is a `::warning::` in the job log and leaves the note as it was
  published, so the mark can never turn the release red. How a browser shows
  the image on the release page is seen by a person; the job reads no page.
- **The marketplace files are read by a command that never fails a release, and
  the plugin directory by a person.** `.github/scripts/plugin_directory_check.py`
  reads the two marketplace files on GitHub, a curated catalog that takes
  outside plugins through the directory's submission and a nightly mirror of
  its review pipeline, and says per file whether the plugin has an entry, which
  commit it pins, and which of `main` and `dist` holds that commit. It exits 0
  whatever it finds: those files sync on somebody else's schedule, and a red nobody here can act on is what `skills/core/SKILL.md` *The first value: efficient development through the AICD process* is against. The directory's own
  state, whether the plugin is published there and at which version, is not
  among its answers, because no script can reach the directory; the command
  says so and prints the page a person opens. Nothing fires it; a person runs
  it at the checklist's box. Submitting a plugin at the developer portal is a
  person's act.
- **`size: now` is spent by a workflow and created by a person.** When
  the release reaches `main`, the close-issues workflow takes `size: now`
  off each issue it closes. No workflow creates the label: it stands on the
  tracker, and a person who deletes it recreates it with `gh label create`.
  `docs/releasing/issues-and-milestones.md` owns what the label means; this says only who
  performs the acts. Whether the label exists is what `gh label list` says.

`docs/releasing/release-checklist.md` *After the merge* carries a box for each of the
first two. The first confirms the workflow fired and is not where the note
gets written; the second is where the command is run.
check: tests/behaviour/test_a_release_publishes_its_note.py tests/github/test_publish_release_note.py tests/github/test_release_readings.py tests/github/test_tag_release.py tests/text/test_the_release_tail_does_not_end_at_the_tag.py tests/behaviour/test_the_release_mark_is_drawn.py tests/github/test_release_mark.py

Which workflows GitHub starts on which event, and which run a newer push
cancels, is GitHub's behaviour. No case here can start a run, so
`gh run list --branch <branch>` on a pull request is what reads it.

**The plugin directory reads `dist`, a branch that holds what the
installed plugin runs, and the publish workflow adds one commit to it at
each release.** The listing has been on hold since 2026-11-08, by the
owner's decision, and the `dist` job and the checklist's directory box keep
running while it holds, so that nothing has to be turned back on when it
resumes. The directory refuses every file other than Markdown from an
organization that is not Verified, and refused v0.34.0 on 2026-11-07
(#1420), so no change in this tree can make the plugin listable today. The
issues that wait for the listing are in the milestone
`backlog: marketplace listing (on hold)`. The directory's form does not
answer in time for this repository's whole tree, and answers for the tree
without its suites and records (#1374). The files of a type the directory
refuses that nothing installed reads leave too: the drawings' `.svg` and
`.ans` sources under `assets/seals/`, `ruff.toml` and `.gitattributes`
itself, and a census case fails where the archive holds any other file of
a refused type but the plugin's code (#1535). The paths that leave are marked
`export-ignore` in
`.gitattributes`, and the tree of each commit of `dist` is `git archive`
of the release's tag. So the list lives in that one file and the workflow
holds none. It lists what leaves and not what stays: a path forgotten
there reaches `dist` and costs size or a finding, where a path forgotten
in a list of what stays would be missing from every listed copy with
nothing here to see it. `.github/` leaves whole, by one line: it holds this
repository's workflows and the release automation they run, and no file
`dist` holds loads one of them. A module a shipped file loads stands under a
directory `dist` holds, so a change to it alone moves the version: the
closing-keyword readers are `lib/closing.py`, and `agentic rules` runs
`skills/settle/scripts/rules.py`. `bin/test` runs `tests/run_tests.py`, the
runner of this repository's suite, which leaves with `tests/`, so the
`bin/test` that `dist` holds answers with its sentence that no runner stands
beside it (#1420). The workflow's `dist` job
builds the commit with `.github/scripts/dist_branch.py` on the previous
commit of `dist`, makes none where that commit's tree is already the
tag's archive, and pushes without force, because the directory serves a scanned commit of the
branch it tracks and a rewritten branch would orphan it. The census that
reads cited sections and names reads the files `dist` holds against
`dist`'s files too, so a cited file marked `export-ignore` fails CI. A
reader here that needs a tag's whole tree checks the tree out rather than
archiving it, since an archive leaves the marked paths out. GitHub's
source archives of a release leave them out too. `marketplace.json`'s
`source` is `./`, so `/plugin marketplace add` installs the whole tree from
the default branch, `main`.
check: tests/github/test_dist_branch.py tests/behaviour/test_a_cited_section_stands_in_its_file.py tests/text/test_the_release_tail_does_not_end_at_the_tag.py

### Work accumulates on a release branch

The marketplace clone tracks `main`, so `claude plugin update` installs
whatever `main` holds. Merging is shipping, and the tag only decides whether
anyone is told. Batching tags is therefore not a way to release less often:
it ships the content and announces nothing, the same silence as an untagged
release.

So `main` moves once per release, and work collects on one
integration branch, `release/next`, which carries no number.

```
main ──cut once──▶ release/next ──cut──▶ feature branches
                    ▲                        │
                    └────── squash ──────────┘
                    │
              merge commit
                    ▼
                  main ──▶ tag
```

**Which button, for each direction.** The method is not a preference. Pick the
other one and something downstream stops resolving, so this table is the whole
rule and the paragraphs below are why.

| From | To | How | The button on GitHub |
|---|---|---|---|
| `main` | `release/next` | cut a branch, once | — |
| `release/next` | a feature branch | cut a branch | — |
| a feature branch | `release/next` | **squash** | *Squash and merge* |
| `release/next` | `main` | **3-way merge** | *Create a merge commit* |

**Nothing reaches `main` but the release pull request from
`release/next`, as a merge commit.** An urgent fix squashes into
`release/next`, and the release is cut then. A branch merged into
`main` beside it puts a version move on `main` that `release/next`
does not hold, and the next release pull request then conflicts on
`plugin.json`: a squash records no parent, so no pull request into
`release/next` can resolve it (#1671).

**What breaks when the last row is squashed.** A squash discards every commit
the release branch wrote, and anything naming one of them by SHA stops
resolving.

**The `target:` line in every `round-N.md` names a commit.** After a squash it
stands on no branch of the base, so the check reads the record the base holds
in its place (`docs/forms/the-round-record.md` *The round record*).

**A third reader of those commits is outside this repository.** A marketplace
file lists an external plugin by pinning a commit of its source repository,
and an entry that also carries a `ref` usually names `main` or `master`, so
the `sha` is what a reader resolves. The plugin directory, the catalog people
browse inside Claude, holds a commit too: a plugin submitted at its developer
portal is served from a scanned commit of the branch or tag the submission
tracks (`claude.com/docs/plugins/submit`), and this plugin's submission tracks
`dist`. The publish workflow adds each commit of `dist` and rewrites none
(*Cutting a release* above), so the rule above does not reach the directory's
commit. A marketplace file's pin can still name a commit of `main`,
and breaking the rule above breaks that pin, a consumer nobody here can reach,
for people the owner cannot name. `docs/releasing/release-checklist.md` *After
the merge* carries the box that reads what is pinned. This paragraph is a record rather than a rule: a
marketplace file pins a commit of each outside plugin's source repository.
The rule it supports, that anything reaching `main` is a merge commit, is held
outside the tree by the `main` ruleset.

**The plugin's name is fixed, and that is not a style question.** Everybody
already running it installed it under its slug, so renaming it breaks their
install, and a marketplace file keys its entry on the same name, so a rename
reads there as the plugin having vanished rather than moved.
`plugin_directory_check.py` reads the name out of `.claude-plugin/plugin.json`
instead of carrying a literal.

**Two rulesets enforce the merge methods.** The repository-wide merge-method
setting is one switch for every branch, so it cannot allow a squash into the
release branch while requiring a merge commit into `main`. A ruleset targets a
branch pattern, so two of them can disagree on purpose.

| Ruleset | Targets | `allowed_merge_methods` | Required checks |
|---|---|---|---|
| `main` | the default branch, `main` | `merge` | `lint`, `release`, `broad gate` |
| `release` | `release/**/*` | `squash` | `lint`, `release`, `broad gate` |

GitHub hides the merge methods a ruleset excludes, so the wrong button is not
offered. Both rulesets require a pull request, so neither branch takes a
direct push. No workflow can therefore commit the version to `release/next`,
which is why the version moves in a pull request into it.

**Both rulesets require the `lint` and `broad gate` jobs of `.github/workflows/test.yml`
and the `release` job of `.github/workflows/hygiene.yml` to pass at the commit that
merges.** A ruleset with no bypass actor still merges a pull request
whose checks are red, unless the ruleset requires those checks. No job that runs the
suite, `pytest`, `pytest-wide` or `pytest-macos`, is required by its own names,
which carry the matrix values, so a required name would be a copy of `test.yml` that
stops matching when the matrix changes, and a version move, which skips the legs,
would wait on it forever. The `broad gate` job stands for `pytest` and `pytest-wide`
under one name that carries no matrix value, passes where a version move skips the
legs, and passes on a skipped `pytest-wide` on a pull request into a release branch
and on a dispatch at a branch not under `release/` that did not ask for it, and on
no other run. It is the check this repository's `Test runner` key names, so no pull
request whose suite is red on a leg the job judges merges, whoever merges it. The
`broad gate` job does not judge the macOS leg, which runs in a job of its own,
`pytest-macos`, that no ruleset and no job waits for, by the owner's decision of
2026-12-25 on #2160: a macOS leg no runner took leaves the gate as it is, and every
other leg no runner took still fails it. Who reads the macOS leg is
`docs/releasing/release-checklist.md` *The release pull request*. The `release`
ruleset does not hold the checks where a branch is created, because a release branch
is cut at a commit of `main` that no pull request's `hygiene` run reported on.
Neither ruleset requires a branch to
be up to date with its base before it merges. Requiring it would make the
second of two work items running side by side merge the release branch in
once the first lands, which is often after the second's broad run and
inspection. The chain check's broad gate arm reads no merge commit, and its records arm
and inspection arm read only what the merge's resolution changed, so the check passes a
merge that its own git makes the same way with no hand in it
(`skills/code-review/scripts/chain_check.py#records` and
`skills/code-review/scripts/chain_check.py#inspection`). The merge still moves HEAD past
the work item's inspection. What the merge
owes then is `skills/code-review/merge-of-the-base.md` *Orchestrator: a
merge of the base into the branch*'s: a round where the merge's
resolution changed a path outside the work item's records, no broad run, since the
`broad gate` check runs again at the merge's push, and the inspector
again where the resolution changed a path other than the work item's closing records, which `docs/forms/the-inspection.md` *The inspection* lists. There are no bypass actors
and no override, so the rule applies to the owner too. A required check
that is red is answered by the commit that turns it green, except where no
hosted runner took the `lint` job or a `pytest` leg other than macOS: the
`broad gate` check
stays red, its log names that job as `not taken: no runner took at least one
of its jobs`, and a rerun of the failed jobs answers it. The `division` job,
which hands the Windows shards their durations file, is one more exception:
where no hosted runner took it, the shards fail at their download, the log
names `pytest: failure` and no job as not taken, and a rerun of the failed
jobs answers it. Where the check
refused correct work, it is answered by fixing the check, never by passing
it. The settings are outside the tree:
`gh api repos/<owner>/<repo>/rulesets/<id>` reads them, and no case reads
them.

- **`release/next` is cut from `main` once, and never again.** The
  release pull request merges its tip into `main`, so after the merge
  `main` holds everything `release/next` held, and the next release's
  range, read from their merge base, holds only what squashed in after.
  Nothing has to be brought back, because nothing reaches `main` but the
  release pull request.
- **Feature branches are cut from the release branch** and squash back into
  it. One squashed commit per branch, so the release branch reads as the
  changelog it is about to become.
- **A squashed feature branch can be deleted once its pull request merged.**
  `chain_check.py` reads a round's `target:` and `fixed` commits as HEAD or an
  ancestor of it, and otherwise by the record a commit shared with the base
  holds, also where the work item goes on in a later pull request
  (`docs/checks/the-pull-request-check.md` *What the check reads at the pull
  request*), so no step fetches a ref the checkout lacks. The
  checks ship to user repositories as `templates/setup/hygiene.yml`, run
  from a clone of this repository at the release the gate record of the
  branch's work item names, and where no record names one, at the release
  installed when `agentic pr-checks install` wrote the file, at first setup
  or later (`docs/checks/the-pull-request-check.md` *What the check reads
  at the pull request*). That command refuses in local mode, because the
  checks read committed files and local mode commits none.

  Keeping the branch is still worth something: it leaves the rounds and the
  verdict readable on a branch nobody merged, which is the only place the
  reason it was not merged is written down.
- **`release/next` merges into `main` as a merge commit**, carrying no
  commit of its own, because the version moved in the last pull request
  into it. The publish workflow then tags the merge commit. It is also the moment every issue this release closes gets closed, by a workflow
  rather than by anybody's hand; the paragraphs below say how, and what a
  feature pull request writes so it has something to read.
- Feature pull requests write their entry to
  `agentory/threads/<work-item-id>/changelog.md` and leave `plugin.json`
  alone. The hygiene workflow asks for the moved version only when the
  base is `main`, where it holds a release whose last pull request did
  not move it, and one that moved it to a number its subjects do not
  read.

**The changelog entries arrive as fragments, and the release note is built
from them at the tag.** Which file a change writes, and why, is
`docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*.
No branch gathers them. `.github/scripts/publish_release_note.py` reads, from
the history at the tag, the fragments the release's commits added and the
previous version tag does not already hold, and writes each under a link to
the pull request that added it. The commit of the range that adds a fragment
is its pull request's squash commit, whose subject ends with `(#N)`, so the
number is read once, at the tag, from the history. The pull request's body
holds the records' text (`agentic pr-body`), so one click leads from an entry to
the reasons behind it. A fragment whose adding commit names no pull request is
written with no link. `DRY_RUN=1` prints the note and writes nothing.
check: tests/github/test_publish_release_note.py

**The two merge shapes are not interchangeable.** Squash into the release
branch keeps one entry per change; a merge commit into `main` keeps
`git log --first-parent main` at one line per release. Reversing them buries
the release history under every review round.

**A closing keyword does nothing when the base is `release/next`.** GitHub
acts on `Closes #N` only when the pull request carrying it merges into the
repository's default branch, and that branch is `main`. A branch cut from the
release branch merges back into it, so nothing reads the keyword, the merge
goes through, and the issue is still open afterwards.

**Such a pull request left no LINK either, though the mention survives.** The
formal link, the one in an issue's sidebar and the one `gh pr view --json
closingIssuesReferences` reports, is not created outside the default branch,
and no `connected` event lands on the issue's timeline. What survives is the
cross-reference, so the issue still shows the pull request mentioning it. The
issue knows a pull request talked about it and does not know one answered it.

**The squash commit message does not carry the keyword either**, so the
release merge does not fire one as a side effect. GitHub builds that message
from the branch's commit subjects, which reference issues by bare number at
most. A release closes nothing on its own.

**So a workflow reads the keywords instead, when the release reaches `main`.**
`.github/workflows/close-issues-on-release.yml` runs on a push to `main`, takes
the `(#N)` out of each squash-commit subject that arrived, reads those pull
request bodies, and closes what their keywords name. The session that knew
which issue it was answering wrote the answer down, and this is what acts on
it.

**A second workflow reads the same keywords earlier, and writes no close.**
It labels the issues those same bodies name at the squash onto the release
branch, which answers *is this in yet*, a question the paragraph above leaves
open for the length of a release; *is this done* is still the close, still when
`main` moves. `docs/releasing/issues-and-milestones.md` *A label says a ticket is
already in, before the release ships* owns that mechanism and the reason the two
moments are different.

Collecting the numbers into the release pull request's own body would be a
step somebody has to remember. The workflow is the same act with nobody to
forget it, and it needs no new writing: keep putting `Closes #N` in a feature
pull request body.

It only ever closes, and an issue already closed is skipped rather than
re-announced, so a re-run changes nothing. A force-push is a different case
and not a safe one: GitHub sends the SHA the push displaced, and where the
runner cannot reach it the range fails and the run stops, which is the right
direction and not the same as being harmless. `DRY_RUN=1` prints what it would
do and writes nothing.

**One issue the tracker refuses does not leave the rest open.** Every issue is
attempted. A refusal on `gh issue close` falls back to the REST route
(`gh api -X PATCH …/issues/<n> -f state=closed`, then the same comment through
`gh api …/issues/<n>/comments` where the refused route did not already post
it; `gh issue close --comment` comments before it closes, so it usually did).
Each fallback is printed, so the job log says how many took it, and the run
exits non-zero only at the end, naming each issue both routes refused with
both errors. A partial close is repaired by re-running the script with the
run's `BEFORE`, `AFTER` and `REPO`: it skips what is already closed and
reaches the rest.
check: tests/github/test_close_issues_on_release.py tests/lib/test_closing.py

```
Closes #88
```

One keyword, one number, in the body of the pull request that answers that
issue. Where one pull request answers several, the keyword repeats before
every number, because GitHub's documentation asks for the full syntax before
each issue and sanctions no shorter form. What GitHub does with
`Closes #88, #92` is written down nowhere, and the workflow above does not
read it as two either.

`Part of #N` remains the form for a pull request that advances an issue without
finishing it. It links for a reader and asks nothing to close.

**A release ships at the number its commit subjects read when it is cut,
and the prefix is never lowered to fit the number.** A `feat:` among the
commit subjects the release brings to `main`, read from the merge base
of `main` and the release pull request's head, makes the release the
next minor of the version `main` holds, and their absence makes it the
next patch; `skills/commit-pr-convention/SKILL.md` *Commit messages*
says which change takes which prefix. The prefix is each pull
request's own judgment and a script reads it exactly. The owner approves
the number once, in the batch of the request that starts the run, and
that approval is the title of the release's milestone; where the number
read at the cut is another, the release check prints
`milestone mismatch:` and the orchestrator names it in the release pull
request's body (`docs/releasing/release-checklist.md` *The release pull
request*). A major is the owner's word alone: a release
pull request that moves the major, to a version whose minor and patch
are 0, is not read against the subjects and says so. The release pull
request refuses a `plugin.json` moved to another version than the one
read, and names the number and each `feat:` subject. The reading counts
the one spelling `feat:`, and names a subject whose first word is
`feat` spelt otherwise as not read. A reverted squash stays in the
range, so a reverted `feat:` still makes a minor. The release branch
carries no number before the cut, and the milestone's title is renamed
only by the orchestrator, where the owner takes an issue that changes it
or after the merge, and never because a `feat:` landed.
check: a-patch-carries-no-feat

**`main` stays the default branch.** A fresh marketplace clone lands on the
default branch, so making a release branch the default would hand every user
the unreleased tree.
