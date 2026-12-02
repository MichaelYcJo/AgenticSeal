# Implementation Plan: a release milestone names its number (#1769)

## Technical context

The tree as read at `c17c1fdff`.

- `.github/scripts/release_completeness_check.py`, the release check: it
  reads the release's subjects once and prints the number reading and the
  label reading. That it runs by hand against the real tracker is
  `frame/design.md` G13.
- `.github/workflows/hygiene.yml`, the step that runs the check on a
  release pull request, with the token and inputs of `frame/design.md` G15.
- `.github/scripts/publish_release_note.py`, whose docstring states the old
  fact and whose code does not change.
- `tests/github/test_release_completeness_check.py` and
  `tests/github/test_publish_release_note.py`, which state and pin the old
  fact (`frame/design.md` G11 and `## Removes`).
- `docs/releasing/issues-and-milestones.md` *A milestone answers when, and
  takes three shapes*, *An issue is titled like a commit* and
  *Reconstructing a missing milestone*;
  `docs/releasing/branch-and-release.md` *Cutting a release* and *Work
  accumulates on a release branch*; `docs/releasing/release-checklist.md`
  *Before starting*, *The release pull request* and *After the merge*.
  The unsettled operations on these documents are `frame/design.md` G16.
- `skills/implement/orchestration.md` *Orchestrator: what needs a person is
  asked in one batch, before the first edit*, the section every
  orchestrator opens at a request's start.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A1. The build rewrites in place the documents of `docs/releasing/` that `frame/design.md` *Scope* items 5 to 7 name | A work item of the same release that states a rule change on a sentence this work rewrites quotes a text that has moved, and the settle reads its `from` as history. `frame/design.md` G16 found no such operation on the sentences this work rewrites. | chosen: the subject of this work is the policy root's text of how a release is named on the tracker. No code carries that convention out, the orchestrator opens these documents when it cuts the very release this work ships in, and the issue's fourth *Done when* line asks that the texts hold no sentence on the old shape (`frame/design.md` G3). |
| The sentences of `docs/releasing/` are carried by `## Rule changes`, for the settle | Until a settle runs, which a release may skip, the checklist the orchestrator works down says no issue moves between milestones and `docs/releasing/issues-and-milestones.md` says no milestone holds a number, while the shipped skill has the orchestrator open one. The two texts contradict each other at the release that ships them. | rejected |
| A2. The rule stands in `docs/releasing/issues-and-milestones.md`, in a section of its own, and the batch section of `skills/implement/orchestration.md` gains one paragraph that is conditional on the repository's policy and cites that section | An orchestrator in a repository whose policy keeps a release milestone under another description reads this repository's section as an example and its own policy as the rule, and has to tell the two apart. | chosen: the batch section is opened at every request's start in every repository, and a milestone's shape is a tracker convention each repository owns, as the skill already says of the version (`frame/design.md` G6). The paragraph holds what every orchestrator needs at the batch, and the section holds the rest for the step that needs it. |
| The whole rule stands in the batch section of the shipped skill | Every orchestrator pays for the description's parts and the rename rule at every request, and an orchestrator in a repository with no such convention opens a milestone no document of that repository ordered, a write `docs/running/the-run.md` *The run* leaves to the person. | rejected |
| A new supporting file under `skills/implement/` holds the rule | The rule of this repository's tracker then stands in a skill and not in the document that owns the tracker's conventions, and `docs/releasing/issues-and-milestones.md` has to restate or cite it for the owner. | rejected |
| A3. The comparison reports and changes no exit code | A release ships with a milestone that names another number, and nothing stops it. The orchestrator names it in the release pull request's body (`frame/design.md` S14). | chosen: the issue asks that a mismatch be named for the orchestrator to report. The number the release ships at is already held by the number reading, which refuses a `plugin.json` moved elsewhere. A title is tracker state a person edits, and `frame/design.md` G13 shows the two numbers differ whenever the check runs before the release's `feat:` items have merged. |
| The check fails on a mismatch | The orchestrator's run of the check by hand, which the checklist orders before the cut, exits 1 through most of a release that holds a `feat:`, and a release pull request goes red for a title one `gh api` call renames. | rejected |
| A4. The comparison is a module of its own, `.github/scripts/release_milestone.py` | A reader of the release check opens a second file to see what the milestone lines mean. | chosen: which milestone names the release and how its number stands is one input and one judgment, and the release check then wires three readings together. |
| The comparison is added to `.github/scripts/release_completeness_check.py` | The file answers for a third judgment with its own read of the tracker and its own failure rule, and it is the file #1740 also changes. | rejected |
| A5. The comparison prints plain lines and writes no workflow command | The lines do not show as annotations on the release pull request, so a person who reads only the pull request's page misses them. The orchestrator reads the output by hand at the checklist's step and writes the mismatch in the body. | chosen: a workflow command built from a milestone's title is a value from the tracker inside a line the runner obeys, the defect #1740 closes in this script. Plain lines add no such writer (`frame/design.md` S8). |
| The mismatch is a `::warning::` annotation | A title that holds a line break or a `::` reaches a line the runner reads, unless the writer escapes it as #1740's change will, which this work would then depend on. | rejected |
| A6. Goal milestones stay the pools, and the release milestone is added beside them | An issue changes milestone once more in its life, and its goal milestone stands empty from the move to the release (`frame/design.md` S15). | chosen: the premise that keeps the structure is that work is planned before any run starts, when nobody can number its release. `frame/design.md` G14 shows the tracker holds such pools, and the issue's point 6 keeps them. |
| The release milestone replaces the goal milestone: work is planned straight into `release: X.Y.Z` milestones | A number is fixed for work no run has started, and each title is renamed by hand whenever a `feat:` lands or moves, the cost #1671 removed. | rejected |
| A numbered release branch names the release | Each merge into the numbered branch sends the other cleared pull requests back, and the branch fixes the number at the cut, the cost the issue names from owlery#279. | rejected: the issue's point 1. |
| A7. The orchestrator works the proposal out from the issues' title prefixes and the release branch | The orchestrator miscounts a prefix. The owner reads the grounds in the question, and the check reads the subjects exactly at the cut. | chosen: the rule has two outcomes, and the comparison of *Scope* item 2 catches a wrong proposal. |
| A command prints the proposal | A new entry point and its cases are kept for an addition the release check makes again at the cut. | rejected |
| A8. A batch that reaches no person opens no milestone | A release built unattended has no milestone until the owner answers, and the check prints `milestone absent:` for it. | chosen: the issue opens the milestone on the owner's approval, and an approval is not taken on a default (`frame/design.md` G2, S10). |
| The orchestrator opens the milestone under the proposed number and marks it unapproved | The tracker names a number nobody approved, and a reader takes the title for the release's number. | rejected |
| A9. A work item whose pull request takes a prefix that changes the number keeps the prefix, and its merge waits for the owner | A cleared pull request stands unmerged until the owner answers, in a run that merges every other item. | chosen: the issue's point 4 takes no such issue into an open release without the owner's word, and the prefix is never lowered to fit a number (`frame/design.md` G7). |
| The orchestrator merges it, and the check reports the mismatch at the cut | The release takes a number the owner did not approve, and the owner learns it at the release pull request, after the work shipped into the branch. | rejected |
| `agentic pr-merge` refuses the merge by reading the milestone | The merge command then holds a gate on tracker text a person edits, which `skills/core/SKILL.md` *The rule a mechanism is kept against* gives to no script, and a title nobody renamed stops a merge the owner approved. | rejected |
| A10. The release note still reads no milestone, and its docstring gives the present reason | The note's theme and the milestone's `Goal:` part can say different things. | chosen: the issue names the docstring alone, and #1671 moved the theme to the release pull request's body, which the orchestrator writes for the note's reader. |
| The note's theme is read from the milestone's `Goal:` part | The publish workflow depends on a tracker read and on a label's spelling in a description a person edits. | rejected |
| A11. The orchestrator closes the release's milestone by hand, in the checklist's act that closes goal milestones | A release milestone stays open where the act is skipped, and the next release's check prints it beside its own, as `frame/design.md` S7 reads. | chosen: the act exists, and S7 keeps a leftover open milestone from reading as a mismatch. |
| The close-issues workflow closes the milestone | A workflow gains a write the issue does not ask for, with its own failure to handle at the release's push. | rejected |
| A12. The description holds no cut point | A reader who wants the commit the release's range starts at runs `git merge-base` on `main` and the release branch. | chosen: `release/next` is cut once and not per release, so the range's start is a fact git gives, and a copy of it in a description goes stale at the next merge into `main` (`frame/design.md` G1). The `Number:` part names the version the number is counted from. |
| A13. A run whose only open milestone opening with `release:` is a title `frame/design.md` S4 names prints `milestone absent:` beside that title's `milestone not read:`, and a run whose only release title is a major prints no `milestone absent:` | The orchestrator reads two lines for one milestone, and has to take from the first that nothing was compared and from the second which title to respell. | chosen: `milestone absent:` says that no open milestone carries a title of H3's form, which is true of a near title and false of a major. Phase 1's builder took the same answer for the gap (`trail/phases/phase-1.md` *What this phase found*), so no phase rebuilds it. |
| A near title alone prints `milestone not read:` and no `milestone absent:` | The run prints no line saying whether a release milestone is open, and a reader takes the near title for the release's milestone, which the comparison did not read. | rejected |
| The words of each line of `frame/design.md` H1 after its opening, and whether other open release titles are named on the `milestone agrees:` line | — | left to the build: the orchestrator and the checklist act on the opening and on the numbers the line names, which H1 and S1 to S7 fix. |
| How the module reads the open milestones from `gh`, and how it keeps a title's text from opening a line | — | left to the build: S5, S7 and S8 fix the results, and no reader outside phase 1 sees the call. Where #1740's change has merged and gives a unit for printing a tracker's value, the build may use it. |
| How the module is loaded by the release check, and the names of its units | — | left to the build: both files are built in phase 1. |
| Where in *Scope* item 5's new section each sentence stands, whether it shows an example description, and how the rewritten paragraphs of the other sections are worded | — | left to the build: H2, H3 and S9 to S16 fix what the texts say, and the citations of the section name its heading, which *Scope* item 5 fixes. |
| Which case reads which text for S9 to S16, and the file each stands in | — | left to the build: each fails where its sentence goes. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 4 of `frame/design.md`, with H1, H4 and the read of H3, the cases of S1 to S8, and the rows of `## Removes` that name a script, the workflow or a test | **Suite.** `bin/test <files> -q`, the runner `CONTRIBUTING.md` gives, over the test files the build finds for the paths it changes, with `tests/text` and `tests/behaviour`, the tree-wide files. No file under `agents/` or `evals/` changes, so the eval harness is not reached. **Run on the real path**, the issue's third *Done when* line: from the top level, after `git fetch origin`, `BASE=origin/main HEAD_SHA=origin/release/next REPO=<owner>/<repo> python3 .github/scripts/release_completeness_check.py` with the real `gh` and the real tracker exits as it did before the change and prints one line of H1 for the open release milestone. It prints `milestone mismatch:` where the release branch's subjects read another number than that milestone names, which `frame/design.md` G13 found on 2026-12-02. Where the two numbers are the same on the day of the run, the run shows `milestone agrees:`, and `gaps.md` says that the mismatch is held by S2's case through the wiring alone. | aa6074012 |
| 2 | H1, H3 and H4 | *Scope* items 5 to 9, with H2, the heading H4 leaves for it, the cases of S9 to S17, and the rows of `## Removes` that name a document | **Suite.** `bin/test <files> -q` over the test files the build finds for the paths it changes, with `tests/text` and `tests/behaviour`. **Search**, from the top level: `git grep --no-color --no-line-number -P '[Nn]o milestone names\|No milestone and no\|A planned milestone is named\|takes three shapes\|no issue moves between\|no milestone moves\|so no person approves\|It reads no milestone and' -- . ':!agentory/threads/1796171339-a-release-milestone-names-its-number'` prints nothing (`frame/design.md` G12; it printed the lines G12 lists at `c17c1fdff`). **Runs on the real path.** *Done when* 1: the cases of S9 to S12 read `docs/releasing/issues-and-milestones.md` and `skills/implement/orchestration.md` in the tree. What the orchestrator does under them needs a batch with a person, which a build cannot start without spawning a session, so the orchestrator takes the run: with `gh api repos/<owner>/<repo>/milestones?state=open` it reads the release milestone its own batch opened, compares the title with H3 and the description with H2, and edits the description to H2 where it differs. *Done when* 2: the case of S13 reads the same section in the tree, and `frame/questions.md` Q2 holds the run. *Done when* 4: the search above, the cases of S16 and S17, and the suite's existing cases on `release/next`. | cffe24fec |

## Overlap with the release

The items read are #1739, #1740 and #1710, as `frame/design.md` G18 dates
them. #1739 changes `skills/code-review/scripts/chain_check.py` and its
cases (its `frame/design.md` *Scope* at `a78153aff`), which this work
neither changes nor reads, so the two do not meet.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1740 | `.github/scripts/release_completeness_check.py`: #1740's issue has it escape the values its workflow commands print, and this work changes its docstring and adds the comparison's call (*Scope* item 2). `.github/workflows/hygiene.yml`: #1740's issue names a step of it, and this work changes the comment above the release check's step (*Scope* item 3). Where #1740 adds a case over every writer of a workflow command, that case reads `.github/scripts/release_milestone.py` | #1740 | It is the smaller change and likely clears first, and this work then takes the merge of the base inside rounds it spends anyway. A check that reads the whole tree would otherwise merge after the content it reads, and that ground does not bind here: the new module writes no workflow command (A5), so such a case passes it in either order. |
| #1710 | `skills/implement/orchestration.md`: #1710's issue rewrites *Orchestrator: drain the rows before the broad run, and keep the records*, and this work adds a paragraph to *Orchestrator: what needs a person is asked in one batch, before the first edit* (*Scope* item 8) | #1710 | The two sections share no line, so git joins them with no hand in it in either order. #1710 rewrites the sentences its issue lists and adds no check, so it likely clears first, and this work does not hold it back. |

## Operational impact

None for an installed repository: no migration, environment variable or
dependency. `.github/` leaves the plugin's `dist`, so the comparison runs
in this repository alone. A repository that runs the plugin gets one
paragraph in the batch section, which asks nothing of a repository whose
policy keeps no release milestone. This pull request carries no version
move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the reading of the frame against the issue propose? 0 proposals; agree 0, agree with a change 0, reject 0 | the frame at `69bb17d88`, read against #1769's points 1 to 6 and its *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-02 | What does the comparison print where the only open milestone that opens with `release:` is a near title, a gap of the frame phase 1's builder filled? The decision goes to the framer: `milestone absent:` beside the near title's `milestone not read:`, and no `milestone absent:` where a major is the only release title | `trail/phases/phase-1.md` *What this phase found*, the paragraph opening **A gap filled, read by the proofer**; `frame/design.md` S3, S4 and S6 do not state the case | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The framer writes a decision's fold** |
| 2026-12-02 | Where does the module's docstring cite the release milestone's section, which phase 2 writes, a handover of phase 1 the frame did not state? The decision goes to the framer: phase 1 cites `docs/releasing/issues-and-milestones.md` by file alone, and phase 2 adds the section's heading to that citation when it writes the section | `trail/phases/phase-1.md` *What this phase found*, the paragraph opening **A departure from the phase boundary the frame names**; `tests/behaviour/test_a_cited_section_stands_in_its_file.py` refuses a citation of a section that does not yet stand | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **The framer writes a decision's fold** |
