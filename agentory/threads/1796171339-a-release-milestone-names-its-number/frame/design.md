# Design: a release milestone names its number (#1769)

## Grounding

The tree as read at `c17c1fdff`. Milestones, issues and labels are tracker
state, read on the date each row names.

| Policy clause | What it fixes for this work |
|---|---|
| G1 `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a fact it reads exactly, and a milestone's title is tracker state that a person edits. So the comparison reports and changes no exit code (`frame/plan.md` *Alternatives considered*, A3). The same section keeps nothing beside the tree to stay in step with it. The title is held to that rule by what it is: the number the owner approved for the release, which only the owner's word changes, and no copy of the number the subjects read. The check prints where the two differ and corrects neither (*Scope* item 2). |
| G2 `skills/core/SKILL.md` *The first value: efficient development through the IADD process* | Asking a person is the costliest step, and what needs a person is asked once, in the batch. So the number is proposed in the batch a request is asked anyway and at no other moment, and a run whose batch reaches no person opens no milestone (S10). |
| G3 `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | A work item whose subject is the policy root's text edits it in its pull request. This work's subject is the tracker's convention, which the documents of `docs/releasing/` state and no code carries out, so the build rewrites those documents in place (A1). |
| G4 `docs/releasing/issues-and-milestones.md` *A milestone answers when, and takes three shapes* | It holds the rule this work changes: a planned milestone is named by its goal and never by a version number. A ticket ranks below it, and this ticket is the owner's request to change it. The owner approved a release's number and the opening of its `release:` milestone in this run's batch on 2026-12-02 (`routing.md` *Why this way*), so the frame builds the change and writes no row asking whether the policy yields. |
| G5 `docs/running/the-run.md` *The run* | A write to the repository's own issues is the run's own act where a document of the plugin orders it of a run, and waits for the person otherwise. Opening a milestone, moving issues into it and editing its description are such writes, so *Scope* item 5 states them as acts the orchestrator takes, in a document the plugin ships. |
| G6 `skills/implement/orchestration.md` *Orchestrator: how the work is routed* | The shipped skill leaves a release's version to the repository's convention. The skill's batch section therefore states the number's question for a repository whose policy keeps a release milestone, and the rule itself stands in the document of the plugin's own repository, which the skill names as such (A2, *Scope* item 8). |
| G7 `skills/commit-pr-convention/SKILL.md` *Commit messages* | The prefix states what the change is and is never chosen to fit a release number, and the orchestrator retitles an issue whose pull request takes another prefix. So a work item whose pull request takes a prefix that changes the release's number keeps the prefix, and its merge waits (S13, A9). |
| G8 `CONTRIBUTING.md` *The test layout* | Each shipped module has one test file named after it, so *Scope* item 1 names the test file of the new module. |
| G9 `docs/releasing/release-checklist.md` *What a release pull request is held to* | A loaded document that names a version at or above the running one fails `tests/behaviour/test_release_hygiene.py`. The texts this work writes name a release milestone as `release: X.Y.Z` and name no real version. |

Facts the scope, a decision or the order of the phases stands on:

- G10, the issue (executed, `gh issue view 1769 --json title,body,comments`
  on 2026-12-02): the body is as filed and the issue has no comment.
- G11, where the old rule is stated (read: the three documents of
  `docs/releasing/` whole, the batch section of
  `skills/implement/orchestration.md`, the docstrings of
  `.github/scripts/release_completeness_check.py` and
  `.github/scripts/publish_release_note.py`, the comment above the release
  check's step in `.github/workflows/hygiene.yml`). The issue's list of
  where the change reads holds, and the read added these places to it:
  the release check's own docstring, the workflow's comment,
  `docs/releasing/issues-and-milestones.md` *An issue is titled like a
  commit* and *Reconstructing a missing milestone*,
  `docs/releasing/release-checklist.md` *After the merge*, and the
  docstrings of the cases in `tests/github/` that state the old fact.
  *Scope* items 2 to 7 name each.
- G12, the search of phase 2 (executed at `c17c1fdff`, from the top
  level): `git grep --no-color -n -P '[Nn]o milestone names|No milestone and no|A planned milestone is named|takes three shapes|no issue moves between|no milestone moves|so no person approves|It reads no milestone and' -- . ':!agentory/threads/1796171339-a-release-milestone-names-its-number'`
  printed lines in these files, and each is a line a *Scope* item
  rewrites: `.github/scripts/publish_release_note.py` and
  `tests/github/test_publish_release_note.py` (item 4),
  `.github/scripts/release_completeness_check.py` and
  `tests/github/test_release_completeness_check.py` (item 2),
  `.github/workflows/hygiene.yml` (item 3),
  `docs/releasing/issues-and-milestones.md` (item 5),
  `docs/releasing/branch-and-release.md` (item 6) and
  `docs/releasing/release-checklist.md` (item 7). The design keeps none
  of them, so the search has no keep file. The search is a sample of the
  old rule's spellings: it reads one line at a time, so it does not see a
  sentence that a line wrap splits, and the round reads the documents for
  those. Each alternative of the pattern is a spelling of the old rule
  alone, so a sentence of the new rule does not match it.
- G13, the release check runs by hand against the real tracker
  (executed on 2026-12-02 in a `git clone --no-local` under the scratch
  directory, `BASE=<origin/main> HEAD_SHA=<origin/release/next>
  REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py`
  with the two commits `d71fc817b` and `25c8efa25`): it exited 0 and
  printed `number read: 0.46.2, the next patch of 0.46.1, from 0 feat:
  subject(s)`. On that date the open release milestone named another
  number (G14), because the release's `feat:` item had not merged. So the
  number read and the milestone's number differ for part of a release's
  life whenever the check runs before the release's items have merged,
  which is why a difference fails nothing (A3) and why the checklist has
  the orchestrator act on it only at the cut (*Scope* item 7).
- G14, the tracker's milestones (executed on 2026-12-02,
  `gh api 'repos/<owner>/<repo>/milestones?state=open&per_page=100'`): one
  open milestone was titled `release: X.Y.Z`, the one this run's batch
  opened, and its description opened with a `Cut point:` paragraph before
  `Goal:`, `Number:`, `Order:`, `Taken in during the run:` and
  `Left to a later release:`. The two goal milestones this run's issues
  left were open with no issue in them. H2 is decided from the issue and
  drops the cut point (A12), and S15 says when an emptied goal milestone
  closes.
- G15, the step that runs the check (read,
  `.github/workflows/hygiene.yml`): the job's `permissions:` block grants
  `contents: read` and `issues: read`, and the step passes `GH_TOKEN`,
  `REPO`, `BASE` and `HEAD_SHA`. No run of the frame could show that the
  job's token lists milestones, since the step runs on a release pull
  request alone. `frame/questions.md` Q3 holds it, and S5 makes a refused
  read cost a line and no failure.
- G16, the unsettled rule changes on the documents this work rewrites
  (executed at `c17c1fdff`, `grep -n 'file: docs/releasing'
  agentory/threads/*/frame/design.md`): one operation names
  `docs/releasing/release-checklist.md` *The release pull request*, on the
  sentence about the release table's readings, and one names
  `docs/releasing/branch-and-release.md` *Work accumulates on a release
  branch*, on the sentence about the chain check and a merge commit. No
  operation names the section whose heading *Scope* item 5 changes
  (`git grep -n 'takes three shapes'` printed the heading alone). So the
  build leaves those two sentences as they stand, and no operation needs
  re-pointing.
- G17, what #1671 already argued (read, `git show
  234eac43f:agentory/threads/1795849901-number-read-at-cut/frame/plan.md`
  *Alternatives considered*, A4): a milestone written from what merged
  equals what the release carries by construction, so a check of the
  milestone's issues against the release's catches nothing. This work
  does not bring that comparison back (*Scope*, out).
- G18, the release's other work items (read on 2026-12-02): #1739's frame
  stood committed at `a78153aff` on its branch, and the branches of #1740
  and #1710 held no frame at `f1e6b9e20` and `c41ab6cec`. Their issues
  were read with `gh issue view`. `frame/plan.md` *Overlap with the
  release* stands on this row.

## Scope

In:

1. **The comparison lives in a module of its own,
   `.github/scripts/release_milestone.py`**, with its cases in
   `tests/github/test_release_milestone.py`. The module answers for one
   judgment: which open milestones name a release by H3's title, and how
   their numbers stand against the number the release's subjects read. It
   reads the open milestones from the tracker and decides the lines of H1.
   It writes nothing to the tracker.
2. **`.github/scripts/release_completeness_check.py` runs the comparison
   in the run that reads the number and the labels, and prints H1's
   lines.** Its exit code stays what the number reading and the label
   reading give (S1 to S8). Its docstring states the comparison and what
   an absent input does to it, and the sentence there saying that no
   person approves the number is rewritten to the fact of *Scope* item 6.
   In `tests/github/test_release_completeness_check.py`, the case that
   holds the check to reading no milestone goes (`## Removes`), and cases
   hold S1 to S8 through the script's own wiring.
3. **The comment above the release check's step in
   `.github/workflows/hygiene.yml` says that the script reads the open
   milestones' titles.** The step's name, its guard, its `env:` entries
   and the job's `permissions:` block stay as they are (G15).
4. **`.github/scripts/publish_release_note.py` still reads no milestone,
   and its docstring gives the reason that holds now**: the note's theme
   is the first sentence of the release pull request's body. The
   sentence saying no milestone names a number goes, and so does the
   same statement in the module docstring of
   `tests/github/test_publish_release_note.py`. No code of the script
   changes (A10).
5. **`docs/releasing/issues-and-milestones.md` states the release
   milestone.** A new section, *A release milestone names the release
   while it is built*, holds the rule of S9 to S15 with H2 and H3: who
   proposes the number and from what, who approves it, what the
   orchestrator opens and moves, what the description holds, how a later
   request's issues enter, what happens to an issue whose prefix would
   change the number, and when the milestone closes. In *A milestone
   answers when, and takes three shapes*, the heading's count becomes
   four, the table gains the `release:` row, and each sentence that
   states the old rule is rewritten in place to agree with the new
   section and to cite it rather than restate it: the paragraph that
   opens **A planned milestone is named by its goal and never by a
   version number**, the paragraph on what caps a milestone, the
   paragraph that opens **What the criterion does not change**, and the
   paragraph on what a milestone's description states. A goal milestone
   is still named by its goal, `backlog:` and `log:` keep their shapes
   (S16). In *An issue is titled like a commit*, the sentence saying no
   milestone moves for a retitled issue is rewritten to S13. In
   *Reconstructing a missing milestone*, the opening says which issue
   needs the reconstruction now: one whose milestone names no release.
   The commit that writes the new section also adds its heading to the
   citation H4 names.
6. **`docs/releasing/branch-and-release.md` separates the two numbers.**
   The version in `plugin.json` still moves at the end of a release, to
   the number the release's commit subjects read, and the release check
   still refuses another. The milestone names the number the owner
   approved at the start of the release's run. The paragraph of *Cutting
   a release* that opens **The version moves at the end of a release**
   and the paragraph of *Work accumulates on a release branch* that opens
   **A release takes its number when it is cut** are rewritten to say
   so: the sentences saying that a number written before the work is a
   prediction kept beside the tree, that no person approves the number,
   and that no milestone carries a number before the cut go
   (`## Removes`), and the second paragraph's `check:` line stays.
   `release/next` and every sentence about it stay.
7. **`docs/releasing/release-checklist.md` reads the milestone at the
   cut and closes it after the merge.** In *Before starting*, the
   sentence saying no issue moves between milestones goes. In *The
   release pull request*, the paragraph on the two commands the
   orchestrator reads says which of H1's lines the release check prints
   and what the orchestrator does with `milestone mismatch:` (S14). In
   *After the merge*, the paragraph on closing goal milestones also
   closes the release's milestone and the goal milestones the release
   emptied (S15).
8. **`skills/implement/orchestration.md` *Orchestrator: what needs a
   person is asked in one batch, before the first edit* gains the
   number's question**, as one paragraph: in a repository whose policy
   keeps a release milestone, a request whose work lands on the release
   branch while no release milestone is open carries the release's
   number in its batch (S9). The paragraph says that a request which
   finds the release milestone open proposes no number and joins it
   (S12), and what the orchestrator does where the batch reaches no
   person (S10). It sends the orchestrator to the document of the
   repository it works in for the rule. It names *Scope* item 5's
   section as the rule that the plugin's own repository keeps, in words
   that an orchestrator in another repository cannot read as naming that
   repository's policy: the skill ships to every repository, and there
   the words "this repository" mean the repository the session works
   in. It restates none of that section.
9. The work item's changelog fragment, written as
   `docs/layout/the-record-layout.md` *A change writes fragments, never a
   shared file* states. This pull request moves no version.

Out:

- **A numbered release branch.** The issue's point 1 keeps `release/next`
  as it is, and no sentence about the branch changes.
- **A check of the milestone's issues against the issues the release
  carries.** #1671 removed it as a comparison with nothing to catch
  (G17), and the issue asks for the number alone.
- **A refusal anywhere.** The comparison fails nothing, and neither
  `agentic pr-merge` nor a hook reads a milestone (A3, A9).
- **A command that computes the proposal** (A7), and a workflow that
  opens, renames or closes a milestone (A11). The orchestrator takes
  each act with `gh`.
- **The release note's theme.** It stays the release pull request's
  first sentence (A10).
- **`skills/implement/routing-question.md`.** The number's question is a
  question of the batch and no part of the routing question, so that
  file's questions and its count of them stay.
- **The `merged: next` label and the label reading.** Both stay, and so
  does each sentence saying the label carries no number.
- **The tracker itself.** Bringing the open release milestone's
  description to H2 is the orchestrator's act in the run, placed in
  `frame/plan.md` *Phases*, and no file of the tree holds it.

## User scenarios & acceptance *(mandatory)*

In S1 to S8 the check is `.github/scripts/release_completeness_check.py`,
"the number read" is the number its subjects read, and "a release title"
is a title of H3's form.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 the milestone agrees | Given one open milestone with a release title whose number is the number read, when the check runs, then it prints a `milestone agrees:` line naming that title, and its exit code is what the number and label readings give. | a case in `tests/github/test_release_milestone.py`, and one through the wiring in `tests/github/test_release_completeness_check.py` |
| S2 the milestone names another number | Given open milestones with release titles, none of whose numbers is the number read, then the check prints one `milestone mismatch:` line that names the number read and each such title, prints no `::error::` line for it, and exits as in S1. A run that would exit 0 without the milestone exits 0. | the same two files; the case through the wiring asserts the exit code |
| S3 no release milestone is open | Given no open milestone with a release title, as in a release whose run opened none or one run by an older build of the plugin, then the check prints a `milestone absent:` line and exits as in S1. An open milestone that S4 names is no release title, so a run whose only open milestone opening with `release:` is such a one prints `milestone absent:` beside S4's line. A run whose only release title is S6's major prints no `milestone absent:` line. | `tests/github/test_release_milestone.py` |
| S4 a title that is nearly a release title | Given an open milestone whose title opens with `release:` and is not a release title, such as `release: 1.2` or `Release: 1.2.3`, then the check prints a `milestone not read:` line that names the milestone, compares nothing with it, and decides nothing on it: the line of S1, S2 or S3 that the other open milestones give is printed beside it. A milestone titled otherwise, a goal, `backlog:` or `log:`, is not named. | the same file, one case per edge: a near title, and a title of another shape |
| S5 the tracker refuses the read | Given the read of the open milestones fails, then the check prints a `milestone not read:` line that carries the tracker's error and says the comparison did not run, and it still prints and judges the number and the labels and exits as in S1. | a case through the wiring, with the read refused |
| S6 a major | Given an open milestone with a release title whose number moves the major above the base's version, with minor and patch 0, then the check prints a `milestone not read:` line saying the major is the owner's word and is not read against the subjects, and prints no `milestone mismatch:` line for it. The major is a release title, so its being open keeps S3's line from printing. | `tests/github/test_release_milestone.py` |
| S7 several open | Given two open milestones with release titles, one naming the number read, then the check prints `milestone agrees:` and no `milestone mismatch:`. Given more open milestones than one page of the tracker's answer holds, a release title on a later page is read. | the same file |
| S8 a title cannot forge a line | Given an open milestone whose title holds a line break or `::`, then no line of the check's output opens with text the title supplied. | the same file, seen red with the guard removed |
| S9 the number is proposed in the batch | Given a request whose work lands on the release branch while no release milestone is open, when the orchestrator puts the batch, then the batch holds one question that proposes the release's number and names its grounds, each issue's prefix among them: the next minor of the version the release branch's `plugin.json` holds where an issue the request names, or a subject already merged for the release, carries `feat:`, and the next patch otherwise. Each answer continues: the number proposed, or another number the owner gives, a major being the owner's word alone. | a case that reads *Scope* item 5's section and *Scope* item 8's paragraph in the tree; the orchestrator's run in `frame/plan.md` *Phases* |
| S10 the batch reaches no person | Given the same request in a run whose batch reaches no person, then the orchestrator opens no milestone and moves no issue, writes the proposal as a row of `frame/questions.md` that a person answers in the request's first work item, and the release check prints S3's line until the owner answers. | the same case |
| S11 the milestone is opened | Given the owner's answer, then the orchestrator opens a milestone titled as H3 states, moves each issue the request names into it from its goal or `backlog:` milestone, and writes the description H2 states. The number and the approval, with its date, are also in `routing.md` *Why this way* of each work item the request opens, where the existing rule on a batch's answers puts them. | the same case; the orchestrator's run |
| S12 a later request, and an interrupted one | Given a request whose batch finds a release milestone already open, then the orchestrator proposes no number and opens no second milestone: it moves the request's issues in and adds each to H2's *Taken in during the run* part with the date. A session that finds the milestone open with an issue of its own request not yet in it, as after an interruption, does the same. | the same case |
| S13 an issue whose prefix would change the number | Given an open release milestone and an issue whose prefix, with the prefixes already in the milestone, reads another number than the title's: at a batch, the orchestrator asks the owner whether the release takes it, and the two answers are the title renamed or the issue left to a later release. After the batch, where a work item's pull request takes such a prefix, the prefix stays, the orchestrator retitles the issue, does not merge the pull request into the release branch, and writes a row of `frame/questions.md` that a person answers. Where the owner takes the issue, the orchestrator renames the milestone and writes the reason in its description in one act. An issue left is named in H2's *Left to a later release* part and stays in, or returns to, its goal or `backlog:` milestone. | the same case; `frame/questions.md` Q2 for the run |
| S14 the mismatch at the cut | Given the check prints `milestone mismatch:` when the orchestrator reads it before opening the release pull request, with no pull request into the release branch open, then the orchestrator names the mismatch at the top of the release pull request's body with the number the release ships at, and after the owner's merge renames the milestone to that number, with the reason in its description, before closing it (`frame/questions.md` Q1). Before that moment a mismatch is not acted on (G13). | a case that reads `docs/releasing/release-checklist.md` in the tree |
| S15 the milestone closes | Given the release has reached `main` and the close-issues run has closed its issues, then the orchestrator closes the release's milestone in the act the checklist already gives for a goal milestone, and closes with it each goal milestone left with no open issue, the ones the move emptied among them. A goal milestone is not closed at the move. | the same case |
| S16 the other shapes hold | A goal milestone is named by its goal and carries no number, and `backlog:` and `log:` read as before. No script reads a goal, a `backlog:` or a `log:` milestone for a release's number. | the same case, on the table of *A milestone answers when, and takes four shapes* |
| S17 no sentence states the old rule | In the texts *Scope* items 2 to 8 name, no sentence says that no milestone names a release's number, that a planned milestone never holds a version number, or that no person approves the number. | the search of phase 2 in `frame/plan.md` *Phases* prints nothing; the round reads the wrapped sentences G12 names as out of the search's reach |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The comparison's lines.** Each line the comparison prints opens with one of four openings, written exactly so: `milestone agrees:`, `milestone mismatch:`, `milestone absent:` and `milestone not read:`. Which is printed when is S1 to S7: `milestone not read:` opens the line of a title S4 names, of a refused read (S5) and of a major (S6). A `milestone not read:` line for a title S4 names stands beside one of the other three, and S3 says when `milestone absent:` is that one. The lines are plain output: none is a workflow command, so none opens with `::`. No line changes the exit code. | the orchestrator, at the two reads `docs/releasing/release-checklist.md` gives it; phase 2, whose checklist text names the openings; the cases of both phases |
| H2 | **A release milestone's description.** Five parts in this order, each a paragraph that opens with its label: `Goal:` the one purpose the release's issues share; `Number:` the number, the version it is the next minor or patch of, the prefix of each issue it was read from, and the owner's approval with its date; `Order:` the order the run takes the issues in with the grounds for each, and where issues run side by side, that they do and where their merge order is stated, which is not restated; `Taken in during the run:` each issue a later request added, with its date, or `none yet`; `Left to a later release:` each issue left, with why, or `none yet`. A rename adds its reason to the `Number:` part. It holds no cut point (A12). | the owner, on the tracker; the orchestrator of a later request, which adds to the last two parts; phase 2's text of *Scope* item 5 |
| H3 | **A release milestone's title.** `release: X.Y.Z`: the word `release:`, one space, and three decimal numbers joined by dots, with nothing before or after. One open milestone carries such a title for the release being built. | the comparison of phase 1, which reads this one spelling; the orchestrator, which writes it; phase 2's text |
| H4 | **The module's citation of the rule.** The docstring of `.github/scripts/release_milestone.py` cites `docs/releasing/issues-and-milestones.md` as the holder of the rule, by the file's path alone, at the close of phase 1. A citation of a section that does not yet stand fails `tests/behaviour/test_a_cited_section_stands_in_its_file.py`, and phase 2 writes the section. Phase 2 adds the heading of *Scope* item 5's section to that citation in the commit that writes the section. | phase 2 |

## Rule changes

- nothing
  why: this work item's subject is the policy root's text of how a release is named on the tracker, so it rewrites `docs/releasing/issues-and-milestones.md`, `docs/releasing/branch-and-release.md` and `docs/releasing/release-checklist.md` in place in its pull request, as `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* states for such a work item (A1). The heading whose count changes is named by no operation of an unsettled design, and the two sentences that unsettled operations quote in those documents stay as they stand (G16), so no operation needs re-pointing.

## Removes

The work adds one mechanism, a report in the release check, and one rule,
the release milestone. What goes in return is the rule of #1671 that the
new one replaces, with the case that pinned it. That rule's record is that
it ended the renaming of a planned milestone whenever a `feat:` landed.
The part of it that did so stays: a goal milestone still carries no
number. The part that goes left the tracker with no statement of which
release an issue ships in, which is the cost the issue names. The number
reading and the label reading stay, because each holds a fact the
comparison does not read.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the rule that a planned milestone is never named by a version number, with its sentences that a title holding a number is a prediction and that a `release:` milestone is only a record from before #1671 | `docs/releasing/issues-and-milestones.md` *A milestone answers when, and takes three shapes* | the same document's new section, *A release milestone names the release while it is built* |
| the sentence that no milestone moves for a retitled issue | `docs/releasing/issues-and-milestones.md` *An issue is titled like a commit* | S13, in the new section |
| the sentence that a number written before the work is a prediction kept beside the tree | `docs/releasing/branch-and-release.md` *Cutting a release* | *Scope* item 6: the version's move keeps its rule, and the milestone's number is the owner's approval |
| the sentences that no person approves the number and that no milestone carries a number before the cut | `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | *Scope* item 6 |
| the sentence that no issue moves between milestones before a release | `docs/releasing/release-checklist.md` *Before starting* | S11 and S12: issues move when the milestone opens and when a request joins it |
| the docstring sentence that no person approves the number | `.github/scripts/release_completeness_check.py` | *Scope* item 2 |
| the comment that the step reads no milestone | `.github/workflows/hygiene.yml` | *Scope* item 3 |
| the docstring sentences that no milestone names a release's number | `.github/scripts/publish_release_note.py`, and the module docstring of `tests/github/test_publish_release_note.py` | *Scope* item 4 |
| the test pin that the check asks the tracker for no milestone | `tests/github/test_release_completeness_check.py#Test_main.test_accepts_a_run_that_reads_no_milestone_and_no_head_name` | the cases of S1 to S8; what the case holds about a run that names no head branch stays in a case |

Framed 2026-12-02 by framer, before the build.
