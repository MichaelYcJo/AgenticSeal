---
name: settle
description: |
  Settle the released work items: show the sections of the policy documents
  (`docs/` unless `Policy root` names another) that their commits changed,
  grouped by section and in merge order, read each section against its
  group's designs and the code, write each section that does not state the
  group's latest decision, decide every open row of their records, then remove
  their directories.
  Use when: preparing a release and the work items have accumulated; a
  session asks what `agentory/threads/` is still holding, or runs `agentic settle`.
---

# settle, write each section's latest decision

A work item's design states the rules the work changes in its
`## Rule changes` section, one row for each, and the section is reviewed with
the design. The work item's build writes each rule into the policy root in
its own pull request (`skills/implement/SKILL.md` *Document layout*), so the
settle meets a section that already holds each decision a build wrote. The
section's form, the shape of a rule and the index are
`skills/settle/rule-changes.md`, which the design's author opens to write
the section. Released
designs pile up into a timeline: a later design may restate what an earlier
one decided, and the code may have moved past both. **The designs say what
was decided and in what order,
the code says what holds now, and the settling session reads each section
against them and writes it as the latest decision the code bears out where
it does not state that decision. The script reads and removes, and lists
where to look: the sections the released work items' commits changed. It
writes no policy document and judges nothing.**

The settling session is the session the owner runs the settle in. **It puts
the person at most two questions, both before its first edit, and none after
them**: which directories besides `agentory/` hold decisions to fold, and, where
the dry run lists a document of one, which of the documents listed the
settle promotes (*Directories a person names*). Everything else it decides
from the tree: it takes a default where the tree does not decide and writes
it down, and the owner reviews its pull request.

```
agentic settle                  the dry run: each group of released work items
                             whose commits changed one section, the work items
                             that changed none, every open row, the files named
                             like a record and not read, and what --apply
                             removes
agentic settle --from DIR       the dry run, and every document of DIR, a
                             directory a person names, with the commits that
                             added and last changed each; repeatable
agentic settle --all-earlier    the dry run, with the judgments of the plans
                             every earlier settle removed, not only those of
                             the two newest removing commits
agentic settle --apply          remove each released directory whose record
                             holds no open row and whose version's published
                             note, where one is read, carries its entry
agentic settle --released-at REF  what counts as released (default origin/main)
```

The script is `skills/settle/scripts/settle.py`, and `agentic settle` runs it;
`bin/agentic` is on the Bash tool's PATH while the plugin is enabled. It needs
python 3.12 or newer.
Where the `agentory/` root is under the common git directory,
`skills/settle/local-mode.md` *In local mode* says what changes, and the
settling session opens it before step 2 of the procedure.

## When it runs

**When the owner calls it, not at every release.** Released work items wait
on disk until then. It is invoked, never triggered: no hook runs it and no
gate refuses a branch over an unsettled work item.

## What the dry run shows

`agentic settle` reads the work items released at `--released-at`, each
`frame/design.md` as that ref holds it, or in local mode as its directory holds it,
and writes nothing:

- **Each group**: the work items whose commits changed one section of the
  policy root, in merge order. A work item's commits are, where the root is
  shared, each commit on `--released-at` that is no merge and that adds a
  file inside its directory or carries a routing trailer naming it, and in
  local mode its pull request's merge commit, read against its first parent.
  A commit changes a place for each heading that holds a line it changed: a
  `.md` file of the policy root, or of one of its groups, and the innermost
  heading above the line, in the commit's text for a line it added and in its
  parent's text for a line it removed. A document the commit added or deleted,
  and a changed line above a document's first heading, are a place with no
  section. A `.ko.md` edition is a document of its own. Two places are one
  group where one section holds the other, because a section's range holds its
  sub-sections, and a work item that changed two sections is in both groups.
  A work item's place in the order is the first commit on `--released-at`
  that adds its `frame/design.md`, or, for a work item with no design, the first
  that adds any file of its directory, or in local mode its pull request's merge
  commit's place on `--released-at`. The group opens with each place's lines
  in the working tree, or the words saying its heading is not there, and
  lists each work item with its design's path. Two work items whose commits no
  ancestry orders are marked `unordered`, for the settling session to order
  by content. A merge commit shows no diff of its own, so a section only a
  merge's own resolution changed is not in a group, which no guard covers.
- **The work items to read whole**: each released work item whose commits
  changed no section, with its design's path where it holds one. A commit
  `git` could not read is named with what git said, and the others are read.
- **Every open row** of every released record's closing memo, each with
  the backticked paths it names and whether each is in the working tree.
  Their heading names the four kinds of *The settling session's procedure*
  step 6 in its table's order, and gives no row a kind: the settling
  session decides each.
- **The files named like a record and not read**: a file in a released
  work item's directory whose name is that of a record the settle reads
  there, `gaps.md`, `frame/design.md` or `frame/plan.md`, at any path but
  that record's own, such as `trail/gaps.md` or a top-level `design.md`,
  each with the record it is named like. Only the exact name is read, and
  no file's content, so none of its rows is counted and none keeps its
  directory: what it holds is the settling session's to judge. The section
  is printed only where it names a file.
- **The judgments**: every row of every released `frame/plan.md` *Judgments
  of the run*, the decisions the orchestrator made in its run with their
  grounds, grouped by the `Judged against` cell, the document each stands
  on, with each work item's round count beside it. A plan with no such
  section prints nothing. A heading whose letters, case folded, are the
  section's and that is not it is named as not read at its line, and so is
  a section whose table is not under the exact header. A `trail/rounds`
  that is a link, or a directory the dry run cannot list, is named in place
  of a count.
- **The judgments earlier settles removed**: every row of the
  `<name>/threads/<id>/frame/plan.md` files that the two newest removing
  commits on `--released-at` deleted, where no directory `<id>` stands in
  the working tree, `<name>` being one directory at the repository's top of
  any name, so a plan a records root held under an earlier name is read. The
  names are the history's: no list of them is kept. A plan of an older
  layout, `<name>/specs/<id>/plan.md` or `specs/<id>/plan.md`, is neither
  read nor named, because the section is younger than that layout. Each
  work item is read once, at the parent of the newest commit that deleted
  its plan under any name.
  A removing commit is a commit at which a plan is read that way, so a
  commit whose every deleted plan was deleted again later, or belongs to a
  directory that stands, is none, and a commit that only moves a plan from
  one root name to another is none. Where older removing commits stand, the
  section ends with a line counting them, never their rows, and naming
  `agentic settle --all-earlier`, which reads the plans of every removing
  commit and prints no such line.
  Each plan is read by the reader *The judgments*
  uses: a near heading and a table not under the exact header are named as
  not read, at the coordinate `<short>^:<path>`, and so is a plan whose
  text git does not hold there, with what git answered, and a plan whose
  path holds a newline, which `git cat-file --batch` would read as two
  names and so is never asked for. The rows are grouped by the `Judged
  against` cell exactly as written, in the order first met, the removing
  commits newest first. Each work item's line gives the lowest `vX.Y.Z`
  tag that holds the oldest commit adding its plan under any name, or says
  no tag holds that commit, and the removing commit's short hash with its
  `(#N)`. A `git` that fails is named with what it said, and the dry run
  goes on.
  The section matches no row to another, so a row here sharing a cell with
  a row above is not a recurrence, and two cells spelt apart are not two
  kinds: whether two rows are one kind is the settling session's judgment
  (step 5). The section is printed only where it holds a row, a line not
  read, or the line counting older removing commits. Two limits no guard
  covers: a shallow clone lists no plan deleted past its boundary, and a
  plan only a merge commit's own resolution deleted is not listed, because
  a deletion is read from the diff of the commit that made it, and a merge
  commit shows no diff of its own.
- **The commits that add no work item**: each commit on `--released-at`
  after the newest removing commit that is no merge, adds no file inside a
  `<name>/threads/<id>/` directory, `<name>` one directory at the
  repository's top of any name, and carries no `IADD-Routing`,
  `AICD-Routing` or `Seal-Routing` trailer that names a work item, newest
  first, each with its short hash, its commit date and its subject, and with
  the trailer where it reads `no work item`. A squash merge writes its own
  message and drops the trailer of the branch commit, but its diff stays, so
  a `direct` change stands here whether or not a trailer was kept. Where no
  commit removed a plan, the range opens after the oldest commit that adds a
  file inside a work item's directory, so a repository's first settle does not list each
  commit made before it adopted the plugin, and the section's first line
  names that commit; a ref with neither says in one line that it found no
  commit to start from. The section holds
  commits that are no route, a settle's commit and a commit that moves the
  version among them, and, where the repository merges without squashing,
  each commit of a work item's branch that adds no file under its directory
  and carries no trailer. The script decides none of them: the settling
  session reads each line (step 5). A `git` that fails is named with what it
  said, and none is listed. The section is printed where it lists a commit
  or says one of those lines, with `--all-earlier` as without it, and not in
  local mode or under `--apply`. A merge commit shows no diff
  of its own, so a file only a merge's own resolution added is not read.
- **The named directories**, printed only with `--from`: each directory
  named, with its count of documents, and under it one line per document.
  A document is every file
  `git ls-files --cached --others --exclude-standard` lists under the
  directory, at any depth and of any extension, so a file git ignores is
  not one. Each line holds the file's path, the commit that added it and
  the commit that last changed it, each as a short hash and a date, read
  from one `git log` per directory. Renames are off, so a moved file counts
  as added where it lands, and a merge's own change is read (`--cc`): a
  merge whose result at the file differs from every parent's changed it,
  and added it where no parent holds it, however the result came to
  differ. A commit that deleted the file is neither its add nor its
  change; for example, a deletion on a branch whose merge kept another
  branch's content is not the file's last change. A line ends `changed in
  the working tree` where `git diff HEAD` names the file.
  A file no commit adds, untracked or staged and never committed, reads
  `no commit adds it`. Documents are listed in the order of the commits
  that add them, and those no commit adds come last, in path order. A file
  two named directories hold is listed under the first one named. A root
  holding no work item prints the listing before its settled line. No line
  of it is a proposal (`skills/settle/named-directories.md` *Directories a
  person names*).
- **What `--apply` removes**, the citations into it from outside
  `agentory/threads/`, and the checks under `tests/` that read `agentory/threads`.

Nothing is refused or held in the dry run: an unordered pair, a commit git
could not read and an open row are all shown.

## The settling session's procedure

1. Put the first question of *Directories a person names* to the person:
   which directories besides `agentory/` hold decisions to fold.
2. Run `agentic settle`, the dry run, on the settle's branch, with
   `--from <dir>` for each directory the answer named.
3. Where the dry run lists a document of a named directory, read each
   document whole with the code it bears on, write its proposal row, and
   put the table to the person as the second question of
   `skills/settle/named-directories.md` *Directories a person names*. The
   listing is git's facts about each file, and the settling session writes
   the row. Where it lists none, ask nothing more.
4. For each group, open `skills/settle/rule-changes.md` once, then read the
   section as it stands, the `## Rule changes` of each design the group
   lists in merge order, and the code the rule names, its `check:` targets
   first. Each row the person's answer left marked `promote` joins the group
   of the place it names, as `skills/settle/named-directories.md`
   *Directories a person names* says. A work item's build writes its
   decisions into the section in its own pull request, so the section is
   read before it is written: where it states the group's latest decision as
   the code bears it out, leave it as it stands; where a design states a rule
   that no build wrote, as in a design built before builds wrote them, write
   the section as the latest decision states it, in the settling session's
   own words; where the code has moved past that decision, write what the
   code does. A commit can change a section for a reason that is no rule, such
   as a rewrap, and the settling session reads it and leaves the section. An
   earlier design's decision that a later one restates is superseded: it is
   settled with its group. Where two designs of a group quote one text, the
   section keeps what each adds, and where the two cannot both stand, the code
   decides between them, as it decides where the code has moved past a
   decision. This step leaves the rest of the document as it was, and writes no
   marker.
5. Open `## Rule changes` of each work item listed to read whole, and write
   by hand a rule it states that the policy root does not hold, an operation
   in the form designs took before builds wrote their rules among them, as
   step 4 writes a group's. Then read *The judgments* and *The judgments
   earlier settles removed*, and read each kind of judgment there against what
   it cost and what it caught: where one kind of judgment recurs across work
   items or across releases, kept costing rounds, or keeps costing more than
   it returns, rewrite the section that kind stands on in this settle, as step
   4 writes a group's, so the guidance improves from the record
   (`skills/core/SKILL.md` *A judgment stands on a source document, and is
   written down with both*). Where the judgments of a kind had no source
   document to stand on, write one, into the section of the policy root that
   answers their question, or, where no section does, into a new section or a
   new document that the index names (`skills/settle/rule-changes.md` *The
   index*). A command run by the owner of the repository whose
   release made the judgments may read, rewrite and write the same way outside
   a settle. Whether an earlier row is one
   kind with a current row is the settling session's judgment, read from
   what each row says and not from its cell's spelling: the dry run groups
   by the cell as written and decides no kind. A row whose `Judgment` cell
   opens with `Which correction the person gave holds for the next run:` keeps
   a correction the person gave, and is written into the section its `Judged
   against` cell names in the first settle that reads it, though no other row
   is of its kind (`skills/implement/reports-and-lessons.md` *Orchestrator: where a
   decision or a lesson is written*). Where that section already states the
   correction, or the code has moved past it, the settling session writes
   nothing into the section and names the row in step 12 with that reason.
   *The judgments earlier
   settles removed* holds the plans the two newest removing commits
   deleted. Where a kind the settling session reads may have come before
   them, run `agentic settle --all-earlier` and
   read the older rows its section adds; a kind standing on a section an
   older settle rewrote is such a kind. The released routes are judgments
   too: each released `routing.md` whose *Why this way* says the orchestrator
   chose its rows, and each commit *The commits that add no work item* lists
   that was a route chosen to run `direct`, with the grounds its body gives.
   That section lists a commit whose trailer reads `IADD-Routing: no work
   item` or `AICD-Routing: no work item`, a commit made before the trailer
   took the name `IADD-Routing`, which carries `Seal-Routing: no work item`,
   and a squash commit that kept no trailer. A settle's commit and a commit
   that moves the version stand in it and are no route, so the settling
   session reads each line before it takes the line for one.
   `git log --grep` on a
   commit's short hash lists the later commits that name it, which is where
   a defect such a route let through shows. Where one kind of route keeps
   letting defects through, the section to rewrite is
   `skills/implement/agentic-route.md` *Under agentic*.
6. Decide each open row against the tree, and close it in its record with
   `state: closed` and a `closure:` line saying what closed it. A memo the
   dry run names as of the old form, or as holding no block, is rewritten
   first, as `skills/implement/SKILL.md` *4. The closing memo holds only what the
   diff cannot show* states in the paragraph opening **A memo of the old
   form is rewritten**:

   | The row is | When | What closes it |
   |---|---|---|
   | moot | it names a unit the tree no longer holds | the coordinate showing the unit gone |
   | answered | another record or a later run already answered it | that record or run, named |
   | a measurement no record asks for | it names a run, a platform or a reading no record holds, and no failure, report or decision on record depends on its answer | the reason, naming what the answer would have decided; nothing is opened |
   | a measurement nobody has taken | it names a run, a platform or a reading no record holds | the issue it is re-homed to |

   On record means in a record that outlives the settle and rests on the
   answer: an open issue, a failed run, or a rule or design of another work
   item. The row's own work item is not such a record, its design, its
   questions and its rounds among them, because `--apply` removes its
   directory and nothing in it can wait on the answer. The row's own
   `answerer:` line is not one either.

   A row that fits more than one kind takes the first that fits, in the
   table's order. A measurement of a unit the tree no longer holds can no
   longer be taken, so it is moot. Every measurement no record asks for
   also fits *a measurement nobody has taken*, and it comes first, so it is
   closed before it can open an issue: an issue nothing on record waits on
   costs its reader a reading and a close.

   A measurement something on record needs is re-homed with one issue per
   distinct measurement (`gh issue create`), its body listing each row it
   would answer with the row's work item, its text, its answerer and the
   record that needs its answer. A repository with no tracker re-homes it
   as an `agentory/follow-up.md` row.

   Open each file the dry run names as not read, and decide each item in it
   that reads as an open row by the same table. Write nothing into the
   file, since `--apply` removes it with its directory; the pull request
   body names each such item with its kind and what closed it, as it does
   a row. Open each fence like a block that the dry run names in a memo too,
   and decide each item in it that reads as an open row by the same table,
   the pull request body naming each with its kind and what closed it.
7. Where the tree does not decide, take a default and write it down for the
   pull request body.
8. Read the facts steps 4 and 5 read for a fact that more than one rule file
   states, keep each such fact in its home, and turn each other statement into a
   citation of the home. A rule file is a file
   `agentic rules --check` reads (`skills/settle/scripts/rules.py#rule_files`).
   The facts are the decisions steps 4 and 5 read: each rule a group's designs
   state in `## Rule changes`, each decision a promoted document adds to a
   group, each rule step 5 writes by hand, and each section step 5 rewrites
   from a recurring kind of judgment. For each such fact, run the search
   contract rule 19 states, from the repository's top, and read each line it
   prints.

   A line becomes a citation of the home, by the home's path and, in italics,
   the heading the home's statement stands under, where it states the fact and
   stands in a rule file other than the home. This step rewrites no line of any
   other file, such as a docstring, a test, `README.md` or a record under
   `agentory/threads/`, and where a new citation breaks a pin, step 11 changes
   the pin. A `.ko.md` edition is no second statement: it follows its English
   edition in the same commit. A sentence that states a named moment stays, as
   contract rule 19 states.

   The home is one of the rule files in which the search printed a line that
   states the fact. So every citation this step makes points to a statement of
   the fact, and this step writes no statement into a file that held none. Among
   those files, the home is the one that the party acting on the fact opens at
   the step where it acts on it, as `skills/core/SKILL.md` *The first value:
   efficient development through the AICD process* cuts documents. Where two
   parties act on the fact from different files among them, the home is the one
   that states the form or the rule the two share. Where that leaves no single
   file, as for a fact no party acts on, the home is the one that the policy
   root's index, `<policy root>/README.md`, names for the question the fact
   answers. Where neither test decides, as where the file a test names states
   none of the fact, take one of those files as a default, as step 7 states.
   Where two statements of
   one fact say different things, write the home as the code bears it out, as
   step 4 decides between two designs, and turn the other statement into a
   citation of it. This step puts no question to the person.

   A session that resumes a settle stopped part way through this step reads the
   citations already made from the settle branch's commits and its uncommitted
   changes, for the list step 12 asks, and judges again each statement left,
   because a settle keeps no log (*A settle is not a work item*).
   check: tests/text/test_settle_reads_before_it_removes.py
9. Run each rule's `check:` targets over what the settling session wrote, and change
   what a failure shows still standing on the old fact. The step is done when every
   `check:` target passes. It does not look for the other checks that read what the
   settling session wrote, such as a line-length check, a pin on a sentence it rewrote,
   or a check that reads the corpus: a search of the tests' text finds a module only by
   how it spells a path, so no such search lists them all, and step 11 runs every one.
10. Run `agentic settle --apply`, with no `--from`, which it refuses.
11. Run the repository's `Broad gate` command. It is the one run that reads
    every check. Where a case fails because a pin under `tests/` or a copy
    such as a README row still states the old fact, change that pin or
    copy, and name each in the pull request body. Where a check that reads
    the corpus fails, answer it as *Answer every check that reads the
    corpus* says. Run the failing modules until they pass, then run the
    `Broad gate` command again. The step is done when the `Broad gate`
    command passes with no edit after it.
12. Open the pull request. Its body lists, per group, the decision and its
    grounds (the work item ids in merge order, the superseded decisions,
    the code coordinate, and the path of each promoted document), each
    rule a design stated that the policy root did not hold with how it was
    written, the rows
    by kind with what closed each, the defaults it took, the answers for
    the checks that read the corpus, each kind of judgment that recurred
    across releases with the releases it recurred in, each source step 5
    wrote for a kind of judgment that had none, with its place and the
    judgments it was written from, each row that keeps a
    correction the person gave with what the settle did with it, and how it
    was checked. It names each
    directory `--apply` kept for its note, with the tag, the pull request
    and where its fragment can be read, as its `kept` line gives them, so
    the owner can repair that note before a later `--apply` removes the
    directory. It names the
    directories the first question's answer named, or says the answer was
    "none" and whether the session took it for want of a way to ask. It
    lists every proposal row with its place, its proposal, its grounds and
    the person's mark. It lists each fact step 8 found stated in more than one
    rule file: the fact, in one sentence; the file kept as its home, with the
    heading; each statement turned into a citation, by its path and heading;
    and each statement found and left standing, by its path, with why it
    stands. The list says that the read started from the facts steps 4 and 5
    read, the released work items' decisions and those of each promoted
    document, so a copy of any other fact was not read.
    Where step 8 found no fact stated twice, or steps 4 and 5 read no
    decision, one sentence says which.

## Directories a person names

**A directory besides `agentory/` that holds decisions, such as architecture
decision records, RFCs or another tool's spec files, reaches the policy
root only through a settle, only where a person names it, and only in the
documents the person marks `promote`.** Nothing in the plugin finds or opens
such a directory on its own, and no configuration key names one. Which
directories hold decisions, and which of their decisions becomes policy,
are the person's to decide, and the tree answers neither, so the settle
asks. Every other judgment of the settle stays the settling session's.

**The first question asks which directories besides `agentory/` hold decisions
to fold.** The settling session puts it before its first edit. Its answers
are "none", which runs the settle as it runs without `--from`, or one or
more paths, each passed to the dry run as `--from <dir>`, relative to the
directory `agentic settle` runs in or absolute. The question states the one
limit no guard covers, in this sentence: a directory that holds the `agentory/`
root, such as the repository's top, lists the root's own files too, and the
settling session proposes each of them `skip`, because the settle already
reads those records. A session that cannot put the question takes "none",
and its pull request body says so.

Where the answer names a directory, the settling session opens
`skills/settle/named-directories.md` before step 2 of the procedure. It
holds what `--from` refuses, the proposal row the session writes for each
document, the second question, and how a promoted row is written.

## What `--apply` does

- **It removes every released work item directory whose record holds no
  open row in the working tree**, whole, its process record included,
  whether or not it wrote a `frame/design.md`. A row closed on disk and not yet
  committed is closed.
- **It keeps a directory whose record still holds an open row**, or whose
  record cannot be read, and names each row.
- **Where the root is shared and the repository's notes are built from the
  fragments, it keeps a released directory whose version's published note
  does not carry its entry, and names it.** The published note is the one
  copy of a fragment outside the history, and the removal leaves the
  history as the only copy, so a note that lost an entry is caught before
  that. The check runs after the open-row check, for each directory that
  check would remove.
  - A note is read where `--released-at` holds the work item's
    `changelog.md` with text in it, the oldest commit adding it ends its
    subject with `(#N)`, and a `vX.Y.Z` tag holds that commit. The version
    is the lowest such tag by number. An empty fragment gets no entry in a
    note, so none is read for it.
  - The note is the version's release in one
    `gh api --paginate 'repos/{owner}/{repo}/releases?per_page=100'` list,
    drafts left out. It carries the entry where its body links
    `https://github.com/<owner>/<name>/pull/<N>`, under any owner and name
    and with no digit after N, or holds the HTML comment naming the work
    item's id, which the notes published before entries linked their pull
    requests carry.
  - **Notes are read only where the repository builds them from the
    fragments.** The release workflow that builds a note from the fragments
    is the plugin's own (`.github/scripts/publish_release_note.py`), and
    the plugin ships no copy, so a repository's notes may be written by
    hand or by another tool and say nothing of a fragment. The same list
    tells the two apart: where no published release holds a whole line
    `[#N](https://github.com/<owner>/<name>/pull/N)`, the line that opens
    an entry, or the old comment on a line of its own, no note is read and
    every directory goes.
  - A directory whose note does not carry the entry is kept, and its `kept`
    line names the tag, the pull request and `git show <commit>:<path>` for
    its fragment's text. So is one whose version has no published release,
    where the list holds at least one; where it holds none, the repository
    publishes no Releases, and the directory goes.
  - A directory with no note to read goes, in each of these cases: no
    `changelog.md` at `--released-at` or one with no text, an adding commit
    that names no pull request, no version tag, no published release, or
    notes not built from the fragments. A `no note read:` line under its
    `removed` line says which case held.
  - The list is asked once, before the first removal, and only where some
    directory gets as far as a version tag. A list `gh` cannot give, and a
    `git` that cannot read what a note is checked by, stop the run with
    exit 2 and one sentence saying what was said, and nothing is removed.
    The dry run reads no note.
- **It names each file the dry run names as not read, and decides nothing
  on it.** A `not read:` line under the directory's `removed` or `kept`
  line names the file, which goes or stays with its directory; the
  directory's record at its place alone decides which.
- **It prints, for each directory it removed, the rows its record closed
  with what closed each**, so the pull request body can copy them.
- **It writes no policy document.** The settling session has written them
  by then, and `--apply` prints `agentic fold`'s lines over the policy root
  after the removals.

It exits 0 when it kept nothing, 1 when it kept a directory, and 2 when the
arguments or the tree are unusable, a note that cannot be checked among
them. Its
last line counts each, the directories kept for a row apart from those kept
for a note.

**A reference root is history, read where the work touches what it
describes, and input to a settle only where a person names it.** A
project's own `specs/`, as `templates/setup/config.md` *Reference specs*
says, is read where the work touches what it describes, and cited in the
`frame/design.md` whose rule changes it informed or in the section a settle
writes from it. It reaches a settle only as a directory the person names at
the first question of *Directories a person names*: the settle does not
read the `Reference specs` key to find such a directory, as
`templates/setup/config.md` *Reference specs* states. `agentic settle`
never writes there, and neither does the
settling session: `--apply` removes only under `agentory/threads/`.

## A released work item with no `frame/design.md`

A released work item with no `frame/design.md` states no rule, and it leaves like
any other: `--apply` removes it once its record holds no open row, unless
its published note keeps it (*What `--apply` does*). The dry
run lists it as stating no rule, and its open rows with every other record's.

## Answer every check that reads the corpus

**A settle is not finished until every check in the repository being settled
that carries a population floor over `agentory/threads/` has been answered.**
A floor is an assertion like `len(records) > 200` over a walk of
`agentory/threads/`. A settle shrinks the corpus by design
(`docs/layout/one-root-by-lifetime.md` *The dependency rule*), so such a
check can fail after `--apply`. No list of such checks that a document
writes down is whole, which is why the dry run lists them: it lists every
`tests/` file that reads `agentory/threads`, and every path outside
`agentory/threads/` that cites into what `--apply` removes. Each check gets
one answer, written down:

| Answer | When it fits |
|---|---|
| **retire the case** | it was about a shape the settle removes, and nothing is left for it to be about |
| **re-point it at a fixture corpus** | the property is still worth checking, and a built tree checks it better than whatever the repository happens to hold |
| **decline** | the case and the floor are right, and the settle waits for that population to exist again |

Lowering the floor until the run passes is not an answer: it turns a check
into a comment.

## A document past its ceiling is split, never trimmed

After the removals, `--apply` names each document past the `Document token
ceiling` key in `agentory/config.json`, as `agentic fold` does, and neither refuses
it. The settling session may split such a document by who opens each
section and at which step, as `skills/core/SKILL.md` *The first value:
efficient development through the AICD process* states, in the settle's
pull request or in a later pull request, and it cuts nothing to fit.
The plugin sets no ceiling; a repository states its own.

## A settle is not a work item

**A settle opens no directory under `agentory/threads/`**: no `routing.md`, no
frame, no round records, and the routing question is not asked for it.
Where the root is shared, its commits carry
`AICD-Routing: no work item` as their trailer
(`skills/commit-pr-convention/SKILL.md`). What it wrote is reviewed at
its pull request. It keeps no log: what
changed is the diff. Where the root is shared the removed designs are in git
history; in local mode no commit holds them, and the dry run names
`agentic export` for whoever wants a copy. A settle that
opened a work item would leave a directory for the next settle to remove, and
settling would never end.

So a settle writes no changelog fragment.

## What this does not do

- The script does not judge. Which decision is latest, whether the code has
  moved past it, what each row is, and the place, the proposal and the
  grounds of each named document are the settling session's, the mark on
  each document is the person's, and the owner reviews them at the pull
  request.
