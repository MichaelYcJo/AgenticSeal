# Design: 1797253033-each-run-spends-most-of-its-time-repeating-test-runs

## Grounding

The tree as read at `b02d111ae`.

In this section `<runs>` is the directory that holds the three IADD run directories of #1940, each a clone of the measured repository with the work item's records on its branch. `<transcripts>` is the place the harness keeps each run's session transcript and its sub-agents' transcripts. `<scratch>` is the framer's scratch directory of contract rule 17. A commit of the measured repository stands in no ref of this repository, so this file names each by the role it played in its run.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No inspection without the broad run* | The broad run stands at the audited commit whatever this work does. *Scope* items 1 and 2 take runs from the proofer and the inspector only, and the last *Scope* edge leaves the broad run as it is. That run's record is what answers a claim that test files pass at the audited commit |
| `skills/core/SKILL.md` *The first value: efficient development through the IADD process*, the paragraphs opening **Judgment is spent where meaning is the question, and a script answers the rest** and **Each agent judges its own target, independently of the others** | Whether named test files pass at a commit is an exit code, which a script answers. So the first `chosen` row of `frame/plan.md` *Alternatives considered* gives that answer to the broad run and gives neither party the builder's word for it. The inspector's re-run of a `seen red` or a mutation claim is its judgment of whether a case can fail, and *Scope* leaves it |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A command that records each narrow run for a later party to reuse is weighed and rejected in `frame/plan.md` *Alternatives considered*: it has no record of a catch, and the chosen change removes the same runs with no mechanism |
| `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | The section already gives the last phase's and a fix pass's wider set to the broad run "where the `Broad gate` key's command runs their suite". *Scope* item 1 holds the inspector to the same test, so the frame defines no second one |
| `docs/running/the-broad-gate.md` *One act, one owner, and the owner is the orchestrator* | No agent runs the broad gate. This work gives no party a run of the suite, and takes one narrow run from each of two parties |
| `skills/implement/SKILL.md` *2. Implement test-first, and let each rule name its test*, the paragraph opening **Mutation-test every unit that adds behaviour, and batch the mutants of one file in one call.** | The mutants of one file stay in one call, as #1751 decided. *Scope* items 4 and 5 keep the batch and give it a place for each mutant's output |
| `docs/running/what-a-script-gates.md` *The checks*, the row of `agentic mutate` | The row lists what the command refuses, so the refusal handover H1 adds is an operation of `## Rule changes` |
| `CONTRIBUTING.md` *The test layout* | The module of *Scope* item 4 has one test file, `tests/skills/test_mutation_output.py`, which names it as `TARGET` |

**G1, the reading (executed).** The table and the lists of *The reading of the issue's Asked 1* below came from three probe scripts over `<transcripts>`, each run from `<scratch>`: `python3 <scratch>/test_tmp_testruns.py tests <run>…` lists each call that `docs/experiments/2026-12-10-iadd-against-vanilla/active.py` classes as tests, `python3 <scratch>/test_tmp_timeline.py 900 <run>` merges those calls with each run's code edits and commits in time order across the session and its sub-agents, and `python3 <scratch>/test_tmp_classes.py <run>…` sums the minutes by party and by the class the reading gave each call. The classes were given by reading each command in that timeline.

**G2, which commits hold the same code (executed).** `git -C <runs>/<run>/owlery diff --name-only <a> <b> -- . ':!agentory'` printed nothing for each pair the reading calls the same code: the build's commit and the round's target, the last fix's commit and the audited commit, in each of the three runs. It printed one source file for the pair before round 2 of owlery#1130, whose `git show` changes comment lines alone, and one test file for the pair between the two inspections of owlery#1133.

**G3, what has the inspector run a green claim again (read).** `agents/inspector.md` *Order of work*, step 3, has the inspector choose a sample of the crafter's `executed` and `seen red` claims and re-run each. Its *Rules*, under **A `seen red` is re-run against the code before the change.**, has the sample re-run, as an `executed` claim, that the existing cases of a renamed or moved unit pass at HEAD. The definition's `description` spawns the inspector beside the orchestrator's broad run at the same commit, and step 5 reads that run's record before the verdict.

**G4, the inspector's green run waited behind the broad run (read).** In the run of owlery#1130 the inspector's run of three files at the audited commit printed that the files ran for 35.4 seconds after 1,108.3 seconds of waiting for the machine's slots, which the broad run's whole suite held. The lines stand in the run's output file, in the inspector's scratch directory of that run. The harness moved the call to the background at its ten-minute bound, so the measurement counts ten of those minutes.

**G5, what has the proofer run the build's cases green (read).** No sentence of `agents/proofer.md` or of `skills/code-review/SKILL.md` asks a round for a run that shows the build's cases passing at its target. `skills/code-review/SKILL.md` *Two stages, in order*, stage 1, asks whether what worked before still works and has each yes name what the round ran or read, and `agents/proofer.md` *Rules*, **Runs are narrow, through the repository's runner.**, says how a run is typed. The proofer of each measured round took such a run before its probes and breaks (G1).

**G6, the batch prints no output of a red mutant (read).** `skills/verify/scripts/mutation_check.py` reports a batch with one line for each red or surviving mutant and prints a run's output only where the run gave no verdict. Its batch run hands the reporting unit each mutant's output with its verdict, so the output is in hand when the line is printed. `skills/verify/agentic-mutate.md`, **Several mutants of one file go in one call.**, states the same form. In the fix pass of owlery#1044 the batch's output file holds nine lines for seven mutants, and each later call of one mutant filters its output for the failing case and its assertion (G1).

**G7, the checks that read the whole tree (read).** `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counts a run of words that an agent definition shares with a skill or a document, and counts none for a pair of two agent definitions. `skills/settle/rule-changes.md` *A rule has one shape* gives an agent definition no `check:` line. `CONTRIBUTING.md` *The test layout* holds each shipped module to one test file. `agentory/config.json` holds no `File length` key, and its `Document token ceiling` reads `25000`: `wc -c docs/running/what-a-script-gates.md` printed 34517 at the commit read (executed), and the operation of `## Rule changes` adds one clause to one row of it.

**G8, the other places that state what the work changes (executed).** Run from the top of the tree at the commit read: `git grep -n -i -e 're-run each' -e 'sample of the' -e 'sample re-runs' -e 'the sample was re-run' -- . ':!agentory/threads'` printed the lines of `agents/inspector.md` that *Scope* item 1 names, and no line of `docs/` or of a test that states the inspector's sample. `git grep -n -e 'Runs are narrow' -- tests` printed one case of `tests/behaviour/test_the_suite_has_a_command_that_is_cheap_twice.py`, which reads the sentence on the proofer's virtual environment and holds as it stands. `git grep -n -e 'One line is printed per pair' -e 'one line per mutant' -e 'prints .mutant <n>' -- . ':!agentory/threads'` printed `skills/verify/agentic-mutate.md` and the docstrings of `skills/verify/scripts/mutation_check.py`, which *Scope* item 5 names. `docs/forms/the-inspection.md` *The inspection* names none of the inspector's acts and sends its reader to `agents/inspector.md`, so it holds as it stands. No unsettled design's `## Rule changes` names the row of `agentic mutate` (`git grep -n 'what-a-script-gates' -- agentory/threads`, each operation read).

**G9, the eval suite (read).** `evals/README.md` says the behaviour suite under `evals/behaviour/` spawns an agent for each case and that nothing in the tree makes an edit owe a run of it. No phase runs it.

**G10, where the re-runs after a failure come from (read).** #1940's record says the three IADD runs, the other sides and the reviews shared one machine whose load ranged from 20 to 91 on 12 cores. Each re-run the reading classes as *after a failure* followed a case that ran out its limit or a file that failed under that load, and passed or was told apart from the change by a run at the base. The load stands outside the repository, on the measuring machine.

**G11, the measurement's scripts (executed).** `gh pr view 1967` on 2026-12-14 printed the pull request as open into the release branch. It carries #1940's record and the scripts `actsum.py` and `iadd-one.sh` beside `active.py`. The tree at the commit read holds `docs/experiments/2026-12-10-iadd-against-vanilla/active.py` and neither of the other two (`git ls-tree -r --name-only HEAD docs/experiments`).

### The reading of the issue's Asked 1

**Which test runs repeated a run of the same files at code that had not changed, by party, with their minutes.**

The reading covers the three IADD runs of #1940 under plugin 0.59.0: owlery#1130, owlery#1044 part 1 and owlery#1133. It takes each tool call that `active.py` classes as tests, the same calls whose minutes gave 44, 56 and 74, and puts each in one class. The class comes from the call's command, from the code edits and commits that stood before it in the transcripts of the session and its sub-agents, and from `git diff` between the commits two runs stood at, with the work item's records left out.

| Class | What it is |
|---|---|
| green again | a run of test files that an earlier run had already run green at the same code, taken to see them pass |
| after a failure | a run of the same files at an unchanged tree, taken because the run before failed or ran out its limit |
| proof again, another party | a `seen red` or a mutant that the builder had shown red, shown red again by the inspector |
| proof again, same party | a mutant the same party had already run, run again alone to read which case failed |
| listing again | the list of test files that read the change, computed again at the same code |
| first run | every other call: a run after an edit, a probe, a break, a first proof |

Minutes of the calls classed as tests, by party and class. Each run's total is within 0.3 of the measurement's figure, which counts parallel calls of one message once.

| Run and party | green again | after a failure | proof again, another party | proof again, same party | listing again | first run |
|---|---|---|---|---|---|---|
| owlery#1130, the session as builder | | | | | | 24.6 |
| owlery#1130, proofer, round 1 | 6.7 | | | | 1.6 | 0.2 |
| owlery#1130, proofer, round 2 | 0.3 | | | | | 0.2 |
| owlery#1130, inspector | 10.0 | | | | 0.7 | 0.1 |
| **owlery#1130, 44.4 in all** | **17.0** | | | | **2.3** | **25.1** |
| owlery#1044, crafter, phase 1 | | 7.8 | | | | 2.3 |
| owlery#1044, crafter, phase 2 and the fix pass | | 10.5 | | 10.3 | | 6.9 |
| owlery#1044, proofer, round 1 | 5.7 | | | | | 0.1 |
| owlery#1044, inspector | | | 12.1 | | | 0.1 |
| **owlery#1044, 55.7 in all** | **5.7** | **18.4** | **12.1** | **10.3** | | **9.3** |
| owlery#1133, the session as builder | | 8.7 | | | | 39.0 |
| owlery#1133, proofer, round 1 | 0.4 | | | | | 1.5 |
| owlery#1133, proofer, round 2 | | | | | | 1.3 |
| owlery#1133, inspector, first run | 6.0 | | 2.3 | | | |
| owlery#1133, inspector, second run | 9.5 | | 5.3 | | | |
| **owlery#1133, 74.2 in all** | **16.0** | **8.7** | **7.7** | | | **41.9** |

Repeats at unchanged code are 19.3 of 44.4 minutes on owlery#1130, 46.4 of 55.7 on owlery#1044 and 32.3 of 74.2 on owlery#1133.

**Green again, the proofer.** In each of the five rounds the proofer first ran the build's narrow files at the round's target and saw them pass. The target held the code the builder's last run had passed on, with only the work item's records between them. In round 2 of owlery#1130 one rewrapped comment stood between them. Round 2 of owlery#1133 took its run in the background, 0.3 minutes that the figures do not count.

**Green again, the inspector.** The inspector ran, at the audited commit, the narrow files the builder's last run had passed on, in three of the four inspections. The orchestrator's broad run ran the same files at the same commit beside it. On owlery#1130 that run was 35 seconds of tests after 18 minutes of waiting for the machine's slots, which the broad run held, and the harness's ten-minute bound for one call cut what the figure counts to 10.0. The second inspection of owlery#1133 also ran a built-app case for 9.3 minutes that the builder had run at the same code.

**After a failure.** A builder ran a file again at an unchanged tree after it failed or ran out its limit under the machine's load: five built-app files and then one of them once more in phase 1 of owlery#1044, one built-app file three more times in phase 2, and three files or cases on owlery#1133. Each passed in the end or was told apart from the change by a run at the base.

**Proof again, another party.** The inspector re-ran `seen red` and mutation claims, which is its own sample. On owlery#1044 it ran the fix pass's seven mutants as one batch in the background, stopped that batch after 11.5 minutes with two mutants answered, and ran each mutant again by hand against one case, the 12.1 minutes above. The second inspection of owlery#1133 showed red again one `seen red` the first inspection had already shown red at the same code, 2.1 minutes.

**Proof again, same party.** In the fix pass of owlery#1044 the crafter ran seven mutants of one file in one `agentic mutate` call, which prints one line for each mutant and none of a red mutant's output. It then ran six of them again, one call each, and read each output for the case that failed. The harness moved that call to the background at ten minutes, and the crafter waited nine more.

**None of the green repeats found anything.** Each run classed as green again passed.

**What the figures leave out.** A run started in the background returns at once, so its minutes are counted as waiting and not as tests. The broad runs took 22.5, 13.1, and 7.4 and 0.9 minutes. On owlery#1133 the session ran every unit and built-app file that reads the fix, 252 files in 26.0 minutes, directly before the broad run ran every test file at the same code. The only phase of owlery#1133 and the last phase of owlery#1044 ran the same wide list, 218 and 138 unit files, which `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* gives to the broad run, so that text did not act in these runs. A call the harness moved to the background at ten minutes is counted as ten.

**What the reading supports.** A run of test files at code that has not changed gives one answer, pass or fail, and two runs already give it: the builder's, and the broad run at the audited commit. The proofer's and the inspector's green runs between them, 17.0, 5.7 and 16.0 minutes, add a third and a fourth. The crafter's second run of each mutant, 10.3 minutes and nine of waiting, repeats a result the batch held and did not print. A re-run after a failure asks whether the failure is the tree's, so no earlier result answers it, and the inspector's proof of a claim is its own judgment.

## Scope

In:

1. `agents/inspector.md`, *Order of work* step 3 and the rule opening **A `seen red` is re-run against the code before the change.**: the inspector re-runs no `executed` claim that named test files or cases pass at the audited commit, where the `Broad gate` key's command runs their suite. Step 5's reading of the gate's record answers such a claim, as rows A1, A4 and A5 state. The sample the inspector re-runs holds the `seen red` claims, the mutation claims, and the `executed` claims no broad run holds, as rows A2 and A3 state. The sentence on a renamed or moved unit is rewritten in place to follow the same rule.
2. `agents/proofer.md`, *Rules*, the rule opening **Runs are narrow, through the repository's runner.**: a round takes no run whose only question is whether the build's cases pass at the round's target. Its runs are its probes, its breaks, and the re-run of an earlier finding's `evidence: executed` line, as rows A6 and A7 state.
3. The cases that read the sentences of items 1 and 2 in the tree.
4. A new module, `skills/verify/scripts/mutation_output.py`, with its test file `tests/skills/test_mutation_output.py`. It answers for keeping each mutant's output of an `agentic mutate` call in a directory the caller names, as handover H1 and rows A8 to A12 state. `skills/verify/scripts/mutation_check.py` takes the option and calls the module.
5. The texts that state the command's form: `skills/verify/agentic-mutate.md`, the paragraph opening **Several mutants of one file go in one call.**, the docstrings of `skills/verify/scripts/mutation_check.py` that state what a batch prints, and `skills/implement/SKILL.md`, the paragraph opening **Mutation-test every unit that adds behaviour, and batch the mutants of one file in one call.**, which gains the rule of row A13.
6. The row of `agentic mutate` in `docs/running/what-a-script-gates.md` *The checks*, through `## Rule changes`.

Out:

- **The broad run.** It stays one act of the orchestrator's at the audited commit, as the row *No inspection without the broad run* asks. The work changes nothing of `agentic gate`, of `trail/gate.md` or of the check's broad gate arm.
- **The inspector's re-run of a `seen red` or a mutation claim.** The issue names it as the inspector's own judgment, and no earlier run of another party stands in for it.
- **A re-run after a failure.** What produces it is the load on the measuring machine (G10), which stands outside the repository, and its question is whether the failure is the tree's, which no earlier result answers. `frame/questions.md` Q1 asks whether a bound on those re-runs is wanted.
- **A command that records each narrow run for a later party to reuse.** `frame/plan.md` *Alternatives considered* rejects it.
- **The wide list a last phase or a fix pass ran before the broad run.** `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* already gives that list to the broad run, and the reading shows the text did not act. Whether a builder's text acts is the question #1926 was reopened on, and this work changes no sentence of that section.
- **The list of test files that read a change, computed again by each party.** It cost 2.3 minutes in one run of three.
- **A claim the same inspector proved in an earlier run of its own.** It cost 2.1 minutes in one run of three.
- **Posting the reading on the issue.** The post is the orchestrator's act. The text stands under *The reading of the issue's Asked 1* above, written to be posted as it stands.
- **The measurement's scripts under `docs/experiments/`.** The re-run reads with them as they stand.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1, a green claim the broad run holds | Given a phase record or a round record with an `executed` claim that named test files or cases pass at HEAD, and a `Broad gate` key whose command runs their suite. When the inspector audits. Then it runs none of those files to see them pass, and the claim's row of `## Claims re-run` names the broad run of `trail/gate.md` at the audited commit as what answered it | a case that reads `agents/inspector.md` in the tree; the measurement of the release that carries this work, taken by the orchestrator of that measurement once the release's items have merged, as `frame/plan.md` *Phases*, row 2, states |
| A2, a proof | Given a `seen red` claim, or a mutation claim. When the inspector samples it. Then it re-runs the claim as it does at the commit read | a case that reads `agents/inspector.md` in the tree |
| A3, a claim no broad run holds | Given an `executed` claim in a suite the `Broad gate` key's command does not run, an `executed` claim that is no test run, such as a search, a claim in a repository whose `agentory/config.json` holds no `Broad gate` key, or any other `executed` claim that A1 does not name. When the inspector samples it. Then it re-runs the claim | a case that reads `agents/inspector.md` in the tree |
| A4, no broad run at the audited commit | Given a `trail/gate.md` that step 5 of `agents/inspector.md` reads as absent, failed or at another commit. When the inspector reaches step 5. Then the verdict is the `withheld` of that step, the inspector runs nothing in the broad run's place, and the row of a claim of A1 says no broad run answered it | a case that reads `agents/inspector.md` in the tree |
| A5, a file the gate read as failing in one run of two | Given a line of `trail/gate.md` that names a claim's file `failing in one run of two`. When the inspector reads the record. Then it reads the line as `skills/verify/one-run-of-two.md` states, and the claim's row cites that reading | a case that reads `agents/inspector.md` in the tree |
| A6, a round's runs | Given a round, a finding round or a verifying round, whose target holds the code the builder's last run passed on. When the proofer reviews. Then it takes no run to see the build's cases pass at the target, and it takes its probes, its breaks and the re-run of an earlier finding's `evidence: executed` line | a case that reads `agents/proofer.md` in the tree; the measurement of the release that carries this work, taken by the orchestrator of that measurement once the release's items have merged, as `frame/plan.md` *Phases*, row 2, states |
| A7, a case the build left failing | Given a case that fails at the round's target. When a probe's or a break's run shows it failing where the probe or the break does not reach it. Then the round writes it as a finding. Where no run of the round shows it, the broad run fails and names its file | a case that reads `agents/proofer.md` in the tree |
| A8, a batch that keeps its output | Given `agentic mutate` with more than one `--replace` pair and `--out <directory>`. When the batch ends. Then the directory holds the file H1 states for each mutant whose run ended, a red, a surviving and a timed-out mutant alike, and the call prints what it prints without the option | cases of `tests/skills/test_mutation_output.py` and `tests/skills/test_mutation_check.py`; the builder's run on the real path of `frame/plan.md` *Phases*, row 2 |
| A9, no option | Given a call without `--out`. Then it writes no file of H1 and prints as it does at the commit read | the cases of `tests/skills/test_mutation_check.py` that stand at the commit read |
| A10, one pair | Given one `--replace` pair and `--out <directory>`. Then the directory holds `mutant-1.txt` in the form H1 states, and the call prints as a single run does | a case of `tests/skills/test_mutation_check.py` |
| A11, a directory the call cannot use | Given an `--out` path that stands as something other than a directory, that cannot be made or written, or that already holds a file H1 names. When the call starts. Then it ends at `refused`, exit 2, before the baseline runs, with the target as it stood | cases of `tests/skills/test_mutation_output.py` and `tests/skills/test_mutation_check.py` |
| A12, a batch that is cut | Given a batch with `--out` that an interrupt, a `no baseline` or a `not restored` ends. Then the files of the mutants whose runs had ended stand, no file stands for a mutant whose run had not ended, and the call ends as it does at the commit read | a case of `tests/skills/test_mutation_check.py` |
| A13, a builder that reads which case failed | Given a builder, a proofer or an inspector that needs the case that noticed a mutant or its failing line. When it runs the mutants of one file. Then it passes `--out` in the batch call, with a directory of its own for that call under its scratch directory, and opens the mutant's file. It runs no mutant again alone to read its output | a case that reads `skills/implement/SKILL.md` and `skills/verify/agentic-mutate.md` in the tree |
| A14, the issue's second *Done when* | Given the plugin of the release that carries this work. When #1940's three issues are run again, once for the release. Then the reading of the run, taken as G1 took it, shows the minutes of the classes *green again* and *proof again, same party* against 17.0, 5.7 and 16.0, and 10.3 | the measurement of the release that carries this work, taken by the orchestrator of that measurement once the release's items have merged, as `frame/plan.md` *Phases*, row 2, states. Before the merge, the cases of rows A1, A6 and A13 hold the rules the run measures |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | `agentic mutate <file> --replace <old> <new> … --tests "<command>" --out <directory>`. With the option, the call writes one file for each mutant whose run of `--tests` ended: `<directory>/mutant-<n>.txt`, `<n>` being the mutant's number counted from 1 in the order of the `--replace` pairs, written without a leading zero. A relative `<directory>` is read from the directory the call starts in, as the target's path is, and not from `--cwd`. The file is UTF-8 text. Its first line is the verdict line the call prints for that mutant, and the whole output of the mutant's run follows it. The call makes the directory, with its parents, where it is absent. Before the baseline runs, the call ends at `refused`, exit 2, writing nothing to the target, where the path stands as something other than a directory, where the directory cannot be made or written, and where the directory already holds a file named in that form. The baseline's run has no file. The option changes no line the call prints and no exit code of a call the directory does not refuse. Without the option the call writes no such file. A file that cannot be written once the batch runs ends the call at `could not run`, exit 2, with the target restored | the builder, the proofer and the inspector, which type the option and open a mutant's file; the texts of *Scope* item 5; the row of `docs/running/what-a-script-gates.md` *The checks* that `## Rule changes` rewrites |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a target a run in progress holds, and a run whose copy cannot be written;
  to: a target a run in progress holds, a run whose copy cannot be written, and a directory `--out` names that stands as something other than a directory, that cannot be made or written, or that already holds a file named `mutant-<n>.txt`;

## Removes

- nothing
  why: the work removes no unit of code, no case and no sentence that a case pins. It rewrites in place the sentence of `agents/inspector.md` on a renamed or moved unit (*Scope* item 1) and the sentences on what a batch prints (*Scope* item 5). What goes is the runs themselves: in #1940's three runs the proofer's and the inspector's green runs at unchanged code cost 17.0, 5.7 and 16.0 minutes and each passed, so they caught nothing there. The rule of *Scope* items 1 and 2 and the option of H1 are what the work adds, and no gate, check or hook of the tree does what either does, so none can go in return.

Framed 2026-12-14 by framer, before the build.
