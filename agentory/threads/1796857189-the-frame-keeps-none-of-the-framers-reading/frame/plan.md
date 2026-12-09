# Implementation Plan: 1796857189-the-frame-keeps-none-of-the-framers-reading

## Technical context

The tree as read at `07b51d1f62fb702650bf271c6ae4fbd463646725`.

- `templates/records/sdd-plan.md` *Technical context*, whose placeholder
  asks for the files the work builds on by path and forbids a line number,
  and whose line above it names the commit (`frame/design.md` *Grounding*,
  the row of `skills/implement/SKILL.md` *Document layout*).
- `agents/framer.md` *Job*, the guide's table under **A frame states the
  plan and leaves the code to the build**, the list of what each frame
  file holds, and the paragraph opening "A coordinate in a frame names the
  file".
- `skills/implement/framing.md` *Order of work* step 4, which reads the
  tree, and *Rules*.
- `agents/crafter.md` *Order of work* step 2, which lists what the crafter
  reads first.
- The test files `frame/design.md` G8 names, which pin sentences of those
  texts, and `tests/text/test_no_passage_is_pasted_into_a_second_file.py`
  (G9).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The map as a table of `frame/plan.md` *Technical context*, rewritten in place (H1) | The proofer, the inspector and the orchestrator read the plan whole and carry the map's bytes without acting on them | chosen: the premise that keeps the section is that it already is the frame's list of the files the work builds on, dated to the commit read, which a fold leaves and a round does not hold against HEAD (read: `frame/design.md` *Grounding*, the rows of `skills/implement/SKILL.md` *Document layout*, `skills/implement/orchestration.md` and `agents/proofer.md`); G7 puts the bytes the other parties carry at 0.19% of an item's crafter weight for each 1,000 tokens of map |
| The map as a file of its own, `frame/map.md`, which only the framer and the crafter open | A new record needs a template, a row of `skills/implement/SKILL.md` *3. The SDD file set* and of `docs/layout/the-record-layout.md`, a place in the dating and the fold rules, and *Technical context* then states the same files a second time or loses its subject | rejected: it saves G7's 0.19% and costs those texts |
| The map as a section of `frame/design.md` | The design states what is built, and the inspector and `agentic pr-body` read its sections; a list of files to open is how the build starts | rejected |
| A column of `frame/plan.md` *Phases* naming the files each phase opens | The table's header is matched by `tests/behaviour/test_the_set_a_work_item_always_has.py` and `evals/scripts/rule_cases.py`, and `agentic path` and the pull request body copy its cells | rejected |
| A row names the phases whose build opens the file (H1's `Phase` cell) | The framer assigns a file to the wrong phase, and that phase's crafter searches for it as today | chosen: G4 shows a phase's crafter touches a median 58% to 67% of the files the frame's lists name, and that opening the rest costs more than the opening read saves |
| One list for every phase, opened whole by each crafter | A phase carries the files of the other phases for its whole spawn (G4) | rejected |
| A row names units, and the crafter reads at the unit | A unit is renamed by an earlier phase, and the later phase's crafter searches for it | chosen: half of a crafter's uses of a frame-named file are a `grep` for the place in it (G3), and a file read whole that the phase reads one unit of is carried by every later call (G4); a unit's name at the commit read is a fact the framer read |
| A row names a line number beside the unit | The line moves at the build's first edit, and a later phase and a fix pass read a false number | rejected |
| The third cell says what stands in the file, in the words `site`, `call`, `precedent` and `test` | The words are new to a framer and a crafter, and the template has to define them | chosen: the issue's words, that the work changes, calls, follows or tests a unit, say what the build will do, which `agents/inspector.md` *Order of work* step 4 holds against HEAD and `agents/proofer.md` reads as a record; the words keep each relation the issue names and state the tree's side of it |
| The third cell in the issue's words, `changes`, `calls`, `follows`, `tests` | A phase that ends up not changing a unit leaves a row HEAD contradicts, which costs a finding, a fix pass and a fold | rejected |
| The opening read binds a phase spawn, and a fix pass opens no row by it (H2) | A fix pass searches for a file the map names | chosen: a fix pass reads the places its round names and is a median 42 calls, so one file opened for nothing costs about 3% of its weight (G5) |
| The crafter opens every file the frame names in any section | The frame names a median 20 files a phase never touches, which opened whole cost a median 31.4% of the spawn's weight (G4) | rejected |
| The crafter opens the files the present *Technical context* names, with no change to the framer | The section names a median 25% of the files a crafter opens first, and a median 4 a phase never touches (G3, G4) | rejected |
| A hook that records each file the framer opens and writes the list for the crafter | The item's crafters touch a median 62% of the files a first framer read (G4); the list holds no unit, no phase and no reason; and a file under the clone's git directory does not reach a crafter in another clone | rejected: which files a phase opens is a judgment of meaning, which `skills/core/SKILL.md` *The first value: efficient development through the IADD process* gives to an agent |
| The orchestrator's spawn prompt carries the coordinates | The orchestrator pays for them in the longest context of the run, and the prompt names a median 12% of the crafter's files now (`test_tmp_overlap3.py`, executed) | rejected |
| A check of `chain_check.py` that each path of the map stands at the plan's commit | It catches a mistyped path, which the builder's judgment of the frame catches at the first read with no script | rejected |
| A rule in the framer's definition alone, with no template change | A session that frames alone begins from the template and never reads the definition | rejected |
| The rule of what a row is in `skills/implement/framing.md`, and the guide's row and the coordinate's place in `agents/framer.md` | A fold that opens no `framing.md` writes a row without the rule | chosen: a fold leaves the map (`frame/design.md` *Grounding*), so only a first frame writes rows, and the definition, which every framer spawn pays for, grows by what every spawn needs |
| Keep the heading *Technical context* | The name does not say the section is a map | chosen: `skills/implement/SKILL.md` *Document layout*, `skills/implement/orchestration.md` and test files cite the heading (G8), and a plan framed under an older build carries it |
| Rename the section | Every citing text and case changes, and an older plan has no section of the new name for the crafter's sentence to read | rejected |
| A fold adds or corrects rows of the map | The map then states the tree at more than one commit, and each fold costs a read of the tree | rejected |
| The A/B on Owlery item `1796730553` (G6) | The issue lets the framer choose the part to frame, so four frames can frame four scopes | chosen: the crafter of this branch's base built its phase 1 on this machine with 82 read or search calls before its first code edit (G6), which leaves the map room to show; #1917's earlier A/B on another machine (its issue's second comment, read) gives the same phase further context; and the run's prompt names the part the item's first framer chose |
| The A/B on another Owlery item of 500 to 1,999 lines | No other item has a run of the base's crafter on this machine to read its result beside. A sample of Owlery's merged items of that size, which is not whole since it did not list item `1796730553` itself, held items of two phases and two rounds merged between 2026-11-29 and 2026-12-01 (executed: `git log` over Owlery's `main`) | rejected |
| Each run starts from Owlery `174d592f78fc` with the item's `routing.md` taken from `545e37ce8f63`, in a repository that holds no later commit | The framer cannot read what the item's first framer fetched from the remote | chosen: both commits stand on Owlery's `main`, the file is the routing commit's own (G6), and no run can read the item's frame or its build; both sides lack the same reads |
| Each run starts from a clone of Owlery at the item's routing commit | The commit stands on no `main` or release ref (G6), and a clone holds the item's squash, where a framer can read the built frame | rejected |
| The targets of row *A/B run* | With two runs a side and a frame drawn anew in each, a move of a quarter can fall inside the spread of side A's own runs | chosen: 49% of a crafter's read and search calls before its first edit name only files the frame names or a framer read (G3), and the target asks for half of that; the weight's computed gain, 3.83% at most before the first edit, is below any spread two runs show, so the weight and the context are held to no rise, and the framer's weight to 110%, since G7's map of 1,000 tokens written once is under 1% of a 2.63M spawn (G6). A record that misses a target or reads no result goes to the framer as a decision before the inspector is spawned |
| Each further place outside the policy root that states or pins what *Scope* items 1 to 4 change, beyond those G8 names | | left to the build: the proofer reads each further place the build finds, and what it did there, in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A frame's plan lists, for each phase, the files standing in the tree that the phase's build opens and the units read in each, and a crafter building a phase opens them before it searches. *Scope* items 1 to 5; H1, H2 | `bin/test <files> -q` for the files under `tests/text`, `tests/behaviour`, `tests/evals` and `tests/skills` that read `agents/framer.md`, `agents/crafter.md`, `skills/implement/framing.md` or `templates/records/sdd-plan.md`, the files of G8 and G9 and `tests/text/test_every_agent_reads_the_contract.py` among them. *Done when* item 1, for what the texts state: the cases of rows *The template asks for the map*, *The definition asks for the map*, *The step's text says what a row is*, *Opening read* and *Fix pass*, each reading its file in the tree. *Done when* item 1 for what a framer and a crafter do under those texts, and item 2, by the orchestrator, since the run spawns agents: Owlery item `1796730553` is framed and its phase 1 built four times on this machine in the order A, B, A, B. Each run starts in a new repository that holds Owlery `174d592f78fc` and its ancestors and no remote, on a branch named as the item's `routing.md` names it, with one commit that adds that `routing.md` as `545e37ce8f63` holds it, and `pnpm install --frozen-lockfile --prefer-offline`. Each run is `claude -p <prompt> --plugin-dir <side> --model claude-opus-5-5 --settings '{"enabledPlugins":{"agentic@agenticseal":false}}'` with no permission bypass, side A a `git clone --no-local` of AgenticSeal at `8ef23ec1d` and side B one of this branch at this phase's commit. The prompt is one text for the four runs: it hands the issue's body as a file, has the session spawn the framer for the part the item's first framer chose, the route's decisions split from their effects (G6), and then spawn the crafter for phase 1 of the frame that framer committed. The record reads the framer and crafter sub-agent transcripts for the measures of row *A/B run*, as `test_tmp_overlap2.py` counts a call, a read, a search and the first code edit, and beside them: the rows and bytes of each side B map; the files side B's crafter opens between its records and its first search; of the files the map gives phase 1, the share the crafter read or edited; of the files the crafter read before its first edit, the share the map names; the lines each run's phase 1 changed, against which its weight is read; and whether any transcript names `545e37ce` or the item's pull request. It is posted on #1921 and closes the phase's `gaps.md` row. *Done when* item 3: *Overlap with the release*, read by the proofer and the inspector | |

## Overlap with the release

The spawn and the issue name #1917. #1918 and #1916 of the same milestone
were merged into the release branch before this branch was cut (executed on
2026-12-10: `git log` shows their pull requests' commits under this
branch's base), so neither meets an open change of this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1917, on its pushed branch as read on 2026-12-10 | `agents/crafter.md` *Order of work* step 2. Its branch rewrites the step's first sentence to read the work item's records in one call, and adds a sentence that opens, in one call, every file the frame's *Scope* items name that the tree holds, ending "before you search the tree for any of them"; its case in `tests/text/test_every_agent_reads_the_contract.py` reads both | #1921 | The owner asked for this order, and that #1917 be run again after this change (`routing.md`, and the issue's *Done when*). At its merge of the base #1917 keeps this item's sentence of H2 whole and its own first sentence. Its *Scope* sentence stands beside H2's: a file *Scope* names that stood at the frame's commit is a `site` row of the map, and what the sentence still adds is a file an earlier phase created, which the map cannot hold. G4 gives that sentence a reading its frame did not have: *Scope* names a median 2 files a phase's crafter never touches, at a ceiling of 3.4% of the spawn's weight when opened whole, against 0.73% for the calls it folds (G3). Whether it narrows to the *Scope* items its phase's *Delivers* cell cites is #1917's framer's to decide, as a fold of that item |

## Operational impact

- **Failure direction**: the change adds no gate and refuses nothing. A
  map that names a file its phase does not need costs that crafter the
  file's carry, and a map that misses a file costs the search a crafter
  makes without it.
- **Prompt budget**: the change asks a person nothing.
- **Platforms not tested**: none applies; the change is text an agent
  reads and its cases read files.
- **Compatibility**: a plan framed under an older build holds no `Phase`
  cell, and a crafter of this build opens nothing by the new sentence for
  it (`frame/design.md` row *Older plan*). A crafter of an older build
  reads a plan that holds the map as it reads any plan.
- **The A/B run** frames and builds one Owlery item four times, at about
  USD 80 on the owner's account, approved in the batch of 2026-12-10
  (`routing.md`).
- **The version** does not move in this pull request (`routing.md`).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| | | | |
