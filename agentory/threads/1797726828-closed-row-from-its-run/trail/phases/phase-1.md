# Phase 1: 1797726828-closed-row-from-its-run

## What this phase found

**A departure from the frame: the form's reader is `lib/closed_row.py`, and its cases stand in `tests/lib/test_closed_row.py`.**
`frame/design.md` *Scope* item 1 and H4 name the new reader `lib/closing.py`
and its cases `tests/lib/test_closing.py`. At `eac69bc55` both paths stand
as another module and its cases: `git show eac69bc55:lib/closing.py` prints
the reader of a pull request body's closing keywords, which
`lib/body_quotes.py`, `lib/frame_parts.py`,
`skills/code-review/scripts/chain_check.py`,
`skills/code-review/scripts/pr_body.py` and the scripts under
`.github/scripts/` load. *Scope* item 1 asks for "a module of its own" that
answers for one kind of input, so the build gave the closed row's reader a
file of its own under a name no file holds. Judged against
`frame/design.md` *Scope* item 1 and H4, and `skills/core/SKILL.md` *The
first value: efficient development through the AICD process*, the paragraph
on a document cut by who opens it.

These frame statements name the old path, and the build does not write
them: *Scope* items 1, 2 and 5, H4, the S4 and S14 rows of *User scenarios
& acceptance*, the third row of `## Removes`, and the `to` and the check
line of the first and the fourth operations of `## Rule changes`, in
`frame/design.md`; the *Phases* row 1 Delivers and *Verified by* cells, A1
and A16, in `frame/plan.md`. The build wrote the first and the fourth
operations into `docs/running/the-broad-gate.md` and
`docs/running/what-a-script-gates.md` with `lib/closed_row.py` in place of
`lib/closing.py`, and the first one's check line names
`tests/lib/test_closed_row.py`. So the records arm refuses both operations
until each is rewritten in place: the preflight in the clone below printed
`frame/design.md:282` and `frame/design.md:297` for them, and
`frame/design.md:307` for the sixth operation, which phase 2 writes.

**A departure from the frame: the two members of `tests/skills/test_gate_records.py#test_accepts_what_the_read_does_not_reach` that `## Removes` row 2 names stay.**
The case calls `answerers`, the read of an open row. A16 of `frame/plan.md`
*Alternatives considered* puts the read of a closed row in a unit beside
it, `closings`, so `answerers` still gives nothing for a closed row of any
wording, and the two members still hold that. Were `answerers` to read a
closed row too, a closed row would get a line from each read, against S5's
"a line of its own". The row's ground, "the behaviour held is the one this
work removes", is false of the case as the build made it. Judged against
`frame/design.md` `## Removes` row 2, S5, and `frame/plan.md` A16.

**Gaps of the frame, filled.** The proofer reads each at round 1.

- The sentences of the refusals, which H2 leaves to the build:
  `lib/closed_row.py#UNSPELT`, and in `skills/verify/scripts/gate_records.py`
  `RAN_NAMES`, `NO_COMMIT`, `COMMITS`, `OFF_BRANCH`, `COMMIT_UNREAD`,
  `RECORDED_NAMES`, `LEAVES_ITEM` and `THE_MEMO`, each in the arm's
  present form `<opening>: <why>, where the opening names <what>`.
- How S2's "more than one" is told from "no commit".
  `git rev-parse --verify --quiet <name>^{commit}` exits 1 for both, as a
  probe over a repository holding two commits named `37ffcff…` showed. On
  exit 1 the arm lists the objects the name opens through
  `git rev-parse --disambiguate=<name>`, and reads each one's type through
  `git cat-file --batch-check`; two commits or more are "more than one",
  and any other list is "no commit". Git's stderr words are read nowhere.
- What S6's "git gives no answer" holds: a git command that does not
  answer, as `lib/gitcmd.py#Unrun` names it, and an exit code of
  `rev-parse` or `merge-base` other than 0 and 1, as a checkout that is no
  repository and a repository whose HEAD names no commit give. Each names
  the row's commit as not read, with git's line.
- `lib/closed_row.py#spelt` gives the opening a `Closing` reads, which the
  arm names a refused row by. `lib/closed_row.py#ran` refuses a command
  that is empty or holds a backtick, a line break or a carriage return, and
  a commit not of the shape H1 gives, so phase 2's command meets one
  refusal for what a cell cannot hold.
- The arm's reader key for the module is `closed` in
  `skills/verify/scripts/gate_records.py#READERS`.
- The repair `skills/code-review/gate-to-pull-request.md` gives a closed row
  in neither opening: it is spelt from what its cell already says, with a
  command and a commit a command read or the record that holds the closing,
  and where the cell names neither, the row is opened again until its run
  is taken. *Scope* item 5 asks for the closed row's repair and does not
  say what it is for a cell that names nothing, which G3 counts as 11 rows.
  The orchestrator reads it.
- The form's home in `skills/implement/SKILL.md` keeps the lead paragraph
  of **The second cell of a closed row names exactly what closed the
  item.** whole, then lists the two openings as bullets, gives an example
  row spelt `ran`, and states what the arm reads in a paragraph after it.
  The example under "An item is closed by marking it" is spelt
  `` recorded in `trail/rounds/round-1.md` ``, since A7 has a look close a
  row once a record holds it. The paragraph on open rows says a closed
  row's cell takes none of their openings and points at the home.
- The cases of S14 stand in a new tree-wide file,
  `tests/text/test_the_memo_form_gives_the_closing_openings.py`, which
  declares no `TARGET`, and in
  `tests/behaviour/test_the_inspector_inspects.py` for step 4. The case of
  `tests/behaviour/test_the_pull_request_language_is_the_repositorys.py`
  that holds the exclusion list against each string a checker matches
  takes `lib/closed_row.py#OPENINGS`, since `templates/setup/config.md`
  *What no key governs* now lists them.
- The S7 cases: one in `tests/lib/test_gaps.py#Test_parse_section` and one
  in `tests/skills/test_settle.py#Test_apply`, each over a cell spelt in
  an opening.

**Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- The length at which the command writes the commit, and what the command
  does with an open row whose first word looks like `closed`: both are
  phase 2's command, and phase 1 takes neither. `ran` composes a commit of
  any length from 7 to 40 digits.
- Further places that state or cite what a closed cell holds or what the
  arm reads: `git grep -n -i "closed row\|what closed\|second cell\|takes no opening\|No check judges\|reads no closed\|read for no opening" -- . ':!agentory/threads' ':!docs/experiments'`
  at the phase's tree, read line by line. Beyond the places *Scope* names,
  it printed the docstring of `lib/answerer.py`, which said a closed row's
  cell takes no opening and now cites `lib/closed_row.py`. The other lines
  it printed speak of the word `closed`, of the settle's closing, or cite
  the home by its heading, as G9 found them. It is a search on words, so a
  sentence that states the fact in other words stays a sample.

**Constraints the next phase needs.**

- A cell is one row of a table that `lib/tables.py#table_cells` splits on
  an unescaped `|`, so a command holding `|` breaks the row into three cells
  unless the writer escapes it as `\|`, and `read` then gives the command
  with the backslash. H3 names a backtick and a line break as what a cell
  cannot hold, and not a pipe.
- The preflight in this branch refuses the first and the fourth operations
  of `## Rule changes` until the orchestrator rewrites them, and the sixth
  until phase 2 writes it.

**Cases seen red.** Each red run is `agentic red` against `eac69bc55`. The arm's run over one memo, with the
open row and the three closed rows of S1, the rows of `dd24fcfd` reason 3
and `56ccd756` reason 2 among them, was seen red against the arm before the
change, failing on its first assertion, where the arm printed the open
row's line alone:

```
bin/agentic red --from eac69bc55 --tests "bin/test tests/skills/test_gate_records.py -q -p no:xdist -k test_refuses_an_open_and_each_closed_row_of_one_memo_on_its_line" skills/verify/scripts/gate_records.py
agentic red: red (exit 1 with the paths as eac69bc55 holds them, exit 0 at HEAD 610c25253; 0 of 1 paths did not stand at eac69bc55, and 0 files of HEAD's were taken out; 1.6s)
```

The three cases of the form's home were seen red against the home before
the change, the example rows' case failing on the read of the example
under "An item is closed by marking it":

```
bin/agentic red --from eac69bc55 --tests "bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -p no:xdist" skills/implement/SKILL.md
agentic red: red (exit 1 with the paths as eac69bc55 holds them, exit 0 at HEAD 610c25253; 0 of 1 paths did not stand at eac69bc55, and 0 files of HEAD's were taken out; 0.8s)
```

```
bin/agentic red --from eac69bc55 --tests "bin/test tests/text/test_the_memo_form_gives_the_closing_openings.py -q -p no:xdist -k test_each_closed_row_the_section_shows_holds_an_opening" skills/implement/SKILL.md
agentic red: red (exit 1 with the paths as eac69bc55 holds them, exit 0 at HEAD 94aa4665e; 0 of 1 paths did not stand at eac69bc55, and 0 files of HEAD's were taken out; 0.8s)
```

The case of step 4 was seen red against `agents/inspector.md` before the
change, failing on "The records arm has read the opening of its second
cell":

```
bin/agentic red --from eac69bc55 --tests "bin/test tests/behaviour/test_the_inspector_inspects.py -q -p no:xdist -k test_step_4_reads_past_the_opening_the_arm_read_of_a_closed_row" agents/inspector.md
agentic red: red (exit 1 with the paths as eac69bc55 holds them, exit 0 at HEAD 610c25253; 0 of 1 paths did not stand at eac69bc55, and 0 files of HEAD's were taken out; 0.8s)
```

The exclusion list's case was seen red against `templates/setup/config.md`
before the change, on the members for both openings:

```
bin/agentic red --from eac69bc55 --tests "bin/test tests/behaviour/test_the_pull_request_language_is_the_repositorys.py -q -p no:xdist -k test_the_exclusion_list_holds_every_string_a_checker_matches" templates/setup/config.md
agentic red: red (exit 1 with the paths as eac69bc55 holds them, exit 0 at HEAD 610c25253; 0 of 1 paths did not stand at eac69bc55, and 0 files of HEAD's were taken out; 0.9s)
```

The S7 case of `tests/lib/test_gaps.py` asserts a closed row's cell is let
through whole, so it was seen red with that guard broken: the reader keeps
three characters of the cell.

```
bin/agentic mutate lib/gaps.py --replace 'closed_rows.append((line_no, rest, who))' 'closed_rows.append((line_no, rest, who[:3]))' --tests "bin/test tests/lib/test_gaps.py -q -x -p no:xdist -k test_accepts_a_closed_row_whatever_its_second_cell_opens_with" --out "<scratch>/mutants-gaps"
1 failed, 95 deselected in 0.04s
```

The S7 case of `tests/skills/test_settle.py` was seen red the same way,
with the settle printing four characters of the cell:

```
bin/agentic mutate skills/settle/scripts/settle.py --replace 'out.write(f"        what closed it: {who}\n")' 'out.write(f"        what closed it: {who[:4]}\n")' --tests "bin/test tests/skills/test_settle.py -q -x -p no:xdist -k test_a_removed_record_prints_a_cell_in_an_opening_as_it_stands" --out "<scratch>/mutants-settle"
1 failed, 220 deselected in 0.27s
```

`<scratch>` is this phase's scratch directory.

**Mutation claims.** `lib/closed_row.py`, eleven mutants over the colon,
the trim, the order of the two holes of `ran`, the read of `recorded in`,
the commit's shape, the command's hole, the refusals of `ran`, the branch
of `spelt`, the composition of `ran` and the sentence `UNSPELT`. The
command's hole widened to any text survived, and the cases
`ran `echo `date`` at `abc1234`` and `recorded in `a`b.md`` of
`tests/lib/test_closed_row.py` were written for it, after which both holes
widened were red:

```
bin/agentic mutate lib/closed_row.py --replace ... (eleven pairs) --tests "bin/test tests/lib/test_closed_row.py -q -x -p no:xdist" --out "<scratch>/mutants-closed_row"
agentic mutate: 11 mutants, 10 red, 1 SURVIVED, 0 with no verdict (2.9s)
```

```
bin/agentic mutate lib/closed_row.py --replace '"<command>": r"([^`\r\n]+)",' '"<command>": r"(.+)",' --replace '"<path>": r"([^`\r\n]+)",' '"<path>": r"(.+)",' --tests "bin/test tests/lib/test_closed_row.py -q -x -p no:xdist" --out "<scratch>/mutants-closed_row-2"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.8s)
```

`skills/verify/scripts/gate_records.py`, eighteen mutants over the new
units and the two seams this change touches: the call
`skills/verify/scripts/gate_records.py#main` makes of `closings`, taken
out, which the case of `tests/skills/test_gate_records.py` that opens
"test_refuses_an_open_and_each_closed_row" fails on; and the reader key
`closed` of `READERS`, taken out, which every case of `Test_closings`
fails on. The other mutants break the unspelt sentence, the closed rows
read, the branch on `ran`, the count of commits, each `return` of a
refusal, the raise on an exit code that is no answer for `rev-parse` and
for `merge-base`, the type filter of `commits`, the leave, rooted, memo,
directory and nothing reads of `record`, and the line `__call__` returns.
Two survived: the raise on `rev-parse`'s exit code, since `merge-base`
then refused for it, and the type filter, since no fixture listed more
than one object that is no commit. The case opening
"test_refuses_a_commit_where_git_exits_with_no_answer" now asserts the line
names `rev-parse`, and the fixture holds two blobs named `51d2738…`, read
as no commit; both mutants were red after:

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace ... (eighteen pairs) --tests "bin/test tests/skills/test_gate_records.py -q -x -p no:xdist" --out "<scratch>/mutants-gate_records"
agentic mutate: 18 mutants, 16 red, 2 SURVIVED, 0 with no verdict (56.2s)
```

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace 'raise gitcmd.Exited(["git", "rev-parse"], done.returncode, done.stderr)' 'pass' --replace 'for line in types if line.endswith(" commit")]' 'for line in types if line]' --tests "bin/test tests/skills/test_gate_records.py -q -x -p no:xdist" --out "<scratch>/mutants-gate_records-2"
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (12.9s)
```

The third seam, the behaviour the pin `"No check judges the cell"` held,
which `## Removes` row 3 removes, is held by
`tests/text/test_the_memo_form_gives_the_closing_openings.py`, whose case
opening "test_the_home_says_what_the_arm_reads" asserts the sentence is
gone and was among the three seen red above.

**S1 on the real path.** In a `git clone --no-local` of the branch at
`fde525b77` under this phase's scratch directory, with the clone's
`origin/release/next` fetched from the repository's own
`refs/remotes/origin/release/next` at `660945045`, `gaps.md` of this work
item was written in the clone's working tree with the closed rows of
`dd24fcfd` reason 3 and `56ccd756` reason 2 as `git -C <owlery> show
1c2e0af31:agentory/threads/1797542348-the-short-wait-case-asserts-after-a-fixed-time/gaps.md`
line 9 and `git -C <owlery> show
cc344dffe:agentory/threads/1797573812-a-failed-inspection-check-shows-the-daemon-state/gaps.md`
line 7 print them, `<owlery>` being Owlery's clone. `bin/agentic gate
--preflight --base origin/release/next`, run in the clone, exited 1, and
its records arm printed a line at `gaps.md:7` and at `gaps.md:8`, each
the sentence `lib/closed_row.py#UNSPELT`. With the first cell spelt
`` ran `bin/test tests/lib/test_closed_row.py -q` at `fde525b77`: `` and
the second `` recorded in `routing.md`: ``, each before the record's own
words, the same command printed no line at either row. Its records arm
printed only `frame/design.md:282`, `:297` and `:307`, the operations the
first part of this record names. The chain arm's lines in both runs name
records a later step writes: no round record, no `trail/gate.md`, no
`inspection.md`, and the check line of phase 2's operation.

**The suites.** Each command ran at the phase's tree on macOS.

- `bin/test tests/lib/test_closing.py tests/lib/test_closed_row.py tests/lib/test_gaps.py tests/skills/test_gate_records.py tests/skills/test_settle.py tests/skills/test_unverified_check.py -q`:
  exit 0, 532 passed. The frame's `tests/lib/test_closing.py` is the
  closing keywords' file, run as the cell names it, beside the new file.
- `bin/test tests/text tests/behaviour -q`: exit 1 at `56caaf637` on two
  files. `tests/text/test_no_passage_is_pasted_into_a_second_file.py`
  found a run of 15 words shared by `agents/inspector.md` and
  `skills/implement/SKILL.md`, which `fde525b77` rewords; and
  `tests/behaviour/test_chain_hooks_hardening.py` found no `gaps.md` for
  this work item, which this record's commit writes. Run again over the
  tree this record's commit holds, before the commit: exit 0, 2263 passed,
  25 skipped.
- The test files outside `tests/text` and `tests/behaviour` that read a
  path the phase changed: `bin/test tests/lib tests/skills/test_broad_gate.py tests/skills/test_chain_check.py tests/skills/test_deferral_check.py tests/skills/test_fold_check.py tests/skills/test_gate_key.py tests/skills/test_mutation_check.py tests/skills/test_passages.py tests/skills/test_payload_meter.py tests/skills/test_pr_body.py tests/hooks/test_core_start.py tests/hooks/test_spawn_marks_orchestrator.py tests/hooks/test_wait_for_spawned_agents.py tests/evals/test_noninferiority.py tests/evals/test_rule_cases.py -q`:
  exit 0, 3181 passed.
- The `Fast checks` key's command, `uvx ruff check . && uvx ruff format --check . && bin/agentic layout --check tests && bin/agentic rules --check`:
  exit 0 at `6ab94ea2c`.
