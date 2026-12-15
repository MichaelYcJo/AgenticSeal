# Design: a broad run that fails only in cases the base also fails (#1985)

## Grounding

The tree as read at `ead72190`.

`<measure>` below is the directory of the measurement data that #1968's re-run left, which the orchestrator's spawn names. `<clone>` is a `git clone --no-local` of this worktree in the framer's scratch directory, and `<scratch>` is that directory.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator*: "The run judges nothing." | The gate writes what its runs read, on lines that keep a record's reading apart from a party's claim (H1). Whether a named file's failure is the base's and not the work's stays the inspector's judgment (*Scope* items 6 and 7). |
| `docs/running/the-broad-gate.md` *What the gate runs*: a failure both runs at `HEAD` give is compared with the base, "which still tells a failure it already had from one the branch brought" | The gate shows the base's failure by running the command at the base, which it does today. The issue's first question is answered by that run and by no earlier record (`frame/plan.md` *Alternatives considered*, the row on an earlier record). |
| `skills/verify/orchestration.md` *The broad gate*, the bullet on `failing on base too`: "not this work's finding", "the failure does not block" | The decision that such a failure does not block already stands. This work builds the record, the reading and the row that the decision lacked (G1 to G3). |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No inspection without the broad run* | The row is the one the inspector's reading has to meet, which is the issue's second question. *Scope* item 8 changes its second cell, and G9 bounds the change. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against*: "A script holds a gate only on a fact it reads exactly" | The gate records a file on `on-base:` only from the record its own run at the base wrote. A file an agent ran at the base by hand is recorded on another line and is re-run by the inspector (H1, S13). |
| `templates/setup/config.md` *The criterion for choosing a value*, rule 1 | A check that is red for reasons unrelated to any branch still does not belong in the command. This work lets a run through while the repository holds such a case, and the pull request body names the case to the person who owns the key (S11). |
| `docs/running/the-run.md` *The run*: "A leftover finding goes where somebody will act on it, and the orchestrator writes why there." | The failure at the base keeps the home that rule gives it, and the row the orchestrator writes for it carries the hand run the inspector re-runs (H4). |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* holds the failure direction, the prompt budget, the platforms and what the gate reads, and `## Removes` holds what goes in return. |

| # | Fact | Label, and what gave it |
|---|---|---|
| G1 | What produces the symptom, first part. Where the suite arm fails, `agentic gate` exits 1 and appends no run block whatever word each failing file reads, a file that reads `failing on base too` among them. | read: `skills/verify/scripts/broad_gate.py`, the loop over the failing checks and the write that follows it; `tests/skills/test_broad_gate.py`, the case over the base `red-base`, which asserts exit 1 and no `trail/gate.md` beside the word `failing on base too`. |
| G2 | What produces the symptom, second part. Step 5 of `agents/inspector.md` *Order of work* gives `withheld reason: no broad run at HEAD` for a record with no run block at the audited commit, "as while the gate still runs or after it failed". `skills/verify/orchestration.md` *The broad gate*, *Three returns and stop*, sends a failed run whose files read only `failing on base too` to a second run of the gate and then to the person. | read: both files. |
| G3 | What produces the symptom, third part. Where the command's run at `HEAD` leaves no record of the gate's pytest recorder, each file its `FAILED` lines name reads `new?`, and neither the second run at `HEAD` nor the run at the base is taken. The command of the repository the issue cites is `node scripts/gate.mjs`, which starts no pytest. | read: `skills/verify/scripts/broad_gate.py`, the branch on a record with no session; `templates/setup/config.md` *What the gate reads when a test fails*; `<measure>/e2e60c/iadd1133/owlery/agentory/config.json`. |
| G4 | In both runs the issue cites, the inspector withheld for `no broad run at HEAD` over `apps/desktop/test/korean-input.test.ts`. In the run of owlery#1133 the inspector ran that file at the base's code itself, found the same case failing there, and wrote that no line of the record answered it. | read: `inspection.md` of the work item under `<measure>/e2e60c/iadd1133/owlery/agentory/threads/` and of the work item `1797293873-the-routes-decisions-split-from-their-effects` under `<measure>/e2e60c/iadd1044/owlery/agentory/threads/`. |
| G5 | The prose lines of `trail/gate.md` in those two runs were written by the cited repository's own command, not by the orchestrator as the issue says. Its `scripts/gate-record.mjs` writes one line of each run into the work item's record. No `agentic gate` wrote there, since no run passed. | executed: `grep -n -F 'with no base to read a change from' -r scripts` in `<measure>/e2e60c/iadd1133/owlery`, which printed lines of `scripts/gate-record.mjs`. |
| G6 | Each reader of `trail/gate.md` takes its last run block for the run the work item is cleared on: the pull request check's broad gate arm reads the commit of its `run:` line and no other line, and `agentic pr-body` copies each run block whole into the body's fold. | read: `skills/code-review/scripts/chain_check.py`, the broad gate arm; `skills/code-review/scripts/pr_body.py`, the section of the broad run. |
| G7 | `lib/fields.py` refuses a line of a run block whose key the block's kind does not hold. So a reader of an earlier release refuses a block that holds a line this work adds, at that line. The pull request's workflow runs its checks from the release the block's `plugin:` line names, where it names one. | read: `lib/fields.py`, the reader of one block; `docs/checks/the-pull-request-check.md` *What the check reads at the pull request*. |
| G8 | The scratch worktree the gate adds at the base holds no dependency directory that git ignores, so a command that needs one fails there for a reason that is not the code's. Contract rule 22 exists for that case and has an agent run a file at the base in its own clone with the dependencies copied. | read: `skills/verify/scripts/gate_compare.py`, the docstring of the run at the base; `skills/agent-contract/SKILL.md` rule 22. |
| G9 | A check of the tree bounds the core. The hook's whole output of `skills/core/SKILL.md` stays under the cap that `lib/core.py` holds, and `tests/lib/test_core.py` holds the output to it. At the commit read the output is 9,995 characters against a cap of 10,000, so the core has room for 4 more. The row of *Scope* item 8 adds 2. | executed: `python3 <scratch>/test_tmp_core_room.py <clone>`, which printed `whole output: 9995 cap: 10000 room: 4`; and a count of the row's two spellings, 191 and 193 characters. |
| G10 | The other checks of the tree that hold a phase's commit: `uvx ruff check .`, `uvx ruff format --check .` and the suite, which are the `Broad gate` key of `agentory/config.json`; `bin/agentic layout --check tests`, which asks one test file for each shipped module (`CONTRIBUTING.md` *The test layout*); and `agentic rules --check`, which refuses a `check:` target that is no file of the repository. Each `check:` line of `## Rule changes` names a file that stands at the commit read. The `Document token ceiling` key is 25,000, and the policy documents this work grows measure 6,388 (`docs/running/the-broad-gate.md`), 12,028 (`docs/checks/the-pull-request-check.md`), 19,794 (`docs/running/what-a-script-gates.md`) and 8,890 (`docs/forms/the-inspection.md`) estimated tokens. | read: `agentory/config.json`, `CONTRIBUTING.md`, `skills/settle/rule-changes.md`; executed: `wc -c` on those documents, halved. |
| G11 | The places that state what this work changes, by four searches at the commit read: `git grep -n -F -e 'failing on base too' -e 'ON_BASE'`, `git grep -n -F 'no broad run at HEAD'`, `git grep -n -i -E 'no run block\|appends no run block\|on a green run\|run that passed'` and `git grep -n -i -E 'passed at (HEAD\|the audited)\|green run\|gate (has since )?passed\|suite passes where\|run that fails appends\|a run that failed'`. Each file they print is named in a *Scope* item, a `## Rule changes` operation or a `## Removes` row, or holds as it stands: `agents/crafter.md` (what a crafter does at each word does not change), `skills/verify/scripts/gate_compare.py` (the words and their reading do not change), `skills/code-review/scripts/run_path.py` and `skills/verify/scripts/stamp.py` (a run block still stands for a run the work is cleared on), `skills/verify/SKILL.md` and `lib/lines.py` (they state the report's head lines, which S1 keeps), `docs/experiments/` (a dated measurement), and the test files other than the one `## Removes` names, whose pinned sentences the build keeps or rewrites with the sentence. The searches are a sample, as contract rule 12 names one. | executed: those commands from the repository's top, their output kept in `<scratch>`. |
| G12 | The pull request's checks are read by `agentic pr-wait`, and `agentic pr-merge` reads them again and refuses where one failed. So a case that also fails the pull request's CI already keeps the orchestrator from merging, with no question put to a person. | read: `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, the table of exits and the paragraph on `agentic pr-merge`. |
| G13 | The inspector already reads a file under the orchestrator's scratch directory that its spawn names, the issue body. | read: `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*; `agents/inspector.md` *Job*. |
| G14 | The operations of `## Rule changes` parse with no refusal and no line named as not read, and each is placed in its document as the tree holds it, so each `from` stands once in its section. | executed: `python3 <scratch>/test_tmp_rule_changes_2.py <clone> <root>/agentory/threads/1797303088-a-base-failing-case-leaves-no-broad-run/frame/design.md`, a probe that hands the section to `skills/settle/scripts/rule_changes.py` in `<clone>` and places each operation in a copy of its document in memory. `<root>` is the repository's top. |
| G15 | Read at `f94faaf3`. The gate's recorder writes a node id on each `test` line and on each line of a failed collection. The reader of the record keeps, of a failed line, the file alone, and the comparison at the base gives a file `failing on base too` wherever the base's record holds a failing line of that file. So a case that fails only at `HEAD` reads as the base's wherever the base fails another case of its file, which round 1's probe showed (`trail/rounds/round-1.md`, finding 1). | read: `skills/verify/scripts/pytest_record/agentic_pytest_record.py`, the docstring's list of what it writes and the two hooks that write a report; `skills/verify/scripts/gate_record.py`, the reader of one record; `skills/verify/scripts/gate_compare.py`, the reading of the base's record for one file. |
| G16 | At `f94faaf3`, one case that fails at `HEAD` and at the base has one node id in the records of the two runs at `HEAD` and in the record of the run in the gate's scratch worktree at the base, whose rootdir is another directory. So a node id compared inside one file tells whether the base fails the same case. | executed: `<clone2>/.venv/bin/python -m pytest -p no:cacheprovider -p no:xdist -q tests/skills/test_tmp_framer2.py` in `<clone2>`, a `git clone --no-local` of the branch at `f94faaf3` in the scratch directory of the fold, with the worktree's `.venv` copied in. The probe ran the gate over the fixture repository with the base `red-base`, and printed `'tests/test_two.py::test_two'` for each of the three records and a rootdir of the base's session that is not the repository. |
| G17 | Read at `f94faaf3`. `trail/gate.md` is a closing record, which may follow the commit the verdict names, and a merge after the verdict whose resolution changed nothing the inspector read owes no inspector. `agentic pr-body` names the files of the newest run block, whichever block the inspector read. So a block appended after the verdict can name a file that no inspector read by `skills/verify/failing-on-base.md`. | read: `skills/code-review/scripts/chain_check.py`, the list of the closing records; `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **A merge after the inspector's verdict**; `skills/code-review/scripts/pr_body.py`, the section naming the files failing at the base. |

## Scope

In:

1. **The record's form.** `lib/fields.py` gives the run block the lines of H1.
2. **The gate's judgment of such a run.** Whether a run that failed is one the gate records, from the words of its files and the files named by hand, is a subject of its own and lives in `skills/verify/scripts/gate_on_base.py`. `skills/verify/scripts/broad_gate.py` wires it in and takes the flag of H2, `skills/verify/scripts/gate_file.py` writes those lines, and `skills/verify/scripts/gate_report.py` names the files in the report. The results are S1 to S10. Each docstring of those files that says a failed run appends no run block is rewritten in place.
3. **The account a person who writes the key reads.** `templates/setup/config.md` *What the gate reads when a test fails* states when the suite is recorded over files that fail at the base, what the record holds, and that a part of the command after the runner is shown by no run while a file fails at the base (S15).
4. **The pull request check's words.** The broad gate arm of `skills/code-review/scripts/chain_check.py` keeps its rule (G6). Its messages and its docstring that say a block is appended "on a green run" are rewritten to the kinds of run H1 names.
5. **The pull request body.** `skills/code-review/scripts/pr_body.py` names the files (S11), and `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* says that `agentic pr-body` composes that naming, so `pr.md` holds none of it.
6. **The inspector's reading of the two lines.** It is a subject of its own and lives in `skills/verify/failing-on-base.md`, which the inspector opens at step 5 where the run block it reads holds either line, and not otherwise. It states S12 to S15, and that the broad run answers no claim that a file either line names passes.
7. **The inspector's step.** Step 5 of `agents/inspector.md` *Order of work* sends the inspector to that file, and no longer withholds for `no broad run at HEAD` over a run block at the audited commit that holds either line. A record with no run block at the audited commit keeps that verdict.
8. **The invariant row.** The second cell of the row *No inspection without the broad run* of `skills/core/SKILL.md` *Judgment is not licence to skip a party* becomes: "the inspector clears a tree with a `Broad gate` run of `agentory/config.json` recorded at HEAD, or at a commit that only the work item's records follow, which the inspector reads at HEAD itself". Its other cells stand. The build adds nothing else to that file (G9).
9. **The orchestrator's half of the gate.** `skills/verify/orchestration.md` *The broad gate*: the bullet on `failing on base too`, the bullet on `new?` and *Three returns and stop* state S16 and S17, and no longer send a run the gate records over files whose failures are the base's to a second run and then to the person.
10. **The steps to the pull request.** `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* states what the orchestrator does at the gate's exit 1 where the files read `new?` (S16), that the inspector is spawned again where the gate has since recorded a run at the audited commit, and what it does where the pull request's check fails only in a file the record names (S18). It cites the sentences that start the gate and the inspector and restates none of them.
11. **The policy documents**, by the operations of `## Rule changes`.
12. **The comparison by case (round 1, finding 1).** `skills/verify/scripts/gate_compare.py` gives a file the word `failing on base too` only as S21 states, from the failing cases that `skills/verify/scripts/gate_record.py` reads off the recorder's lines, and `skills/verify/scripts/gate_report.py` names the cases of S21 in the report. `skills/verify/scripts/gate_on_base.py` keeps its judgment, which reads the word. The inputs the comparison handles are the kinds of failed line the recorder writes and the states of the base's record: a `test` line whose outcome is failed, in whichever phase of the test; a line of a failed collection; a failed line with no node id; and a base's record that left something out. The texts that state how the word is read are rewritten in the same fix. `git grep -n -F 'failing on base too' f94faaf3 -- docs skills agents templates` lists them: `templates/setup/config.md` *What the gate reads when a test fails*, `skills/verify/orchestration.md` *The broad gate*, the docstrings of `skills/verify/scripts/gate_compare.py` and `skills/verify/scripts/gate_on_base.py`, and `docs/running/the-broad-gate.md`, which `## Rule changes` rewrites. `agents/crafter.md` stands, since what a crafter does at the word does not change. The command finds the word and not a sentence that states the reading in other words, which the row of `frame/plan.md` *Alternatives considered* opening "Each further place" leaves to the build.
13. **A run block after the verdict (round 1, finding 5).** `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* states S23 beside its rule on a merge after the inspector's verdict, and the sentence of `skills/code-review/scripts/pr_body.py` that opens the body's naming states no party's read of the files (S23).

Out:

- **When the inspector reads the record against the gate's end.** That is #1983's. This work changes what a record at the audited commit may hold.
- **A recorder for runners other than pytest.** A command that starts no pytest stays unmeasured (G3), and its files reach the record by hand (H2).
- **A list of failures kept in `config.json` or beside the tree.** `frame/plan.md` *Alternatives considered* holds why.
- **Naming the failing case inside a file.** The gate's unit stays the test file. The inspector compares cases where S12 and S13 have it run a file.
- **Rule 1 of `templates/setup/config.md` *The criterion for choosing a value*.** It stands as it is.
- **`agents/crafter.md`.** What a crafter does at each word stands (G11).
- **The version.** `routing.md` *Why this way* leaves it to the release.

## User scenarios & acceptance *(mandatory)*

"The base fails it too" below means the word `failing on base too`, read by the gate from the record of its own run at the base. "Named by hand" means named with the flag of H2.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a measured run that failed only at the base | Given a command whose pytest loads the recorder, and each file its two runs at `HEAD` failed is one the base fails too. When the orchestrator runs `agentic gate --base <base> --record <item>`. Then it exits 0, its stdout opens with the passing form's head, the report names each such file with its word, and the run block it appends holds an `on-base:` line naming each. | a case that runs the gate over a repository whose base fails a test file |
| S2 files of one run of two beside it | Given S1, and the first run also failed a file the second run's record holds passing. Then the run is recorded as in S1, and the line of a file `failing in one run of two` stands below the block as it does after a run that passed on its second run. | a case of the gate |
| S3 a file the branch broke | Given any file reads `new`. Then the run exits 1 and appends no run block, whatever the flag names. | a case of the gate |
| S4 a file nothing measured | Given a file reads `new?` and is not named by hand. Then the run exits 1 and appends no run block. | a case of the gate |
| S5 a file named by hand | Given each file the run fails reads `new?` and is named by hand, or the base fails it too. Then the run exits 0, and the block holds an `on-base-by-hand:` line naming each file named by hand that reads `new?`, and an `on-base:` line where the base fails another. | a case of the gate |
| S6 a command that starts no pytest | Given the command's run at `HEAD` fails, leaves no record, and its output holds no `FAILED` line. With no file named by hand the run exits 1 as before. With files named by hand it exits 0, and the block holds an `on-base-by-hand:` line naming each. Where `FAILED` lines name files, each is read as in S4 and S5. | a case of the gate over a command that is not pytest |
| S7 the gate's own reading wins | Given a file named by hand that the run's record holds passing, or that the base fails too by the gate's record. Then the `on-base-by-hand:` line does not name it. Given a command that passes, the block holds neither line, whatever was named. | a case of the gate |
| S8 anything else that fails | Given another arm fails, or the record of the second run at `HEAD` counts a session that stopped part-way, a report left out of every list or a line that did not parse. Then the run exits 1 and appends no run block, whatever its files read. | a case of the gate |
| S9 a path the line cannot hold | Given a file of S1 or S5 whose path holds a backtick or a line break. Then the run exits 1 and appends no run block, since the line would leave the file out. | a case of the gate |
| S10 a second run at one commit, and a preflight | Given the last block names the same run and release and differs in either line of H1. Then a new block is appended. Given `--on-base-by-hand` beside `--preflight`. Then the command exits 2 with nothing run, as it does for `--record`. | cases of the gate and of the record's writer |
| S11 the body names the files | Given the newest run block holds either line. When `agentic pr-body` composes the body. Then the body names each file those lines name outside every fold, and says of each line what named its files. The pull request check's body arm composes the same. A block with neither line adds nothing to the body. | a case of `agentic pr-body`; the run of `bin/agentic pr-body` in phase 2's *Verified by* cell |
| S12 the inspector reads `on-base:` | Given a run block at the audited commit, or followed only by the work item's records, that holds an `on-base:` line. Then step 5 goes on with no `no broad run at HEAD` reason. For each file of the line the inspector reads whether the diff changes the file or the code its tests exercise. Where it does, the inspector runs the file at the base's code and at the audited commit as contract rule 22 states, and a case that fails at the audited commit and passes at the base is a `withheld` reason naming the file and the case. Where the diff reaches neither, the line is no reason to withhold. Each file is a row of `## Claims re-run`. | a case that reads `skills/verify/failing-on-base.md` and `agents/inspector.md` in the tree; the orchestrator's run that spawns the inspector, in phase 3's *Verified by* cell |
| S13 the inspector reads `on-base-by-hand:` | Given such a block that holds an `on-base-by-hand:` line. Then for each file of the line the inspector runs the command of the orchestrator's row (H4) at the base's code and at the audited commit. A file that passes at the base, or a case that fails at the audited commit and passes at the base, is a `withheld` reason naming it. The inspector also reads the command's output at the audited commit in the directory its spawn names (H5), and a failure there outside the files the block names is a `withheld` reason naming it. A row or a directory that is missing is a `withheld` reason naming what is missing. | a case that reads the file in the tree; the orchestrator's run |
| S14 no record, or a failed run | Given `trail/gate.md` holds no run block at the audited commit. Then the verdict is `withheld reason: no broad run at HEAD` as before. | a case that reads `agents/inspector.md` in the tree |
| S15 a part of the command after the runner | Given a block that holds an `on-base:` line, and a `Broad gate` command in which a part stands after the test runner, so that the failing suite kept it from running or its exit hides the part's own. Then that part was shown passing by no run, and it is a `withheld` reason naming the part. The person reorders the key so the runner comes last. | a case that reads `skills/verify/failing-on-base.md` and `templates/setup/config.md` in the tree |
| S16 the orchestrator at `new?` | Given the gate exits 1 and its files read `new?`, or its command left no record. Then the orchestrator runs each failing file at the base's code and at HEAD as contract rule 22 states. Where each fails at both, it writes the row of H4 for each, commits the records, and runs the gate again with each file named by hand and its outputs kept as H5 states, with the inspector spawned as `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* spawns it for a run of the gate. A file that passes at the base is `new`, and the work returns to the implement and review loop. A later run of the gate in the same work item names the same files again. | a case that reads the two orchestrator texts in the tree |
| S17 the orchestrator at `failing on base too` | Given a run the gate recorded with an `on-base:` line. Then the orchestrator commits the record as after a run that passed, gives each file's failure the home `docs/running/the-run.md` *The run* gives a leftover finding, and names the files in its report to the person. The run is no return and asks for no second run of the gate. | a case that reads `skills/verify/orchestration.md` in the tree |
| S18 the pull request's CI | Given the pull request is open and `agentic pr-wait` exits 1 naming a check that failed only in a file the newest run block names. Then the orchestrator repairs nothing, says so in its report with the file and the check, does not treat the pull request as checked, and leaves it open for the person. It asks the person nothing during the run. Where the pull request's checks pass, the pull request is merged as `routing.md` routes it. | a case that reads `skills/code-review/gate-to-pull-request.md` in the tree |
| S19 the invariant row | The row of *Scope* item 8 stands in `skills/core/SKILL.md` in that spelling, its `Held by` cell unchanged, and the core's whole output stays under its cap (G9). | `tests/lib/test_core.py`, and a case that reads the row in the tree |
| S20 an older build, and an older record | Given a reader of an earlier release meets a block that holds either line. Then it refuses the block at that line (G7), and the pull request's workflow runs its checks from the release the block's `plugin:` line names. Given a record written before this work. Then every reader reads it as before, since neither line is required. | a case of `lib/fields.py`; G7 for the earlier release |
| S21 a case the base does not fail, in a file it fails | Given the record of the gate's run at the base holds a case of a file failing, and a run of the command at `HEAD`, the first or the second, failed in that file a case that record does not hold failing: a case the branch broke, a case it added, or a collection of the file that fails only at `HEAD`. Then the file does not read `failing on base too`. It reads the word that the table of `templates/setup/config.md` *What the gate reads when a test fails* gives a file the base's record holds with nothing of it failed: `new`, or the `new?` word that names a count where that record left something out. The report names each such case with its file. On `new` the run exits 1 and appends no run block (S3), and on `new?` the file is read as S4 and S5 read one. A case is a node id the gate's recorder wrote, compared inside the file its line names, whichever phase of the test failed. A failed line with no node id is a case the base's record does not hold. Where each case the runs at `HEAD` failed in the file is one the base's record holds failing, the file reads `failing on base too` and S1 holds as written. | a case of the gate over the base `red-base` with a failing case added to the file the base fails, seen red against `f94faaf3`; cases of the comparison for a failed collection, for a line with no node id and for a base's record that left something out |
| S22 what else the command failed in, under either line | Given a block that holds either line. Then the inspector reads the `Broad gate` key for a part after the test runner as S15 states, whichever line the block holds. Where the key runs a script of the repository, the inspector reads the order of the script's parts the same way, and a part the script runs after its tests is a `withheld` reason naming the part. Given an `on-base-by-hand:` line, and the output of H5 shows no failure of a file the line names. Then that file is a `withheld` reason naming it, since the output shows the command's failure as no named file's. | a case that reads `skills/verify/failing-on-base.md` in the tree, seen red with each sentence it pins deleted |
| S23 a run block after the verdict | Given the inspector wrote `Verdict: cleared`, and a later run of the gate appends a run block that names, on either line, a file that the block the inspector read does not name. Then the inspector is owed again. The orchestrator spawns it as the rule on a merge after the inspector's verdict spawns one that is owed, and its step 5 reads the newest block. A later block whose lines name no file beyond those of the block the inspector read owes no inspector. The sentence that opens the body's naming (S11) says which block the lines come from and states no party's read of the files. | a case that reads `skills/code-review/orchestration.md` in the tree; a case of `agentic pr-body` over the sentence |
| S24 a case the base does not hold | Given the inspector runs a file at the base's code and at the audited commit (S12, S13). Then a case that fails at the audited commit and does not fail at the base, a case the base does not hold among them, is a `withheld` reason naming the file and the case. | a case that reads `skills/verify/failing-on-base.md` in the tree, with the pin of the earlier wording replaced in the same commit |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The run block of `trail/gate.md` may hold two more lines. `on-base:` names each test file that the run failed and that the record of the gate's own run at the base holds failing. `on-base-by-hand:` names each test file that the run failed and that the orchestrator named by hand. The value of either is one or more paths joined by a comma and a space, each path in backticks, spelt from the repository's top with `/` as the gate's record spells a file. A block holds each line at most once and needs neither. A block that holds either line records a run that failed only in the files those lines name, and a block that holds neither records a run that passed. | phases 2 and 3; `skills/code-review/scripts/chain_check.py`, through `lib/fields.py`; `agentic pr-body`; the inspector; a reader of an earlier release, which refuses the line (S20) |
| H2 | `agentic gate` takes `--on-base-by-hand <path>`, given once for each file, the path spelt as H1 spells one. It names a file the caller ran at the base's code and saw fail there. | phase 3; the orchestrator; a person who types the command |
| H3 | `agentic gate` exits 0 on a run it records with either line of H1 and exits 1 on every other run that failed. On exit 0 its stdout opens with the passing form's head. | phase 3; the orchestrator |
| H4 | For each file the orchestrator names by hand, it writes one row of `frame/plan.md` *Judgments of the run* before it runs the gate with the flag. The `Judgment` cell names the question, which home the failure of that file at the base takes, and its answer. The `Grounds` cell holds the command the orchestrator ran at the base's code and the last line it printed, then the same for the run at HEAD. | the inspector, which runs that command again (S13) |
| H5 | Where the orchestrator runs the gate with `--on-base-by-hand`, it passes `--keep-output` with a directory under `<scratchpad>/<work-item-id>/`, and its spawn of the inspector names that directory. The command's output at the audited commit is the file `suite.txt` there. | the inspector (S13) |

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: its record shows each file the first run failed passing (*What the gate
    runs*).
  to: its record shows each file the first run failed passing, or that second
    run counts no session that stopped part-way and each file it failed is one
    the gate records as failing at the base (*What the gate runs*).
- add
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  to: **A run that failed only in test files that fail at the base's code is
    recorded, and its run block names each such file.** A file that fails at
    the base cannot pass at any commit of the work item, so a gate that
    records no run over it leaves a repository with one such file unable to
    clear an inspection. The gate records the run and exits 0 where each
    file the command's second run at `HEAD` failed reads
    `failing on base too` from the record of the gate's own run at the base,
    or is one the orchestrator named with `--on-base-by-hand` after it ran
    the file at the base's code itself, and each other file the first run
    failed reads `failing in one run of two`. A file reads
    `failing on base too` only where the base's record holds failing each
    case a run at `HEAD` failed in it, a case being the part of a node id
    the gate's recorder wrote that follows its file, compared inside the file
    the record places by its path. So a case the branch broke
    or added in a file the base already fails keeps the file from that
    word, and the gate's report names the case. A command whose run left no
    record is recorded only over the files named by hand. The run block
    names the files the base's record holds failing on an `on-base:` line
    and the files named by hand on an `on-base-by-hand:` line, so a reader
    tells what a record showed from what a party claimed. The gate judges
    neither line. The inspector reads both before its verdict, at step 5 of
    `agents/inspector.md`, and `agentic pr-body` names the files in the
    pull request body. A file that reads `new`, a file that reads `new?`
    and is not named, another arm that fails and a session that stopped
    part-way each fail the run and append no run block.
    check: tests/skills/test_broad_gate.py tests/skills/test_gate_file.py tests/skills/test_gate_compare.py
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: `agentic gate --record <item>` appends there, on a green run, below the
    block of every earlier run, an `iadd` block holding
    `run: <tree> against <base>`;
  to: `agentic gate --record <item>` appends there, on a run that passed and on
    a run that failed only in test files that fail at the base's code, below
    the block of every earlier run, an `iadd` block holding
    `run: <tree> against <base>`; then, on the second kind of run, an
    `on-base:` line naming each such file the record of the gate's own run
    at the base holds failing, and an `on-base-by-hand:` line naming each
    such file the orchestrator named after its own run at the base, each
    path in backticks;
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: It appends nothing where the last
    block names the same run and the same release, so a plugin updated between
    two runs at one commit leaves a block naming the release that composes
    now.
  to: It appends nothing where the last
    block names the same run, the same files on those two lines and the same
    release, so a plugin updated between two runs at one commit leaves a block
    naming the release that composes now. The check reads the shape of an
    `on-base:` and an `on-base-by-hand:` line and decides nothing on the
    files they name, which the inspector reads.
- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: A run that fails appends no block, and appends at the end of
    the file one such line for each file it read `failing in one run of two`,
    which also names the failed run's tree and base.
  to: Every other run that fails appends no block, and appends at the end of
    the file one such line for each file it read `failing in one run of two`,
    which also names the failed run's tree and base.
- add
  file: docs/forms/the-inspection.md
  section: The inspection
  to: **The body names, outside every fold, each test file the newest run
    block of `trail/gate.md` names as failing at the base's code.**
    `agentic pr-body` composes the naming from the block's `on-base:` and
    `on-base-by-hand:` lines and says of each line what named its files, the
    record of the gate's run at the base or the orchestrator's own run. The
    run the work item is cleared on failed in those files, so whoever
    decides the merge meets them before the fold, and `pr.md` holds none of
    it. A block with neither line adds nothing to the body.
    check: tests/skills/test_pr_body.py
- add
  file: docs/forms/the-inspection.md
  section: The inspection
  to: **A run block the gate appends after the verdict owes the inspector
    again where it names, on its `on-base:` or its `on-base-by-hand:` line,
    a file that the block the inspector read does not name.**
    `trail/gate.md` may follow the commit the verdict names, since a block
    that records a run that passed holds nothing for the inspector to read.
    A block that names a file the run failed in does: the inspector's
    reading of that file (`skills/verify/failing-on-base.md`) is part of
    what it clears. No script holds this rule. The orchestrator reads the
    two blocks and spawns the inspector, whose step 5 reads the newest
    block. A later block whose lines name no file beyond those of the block
    the inspector read owes no inspector.
    check: tests/text/test_a_run_that_failed_only_at_the_base_is_read.py
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: none; `new`, `failing on base too`, `failing in one run of two` and `new?` are reported and the orchestrator acts; whether the diff reaches a file read `failing in one run of two`: the inspector
  to: none on `new`, `failing in one run of two` and `new?`, which are reported and the orchestrator acts; a run that failed only in files the base's record holds failing, or that the orchestrator named by hand, is recorded with its run block; whether the diff reaches a file read `failing in one run of two` or named on an `on-base:` line, and whether a file named on an `on-base-by-hand:` line fails at the base's code: the inspector

## Removes

The work adds a mechanism: two lines of the run block, a flag of the gate and a reading of the inspector's. What goes in return is the rule of the first row. Its record holds no catch, and it cost two of the three runs of #1968's re-run their pull request (G4). The comparison by case (*Scope* item 12) and the rule on a run block after the verdict (*Scope* item 13) are parts of that mechanism, and nothing more goes in return for them: each narrows what the removals of the rows below let through.

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The rule that a failed run whose files read only `failing on base too` is run again and, where it fails the same way, goes to the person, for a run the gate now records (S1) | `skills/verify/orchestration.md` *The broad gate* | The gate records such a run (S1), so no second run and no person is owed for it. The rule stays for a failed run whose files read `failing in one run of two`, and for a failed run over `failing on base too` files that the gate does not record (S8). |
| The inspector's `no broad run at HEAD` over a run that failed only in files that fail at the base | `agents/inspector.md` *Order of work* | `skills/verify/failing-on-base.md` owns the reading of such a run's block (S12, S13). The verdict stays for a record with no run block at the audited commit (S14). |
| A test pin: the case no longer asserts that a red session behind an exit of 0 fails the run where the base fails the file too | `tests/skills/test_broad_gate.py#Test_gate.test_refuses_a_red_suite_an_act_after_the_run_loop_turned_to_exit_0` | The case held that a red session fails the suite whatever the command's exit, that its file is compared at the base, and that no `trail/gate.md` is written. The same case holds each of them over a base that passes the file, where the file reads `new`. A new case of S1 holds what the gate does where the base fails the file. |

Framed 2026-12-15 by framer, before the build.
