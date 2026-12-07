# Implementation Plan: the path list holds one short line per step (#1873)

## Technical context

The tree as read at `0f789d149`.

- `skills/code-review/scripts/run_path.py`, which builds each step and the
  list under the flowchart for `agentic path` and for the body's section.
  What it prints today is `frame/design.md` G1, and the drawing it keeps is
  G3.
- `lib/questions.py`, the one reader of the questions' table for both
  commands, which finds a header with an added cell (G4).
- `skills/code-review/scripts/pr_body.py`, which composes the body, copies
  `frame/questions.md` whole into `## Questions`, holds `PATH_FROM`, and
  refuses a record's line as G5 states.
- `lib/frame_parts.py`, which gives a change of the frame's lines to
  `run_path.py`, the one module that loaded it at `0f789d149`
  (`grep -rn frame_parts lib skills evals hooks bin`).
- `templates/records/sdd-questions.md`, `skills/implement/SKILL.md` *3. The
  SDD file set* and `agents/framer.md` *Job*, the form's text (G8).
- `evals/scripts/rule_cases.py`, whose output `evals/behaviour/inspector/`
  must equal (G7).
- `README.md` and `README.ko.md`, the `agentic path` row of the command
  table.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The summary in a `Summary` cell of its own, after `#` (H1) | A framer copying an older file's header leaves the cell out; `agentic pr-body` then names every row, and one commit of the records adds the cell | chosen: a script reads a cell through the table walker exactly, and `lib/questions.py` finds the new header as it stands, in this release and in an earlier one (`frame/design.md` G4) |
| The summary as a bold span opening the `Question` cell | A `Question` cell runs to 823 characters (G2) and its grounds may hold their own bold words, so a second span grammar inside the cell decides which bold phrase is the summary, and a writer who bolds a word of the grounds first gives a wrong summary that passes | rejected |
| The `Question` cell made short, and its grounds moved to a new cell | `pr.md` quotes the `Question` cell of a person's row as what the person is asked (`skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*), and `docs/running/the-run.md` has it name the act, so the person loses the grounds at the top of the body or every reader of the cell changes with it | rejected |
| The chosen option named in `Status` by its bold name, compared exactly with the bold spans of the options cell (H2) | An answerer writes the name in another case, or in words as every answered row did before (G2), and `agentic pr-body` refuses the row until the bold name is copied | chosen: the issue asks this spelling, and two spans compared exactly is a fact a script reads, where a name written in words is a reading guessed from words (`skills/core/SKILL.md` *The rule a mechanism is kept against*) |
| `agentic pr-body` refuses a row with no summary or a `Status` that names no option | A body cannot be written until the row is repaired, one commit of the records | chosen: the issue asks that the command name the row, both facts are read exactly, and a refusal is the one way a missing summary reaches the session before the body opens |
| `agentic pr-body` writes the body and only notes such a row | The body's list opens with `no summary` or `no option named` where a reader expected the question, and no step of the run makes anyone repair it | rejected |
| The refusal only where the body holds the path's section, a round record standing | A work item with no round record ships rows with no summary, which `agentic path` shows with fixed words, and the row is refused only if a later round record appears, at a step where nobody wrote it | rejected: the form is one for every work item, and the check reads it wherever the table is read |
| An open question's line is its summary and `open` | A reader of the list does not see the default the run built on there | chosen: the `Default until answered` cell names no option in a spelling a script reads, and `pr.md` quotes the default of a person's row at the top of the body |
| An open question's line names its default by a bold name of the options cell | A third bold spelling the issue does not ask, and a default written in words is refused or guessed | rejected |
| Each step is its label's item with at most one nested line under it | none found: the label's line stays the key a reader matches to the flowchart's node | chosen: the existing step cases and the inspector cases' check of `- 3 judgment` and its nested line keep their label lines, and only the nested lines change |
| Each step is one line, the label then a colon then the text | The colon after a label meets the colons the routing and question lines hold, and every case and every inspector case's label line changes with no reader gaining a line | rejected |
| A round's line counts its findings for each `severity:` value as written, in the order of the first finding that carries it | none found | chosen: the value is any words after the key (G6), so a fixed order needs a list of its spellings, which no script carries (`skills/core/SKILL.md` *The rule a mechanism is kept against*) |
| A round's line in the fixed order `must`, then `should` | A value outside the list falls out of the count, and the list is a second statement of the round record's form | rejected |
| A change of the frame names its headings and no row | A reader who wants to know which handover changed opens the frame's files at the commit | chosen: the issue asks for the headings, and a scenario's id is its own words (`lib/frame_parts.py` `TABLES_OF`), so a row's id brings the copy back |
| A change of the frame names its headings and each changed row's id | A scenario row copies its whole words as its id, and a change of many rows grows the step's line with each | rejected |
| `lib/questions.py` reads the summary and the chosen option beside the rows it reads now | none found | chosen: a row's cells are the questions' table, the subject #1844 gave one module so the two commands agree on which lines are a row; this is no unit added to another subject |
| A module of its own for a row's short form | Two modules read one table and disagree on which lines are a row, the defect #1844 removed | rejected |
| Keep the list under the drawing, each step one short line | none found: the premise that keeps it is that the body's `## Questions` and `## Review rounds` sections hold the rows whole, which `pr_body.py` `SECTIONS` builds for every work item | chosen |
| Replace the list by the flowchart alone, the body's sections holding the rest | `agentic path` in a terminal holds no other section, so a person following a run sees step kinds and numbers only, the defect #1842 fixed | rejected |
| A row with no summary shown in `agentic path` by the fixed words `no summary` | none found | chosen: `agentic path` refuses nothing, and the words tell the person what `agentic pr-body` will refuse |
| A row with no summary shown by its whole `Question` cell | The paragraph comes back into the list, the defect this work removes | rejected |
| A phase, a judgment and an inspection's reason keep their one cell whole | G1 shows them at 341 to 510 characters, so the list stays longer than one short line there | chosen: the issue names four kinds of step, and a short form for a phase changes the plan's *Delivers* rule (#1842 *Scope* item 8); `frame/questions.md` Q1 asks whether to go on |
| Two phases: the form and its check, then the list | none found | chosen: phase 1's refusal and form hold on their own, and one spawn over the reader, the gate, the list, the template, three texts and the eval regeneration is more than one build reads whole |
| One phase | One build reads every file at once, and a defect in the form reaches the list's cases before it is found | rejected |
| The names, arguments and return shape of the reading H3 states | | left to the build: phase 2 reads what phase 1 takes, in `trail/phases/phase-1.md` under `## What this phase found` |
| Whether `lib/frame_parts.py` joins a change's file lines into one or `run_path.py` does | | left to the build: no program but `run_path.py` reads the module's lines (*Technical context*), and the line *A change of the frame in the list* states is the same either way |
| The full text of the refusal, of the note and of the template's row cells, beyond what *Scope* items 1 and 5 and the scenarios state | | left to the build: no program reads the wording, the inspector copies a `refused:` line as text, and the cases pin the text the build writes |
| Whether `run_path.py` reads the rows through the reading H3 states or through `rows` as now, in phase 1 | | left to the build: phase 2 rewrites the call, and phase 1's suites hold the list as it stands |
| Each further place outside the policy root that states the whole copy or the form of a `Status` cell, past G8's list | | left to the build: the proofer reads what the build found, in `trail/phases/phase-N.md` under `## What this phase found` of the phase that changes it |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | A question of `frame/questions.md` gets a one-line summary and names its chosen option by its bold name, and `agentic pr-body` names a row that lacks either. *Scope* items 1, 2, 3, 4 and 5; H1, H2 and H3 | `bin/test tests/lib/test_questions.py tests/skills/test_pr_body.py tests/skills/test_run_path.py tests/lib/test_record_history.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py -q` and `bin/test tests/text tests/behaviour -q`. The issue's second *Done when* item: in a `git clone --no-local` of the branch under the builder's scratch, each record the command refuses as absent written there first, such as `pr.md`, which it refused on 2026-12-07 at `0f789d149` before reading the questions, `bin/agentic pr-body <this work item's directory> --body <scratch file>` run once with Q1's `Summary` cell emptied and once with its `Status` set to `answered 2026-12-07 by the owner: the default` exits 1 with a `refused:` line naming `frame/questions.md`, Q1's line and `Q1`, and over the directory as committed prints no `refused:` line naming `frame/questions.md`. The third: a case reading `templates/records/sdd-questions.md`, `agents/framer.md` and `skills/implement/SKILL.md` in the tree for the header H1 and for where the summary and the chosen option's bold name are written | f0b2925d2 |
| 2 | H3 | Each step of the path's list, in `agentic path` and in the pull request body, is one short line: a question by its summary and chosen option, a round by its count of findings by severity, a fix by the findings it closed, and a change of the frame by the headings it changed. *Scope* items 6, 7, 8, 9 and 10 | `bin/test tests/skills/test_run_path.py tests/skills/test_pr_body.py tests/lib/test_frame_parts.py tests/lib/test_record_history.py tests/skills/test_chain_check.py tests/evals/test_rule_cases.py -q` and `bin/test tests/text tests/behaviour -q`, which holds `tests/behaviour/test_evals_layout.py` after `python3 evals/scripts/rule_cases.py --out evals/behaviour` (`frame/design.md` G7). The issue's first *Done when* item: in a git repository under the builder's scratch whose work item holds a round record with findings of two severities, their closes, a question answered with a bold option and a commit after the first that changed `frame/design.md`, `bin/agentic path <item>` and `bin/agentic pr-body <item> --body <scratch file>` each print or write the list with the lines of the scenarios *A question in the list*, *A round in the list*, *A fix in the list* and *A change of the frame in the list*; and `bin/agentic path` over this work item's directory on the branch lists Q1 as its summary, `: ` and `open` | 1ce0123ac |

## Overlap with the release

`gh issue list --milestone "release: 0.51.5" --state all` named #1873 alone
on 2026-12-07, so no other item of the release meets this work. #1872, which
the issue splits this work from, stood open in the milestone `backlog:
review chain & agents` with no frame on that date, and changes
`run_path.py` and `pr_body.py` again when it is framed; this work merges
first, since it is the one of the two that is built now.

## Operational impact

- No migration, no environment variable and no dependency.
- The questions' table gains a `Summary` cell after `#` (`frame/design.md`
  H1), and a `Status` other than `open` names the chosen option by its bold
  name (H2). A work item whose rows lack either is refused by this
  release's `agentic pr-body` at each such row until a commit of the records
  adds them. A pull request whose gate record names an earlier release is
  checked by that release, which refuses nothing new.
- **Failure direction**: the refusal blocks more. A wrong deny, such as a
  bold name that differs from the option's in a letter's case, stops the
  body until the row is repaired, one commit of the records that the
  inspector reads; a wrong allow would put the fixed words `no summary` or
  `no option named` into the body's list. The deny is the cheaper mistake,
  because it costs one edit and names the row it needs.
- **Prompt budget**: none. The refusal asks no person anything; the session
  that composes the body repairs the row.
- **Platforms**: the change reads text and inspects no process. The builder's
  machine runs the narrow suites; the suite's Linux and Windows legs in CI
  run the rest.
- **What the gate reads**: of each row `lib/questions.py` reads, the
  `Summary` cell, the `**` spans of the `Options & what each implies` cell and
  the `Status` cell. Where that reader refuses the table, the command names
  it on a line opening `agentic pr-body:` and refuses no row for it. Whether
  a summary says what its row asks, and whether the bold name is the choice
  the answerer made, is the rounds' to judge.
- The version is not moved here: it moves at the release in a pull request
  of its own.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-07 | What did the reading of the frame against #1873 propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject. | The frame as the framer wrote it on `d08b63351`, read against the issue's *Asked* and *Done when*: each of the four kinds of step stands in a scenario, the two drawing points in G3, the refusal in *Scope* item 5, and the form's text in *Scope* items 1 to 3; `frame/questions.md` Q1 asks a person about steps the issue does not name and builds this work item as framed under either answer | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-07 | Does a verifying round follow round 1's fix pass? No: the inspector confirms both closes. | `chain_check.py --worktree` at `97276228e` named both findings of `trail/rounds/round-1.md` with the words of `CONFIRMATION_OWED`; of the two judged clauses, finding 1's fix is the two cases themselves, each seen red with its one guard removed, and finding 2's is a sentence of `README.ko.md` that no program reads, so neither fix alters a format another program reads | `skills/code-review/orchestration.md` *Orchestrator: the run ends with a verifying round*; `skills/implement/orchestration.md` *A small change* |
| 2026-12-07 | Which prefix the pull request's title takes: `fix:`. | The list under the path copied whole records where its reader meant to skim it, a defect #1873 reports against what `agentic path` and the body's section are for; the questions' form gains a cell the list reads and `agentic pr-body` refuses a row that lacks it, and the change adds no command and no argument. | `skills/commit-pr-convention/SKILL.md` *Commit messages* |
