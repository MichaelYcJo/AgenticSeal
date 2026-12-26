# The record layout

Where each kind of record lives. Every kind of record this repository keeps
has one home, and this document is the index: one table per place, each row naming a file
or a file shape and the one question it answers. A reader looking for a rule
or a record opens this index and then one file.

It is a policy document. A file that states a rule this index gives another
home links to that home and does not restate it, because two copies of one
rule are one rule today and two after the first edit to either. Where a copy
is found, the copy is the defect.

## Every kind of record, at a glance

| Kind | Home | Size target | Index |
|---|---|---|---|
| The changelog | `agentory/threads/<work-item-id>/changelog.md` while a work item is open; the GitHub Release at the `vX.Y.Z` tag once its release is published | each fragment is under target | the repository's releases on GitHub, by tag |
| A work item's files | `agentory/threads/<work-item-id>/` | each file under target, but a keep file, which `diff` compares and `agentic range` prints by the lines a range changes | the table under *agentory/threads/<work-item-id>/* below |
| The repository's rules | `skills/core/SKILL.md` for the core every party reads, `CLAUDE.md` for how a session in this repository reaches it, `CONTRIBUTING.md` for a contributor's procedure, and the `docs/` document each one links to | each file under target | this document, and `docs/README.md` |
| The configuration | `agentory/config.json`, one key per item; `templates/setup/config.md` documents every key | under target | its keys |
| The follow-up list | `agentory/follow-up.md`, one row per item that waits on a named party | under target | its rows, each naming who answers it |
| The process rows | a `### Process changes` table at the end of a work item's `changelog.md` while its work item is open; the release note's table of the same name once its release is published | each fragment is under target | the repository's releases on GitHub, by tag |

## The size a reader takes whole

**A file a reader is meant to take whole fits one read.** The row and the
estimate are `templates/setup/config.md` *The fold's values*, and what a document
past it owes is `skills/settle/SKILL.md` *A document past its ceiling is
split, never trimmed*.
check: tests/skills/test_fold_check.py

**A supporting file under `skills/`, a Markdown file beside a skill's
`SKILL.md`, is under the 30,000 bytes the shell shows of one command's
output.** A session that prints a longer file is shown its beginning and
misses the rest, so a supporting file past the size is cut at the step that
opens each part. A `SKILL.md` past that size which stands beside an
`orchestration.md` says at its top which part the orchestrator opens at which
step, and any other `SKILL.md` is held to no size.
check: tests/text/test_a_file_opened_whole_fits_one_shell_call.py

## A change writes fragments, never a shared file

A file every branch appends to costs a conflict at the worst moment — after
the broad gate has run, which forces it to run again. So a change writes its
changelog entry into a file of its own, `agentory/threads/<work-item-id>/changelog.md`,
never under a heading of a file every branch shares. No two work items
share an id, so no two branches share a file.

**The release note is built from the fragments at the tag, and no copy of
the notes is kept in the tree.** On the `vX.Y.Z` tag push,
`.github/scripts/publish_release_note.py` reads every fragment the commits
after the previous `vX.Y.Z` tag added and that tag does not already hold,
from the history, so a fragment a settle removed before the tag is still
read. The GitHub Release at the tag is the release's notes. A copy in the
tree is the one nobody works from, and so the one that drifts from its
fragment. A fragment lives from the work item's first entry to the settle
after the release that ships it, and the history keeps it after that.
check: tests/github/test_publish_release_note.py

**A change to the way of working writes its process row in its own
fragment.** A work item whose diff changes `skills/core/SKILL.md`,
`CLAUDE.md`, an `agents/*.md` file, a `skills/*/orchestration.md` file, or
one of the files cut from those for the step that opens them,
`skills/code-review/after-the-inspection.md`,
`skills/code-review/broad-run.md`,
`skills/code-review/dispatch-and-opening.md`,
`skills/code-review/file-length.md`,
`skills/code-review/gate-record.md`,
`skills/code-review/later-inspection.md`,
`skills/code-review/merge-of-the-base.md`,
`skills/code-review/merge-round.md`,
`skills/code-review/open-pull-request.md`,
`skills/code-review/preflight.md`,
`skills/code-review/pr-first-part.md`,
`skills/code-review/the-rounds.md`,
`skills/code-review/when-a-case-acts.md`,
`skills/implement/agentic-route.md`,
`skills/implement/before-the-preflight.md`, `skills/implement/bootstrap.md`,
`skills/implement/decisions-after-the-frame.md`,
`skills/implement/fix-pass.md`, `skills/implement/fold-and-reframe.md`,
`skills/implement/frame-reading.md`,
`skills/implement/framing.md`, `skills/implement/kept-corrections.md`,
`skills/implement/merge-order.md`,
`skills/implement/multi-repository.md`,
`skills/implement/merged-in-parts.md`,
`skills/implement/reports-and-lessons.md`,
`skills/implement/routing-question.md`,
`skills/implement/sentences-against-the-code.md`,
`skills/implement/start-of-a-run.md` and
`skills/verify/one-run-of-two.md`, ends its `changelog.md` with the line
`### Process changes` and a table in the shape `templates/records/process.md`
gives: one row per change, holding the date, the change, one line of why,
and a link to the issue comment or commit it came from. The party that
writes the fragment writes the table with it: the last phase's crafter where
a crafter builds the work item (`agents/crafter.md` *Job*), and the
orchestrator where the session does. The one exception is a work item whose
orchestrator defers the last rows of `frame/plan.md` *Phases* after the phase
before them closed: there the writer is the one
`skills/implement/sentences-against-the-code.md` *implement, the sentences read
against the code* names for that case. A row written with its change leaves no
write for the end of the release, and the next framer reads what the way of
working became and why.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py

**The release note lifts every process row into one table.** Under the
heading `### Process changes`, above the fragments, the note carries every
row of every fragment's process section, in work item id order, and each
fragment follows without its section, so a row is shown once.
check: tests/github/test_publish_release_note.py

## A commit after the build brings its changelog fragment along

**A commit after the build that changes what the work item ships updates the
work item's `changelog.md` in the same range.** The build writes the fragment,
and the release note is built from it as it stands at the tag, so a later
commit that changes behaviour can leave it describing something that no longer
ships. The rule binds whoever writes the commit: the crafter's
fix pass, a fix written after the last round, and an integration commit after a sibling's squash, which the
orchestrator writes. A commit that changes nothing a release note states owes
the fragment nothing.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py

## docs/

The standing policy. Its index is `docs/README.md`.

## agentory/

What the plugin maintains, read and written by machines. Every `agentory/…` path
means the records root, found where the opening paragraph of
`skills/core/SKILL.md` says.

| File | The question it answers |
|---|---|
| `agentory/README.md` | what the root holds, where it lives in each mode, and which file states the export rules |
| `agentory/config.json` | what this repository says about itself, one key per item |
| `agentory/pact.md` | what two or more repositories keep together; present only in the repository that holds the pact |
| `agentory/follow-up.md` | which items wait on a named party, and who |
| `agentory/threads/<work-item-id>/` | one work item's records, the table below |

## agentory/threads/<work-item-id>/

One work item's records, from its first commit to the `settle` fold that
retires the directory. Which file each agent writes is
`skills/implement/SKILL.md` *3. The SDD file set*; this table says what each
file answers.

| File | The question it answers |
|---|---|
| `routing.md` | who frames, builds and reviews this work, where it ends, and whether the orchestrator may merge it into the release branch — answered before the first edit |
| `frame/design.md` | what is built, its scenarios, and the decisions, with the commit the framer read |
| `frame/grounding.md` | the grounds of the frame: the policy clauses it stands on, the facts it stands on with the runs that gave them, and the alternatives dropped |
| `frame/plan.md` | in which phases it is built, how each is shown, which decisions were taken and which choices were left to the build, and the judgments the orchestrator made in the run, each with its grounds and the document it stands on |
| `frame/questions.md` | which questions the tree and a probe could not settle and what was left for a person to do, who answers each, and how each was answered |
| `gaps.md` | what was not verified and who answers it, and what its `## Not done` section holds, which `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* defines |
| `trail/phases/phase-N.md` | what building one phase found, each departure from the frame among it |
| `trail/rounds/round-N.md` | what one review round read, found and closed |
| `changelog.md` | this work item's entry in the next release's notes |
| `trail/gate.md` | the orchestrator's one broad run, on either routing answer |
| `inspection.md` | whether the inspector cleared the work, against the issue and the tree |
| `user-flow.md` | which flow the merged work gives a user, drawn by the builder from the code after the last round where `frame/design.md` `## User flow` says the work changes one; `agentic pr-body` copies it into the pull request body |
| `pr.md` | what the pull request body opens with, after `pr.<lang>.md` where the two language keys of `agentory/config.json` differ: the `Closes` and `Part of` lines and the quotes `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part* lists, each with its coordinate, written once the inspection reads `cleared`, at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and read by no round and no inspection |
| `pr.<lang>.md` | the body's opening in `Commit and pull request language`, where that key and `Record language` name different languages; written and committed with `pr.md`, read by no round and no inspection, and placed by `agentic pr-body` as the body's first part |
| `frame/keep-<N>.txt` | which lines the content search of phase N's *Verified by* cell is to print at that phase's close, one line each as `git grep` prints it with no line number; `diff` compares it, and `agentic range` prints the lines a range changes in it (`skills/verify/SKILL.md` *An absence claim is only as good as the search behind it*) |
| `frame/keep-<N>-paths.txt` | which paths the path search of phase N's *Verified by* cell is to print at that phase's close, where the old spelling stands in a path |
| `screenshots/` | which screenshots the work item committed, where the repository's own policy asks for them; `agentic pr-body` shows each file git carries there at HEAD as an image in the pull request body |

**The files keep these paths until the settle after their release, and
leave together.** `routing.md`, the frame (`frame/design.md`, `frame/grounding.md`, `frame/plan.md`, `frame/questions.md`, and each keep file `frame/keep-<N>.txt` and `frame/keep-<N>-paths.txt`), the trail (`trail/rounds/`,
`trail/phases/`, `trail/gate.md`), the files at the thread's top
(`gaps.md`, `changelog.md`, `inspection.md`, `user-flow.md` where the frame owes it, `pr.md`, and `pr.<lang>.md`
where the two language keys differ) and `screenshots/`, where the work item
committed screenshots, go with the directory, whole, when the
settle removes it (`docs/checks/the-fold.md` *The fold, and what tells it from a deletion*,
and `docs/releasing/release-checklist.md` *Settle what earlier releases left
behind*). A document that still cites a record of it writes the path a
commit holds, as `<commit>:<path>`, which `git show` opens as written.
check: tests/skills/test_settle.py

**A record a template starts carries no HTML comment.** Its template holds headings, table headers, placeholders, the `aicd` blocks the record's grammar asks for and the foot line, and nothing else. The guidance for
writing the record is in the skill or agent definition its writer reads,
stated there once. A comment copied into every record is a second copy of
that guidance, and every reader of the record has to model it.
check: tests/text/test_a_record_carries_no_comment.py

**A record holds a fence around a finding's paste-ready fix and around each of its `aicd` blocks, and a field a check reads stands inside an `aicd` block and nowhere else.** The readers keep one fence state, by the fence rule of `lib/blocks.py`, so an `aicd` block quoted inside a fix belongs to the fix and is not read, and `lib/fields.py` is the one reader of the blocks.
check: tests/skills/test_chain_check.py

**A reader of a record keeps no comment state: it reads `<!--` as text, and
refuses at its line a line outside every fence that begins with `<!--`.** A
record carries no comment, so a comment state in its reader models nothing
the record holds. The refusal stands where the reader reads:
`chain_check.py` in a round record, an `inspection.md` and a `trail/gate.md`,
and `lib/gaps.py` in a `gaps.md`. A `routing.md` is
the exception: its reader, `lib/routing.py`, runs at the pull request
(`docs/checks/the-routing-check.md`), where a refusal would fail the
pull request of a work item framed before its template lost its comments,
so that reader keeps the comment walk of `lib/blocks.py`.
check: record-comment-line-refused

**A fact of a work item has one record, and every other record cites it by path and heading.** What changed, for a user, is `changelog.md`'s. What is built, its rule changes and its removals are `frame/design.md`'s, and the grounds of what is built, `frame/grounding.md`'s. In which phases, by which approach and with which commit each closed is `frame/plan.md`'s. The lines and paths the search of phase N is to print at that phase's close are phase N's keep files'. What the tree and a probe could not settle, what was left for a person to do, and what was assumed in the place of each, is `frame/questions.md`'s. What building one phase found, each departure from the frame among it, is that phase's `trail/phases/phase-N.md`. What one round found is its `trail/rounds/round-N.md`. The one broad run is `trail/gate.md`. What went out unproved is `gaps.md`, and so is what its `## Not done` section holds, which `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* defines. The inspector's audit is `inspection.md`. A record cites another's fact by its path and heading and does not restate it, so a template holds no section or cell that could hold only a copy. `pr.md` and `pr.<lang>.md` are the one exception, because the pull request's reader meets them before the fold: what each holds is stated in `skills/code-review/pr-first-part.md` *Orchestrator: the pull request body's first part*, and neither holds a fact of its own. `changelog.md` is no part of the exception, because `agentic pr-body` writes it before the fold whole.
check: tests/behaviour/test_a_phase_hands_the_next_one_a_record.py tests/behaviour/test_unverified_rows_close.py

**A cited commit is one that `main` or a release branch reaches: a
`<commit>:<path>` citation anywhere except a work item's `trail/` and its
`inspection.md`, and a bare commit in a file outside `agentory/`.** A feature
branch squashes into its release branch, and the squash discards every commit
the branch wrote, so a citation of one opens in no clone after the merge, and
a reader sent to it finds no source. The commit to cite is the squash that
holds the same file, or the path at HEAD where the file is the branch's own. A
round record, a phase record and an inspection cite what a party ran at the
branch's own commits, which the squash orphans as it orphans the round's
`target:` line, and they leave with the work item; a file under
`evals/behaviour/` is not read either. Outside `agentory/` no file has a reason to
name a commit that no clone will hold, so a bare hex token that resolves as a
commit is read there, and one that resolves to no commit is not. Under `agentory/`
a bare commit is not read: a plan's Status cell and a round's `fixed` line
name the branch's own commits by rule, and whether a sentence there cites a
bare commit as where a file was read is the reviewer's reading. Where the
checkout holds no `main` or release branch ref, nothing is judged.
check: tests/text/test_a_cited_commit_outlives_the_squash.py

**Each file is read in a context other than its writer's, by a reader that acts
on a part of it.** `routing.md` is read by every agent the run spawns, by
`lib/routing.py` at the pull request and by a session that resumes the run, for
the rows of its table and for *Why this way* where the orchestrator chose them.
The frame's files other than `frame/grounding.md`, and the keep files, are
read by the builder, the round, `agentic pr-body`, `agentic path` and the
settle, for the sections that `agents/proofer.md` lists in the rule opening
**A round reads the records a later step acts on**, and the inspector opens
`## Removes` of `frame/design.md` only for the removals it confirms; the framer
that answers a later decision reads the rest. `frame/grounding.md` is read by
the orchestrator in its reading of the frame, by the framer that answers a
later decision, and by a round only before a finding that disputes a fact or a
decision the frame states, and no crafter and no inspector opens it, since a
party pays for each byte of each file it opens (`skills/core/SKILL.md` *The
first value: efficient development through the AICD process*). `agentic path`
reads it for the commits that changed it.
`trail/phases/phase-N.md` is read by the next phase's builder, a session that
resumes the run and the round, for each departure from the frame, each choice
taken from a `left to the build` row, what the next phase needs and each claim
that a case was seen red; the inspector opens it only for the claims it samples.
The round and the orchestrator read its `Cases that drive another program:`
line, and the orchestrator reads the round record's line of the same label
(`skills/code-review/orchestration.md`, the paragraph opening **A round record
that does not answer for the cases that drive another program goes back to its
proofer.**).
The record of the plan's last phase holds the account of its search, which the
round reads and the inspector samples
(`skills/implement/sentences-against-the-code.md` *Each fact the change
removed or changed*). `trail/rounds/round-N.md` is read by the
fix pass, the next round, `chain_check.py` and `agentic pr-body`, for its `aicd`
blocks, each finding's grounds and paste-ready fix, and the rows of `## Nits`,
`## Not judged` and `## Probes`; the inspector opens it only for the closes it
confirms. `gaps.md` is read by the
orchestrator and `lib/gaps.py`, for its row blocks, wherever they stand. `changelog.md` is read whole by `agentic pr-body`, the
release note, the round and the inspector.
`trail/gate.md` is read by the inspector and
`chain_check.py`, for its last run block and each line naming a file
`failing in one run of two`. `inspection.md` is read by the orchestrator,
`chain_check.py` and the stamp for its newest verdict block, and by an inspector
that runs again for the claims and their commands. `pr.md` and `pr.<lang>.md`
are read whole by `agentic pr-body` and by the pull request's reader. `user-flow.md` is read whole by `agentic pr-body`, by the inspector against the tree and the issue, and by the pull request's reader.
check: tests/text/test_a_change_reads_its_sentences_against_the_code.py tests/text/test_a_record_states_what_each_case_waits_for.py

## The root records

| File | The question it answers |
|---|---|
| `CLAUDE.md` | how a session in this repository reaches the core, `skills/core/SKILL.md`, which the plugin's `SessionStart` hook prints from the tree here; any rule this repository alone asks of a session, each linking to its home |
| `CONTRIBUTING.md` | how a contribution is made and checked, and what a change to a gate must carry |
| `README.md` and `README.ko.md` | what the plugin is and how to install it |

**A `CLAUDE.md` row that points at a home carries three things: the home's
path and section, the moment a session needs the rule, and the act in one
sentence of the row's own, with the value the act needs.** It carries no
table, reasoning or history. Only the home's sentences are pinned, so a stale
value in a row is a reviewer's finding. No two rule documents share a 15-word run, except two agent definitions, since a passage two definitions share states a fact about each file that holds it; the check does not see a rule restated in fresh words.
check: tests/text/test_the_rules_claude_md_names_have_one_home.py tests/text/test_no_passage_is_pasted_into_a_second_file.py

**Shipped text an agent or a user reads points only at documents the plugin ships: no agent definition, template, skill document or message a script prints names this repository's `CONTRIBUTING.md` or `CLAUDE.md`.** An agent reads a `skills/`, `templates/` or `docs/` path as the plugin's and a bare file name as the repository it works in, so a shipped sentence naming `CONTRIBUTING.md` names, in a user's repository, a file that is not this one. A rule an agent applies lives in its definition or in the skill it opens at that step, and this repository's contributor's guide cites it where a person needs it. A comment or docstring in a shipped script is read by whoever maintains the plugin, a contributor, so it may cite `CONTRIBUTING.md`. The direction is read from the links as written, by `git grep -l 'CONTRIBUTING\|CLAUDE\.md' -- agents templates 'skills/**/*.md'`, whose only hits name a user's own `CLAUDE.md`, and by reading the printed messages of a script the review changes; the proofer does both at stage 1 of a review that changes a shipped document.
