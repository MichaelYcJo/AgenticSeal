# Design: 1796686163-close-blocks-are-placed-by-code

## Grounding

The tree as read at `bbab6130c`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/forms/the-round-record.md` *The round record*, the paragraph opening **The fix pass appends one close block per finding and edits nothing else in the file** | where a close block stands (in its finding's section, after its paste-ready fix) and what it holds, which H2 writes unchanged; the paragraph's bold sentence is cited by `skills/implement/fix-pass.md` and read by a case, so `## Rule changes` keeps it and changes the sentence after it |
| `docs/forms/the-round-record.md` *The round record*, the paragraph opening **Each finding's close block has one writer** | the writer of each close block stays the fix pass, or the orchestrator for a finding it closes with no fix pass, and the orchestrator still commits the record once per step; so the command is run by that writer and commits nothing (*Scope* item 1, `frame/plan.md` *Alternatives considered*) |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | the command decides only on what `lib/fields.py` and the round record's reader return, and names as not read a fence that looks like a block's opener and is not one, deciding nothing on it (S11) |
| `skills/core/SKILL.md` *Judgment is spent where meaning is the question, and a script answers the rest* | where a block stands and whether a finding is open are closed facts of the form, so a script places them; whether a close answers its finding stays the judgment of the round that follows the pass |
| `skills/implement/SKILL.md` *Document layout* | the work item's subject is the code, so the policy documents change by `## Rule changes` for the settle and are not edited in this pull request |
| `docs/running/what-a-script-gates.md` *Which gate a script holds* and *The checks*, which list every check that gates | the command refuses a write, so it takes a row of *The checks* (`## Rule changes`) |
| `CONTRIBUTING.md` *What a change to a gate must carry* | a mechanism added names what it removes (`## Removes`), and `frame/plan.md` *Operational impact* holds the failure direction, the prompt budget, the platforms not tested and what the gate reads |
| `CLAUDE.md` *The core*, the paragraph opening **An agent spawned here receives the installed plugin's copy**, and `bin/agentic`'s header comment, which says the plugin's `bin/` is on the Bash tool's PATH | a crafter spawned in this run follows the installed release's `skills/implement/fix-pass.md` and types the installed release's `agentic`, so no fix pass of this run uses `agentic close`; the promise of what a fix pass does is first applied after the release ships (`frame/plan.md` *Phases*, *Overlap with the release*) |

- G1 `executed`. A close block inserted after the last line of a finding's
  section is read as that finding's close, and the two placements the issue
  names are refused by the reader the pull request check uses. Command:
  `python3 -I test_tmp_placement.py` in
  `/private/tmp/claude-501/s/393238366713/scratchpad/1796686163-close-blocks-are-placed-by-code/framer/`,
  against a `git clone --no-local` of the repository at `bbab6130c`, over
  `agentory/threads/1796618525-the-path-list-holds-one-short-line-per-step/trail/rounds/round-1.md`
  as `git show v0.51.5:` gives it, with finding 2's close block taken out.
  The probe loaded `skills/code-review/scripts/chain_check.py` through
  `lib/sibling.py` from outside the script's directory, built the block with
  the block builder of `lib/fields.py`, and read each text with the check's
  reader of a round record. It printed: before the insert, finding 2 `open` and no
  error; with the block inserted at the end of finding 2's section, which
  ends at the `## Confirmations` heading, finding 2 `('fixed', '1a2b3c4')`
  and no error; with the block inserted at the end of finding 1, which was
  already closed, `a second close block: a finding holds one` at finding
  1's heading; with the block inserted under `## Findings` above the first
  finding, `a close block outside every finding`. The first run of the
  probe failed on an attribute name of the probe's own and the second
  built the inserted text from lines the reader had rewritten; the third
  run, on the record's own lines, printed the results above.
- G2 `read`. `lib/fields.py`'s block builder builds a block's text from
  `(key, value)` pairs and raises on the first line the reader would
  refuse; the close block's kind holds one `verdict:` line
  (`fixed <commit>`, `rejected` or `deferred <home>`), at most one
  `answer:` line and at most one `location:` line. The module's docstring
  makes it the one statement of the `iadd` grammar, so the kind H1 reads is
  added there (*Scope* item 2).
- G3 `read`. `bin/agentic` runs `skills/implement/scripts/agentic.py`, whose
  table of subcommands maps each name to a script and hands it every
  argument after the name; `skills/verify/scripts/gate_file.py` is a script
  that already appends a block built by that builder to a work item's
  record.
  `executed`: `grep -n '"close"' skills/implement/scripts/agentic.py`
  printed nothing, so the name is free.
- G4 `read`. Once it has committed a fix pass's round record, the
  orchestrator runs `chain_check.py --worktree` and has the fix pass repair
  a close-block line the output names
  (`skills/code-review/orchestration.md` *Orchestrator: the run ends with a
  verifying round*). In this plugin a misplaced close block is therefore
  refused before the pull request, at the cost of a repair turn and a
  second record commit, not only at the pull request as the issue says of
  Owlery's runs.
- G5 unverified, nobody's finding. That crafters of Owlery's releases 0.4.0
  and 0.5.0 placed a close block outside its finding or wrote a second one,
  and what Owlery's #869 builds, are the issue's prose; Owlery's repository
  is not in this clone. The owner of both repositories answers it. No
  *Scope* edge stands on it beyond the issue's request itself.
- G6 `executed`. The places that state how a close block reaches a round
  record, from `git grep -n -i "close block"` and
  `git grep -n -i "append"` filtered for close, verdict and deferred, over
  `skills`, `agents`, `docs`, `templates` and `CONTRIBUTING.md` at
  `bbab6130c`. The places this work changes are *Scope* items 4 and 5 and
  the two operations of `## Rule changes`. Every other place the searches
  printed holds as it stands, because each says that a party appends or
  writes a close block, or where it stands, and the command keeps both the
  writer and the place: `agents/crafter.md` (its write list);
  `skills/code-review/SKILL.md` *The record*; `skills/implement/SKILL.md`
  *The frame is judged before it is built to*, *4. The closing memo holds
  only what the diff cannot show* and *5. Incorporate review: read the
  round records first*; the paragraphs of
  `skills/code-review/orchestration.md` that have the orchestrator append a
  close block at the stop, at a rung's home and on the framer's route,
  which *Scope* item 5's sentence governs; `docs/running/the-agent-set.md`
  *What each party writes, and when*; the other paragraphs of
  `docs/forms/the-round-record.md` *The round record*;
  `templates/records/sdd-round.md` and `templates/records/sdd-gaps.md`; and
  the refusal text `skills/code-review/scripts/chain_check.py` prints for
  an open finding. The cases that read `skills/implement/fix-pass.md` *The
  close blocks, last* and the form's paragraph are
  `tests/text/test_a_rule_reaches_the_copies_it_names.py`,
  `tests/text/test_a_moved_rule_leaves_its_definition.py`,
  `tests/text/test_the_rules_have_one_owner.py`,
  `tests/text/test_the_record_is_written_in_words.py` and
  `tests/skills/test_chain_check.py`; the sentences they pin that *Scope*
  items 4 and 5 rewrite are kept in step by the build.
- G7 `read`. `skills/verify/scripts/test_layout.py` puts the test file of a
  `.py` module at `tests/<area>/test_<stem>.py`, the area being the
  module's first directory, so the cases of *Scope* item 1 stand in
  `tests/skills/test_close_blocks.py`, which `## Rule changes` names on a
  check line.
- G8 `executed`. `agentory/config.json` holds no `File length` key, so no
  check of the tree limits a file's lines; its `Document token ceiling` of
  25000 governs the policy documents at the settle, and
  `wc -c docs/running/what-a-script-gates.md` printed 27502 bytes, far
  below it after the one row `## Rule changes` adds.
- G9 `executed`, at `6785f782c`, for the fold of `trail/rounds/round-1.md`
  finding 3. A closes file is read through `lib/fields.py#read`, which
  refuses some lines outside every block in every file it reads, so H1's
  prose decides nothing only outside those lines. Command:
  `python3 -I test_tmp_closes_prose.py` in
  `/private/tmp/claude-501/s/393238366713/scratchpad/1796686163-close-blocks-are-placed-by-code/framer-3/`,
  against a `git clone --no-local` at `6785f782c`, running
  `skills/implement/scripts/agentic.py close` over copies of this work
  item's `trail/rounds/round-1.md`, whose findings are all open, with a
  closes file holding `closes: 4` and `verdict: rejected`. It printed: the
  block alone, and the block with plain prose lines above and below it,
  exit 0; a `<!-- my closes -->` line above the block, exit 1 at
  the closes file's line 1 with the reader's refusal of an HTML comment; a
  `<the closes of round 1>` line above the block, exit 1 at both of the
  block's fence lines with the reader's refusal of a fence line the walk
  cannot place; a `text` fence below the block that never closes, exit 1
  at that fence's line with the reader's refusal of a fence that never
  closes; a file of prose alone, exit 1 naming the closes file and no
  line. Each exit 1 left the record's bytes unchanged.

## Scope

In scope:

1. `skills/implement/scripts/close_blocks.py`, a new module and its own
   subject: placing the close blocks a closes file holds (H1) into a round
   record, refusing what H2 names. It is the `agentic close` command (H2).
   It reads the record through
   `skills/code-review/scripts/chain_check.py`'s round reader, loaded
   through `lib/sibling.py`, so placement and the pull request check read
   one record one way (G1), and builds each block through `lib/fields.py`
   (G2). Results: S1 to S12.
2. `lib/fields.py`: the closes block's kind (H1), beside the close block's
   kind, and the loaders its docstring names. The kind is part of the one
   statement of the `iadd` grammar the module holds, which is the module's
   own subject.
3. `skills/implement/scripts/agentic.py`: `close` joins its table of
   subcommands, so `agentic close` runs the module and `agentic --help`
   lists it (S13).
4. `skills/implement/fix-pass.md`. *The close blocks, last*: the pass writes
   one closes block per finding it answers into a closes file outside the
   working tree, in its scratch directory, then runs `agentic close`; it
   writes no close block into the record by hand, and where the command
   refuses, the pass corrects its closes file and runs it again, or, where
   the refusal is the command's error, names it in its hand-back as contract
   rule 18 asks. The section keeps its heading, which other files cite. The
   file's opening paragraph names the orchestrator as a party that opens
   *The close blocks, last* for a close block it writes with no fix pass
   (S14).
5. `skills/code-review/orchestration.md` *Orchestrator: a phase is a fresh
   crafter, and a fix pass resumes the implementer*: one statement that
   every close block the orchestrator writes, those of its own pass and
   those of a finding it closes with no fix pass, reaches the record through
   `agentic close` as `skills/implement/fix-pass.md` *The close blocks,
   last* gives it (S14).

Out of scope:

- Whether a `fixed` commit is on the branch, and whether it touches a path
  the finding names. The chain check's records arm reads both at the
  orchestrator's `--worktree` run and at the pull request (G4), and the
  issue names placement alone.
- The pull request check's refusals of a close block outside every finding
  and of a second close block. They stay (`## Removes`).
- The proofer's finding blocks. The issue names close blocks, and the
  proofer runs the chain check over its own record before it hands back
  (`agents/proofer.md` *Order of work*).
- `agents/crafter.md`. Its write list says the fix pass writes one close
  block under each open finding, which stays true (G6).
- Two `agentic close` runs on one record at once. One writer closes a
  round's findings at each step, and the orchestrator commits that step's
  blocks together (`docs/forms/the-round-record.md` *The round record*), so
  no step of the run starts a second writer; the command takes no lock.
- A commit by the command. The orchestrator commits the round record as
  the writer left it, by the same paragraph.
- Owlery's own daemon and texts, which are not in this repository.
- The version, which moves at the release in a pull request of its own
  (`docs/releasing/branch-and-release.md`).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 one close placed | Given a round record whose finding `n` is open, and a closes file holding one block for `n`, when `agentic close <record> <closes file>` runs, then it exits 0, the record holds a close block with the same `verdict:`, `answer:` and `location:` lines after the last line of finding `n`'s section that is not blank, every other line of the record is as it was, and the chain check's round reader reads finding `n` with that verdict and no error. This holds for the last finding of `## Findings`, whether a `## ` heading or the end of the file follows it | a case of `tests/skills/test_close_blocks.py` reading the record back through the round reader |
| S2 several closes in one run | Given open findings and a closes file holding one block for each, in any order, when the command runs, then each block stands in its own finding's section and the record is written once | a case of the same file |
| S3 a second close | Given a closes block for a finding the record already closes, when the command runs, then it exits 1, names the finding's number and that it is closed, and the record's bytes are unchanged | a case seen red with the check for a closed finding taken out |
| S4 a finding the record does not hold | Given a closes block whose `closes:` names no `### <n>.` finding of the record, or a record with no `## Findings` section, when the command runs, then it exits 1 naming the number and the record is unchanged | a case |
| S5 two blocks for one finding | Given a closes file holding two blocks that name one finding, when the command runs, then it exits 1 naming the number and the record is unchanged | a case |
| S6 a block the grammar refuses | Given a closes file one of whose blocks `lib/fields.py` refuses, such as one with no `closes:` line, a `verdict:` of another shape, a key the kind does not take or a blank line, when the command runs, then it exits 1 naming the closes file's line and the reader's reason, and the record is unchanged | a case |
| S7 a finding the reader cannot read, or a number two headings carry | Given a finding whose section the round reader refuses, such as one with no finding block, or one below a fence that never closes, when a closes block names it, then the command exits 1 naming the number with the reader's reason, and the record is unchanged. Given a record in which two `### <n>.` headings carry one number, when a closes block names that number, then the command exits 1 naming the number and that two headings carry it, and the record is unchanged | a case |
| S8 nothing to place | Given a closes file that holds no closes block, when the command runs, then it exits 1 saying that nothing was placed, and the record is unchanged | a case |
| S9 a file it cannot read or write | Given a record or a closes file that cannot be read, or a record that cannot be written, when the command runs, then it exits 2 with the path and the reason, and the record is unchanged; argparse's usage error is exit 2 too | a case |
| S10 interruption | Given a run that stops while it writes, then the record holds either its old text or its text with every block placed, never part of a block | a case that makes the final replacement fail and reads the record unchanged |
| S11 a fence that is almost a block | Given a closes file holding a fence whose info string is `iadd` but whose opener line is not exactly the block's opener, when the command runs, then it names that line as not read on stderr and decides the exit by the other blocks alone | a case |
| S12 a record an older build closed by hand | Given a round record whose closed findings were closed by hand under an earlier release, when the command places a block for an open finding of it, then the earlier close blocks are read as they stand and S1 holds | a case over a record from a release tag, and the real-path run of `frame/plan.md` *Phases* |
| S13 the subcommand | `agentic --help` lists `close`, and `bin/agentic close` runs the module | the real-path run |
| S14 the writer's text | `skills/implement/fix-pass.md` *The close blocks, last* has the fix pass write its closes file outside the working tree and run `agentic close`, and write no close block by hand; `skills/code-review/orchestration.md` has every close block the orchestrator writes go through the command | a case reading each file in the tree |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The closes file. A text file outside the working tree, in the writer's scratch directory (contract rule 17). Its fields stand in `iadd` blocks as `lib/fields.py` reads them, one block per finding the writer closes. A block's first line is `closes: <n>`, where `<n>` is the number of the finding's `### <n>. <symptom>` heading, a whole number from 1. Then come the lines of the close block, each spelt as the close block's kind spells it: one `verdict:` line (`fixed <commit>`, `rejected` or `deferred <home>`), at most one `answer:` line, and at most one `location:` line. A line outside every block is prose and decides nothing, except a line that `lib/fields.py#read` refuses in every file it reads, such as a line opening with `<!--`, a fence that never closes, or a fence line below a line that opens an HTML block (G9). H2 refuses such a line, because a block below it could go unread. The kind is defined in `lib/fields.py` beside the close block's kind, from the same value shapes | `agentic close`; the fix pass and the orchestrator, which write the file by `skills/implement/fix-pass.md` *The close blocks, last* |
| H2 | The command. `agentic close <round record> <closes file>`, both paths as given on the command line. It reads the record from the disk, never from a commit, and writes it only where every block of the closes file is placed; it makes no commit. For each block it writes, into the section of the finding `closes:` names, after the last line of that section that is not blank, the close block holding the same `verdict:`, `answer:` and `location:` lines in that order and no `closes:` line, so the record holds the form `docs/forms/the-round-record.md` *The round record* gives. It refuses a block that names a finding the record's round reader does not return as open, a finding the record does not hold, a number that two `### <n>.` headings of the record carry, a finding named by two blocks, a block or a line outside every block that `lib/fields.py` refuses (H1), and a file holding no closes block. Exit 0: every block placed. Exit 1: a refusal, each refusal on its own stderr line naming the finding's number, the closes file's line, or, for a file holding no closes block, the closes file, and the record unchanged. Exit 2: a file that cannot be read or written, or arguments argparse refuses, and the record unchanged | the fix pass and the orchestrator, which run it; `skills/code-review/scripts/chain_check.py`, `agentic pr-body`, `agentic path` and `.github/scripts/finding_counts.py`, which read the record it leaves |

## Rule changes

- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: The block stands in the finding's section, after its paste-ready fix, and holds its `verdict:` line
  to: The block reaches the record through `agentic close`, which
    places it at the end of the finding's section, after its paste-ready
    fix. Every close block reaches a round record through that command,
    the orchestrator's for a finding it closes with no fix pass among them,
    so none is written into the record by hand. The command reads the
    record through the pull request check's own reader, refuses a close of
    a finding the record does not hold open and a second close of one
    finding, and writes nothing where it refuses one. The block holds its
    `verdict:` line
- change
  file: docs/forms/the-round-record.md
  section: The round record
  from: check: fix-pass-two-lines
  to: check: fix-pass-two-lines tests/skills/test_close_blocks.py
- add
  file: docs/running/what-a-script-gates.md
  section: The checks
  to: | `agentic close` (`skills/implement/scripts/close_blocks.py`) | the fix pass, the crafter's or the orchestrator's, after its last fix commit; the orchestrator, where it closes a finding with no fix pass | the file it is given, its `closes:` blocks and each line outside them, through `lib/fields.py`'s reader; the round record's findings and their sections, through `chain_check.py`'s round reader | refuses at exit 1, writing nothing, a block, or a line outside every block, that `lib/fields.py`'s reader refuses, a `closes:` line naming a finding the record does not hold open, a `closes:` number that two `### <n>.` headings of the record carry, two blocks naming one finding, and a file holding no `closes:` block; names a fence whose info string is `iadd` and whose line is not the opener as not read, and decides nothing on it; exits 2, writing nothing, where a file cannot be read or the record cannot be written | whether the close answers its finding: the round that follows the pass, or the inspector where no round follows it |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| the rule sentence that has the fix pass write each close block's lines into the record itself, "each line spelt as `lib/fields.py` reads it" | `skills/implement/fix-pass.md` *The close blocks, last* | `agentic close` builds each block through `lib/fields.py` and places it (*Scope* items 1 and 4); the pass writes the closes file of H1 in its place |

No gate goes. The pull request check's refusals of a close block outside
every finding and of a second close block
(`skills/code-review/scripts/chain_check.py`) stay, because
they also hold a finding block the proofer writes by hand, a record a
person edits, and a record an earlier release wrote, none of which passes
through the command. What they caught in this plugin's own runs is not
counted here: the issue's account of Owlery's runs is the one catch record
named (G5). What goes is a repair turn, the fix pass moving or removing a
block the orchestrator's `--worktree` run named (G4), and the one sentence
above.

Framed 2026-12-08 by framer, before the build.
