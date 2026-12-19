# Phase 1: 1797714839-gaps-answerer-has-a-spelling

## What this phase found

**A departure from the frame: the record of `a0eced7d` holds a `frame/questions.md`.**
`frame/design.md` *Scope* item 5 and the row `a0eced7d` of G4 say that Owlery's
`1797457420` holds no `frame/questions.md` at the target of `a0eced7d`. At
`389016641`, `git show 389016641:agentory/threads/1797457420-stopped-pull-request-stage-restart/frame/questions.md`
prints the file, and its questions' table holds a header and no row. The case
on that record, in `tests/skills/test_gate_records.py`, copies the file's
table as the record holds it. The row is refused under the S3 member "no
row's `#` cell is `Q1`". The member "the work item holds no
`frame/questions.md`" has a case of its own among S3's other members. The
row is refused either way, so the count below does not change. Judged against
`frame/design.md` S3 and *Scope* item 5.

**A departure from the frame: one case of `tests/lib/test_gaps.py` is edited.**
S10 says the cases of `tests/lib/test_gaps.py` pass with no edit of this
work's. The case `test_the_template_is_the_shape_the_checker_reads` fills the
template's second cell by replacing its placeholder text, and *Scope* item 4
changes that text. The edit changes only the string the case replaces. The
case still holds that the template as copied is refused for its placeholder,
and that the filled template reads one open row. No case that reads a memo
of prose at `agentic unverified`, `agentic pr-body` or `agentic settle`
changed. Judged against `frame/design.md` S10 and *Scope* item 4.

**Choices taken from the `left to the build` rows of `frame/plan.md` *Alternatives considered*.**

- Rows of a memo that the memo's reader also refuses: the read gives a line
  for each open row the reader returns, whatever else the reader refuses in
  the same memo. A memo with a row of three cells and an unspelt row gets
  both lines in one run, so the orchestrator repairs both before the next
  run. The case is `test_refuses_each_of_several_rows_at_its_own_line`.
- Members of S1 and S3 to S5 that the rows do not name: two rows of
  `frame/questions.md` with one `#` cell are refused, since the coordinate
  then names no one row. A path that begins with `/` or `\`, or names a
  drive, leaves the repository on every platform. A phase number is read as
  an integer, as the reader of `agentic path` keys its phases, so
  `phase 01` names phase 1. Each refused member has a case in
  `Test_answerers`.
- Existing cases that pin rewritten words or carry prose rows through the
  arm: the only one changed is the case of `tests/lib/test_gaps.py` named
  above. `Test_memo.test_accepts_open_closed_and_near_closed_rows` keeps its
  open rows in prose and passes, because the new read is a function of its
  own, `answerers`, and `memo` is unchanged. No fixture of
  `tests/skills/test_broad_gate.py` holds an open row.
- The count over the rows of G4: see the last part of this record. It
  equals *Operational impact*.

**Gaps of the frame, filled.** Each is read by the proofer at round 1.

- The sentences of the refusals (H2 leaves their full text to the build):
  `UNSPELT` in `lib/answerer.py`, and `BEFORE_PREFLIGHT`, `UNRESOLVED` and
  the sentences of each member in `skills/verify/scripts/gate_records.py`.
  Each names the opening as the cell spells it and what the coordinate names.
- The arm takes the value `a person` from `lib/body_quotes.py#PERSON`, so
  the person's row has one spelling for the pull request body and the gate.
  That adds `lib/questions.py` and `lib/body_quotes.py` to the arm's
  readers, and one that does not load fails the arm (S14), as each reader
  already does.
- A `frame/questions.md` or `frame/plan.md` that is no UTF-8 text is named
  at the line of the row whose coordinate needs it. S14 asks for one line
  that names it. The case is
  `test_refuses_a_questions_file_that_is_no_utf8_text`.
- The case of S12 stands in a new tree-wide file,
  `tests/text/test_the_memo_form_gives_the_answerer_openings.py`, which
  declares no `TARGET`. It holds the text of two files against the module's
  values, which `CONTRIBUTING.md` *The test layout* places under
  `tests/text/`.
- The `add` operation of `## Rule changes` stands as the last paragraph of
  `docs/running/the-broad-gate.md` *What the gate runs*, after the paragraph
  on the records arm that it extends.

**Constraints the next phase needs.**

- A cell is matched as `lib/tables.py#table_cells` gives it, trimmed. The
  openings match exactly, in lower case. A word after an opening needs the
  colon first: `the broad run, by the orchestrator` is refused under S1.
- The form's home, `skills/implement/SKILL.md` *4. The closing memo holds
  only what the diff cannot show*, now lists the five openings as bullets.
  Phase 2's texts cite that section.

**Cases seen red.** The edited case of `tests/lib/test_gaps.py` was seen red
against the template as `33092e4fa` holds it. `<root>` is the repository.

```
bin/agentic red --from 33092e4fa --tests "bin/test tests/lib/test_gaps.py -q -p no:xdist -k test_the_template_is_the_shape_the_checker_reads" templates/records/sdd-gaps.md
agentic red: red (exit 1 with the paths as 33092e4fa holds them, exit 0 at HEAD 4d01bf996; 0 of 1 paths did not stand at 33092e4fa, and 0 files of HEAD's were taken out; 1.6s)
```

The two cases of S12 were seen red against the form's home and the template
as `33092e4fa` holds them.

```
bin/agentic red --from 33092e4fa --tests "bin/test tests/text/test_the_memo_form_gives_the_answerer_openings.py -q -p no:xdist" skills/implement/SKILL.md templates/records/sdd-gaps.md
agentic red: red (exit 1 with the paths as 33092e4fa holds them, exit 0 at HEAD 4d01bf996; 0 of 2 paths did not stand at 33092e4fa, and 0 files of HEAD's were taken out; 1.4s)
```

**Mutation claims.** The run over `lib/answerer.py` broke `read`'s trim, its
`fullmatch`, its coordinate, the colon after an opening, each hole's pattern
of `HOLES`, and `_pattern`'s filling of the holes, under the cases of
`tests/lib/test_answerer.py`. `<scratch>` is the crafter's scratch
directory.

```
bin/agentic mutate lib/answerer.py --replace 'r"(?::.*)?"' 'r"(?:.*)?"' --replace 'r"(Q[0-9]+)"' 'r"(Q?[0-9]+)"' --replace 'r"([^`]+)"' 'r"(.+)"' --replace 'text = cell.strip()' 'text = cell' --replace 'found.group(1) if found.groups() else None' 'None' --replace 'found = pattern.fullmatch(text)' 'found = pattern.match(text)' --replace 'r"([0-9]+)", "<path>"' 'r"([0-9a-z]+)", "<path>"' --replace 'pattern = pattern.replace(re.escape(hole), group)' 'pattern = pattern' --tests "bin/test tests/lib/test_answerer.py -x -q -p no:xdist" --out "<scratch>/mutants-answerer"
agentic mutate: 8 mutants, 8 red, 0 SURVIVED, 0 with no verdict (2.9s)
```

The run over `skills/verify/scripts/gate_records.py` at `6a2defcd5` broke
the seam the change touches, the call
`skills/verify/scripts/gate_records.py#main` makes of `answerers`, which
the case of `tests/skills/test_gate_records.py` opening "test_refuses_an_unspelt_row_of_a_judged_item"
fails on. It also broke each refusal and each resolution of `answerers` and
`Coordinates`, under the cases of `tests/skills/test_gate_records.py`.

```
bin/agentic mutate skills/verify/scripts/gate_records.py --replace 'found += answerers(r, root, item, rel)' 'found += []' --replace '            said = r.answerer.UNSPELT' '            said = None' --replace 'elif found.opening == r.answerer.BEFORE:' 'elif False:' --replace '            said = resolve(found)
        if said:' '            said = resolve(found)
        if True:' --replace '        if not why:
            return None' '        if False:
            return None' --replace '            spelt = spelt.replace(hole, found.coordinate)' '            pass' --replace 'return f"`` {text} ``" if "`" in text else' 'return f"`` {text} ``" if False else' --replace 'return NO_QUESTIONS.format(questions=rel)' 'return None' --replace 'return QUESTIONS_REFUSED.format(questions=rel, why=why)' 'return None' --replace 'if q.table_lines(text) and q.WHO_CELL not in q.header(text):' 'if False:' --replace '        if not rows:
            return NO_QUESTION' '        if False:
            return NO_QUESTION' --replace 'if len(rows) > 1:' 'if len(rows) > 2:' --replace 'who = rows[0].who.strip()' 'who = rows[0].who' --replace 'if who != self.r.quotes.PERSON:' 'if False:' --replace 'return NO_PLAN.format(plan=rel)' 'return None' --replace 'return PHASES_REFUSED.format(plan=rel, why=said)' 'return None' --replace 'return NO_PHASES.format(plan=rel)' 'return None' --replace 'if int(number) not in found:' 'if False:' --replace 'rooted = rel.startswith(("/", "\\")) or os.path.splitdrive(rel)[0]' 'rooted = False' --replace 'leaves = rooted or not gitcmd.inside(' 'leaves = rooted or False and gitcmd.inside(' --replace 'return DIRECTORY_AT.format(path=rel)' 'return None' --replace 'return NOTHING_AT.format(path=rel)' 'return None' --replace '        if why:
            return f"`{rel}` {why}"
        if text is None:
            return NO_QUESTIONS' '        if False:
            return f"`{rel}` {why}"
        if text is None:
            return NO_QUESTIONS' --tests "bin/test tests/skills/test_gate_records.py -x -q -p no:xdist" --out "<scratch>/mutants-gate-records"
agentic mutate: 23 mutants, 22 red, 1 SURVIVED, 0 with no verdict (25.3s)
```

The survivor was the `.strip()` of the `Who can answer` cell. The reader
already gives each cell trimmed (`lib/tables.py#table_cells`), so the mutant
changed nothing. `4d01bf996` removed that strip and the one on the `#` cell,
and kept no unit that no case holds.

**The suites.** The commands of the *Verified by* cell of phase 1, at
`4d01bf996` with this record and `gaps.md` in the tree:

```
bin/test tests/lib/test_answerer.py tests/lib/test_gaps.py tests/skills/test_gate_records.py tests/skills/test_broad_gate.py tests/skills/test_unverified_check.py tests/skills/test_pr_body.py tests/skills/test_settle.py -q
809 passed in 46.14s
```

```
bin/test tests/text tests/behaviour -q
2216 passed, 24 skipped, 1 warning in 23.80s
```

**The preflight on the records of *Scope* item 5.** In a clone of the branch
at `4d01bf996` under the scratch directory, a probe commit added two work
items. The first names the clone's branch, and its memo holds the row of
`2a7d2e5c` as the record holds it, the same row spelt `before the
preflight:`, and the row of `ad3300bd` spelt `a person, Q1:` beside that
record's Q1. The second holds the row of `a0eced7d` spelt `a person, Q1:`
beside that record's `frame/questions.md`. `<clone>` is that clone.

```
<clone>/bin/agentic gate --preflight --base 4d01bf99 --root <clone>
PREFLIGHT FAILED   ede6d6e3 against 4d01bf99 · the record arms: the `Broad gate` command was not run and nothing is written
```

Under `records  exit 1`, the failure form printed one line for each row:
`1799900001-probe-s1-s2-s3/gaps.md:7` with the sentence that names the five
openings, `:8` with the sentence for `before the preflight`, `:9` naming
`a person, Q1` and Q1's `a measurement`, and
`1799900002-probe-s3-a0eced7d/gaps.md:7` naming no row `Q1`. No other arm
failed.

**The count over the rows of G4** (the last `left to the build` row). A probe
spelt each ground's open rows by G4's rule, with the `frame/questions.md` and
`frame/plan.md` of the verdict's target, and ran
`skills/verify/scripts/gate_records.py#answerers` on each. The rows of the
three grounds of this repository, whose targets resolve in no clone, were
built from each verdict's reason, with `.github/workflows/test.yml` of this
tree standing for the checks row of `e736f58f`. The later act's rows of
`971b7cff` reason 4 and `517804b4` were spelt `a later act, phase 1`, the
only phase of each plan. The cell of `cfdc8c09` names "the run of the row
above", and it was spelt `a person, Q2`, as G4 reads it. `<owlery>` is
Owlery's clone, and `<scratch>` the crafter's scratch directory.

```
python3 <scratch>/test_tmp_count.py <root> <owlery> <scratch>/count
TOTAL	refuses 14	passes 12	grounds 26
```

Refused: `940c7d67` reasons 1 and 2, `11dbfdec`, `2a7d2e5c`, `422dc04e`,
`3c21306d`, `33bb39ff`, `55cf992c`, `ad3300bd`, `66b68d35` reason 1 and
`971b7cff` reason 3 as `before the preflight`; `502e1e89` and `e266053c`
with no opening; and `a0eced7d` with no row `Q1`. Passed: the closed rows of
`52861cf7`, `b99d7a1b`, `dd24fcfd` reason 3, `56ccd756` reason 2 and
`a0242918`, and the open rows of `e736f58f` reason 2, `cfdc8c09`,
`9a484dc5`, `dd24fcfd` reason 2, `517804b4`, `971b7cff` reason 4 and
`7fc66469` reason 1. This is the count of `frame/plan.md` *Operational
impact*. `502e1e89` is refused here under S1, as G4 states, and `a0eced7d`
under S3.
