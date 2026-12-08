# Design: 1796702512-pr-body-composes-the-quote-lines

## Grounding

The tree as read at `7171796c5`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No pull request without a cleared inspection* | The row names the files that may follow a cleared verdict and what the body arm compares. *Scope* items 4 and 5 change the first and keep the second, so the body is still held at the pull request by the script and by no party (S11, S15). |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraph opening **Judgment is spent where meaning is the question** | A cell of the plugin's own form holds no judgment, so a script copies it and no agent is spent on the copy. *Scope* items 1 to 3 stand on it. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script gates only on a line of a form in the one spelling the form gives, and names a line that is not one as not read. H1 and H3 give each form one spelling, and S8 names a cell outside the form and decides nothing on it. `## Removes` carries what the readings it takes out caught against what they cost. |
| `skills/implement/SKILL.md` *3. The SDD file set*, the paragraph opening **A row's `Who can answer` cell takes one of three values** | The cell is a form with the values `a person`, `a measurement` and `the work`, so H3 reads it exactly. The same paragraph has a person's row quoted at the top of the body, so the quotes stand above the changelog and never fold (H2, S18). |
| `docs/running/the-run.md` *The run* | A default the run went on, and an act left for the person, is a row the owner overturns from the pull request body. The quotes are composed for every such row, so no row waits on a hand copy (S2). |
| `docs/forms/the-inspection.md` *The inspection* and *The three states* | They state that the inspector reads the orchestrator's part and checks the body, and which files may follow the verdict. `## Rule changes` restates each for the settle. |
| `docs/checks/the-pull-request-check.md` *What the check reads at the pull request* | The body arm compares the pull request's body with what `agentic pr-body` composes at HEAD through the function `--check` calls. So a quote the command composes is held at the pull request with no new arm (S11). |
| `skills/implement/SKILL.md` *Document layout* | This work item's subject is code and skill text. Each rule of the policy root it changes is an operation of `## Rule changes`, and the build edits no file under `docs/`. |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The failure direction, the prompt budget, the platforms not tested and what the gate reads stand in `frame/plan.md` *Operational impact*, and what goes in `## Removes`. |

The facts the scope, the decisions and the phases' order stand on:

- G1 (executed, `gh issue view 1888 --json title,body,comments` on 2026-12-08). The body holds the owner's decision of 2026-12-08: the pull request body is a report of the result, written once the inspector has cleared the work, as the final text, and no inspection is withheld on it. Its one comment, by the owner's account, states the same decision and the points the fix answers. The issue lists no *Done when*, so each promise is a row of *User scenarios & acceptance*.
- G2 (executed, `git show 22715dc0d:agentory/threads/1796686613-old-code-runs-without-git-stash/inspection.md` and `git show 67e233130:agentory/threads/1796689008-the-path-marks-what-a-lapsed-inspection-owes/inspection.md`). The verdict blocks the issue counts stand there. #1868's third block withholds on `pr.md` alone: the quote of Q1 lacked its `Question` line. #1856's first block withholds on a `seen red` claim and on a prefix quote without its `Grounds` cell, and its second on the same prefix quote and on a sentence of `trail/phases/phase-1.md`. Each reason located in `pr.md` names a cell of a fixed row that the hand copy left out, and none names a sentence the tree contradicts.
- G3 (read, `skills/code-review/scripts/pr_body.py`). The body's part above the line the file's `HEADING` holds is the bytes of `pr.<lang>.md` and `pr.md`, and the part below it is composed from the records. A quote of `pr.md` is read against the file its path names, by its words. The command refuses where `pr.md` is not there. It copies no row of *Judgments of the run*, and it copies `frame/questions.md` whole inside the fold.
- G4 (read, `lib/questions.py`). The one reader of the questions' table gives a row's `#`, `Summary`, `Question` and `Status` cells and the option the status names. It reads neither the `Who can answer` cell nor the `Default until answered` cell.
- G5 (read, `skills/code-review/scripts/run_path.py` and `skills/settle/scripts/settle.py`). Each reads the table under `## Judgments of the run` through `lib/tables.py`, by the header `Date`, `Judgment`, `Grounds`, `Judged against`. No module under `lib/` reads that table.
- G6 (executed, at `cb45a235e`, `v0.50.0` and `v0.45.0`: `git grep -h "Which prefix\|prefix" <commit> -- 'agentory/threads/*/frame/plan.md'`, the rows that open with a date, counted by the opening of the `Judgment` cell). 50 of the 52 rows that state a prefix open `Which prefix the pull request's title takes:`, and the other 2 open `Which prefix does the pull request's title take?`. The spelling H1 makes the form is the one the orchestrators already write from `templates/records/sdd-plan.md`.
- G7 (executed, at `cb45a235e`, `v0.50.0` and `v0.47.0`: the `Who can answer` cell of each row of each `frame/questions.md` under `agentory/threads/`, read by its header's column). Of 56 rows, 48 read `a person`, 4 `a measurement`, 2 `the owner` and 2 are empty.
- G8 (read, `skills/code-review/scripts/chain_check.py`; executed, `git grep -n "CLOSING_RECORDS\|follows_inspection" -- '*.py' ':!tests'`). One tuple names the files that may follow the commit a verdict names, and one function asks it. The inspection arm, the inspection mark of `skills/code-review/scripts/pr_body.py`, `skills/code-review/scripts/run_path.py`, `skills/code-review/scripts/pr_merge.py` through the arm, and `hooks/ask-under-automation.py` through the mark's reader, each read that function's answer. It matches each file by its whole path under the work item's directory, so a file named by a pattern, as `pr.<lang>.md` is, is not matched today.
- G9 (read, `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, and the body arm of `skills/code-review/scripts/chain_check.py`). Under the gate's own run the body arm reads no body and names it as not read. So before the inspector is spawned, `agentic pr-body` is the one command that says whether the records compose.
- G10 (read, `templates/setup/hygiene.yml`, the comment opening `What the pin decides`). The checks run from the release the work item's gate record names, and from the workflow's pin where no record names one. The plugin's own repository runs them from its tree.
- G11 (read, `evals/scripts/rule_cases.py`, `evals/README.md` and `tests/evals/test_rule_cases.py`). The script writes each inspector case with a `pr.md` holding the prefix quotes, a body file composed by `pr_body.py`, and a prompt naming that file. The case `rule-inspector-untrue-body` seeds a claim in `pr.md` that the tree lacks. `evals/README.md` says nothing in the tree makes a later edit owe a run of the suite.
- G12 (executed at `7171796c5`, from the top level). The searches for the other places that state what the work changes: `git grep -n -I "pr\.md\|pr\.<lang>\|pr\.\*\.md" -- . ':!agentory/threads' ':!tests'`; `git grep -n -I -i "closing record\|CLOSING_RECORDS\|follows_inspection\|those two files" -- . ':!agentory/threads'`; `git grep -n -I "pr-body --check\|body file\|holding the pull request body\|before \`agentic gate --preflight\`\|No pull request without a cleared" -- . ':!agentory/threads' ':!tests'`. Each place they print that the work changes is named by a *Scope* item or an operation of `## Rule changes`. These printed places hold as they stand: `docs/layout/one-root-by-lifetime.md` and its `.ko.md` edition, which state the order of the first part's files; `docs/method/iadd.md` and `docs/forms/the-inspection.md` *The three states*, which use the term *closing records* and list no file; `docs/releasing/branch-and-release.md`, on the `Part of` line `pr.md` keeps; `skills/implement/routing-question.md`, on the sentence `pr.md` still quotes by hand; `lib/optin.py`, which names the file; `hooks/edit-leaves-copies.py`, which searches `pr.md` as a record; and `CONTRIBUTING.md`, on the two frame sections the body copies. The searches are a sample, and the files they print under `lib/`, `skills/config/`, `skills/verify/` and `.github/` were not each opened.
- G13 (read on 2026-12-08, in the worktrees the spawn names). #1879's frame and build stand committed at `4b441eba8`: its diff changes one sentence of step 2 of `skills/implement/orchestration.md` and adds a case to `tests/text/test_the_rules_have_one_owner.py`. #1886's build stands at `b47934775` and changes `lib/routing.py` and cases of `tests/skills/test_chain_check.py`. The frames of #1884, #1885 and #1880 held a skeleton `frame/design.md` and no scope. #1883's frame stands committed at `975bf6f5f` (read, its `frame/design.md` *Scope* and `## Rule changes`; executed, `git diff --name-only 975bf6f5f HEAD` in its worktree at `ddd6fd72c`): its *Scope* leaves `agents/inspector.md` out, its build changes `agents/proofer.md`, `skills/agent-contract/SKILL.md`, `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py` and `tests/text/test_the_agent_contract_holds_the_universal_rules.py`, and its one operation of `## Rule changes` names `docs/running/the-agent-set.md` *One contract every agent receives, and one definition each*.
- G14 (executed, in a `git clone --no-local` of the worktree at `7171796c5` under the framer's scratch directory: a probe that reads this file's `## Rule changes` through `skills/settle/scripts/rule_changes.py` and places each operation in its document). The section parses with no refusal and no line named as not read, and each `from` is found once in its section.

## Scope

In:

1. `lib/body_quotes.py`, a new module, answers for which rows of the records the body quotes and for the quote lines it composes from them: the prefix row (H1) and each row a person answers (H3), in the shape H2 gives, with the refusals of S4 to S7 and the names of S8 and S10.
2. `lib/questions.py` gives the cells of a row that item 1 reads and it does not give today (G4). It stays the one reader of the questions' table.
3. `skills/code-review/scripts/pr_body.py` composes the quotes' section in the write form, under `--check` and for the pull request's check (S1 to S11, S18), takes the form `--records` (H4, S12), and says in its refusals of a missing `pr.md` or `pr.<lang>.md` when the orchestrator writes them (S13). The line of `skills/implement/scripts/agentic.py` that describes the subcommand follows it.
4. `skills/code-review/scripts/chain_check.py` lets the files of H5 follow the commit a verdict names (S15 to S17). The texts that list the closing records as two files take the list of H5: the docstrings and messages of that file and of the readers G8 names, the rule *The inspection covers HEAD* of `agents/inspector.md`, the paragraphs of `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* on a merge after the verdict and on a commit after the newest broad run, and `templates/setup/config.md` on the inspection mark.
5. `skills/core/SKILL.md`, the row *No pull request without a cleared inspection*: its *Held by* cell names the closing records as H5 gives them, and its *What it protects* cell says that the body's first part is a report written after the verdict, which no party clears (S21).
6. `agents/inspector.md`: the description, *Job* and *Order of work* steps 2 and 4 name no body file, no run of `agentic pr-body --check` and no reading of `pr.md` or `pr.<lang>.md`, and say that no `withheld` reason is located in the body or its first part (S19).
7. `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, steps 2 and 3: the order of S20.
8. `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*: what `pr.md` holds and what the command composes (S14, S22, and *Out* below); what `pr.<lang>.md` renders, which is the changelog's openers, then each line of the quotes' section in its order, then each quote of `pr.md`, each with its coordinate; when both files are written; that no round and no inspection reads them; and the paragraph on a quote whose sentence changed, without the repair of a `withheld` reason located in either file.
9. `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: the steps in the order of S20, with `--records` before the spawn, no body file in the inspector's spawn, and no repair of a verdict located in `pr.md`.
10. The other texts that state when `pr.md` is written, who reads it, or that it quotes the prefix row or a person's row: `skills/implement/SKILL.md` *3. The SDD file set*, `skills/commit-pr-convention/SKILL.md` *Pull request bodies*, `templates/records/sdd-plan.md` (which gives H1's spelling as the form), `templates/setup/config.md` *Commit and pull request language*, `templates/setup/agentory-README.md` with its copy `agentory/README.md`, `README.md` and `README.ko.md`, and `skills/writing-style/outside-the-review.md`.
11. `evals/scripts/rule_cases.py` and the inspector cases it writes: a case holds no `pr.md` and no body file, its prompt names none, and the case `rule-inspector-untrue-body` goes (`## Removes`). The phase whose change moves what the script writes runs it again.
12. The cases of the suite for items 1 to 11, each new one seen red as contract rule 15 states.
13. The rules of the policy root, as `## Rule changes` states them.

Out:

- **Composing the `Closes` and `Part of` lines.** No record holds the issue's number or whether the work finishes it: `templates/records/sdd-routing.md` has no such row. A row for it is a new form, which the issue does not ask for. The orchestrator writes the line in `pr.md`.
- **Composing the quote of a standing row of *Alternatives considered* and of the sentence on a defaulted language key.** No form marks either. Each stays a quote line of `pr.md`, which the command reads against its record by its words as it does today. `frame/plan.md` A5 holds the grounds.
- **The attribution line.** It is the session's, and no record holds it.
- **A check of what `pr.md` owes or of what `pr.<lang>.md` renders.** The owner's decision takes the body out of every inspection (G1).
- **One reader of the *Judgments of the run* table for `run_path.py`, `settle.py` and item 1.** No defect is recorded against the two readers that stand (G5).
- **The subjects of #1884 and #1885**, which change how a merge and a failed git are read by the same file.

## User scenarios & acceptance *(mandatory)*

Each row that names `agentic pr-body` holds for the write form, for `--check`, and for the pull request's check, unless it names one form.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 The prefix row is quoted | Given `frame/plan.md` holds one row in H1's form, when `agentic pr-body` composes the body, then the quotes' section holds the row's `Judgment` cell and then its `Grounds` cell, as H2 spells them, and `pr.md` holds neither. | A case of `tests/skills/test_pr_body.py`; the run of phase 1's *Verified by* cell. |
| S2 A person's row is quoted | Given a row of `frame/questions.md` whose `Who can answer` cell reads `a person`, then the section holds its `Question` cell and then its `Default until answered` cell where its `Status` reads `open`, and its `Status` cell in place of the default otherwise, in the table's order, after the prefix row's lines. | A case of `tests/skills/test_pr_body.py`. |
| S3 The other rows are not quoted | Given rows whose cell reads `a measurement` or `the work`, then the section quotes none of them, and with no person's row it holds the prefix row's lines alone. | A case of `tests/skills/test_pr_body.py`. |
| S4 No prefix row | Given `frame/plan.md` is absent, holds no *Judgments of the run* section, holds a table `lib/tables.py` refuses, or holds no row in H1's form, then the command exits 1 with a `refused:` line at `frame/plan.md` that gives H1's spelling, and writes nothing. | Cases of `tests/skills/test_pr_body.py`, one for each. |
| S5 Two prefix rows | Given two rows in H1's form, then the command refuses at the second row's line. | A case of `tests/skills/test_pr_body.py`. |
| S6 An empty quoted cell | Given a prefix row with an empty `Grounds` cell, or a person's row with an empty `Question` cell, or one whose `Status` reads `open` with an empty `Default until answered` cell, then the command refuses at the row's line and names the cell. | Cases of `tests/skills/test_pr_body.py`. |
| S7 A cell GitHub would misread | Given a quoted cell in which `lib/closing.py` reads a closing keyword, a `details` tag or a comment that hides what follows, then the command refuses at the row's line, as it refuses a copied line. | A case of `tests/skills/test_pr_body.py`. |
| S8 A cell outside the form | Given a row whose `Who can answer` cell is none of the values of H3, then the section quotes nothing of the row, the line opening `agentic pr-body:` names the row by its `#` cell and the cell's text as not read, and no exit code changes. | A case of `tests/skills/test_pr_body.py`. |
| S9 A table the reader refuses | Given a questions' table `lib/questions.py` refuses, then no row is quoted, and the note that names the file today stands as it does. | A case of `tests/skills/test_pr_body.py`. |
| S10 A header of an older form | Given a questions' table whose header holds no `Who can answer` cell or no `Default until answered` cell, then no row is quoted, the line opening `agentic pr-body:` names the missing cell, and no exit code changes. | A case of `tests/skills/test_pr_body.py`. |
| S11 The check composes the same lines | Given a body whose quotes' section differs from what the records give at HEAD, then `--check` and the pull request's check refuse naming the body's line and the record's line. | A case of `tests/skills/test_pr_body.py` and one of `tests/skills/test_chain_check.py`; on GitHub's runner, the row Q1 of `frame/questions.md`. |
| S12 The records are checked before the inspector | Given a work item with no `pr.md`, when `agentic pr-body <item> --records` runs, then it writes no file and exits 0 where the part below the heading composes, and exits 1 with the `refused:` lines of S4 to S7 and of every record the write form refuses, a language key among them. With `--body` or `--check` beside it, it exits 2. | Cases of `tests/skills/test_pr_body.py`; the run of phase 1's *Verified by* cell. |
| S13 The write form without `pr.md` | Given no `pr.md`, or keys that differ and no `pr.<lang>.md`, then the write form and `--check` refuse as today, and the refusal says the orchestrator writes the file once `inspection.md` reads `cleared`. An interrupted run that committed the verdict and no `pr.md` meets this refusal at its next `agentic pr-body`. | A case of `tests/skills/test_pr_body.py`. |
| S14 A `pr.md` written under an earlier release | Given a `pr.md` that holds a quote line of the prefix row or of a person's row, then the command refuses nothing for it, and the body holds the row in `pr.md`'s line and in the quotes' section. | A case of `tests/skills/test_pr_body.py`. |
| S15 `pr.md` follows the verdict | Given `inspection.md` reads `cleared` at a commit, and later commits of the branch touch only files of H5, then the inspection arm passes, `agentic pr-body` writes the inspection mark, `agentic pr-merge` reads the inspection as cleared, `agentic path` draws no inspection owed, and `hooks/ask-under-automation.py` reads the run as ended. | Cases of `tests/skills/test_chain_check.py` and `tests/skills/test_pr_body.py`; the run of phase 2's *Verified by* cell; on GitHub's runner, the row Q1 of `frame/questions.md`. |
| S16 Another path still lapses it | Given a commit after the verdict that touches a record of the work item outside H5, a file named `pr.md` below a directory of the work item, a `pr.md` of another work item, or a path outside the records, then the inspection has lapsed, as today. | Cases of `tests/skills/test_chain_check.py`, one for each. |
| S17 A merge that resolved `pr.md` | Given a merge of the base after the verdict whose resolution changed only files of H5, then the inspection is not lapsed. | A case of `tests/skills/test_chain_check.py`. |
| S18 The quotes never fold | Given a body past GitHub's limit, then the quotes' section stays whole while the sections that fold today fold, and a body past the limit with each of those folded is refused naming the section's length beside the lengths it names today. | A case of `tests/skills/test_pr_body.py`. |
| S19 The inspector reads no body | `agents/inspector.md` names no body file and no `agentic pr-body --check`, lists neither `pr.md` nor `pr.<lang>.md` among what it reads, and says no `withheld` reason is located in the body or its first part. An inspector spawned from it clears a work item that holds no `pr.md` and is handed no body file. | A case of `tests/behaviour/test_the_inspector_inspects.py` that reads the file; the run phase 3's *Verified by* cell gives the orchestrator. |
| S20 The order of the run | `skills/implement/orchestration.md` step 2 and `skills/code-review/gate-to-pull-request.md` give this order: the orchestrator commits the prefix row before `agentic gate --preflight`; after the gate's record is committed it runs `agentic pr-body <item> --records` and repairs what that refuses; it spawns the inspector with no body file; once `inspection.md` reading `cleared` is committed it writes and commits `pr.md`, with `pr.<lang>.md` where the keys differ, runs `agentic pr-body`, and opens the pull request. | Cases of the text suite that read both files. |
| S21 The core's row | `skills/core/SKILL.md` states the row as *Scope* item 5 gives it. | A case of the text suite that reads the file. |
| S22 A branch handed back | Where `Destination` reads `stop before the pull request`, the orchestrator writes and commits `pr.md` after the verdict as for a pull request, and a person's row is read in `frame/questions.md` on the branch. | A case of the text suite that reads `skills/code-review/orchestration.md`. |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The prefix row's form.** A row of the table under `## Judgments of the run` of `frame/plan.md` is the prefix row where its `Judgment` cell, with blanks at its start dropped, opens with the characters `Which prefix the pull request's title takes:`. A work item holds exactly one. `templates/records/sdd-plan.md` gives the spelling as the form. | `agentic pr-body`; the orchestrator, which writes the row; phase 3, whose texts name the row |
| H2 | **The quotes' section of the body.** It stands below the line `HEADING` of `skills/code-review/scripts/pr_body.py` holds, after the inspection mark's line where one is written and before the changelog's section, outside every fold. Each of its quote lines is one line, `- "<cell>" (<coordinate>)`, where `<cell>` is the cell's text as `lib/tables.py` reads it with its ends trimmed. The prefix row gives two lines, its `Judgment` cell and then its `Grounds` cell, each with the coordinate `` `frame/plan.md` *Judgments of the run* ``. Each row H3 quotes then gives two lines, in the table's order: its `Question` cell, and then its `Default until answered` cell where its `Status` cell, trimmed, reads `open`, and its `Status` cell otherwise, each with the coordinate `` `frame/questions.md` <#> ``, `<#>` being the row's `#` cell. | the pull request's reader; the pull request's check, which composes it again; the orchestrator, which renders its lines in `pr.<lang>.md`; phase 3 |
| H3 | **The rows of `frame/questions.md` the body quotes.** A row is quoted where its `Who can answer` cell, trimmed, is exactly `a person`. A row whose cell is exactly `a measurement` or `the work` is not quoted. Any other cell, an empty one among them, is named as not read and nothing of its row is quoted (S8). | `agentic pr-body`; the framer and the orchestrator, which write the cell |
| H4 | **`agentic pr-body <item> --records`.** It reads the work item as the write form does, but for `pr.md`, `pr.<lang>.md` and the inspection mark, composes the part below the heading, and writes no file. Exit 0 where nothing is refused; exit 1 with one `refused:` line for each cause, in the write form's spelling; exit 2 where `--body` or `--check` stands beside it. | the orchestrator, before it spawns the inspector; phase 3, whose texts give the command |
| H5 | **The closing records.** The files that may follow the commit a verdict names, by their paths under the work item's directory: `trail/gate.md`, `inspection.md`, `pr.md`, and each file directly in that directory whose name matches `pr.*.md`, the pattern `skills/code-review/scripts/pr_body.py` reads `pr.<lang>.md` by. Each reader G8 names reads this one list. | the pull request's check, `agentic pr-body`, `agentic pr-merge`, `agentic path`, `hooks/ask-under-automation.py`; phase 3, whose texts place the commit of `pr.md` after the verdict |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: It runs after the changelog fragment is written, the orchestrator's broad run has written `trail/gate.md`, and the pull request body is written from the records, on both routing answers;
  to: It runs after the changelog fragment is written and the orchestrator's broad run has written `trail/gate.md`, on both routing answers, and before the pull request body is written;
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: **The pull request body opens with the orchestrator's part, the work item's `pr.md`, and the records' copy follows it, the sections a reader must meet before the fold first and the rest in one fold; the inspector reads only the orchestrator's part.**
  to: **The pull request body is a report of the result, written once the inspector has cleared the work, and no inspection reads it: it opens with the orchestrator's part, the work item's `pr.md`, and the records' copy follows it, the sections a reader must meet before the fold first and the rest in one fold.**
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: each section outside the fold until the last: the changelog fragment, whole;
  to: each section outside the fold until the last: the quotes of the rows a reader must not miss, which are the `Judgment` cell and then the `Grounds` cell of the row of `frame/plan.md` *Judgments of the run* that says why the title takes its prefix, and, for each row of `frame/questions.md` whose `Who can answer` cell reads `a person`, its `Question` cell and then its `Default until answered` cell, or its `Status` cell once the row is answered; the changelog fragment, whole;
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: after any review rounds have ended, so no round reads them and the inspector is their reader.
  to: once `inspection.md` reading `cleared` is committed, so no round and no inspection reads them: `agentic pr-body` reads each quote of `pr.md` against the record its path names, and the reader of the rest is the pull request's.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The inspector runs `agentic pr-body --check` on the body file before it compares the parties, and withholds where the part above the line is not what `pr.md` and, where the keys differ, `pr.<lang>.md` give, or the part below it is not what the records and git's listing of the work item's `screenshots/` at HEAD give. The copy then gives it nothing to compare: the records it copies are what the inspector audits.
  to: Before it spawns the inspector, the orchestrator runs `agentic pr-body --records`, which composes the part below the line and writes nothing, so a record the body would refuse is repaired before the audit and not after it. The inspector reads no body: the records the copy holds are what it audits, and in the run of one release three verdicts were withheld on a hand copy of a row's cell (#1888).
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: Only the closing records, `trail/gate.md` and `inspection.md`, may follow the commit it names, since every other file on the branch is one the inspector audited.
  to: Only the closing records may follow the commit it names: `trail/gate.md` and `inspection.md`, and the files of the body's first part, `pr.md` and `pr.<lang>.md`, which the orchestrator writes after the verdict as a report of it. Every other file on the branch is one the inspector audited.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The inspector's `agentic pr-body --check` runs before its own verdict exists, so the copy it checks carries no mark from that run. The orchestrator runs `agentic pr-body` once more after it commits a `cleared` inspection, and that run changes no copied line, because the copy reads no `inspection.md`. The pull request's check reads the body against what `agentic pr-body` composes at HEAD, so a body sent before that run fails a ready pull request on the mark's line
  to: The orchestrator writes the body with `agentic pr-body` after it commits a `cleared` inspection, so that run writes the mark. A run after a later commit of the closing records changes no copied line, because the copy reads neither `inspection.md` nor a file of the first part. The pull request's check reads the body against what `agentic pr-body` composes at HEAD, so a body composed while the work item was not cleared fails a ready pull request on the mark's line
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: The changelog's section and the screenshots' links are never folded, and a body that passes the limit with every other section folded is refused, with nothing written and the length of the first part's files, of the changelog and of the screenshots' section named, so one of them is cut first. The fold leaves room for the inspection mark's line whether or not the mark is written, so the run after a `cleared` inspection folds what the inspector's check folded and changes no copied line.
  to: The quotes' section, the changelog's section and the screenshots' links are never folded, and a body that passes the limit with every other section folded is refused, with nothing written and the length of the first part's files, of the quotes' section, of the changelog and of the screenshots' section named, so one of them is cut first. The fold leaves room for the inspection mark's line whether or not the mark is written, so a run while the work item is cleared folds what a run after its inspection lapsed folds, and the mark's line is the one line that differs.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: the inspection mark where the `Pull request inspection mark` key reads `yes` and the work item is cleared at HEAD, the records' copy,
  to: the inspection mark where the `Pull request inspection mark` key reads `yes` and the work item is cleared at HEAD, the quotes of the prefix row and of each row a person answers, the records' copy,
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: so the inspector and the pull request read the body by one code path.
  to: so the orchestrator's check of a body file and the pull request read the body by one code path.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: In local mode nothing is declared, and the body is held by the inspector's `agentic pr-body --check` and by the orchestrator's run after the inspection.
  to: In local mode nothing is declared, and the body is held by the orchestrator's run of `agentic pr-body` after the inspection alone.
- change
  file: docs/running/the-run.md
  section: The run
  from: It writes that default as one row of `frame/questions.md`, and quotes that row in the work item's `pr.md`, which the pull request body's first part holds, after `pr.<lang>.md` where the two language keys differ, where the owner can overturn it.
  to: It writes that default as one row of `frame/questions.md` whose `Who can answer` cell reads `a person`, and `agentic pr-body` quotes that row in the pull request body, above the changelog, where the owner can overturn it.
- change
  file: docs/running/the-run.md
  section: The run
  from: The run then goes on to its destination, and `pr.md` quotes the row as it quotes a default.
  to: The run then goes on to its destination, and the pull request body quotes the row as it quotes a default.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `agentic pr-body` and `agentic pr-body --check` | the orchestrator, writing the body; the inspector, before its verdict; the pull request's check, through the same function |
  to: | `agentic pr-body`, `agentic pr-body --records` and `agentic pr-body --check` | the orchestrator, before it spawns the inspector and when it writes the body after the verdict; the pull request's check, through the same function |
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the body against them, the records, the table lines of `frame/questions.md` through `lib/questions.py`,
  to: the body against them, the records, the row of `frame/plan.md` *Judgments of the run* whose `Judgment` cell opens with the prefix row's one spelling, the table lines of `frame/questions.md` through `lib/questions.py` with each row's `Who can answer` cell,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: names it on a line opening `agentic pr-body:` and refuses no row; withholds at the inspector; refuses at the pull request |
  to: names it on a line opening `agentic pr-body:` and refuses no row; refuses where the plan holds no prefix row or a second one, and at a quoted row with an empty cell; names a `Who can answer` cell that is none of the form's values and quotes nothing of its row; refuses at the pull request |
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: and whether `pr.md` holds each line it owes: the inspector.
  to: and whether `pr.md` holds each line it owes: the orchestrator that writes them and the reader of the pull request, since the body is a report that no party inspects.
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: each with its coordinate, written at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives and read by the inspector |
  to: each with its coordinate, written once the inspection reads `cleared`, at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and read by no round and no inspection |
- change
  file: docs/layout/the-record-layout.md
  section: agentory/threads/<work-item-id>/
  from: written and committed with `pr.md`, read by the inspector, and placed by `agentic pr-body` as the body's first part |
  to: written and committed with `pr.md`, read by no round and no inspection, and placed by `agentic pr-body` as the body's first part |
- change
  file: docs/running/the-agent-set.md
  section: What each party writes, and when
  from: so the orchestrator's part of a pull request body, a phase record or a review verdict that says what the tree does not is caught by a party that wrote none of them.
  to: so a phase record or a review verdict that says what the tree does not is caught by a party that wrote none of them. The pull request body is a report written after its verdict, and it reads none of it.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The inspector's reading of each line of `pr.md` against the list of what it holds, and of each line of `pr.<lang>.md` against its sentence, with the `withheld` reasons it gives | `agents/inspector.md` *Order of work* | Nothing takes its place, by the owner's decision (G1). Its record in the run G2 reads: verdicts withheld on a cell the hand copy left out, each costing a repair, a recomposed body and an inspection, and no sentence the tree contradicts. The rows it read are composed by `lib/body_quotes.py`. |
| The inspector's run of `agentic pr-body --check` on a body file, and the body file in its spawn | `agents/inspector.md` *Job* and *Order of work* | The orchestrator's `agentic pr-body --records` before the spawn (H4), and the body arm at the pull request, which compares through the same function. |
| The hand-written quote lines of the prefix row and of each person's row in `pr.md` | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | `lib/body_quotes.py` composes them into the quotes' section (H2). |
| The repair of a `withheld` reason located in `pr.md` or `pr.<lang>.md` | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* and `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* | No verdict is located in either file, so nothing owns the repair. |
| The eval case in which the inspector withholds on a claim of `pr.md` that the tree lacks | `evals/behaviour/inspector/rule-inspector-untrue-body/` | It holds the reading the first row removes. |

Framed 2026-12-08 by framer, before the build.
