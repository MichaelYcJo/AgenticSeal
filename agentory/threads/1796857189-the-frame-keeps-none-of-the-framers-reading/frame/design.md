# Design: 1796857189-the-frame-keeps-none-of-the-framers-reading

## Grounding

The tree as read at `07b51d1f62fb702650bf271c6ae4fbd463646725`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **A document is cut by who opens it and at which step** | Where the reading map stands is weighed by which parties open that file and pay its bytes (G7), and the rule of what a row is stands in `skills/implement/framing.md`, which a first frame opens, while `agents/framer.md` holds only what every framer spawn needs (*Scope* items 2 and 3) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | "Nothing is kept beside the tree to stay in step with it, such as a stored count or coordinate": the map states the tree at one named commit, no party keeps it in step with HEAD, and it holds no line number (H1) |
| `skills/implement/SKILL.md` *Document layout*, the paragraph opening **A record that says what the tree held names the commit that held it** | `frame/plan.md` *Technical context* is already dated to the commit the framer read, so each coordinate there is a claim about that commit that HEAD does not contradict. The map stands in that section, and the third cell of a row says what stands in the file at that commit and never what the build will do (H1) |
| `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **One fold reaches every statement of the fact it changes** | "In a section the frame dates to the commit it read, a statement of the tree is not folded": a fold leaves the map's rows as written, so this work changes no text of the fold (*Scope*, out of scope) |
| `skills/implement/SKILL.md` *The frame is judged before it is built to* | A row of the map that is wrong about the tree is the builder's *no*, written in the phase record, as a path any row of a frame states is. No check of the map is added (`frame/plan.md` *Alternatives considered*) |
| `agents/proofer.md`, the rule opening **A round reads the records a later step acts on** | The rule's list holds no *Technical context*, and holds "a sentence that says what the work does or concludes" in any section. The words H1 gives the third cell name the tree's side of each relation, so a row is no such sentence and a round raises no finding on it |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `## Removes` says why nothing goes in return for the rule, and `frame/plan.md` *Operational impact* states the failure direction and the prompt budget |
| `docs/running/measuring-a-run.md` *What a measurement must survive, and what it must not invent*, the paragraph opening **A band flags a reading for judgment** | The A/B record reads a difference against the spread between side A's own two runs, and weighs a reading past a target toward more cost beside what the change bought (row *A/B run*) |

The readings G1 to G7 were run on 2026-12-10 on this machine, over the
Owlery transcripts under the Owlery repository's folder under
`~/.claude/projects/` (1,236 sub-agent transcripts), with the weights of
#1917: input 1, output 5, cache write 1.25, cache read 0.1. The scripts are
`overlap.py` (the issue's, unchanged), `ovlib.py`, `test_tmp_overlap2.py`,
`test_tmp_overlap3.py` and `test_tmp_precision.py`. They stand in the
framer's scratch directory, which the framer's hand-back names, for the
orchestrator to post on #1921. A call is one assistant message. A file is a
path that Owlery's history holds outside its records (`git log --all
--name-only`), and a token of a transcript counts as that file where it is
the path or its end from a `/`, in one file only.

- **G1, the issue's reading reproduces.** `TRANSCRIPTS=<the folder> python3
  overlap.py` prints the issue's figures: 114 work items, 358 crafter
  spawns, a median of 12 files in 29 calls, 44% and 76% (executed).
- **G2, the issue's reading is wrong in four ways, and its conclusion in
  one.** Read in `overlap.py` and corrected in `test_tmp_overlap2.py`
  (executed). Its path pattern keeps only six top directories and six
  extensions and reads `src/x.ts` and `apps/desktop/src/x.ts` as two files.
  It counts every framer spawn of the item, a fold that ran after the
  crafter among them: a mean 15% of a crafter's files, and a median 0%,
  were read only by a framer spawn that ended after the crafter started. It
  stops at a write to a scratch file as the first code edit. It counts a
  suite run piped to `tail` as a read. Its pairing by the first id of the
  prompt moves 7 of 663 spawns to another item than their tool calls
  name, which changes nothing. Corrected, over 258 phase builds of 97 work
  items with a framer spawn that ended before the crafter started: a median
  of 16.5 files in 17 read or search calls before the first code edit.
  **The frame does not keep none
  of the framer's reading: it names most of those files, and names them
  scattered.** G3 holds the shares.
- **G3, where the files of a crafter's opening reading stand.**
  `test_tmp_overlap3.py`, over the 219 phase builds of 93 work items whose
  transcript holds the frame the crafter read (executed). Of the files a
  crafter read or searched by name before its first code edit, median and
  mean:

  | Where the file stands | Median | Mean |
  |---|---|---|
  | the design's *Scope* names it | 15% | 19% |
  | the plan's *Technical context* names it | 25% | 27% |
  | either of those | 37% | 37% |
  | the design's *Grounding* names it | 38% | 38% |
  | the frame names it in any section | 67% | 65% |
  | a framer read or searched it by name, and the frame names it nowhere | 8% | 8% |
  | a framer saw it in a result only, and the frame names it nowhere | 12% | 15% |
  | no frame text and no framer result holds it | 7% | 11% |

  A file the frame names by its bare file name counts as not named, so the
  fifth row is a floor. Of the 4,893 read or search calls before the first
  code edit, 10% name only files *Scope* names, 21% only files *Scope* or
  *Technical context* names, 42% only files the frame names anywhere, 49%
  only files the frame names or a framer read, and 32% name no file, a
  search of the tree. Their cache read and input are 0.73%, 1.57%, 3.33%,
  3.83% and 3.25% of the spawns' whole weight. Read and search calls after
  the first code edit are 23.8% of that weight, 8.54% of it in calls
  naming only files the frame names. Of the tool uses that name a
  frame-named file before the first edit, 49% are a `grep` in that file,
  21% a `sed -n` range, 17% a `cat`, and 8% a `Read`.
- **G4, a list of files opened at the start costs more than it saves
  unless it holds only what the phase opens.** `test_tmp_precision.py`,
  over 275 phase builds of 20 calls or more (executed). The spawn read,
  searched or edited a median 67% of the files *Scope* names, 58% of those
  *Technical context* names, 45% of those *Grounding* names and 43% of
  those the frame names anywhere, which leaves a median of 2, 4, 11 and 20
  named files a spawn never touched. One file read whole is a mean 4,525
  tokens (`carry.py` of #1917, issuecomment-7565932960, read), written once
  and read again by every later call, so those untouched files, opened
  whole at the start, would cost a median 3.4%, 6.3%, 17.3% and 31.4% of
  the spawn's weight, against G3's 0.73% to 3.83%. The estimate counts a
  file of a later phase that the tree does not hold yet as opened, so it
  is a ceiling for a plan of more than one phase. Of the files the first
  framer spawn of an item read or searched by name, a median of 30.5, the
  item's crafters later touched a median 62% (`test_tmp_overlap2.py`,
  executed).
- **G5, a fix pass reads what its round names.** `test_tmp_overlap2.py`
  (executed): a fix pass is a median 42 calls and 0.77M weight, against
  92.5 calls and 2.97M for a phase build, so one untouched file read whole
  costs it about 3% of its weight.
- **G6, the item of the A/B, under this branch's base.** An A/B of
  #1917 built phase 1 of Owlery item `1796730553` on this machine from the
  item's own frame; its transcripts stand under `~/.claude/projects/`
  (read on 2026-12-10). Side A's first run, whose crafter #1917's plan
  gives as that of `8ef23ec1d` (read):
  172 calls, 4.86M weight, a median context per call of 179k, and before
  its first code edit 82 read or search calls over 49 files, of which the
  item's frame names 22 anywhere, 8 in *Technical context* and 3 in
  *Scope* (executed). The item's first framer spawn of 2026-12-08 weighed
  2.63M in 86 calls (executed). Owlery commit `174d592f78fc`, the base the
  item's branch was cut from, and `545e37ce8f63`, the item's squash, whose
  parent is `174d592f78fc` and which changes 997 lines outside its
  records, stand on Owlery's `main` (executed: `git for-each-ref
  --contains`, `git show --numstat`). The item's `routing.md` at
  `545e37ce8f63` is the file its routing commit wrote, byte for byte
  (executed: `git diff --quiet` between the two, exit 0), and the routing
  commit itself stands on no `main` or release ref of Owlery (executed),
  so this frame names the base and the squash and takes the routing file
  from the squash. The item's first framer was told to frame the issue's
  first part only and chose the route's decisions (read: its spawn prompt
  in the transcript).
- **G7, what the map's bytes cost each party that opens the plan.**
  `test_tmp_overlap2.py` (executed), over 120 work items with a framer and
  a crafter: a median 274.5 crafter calls in 3 spawns, 84.5 proofer calls
  in 2 spawns, 45 inspector calls in 1 spawn, and 8.53M crafter weight an
  item. A map of 1,000 tokens carried by every call of every crafter,
  proofer and inspector spawn, and written once by the framer, weighs a
  median 0.67% of the item's crafter weight; carried by the crafter alone,
  0.48%. The orchestrator's own session, which reads `frame/plan.md` at
  the spawn, is not counted: its transcript holds several work items.
  `agents/proofer.md` *Order of work* step 3 and `agents/inspector.md`
  *Order of work* step 2 read `frame/plan.md` whole (read).
- **G8, the places that state what this work changes.** `git grep` at the
  commit above for `unit of code`, `Technical context`, `the work builds
  on` and `Read the work item` (executed) prints, beside the texts of
  *Scope* items 1 to 4: `tests/text/test_review_axes.py`,
  `tests/text/test_the_rules_have_one_owner.py`,
  `tests/text/test_a_moved_rule_leaves_its_definition.py` and
  `tests/behaviour/test_the_set_a_work_item_always_has.py`, whose cases pin
  sentences of those texts and which *Scope* item 5 names;
  `skills/implement/orchestration.md` and `skills/implement/SKILL.md`,
  which name *Technical context* as a dated section and hold as they
  stand; and `templates/records/sdd-design.md`, whose `## Removes`
  placeholder names a unit of code for its own rows and holds as it
  stands. The same search over `docs/`, `README.md`, `README.ko.md` and
  `CONTRIBUTING.md` for the framer's rule and the crafter's first read
  prints no statement of either (executed), which is why `## Rule changes`
  holds the no-change block.
- **G9, what a check of the tree holds the phase's commit to.**
  `agentory/config.json` holds `Document token ceiling` at 25,000 and no
  key for a file's length (read); the ceiling reads the policy root, which
  this work does not write. `tests/text/test_no_passage_is_pasted_into_a_second_file.py`
  reads every `*.md` under `skills/`, `agents/` and `templates/` for a
  passage two files share (read), so the template, the framer's
  definition, `skills/implement/framing.md` and the crafter's definition
  each state their own part of the map and cite the others. The broad
  gate is the config key's command, the orchestrator's.

## Scope

1. `templates/records/sdd-plan.md` *Technical context*: the placeholder
   asks for the reading map of H1 in place of its list of the files the
   work builds on. It keeps the line naming the commit, the citation of a
   *Grounding* row for a structural assumption, and its heading (row *The
   template asks for the map*).
2. `agents/framer.md`: the guide of *A frame states the plan and leaves
   the code to the build* states the map among what a frame states; the
   paragraph on a coordinate names a row of *Technical context* among the
   places a coordinate names a unit of code, as the unit's name at the
   commit that section names; the guide says why code that stands at the
   commit read is a fact the framer read and a line number is not; and the
   list of what `frame/plan.md` holds names the map (row *The definition
   asks for the map*).
3. `skills/implement/framing.md`: step 4 of *Order of work* sends the
   files its reading found that a phase's build opens to the map, and one
   rule under *Rules* says what a row is and what is none (row *The step's
   text says what a row is*).
4. `agents/crafter.md` *Order of work* step 2: the sentence of H2 (rows
   *Opening read*, *Fix pass*, *Older plan*).
5. The cases of `tests/` that pin the sentences items 1 to 4 change, in
   the test files G8 names, hold the changed texts.
6. The reading the issue's *Asked* item 3 asks for before building is G1
   to G7, with its scripts posted as the paragraph above G1 says.
7. The A/B run of row *A/B run*, which the orchestrator takes
   (`frame/plan.md` *Phases*).

How each item of the issue's *Asked* is met, and where the frame corrects
the issue:

- **Item 1, the map.** H1. The issue says the frame keeps none of the
  framer's reading. G3 shows the frame names two thirds of the files a
  crafter opens first, in sections the crafter cannot tell apart from the
  files it need not open (G4). The map therefore gathers, for each phase,
  the files that phase's build opens, with the units read there, and adds
  the files the framer read and named nowhere.
- **Item 2, the opening read.** H2. It reads the rows of the crafter's own
  phase, at the units they name, and not in a fix pass (G4, G5).
- **Item 3, the recount.** G2 to G7.

Out of scope, each with why:

- **A file of its own for the map, and a section of `frame/design.md`.**
  `frame/plan.md` *Alternatives considered* weighs both.
- **The proofer's, the inspector's and the orchestrator's texts.** None
  opens the map as a list to act on, G7 puts its bytes in their context at
  0.19% of an item's crafter weight for each 1,000 tokens, and the table
  of `## Grounding` says why a round and a fold already leave it as it
  stands.
- **A line number in the map.** A line moves at the build's first edit,
  and a later phase and a fix pass read the same row.
- **`skills/implement/fold-and-reframe.md` and the fold's rules.** A fold
  leaves a dated statement of the tree, the map among them.
- **#1917's sentence of the same step**, which opens the files *Scope*
  names. `frame/plan.md` *Overlap with the release* states how the two
  meet.
- **The crafter's searches after its first code edit**, 23.8% of its
  weight (G3). The opening read does not reach them, and the A/B's weight
  per spawn reads whether the map does.
- **An index of the tree for the framer and the proofer**, which is #1554.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| The template asks for the map | Given `templates/records/sdd-plan.md`, when a framer or a session framing alone begins `frame/plan.md` from it, then *Technical context* holds the line naming the commit, H1's header row, and a placeholder that asks for H1's cells, names the words that open the third cell, forbids a line number and a file or a name the build writes, and cites a *Grounding* row for a structural assumption | a case reading the template in the tree |
| The definition asks for the map | Given `agents/framer.md`, when a framer reads *A frame states the plan and leaves the code to the build*, then the guide's first column holds the map, the coordinate paragraph names a row of `frame/plan.md` *Technical context* as a place that names a unit of code, and the text says that code standing at the commit read is stated by file and unit and never by line. The paragraph still states no count of its places | a case reading the definition in the tree |
| The step's text says what a row is | Given `skills/implement/framing.md`, when a framer reads the tree at step 4, then the text sends each file a phase's build opens to the map, and a rule says that a row is such a file with its units, one of the words H1 gives its third cell and its phases, and that a file read only to rule something out, a policy document, a record of a work item, a file the build creates and a name the build gives are no row | a case reading the file in the tree |
| Opening read | Given a crafter spawned to build a phase of a work item whose plan holds H1's table, when it reaches step 2 of its *Order of work*, then after the work item's records it opens the files that the rows whose `Phase` cell names its phase name and the tree holds, each at the units its row names, together, before any search of the tree for one of them | a case reading `agents/crafter.md` in the tree; in the A/B, side B's calls after the records |
| Fix pass | Given a crafter spawned for a fix pass, when it reaches step 2, then the step has it open no row of the map, and it reads what the round record names | the same case, which reads that the sentence is bound to a phase spawn |
| Older plan | Given a plan framed before this change, whose *Technical context* holds no `Phase` cell, when a crafter reaches step 2, then no row names its phase and it opens nothing by that sentence, as the crafter of the base does | read, from H2's sentence; side A of the A/B builds from a plan with no such cell |
| A wrong row | Given a row that names a file or a unit the tree at the plan's commit does not hold, when the builder judges the frame, then it is a *no* of `skills/implement/SKILL.md` *The frame is judged before it is built to*, written in the phase record, and the build goes on | read, from that section, which this work does not change |
| A/B run | Given Owlery item `1796730553` framed and its first phase built twice by side A, a clone of AgenticSeal at `8ef23ec1d`, and twice by side B, a clone of this branch at phase 1's commit, as `frame/plan.md` *Phases* runs it, when the orchestrator reads the four runs' framer and crafter transcripts, then side B's mean count of the crafter's read and search calls before its first code edit is at most 75% of side A's mean; side B's median context per crafter call is at most 110% of side A's; side B's mean crafter weight per spawn is at most side A's mean plus the spread between side A's two runs; side B's mean framer weight is at most 110% of side A's; and the suites the phase's *Verified by* cell of each run's own plan names pass in all four runs. A difference smaller than the spread between side A's two runs is read as no result | the orchestrator's A/B record, posted on #1921, against these targets and against G3's and G4's computed shares |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The reading map.** In `frame/plan.md` *Technical context*, under the line naming the commit, one table whose header row reads exactly `\| File \| Units \| What stands there \| Phase \|`. A row is one file the tree holds at that commit. `File`: its path from the repository's top, backticked. `Units`: the names of the functions, classes, cases or headings read in it, each backticked and spelt as the file spells it at that commit, or the word `whole`; no line number. `What stands there`: opens with one of four words in lower case, then the number of the *Scope* item it serves, and the *Grounding* row where a structural assumption of the plan stands on the file. `site`: the code that *Scope* item changes stands in these units. `call`: these units call a `site` unit, or one calls them. `precedent`: an implementation of the kind the work adds, which stands already. `test`: the cases, fixtures or helpers that pin a `site` unit or that the work's new cases stand beside. `Phase`: the numbers of the phases whose build opens the file, separated by commas. The table holds no file the build creates and no name the build gives | the framer, which writes it; the crafter, at step 2; the case that pins the template; the orchestrator's A/B reading, which counts side B's rows, their bytes and the files of phase 1 |
| H2 | **The crafter's sentence.** Step 2 of `agents/crafter.md` *Order of work* holds one sentence, after the sentence that lists the work item's records, that binds a phase spawn and no fix pass, names `frame/plan.md` *Technical context* and the `Phase` cell, and ends in the words `before you search the tree for any of them`. It has the crafter open, together, the files that the rows naming its phase name and the tree holds, each at the units its row names. The rest of its wording is the build's | the crafter; the case that reads the step; #1917's branch at its merge of the base, whose sentence of the same step ends in the same words (`frame/plan.md` *Overlap with the release*) |

## Rule changes

- nothing
  why: the policy root states neither what a frame leaves to the build nor what a crafter reads first (G8), and the texts this work changes are an agent's definition, a skill's file and a template, which the work edits in place.

## Removes

- nothing
  why: the work rewrites one placeholder, one guide and one step in place, and takes no text, check or case out of the tree. Nothing can go in return for the rule it adds to the framer: the list of files that *Technical context* asked for is the same section's table now, and no other mechanism of the tree tells a crafter which files to open. What the rule costs is G7's bytes and the framer's writing, which the A/B's framer weight reads, and what it catches is G3's calls, which the A/B's first measure reads.

Framed 2026-12-10 by framer, before the build.
