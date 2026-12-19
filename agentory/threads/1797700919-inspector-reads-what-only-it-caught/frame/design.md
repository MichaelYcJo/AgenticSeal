# Design: the inspector's definition names as reads the four kinds of defect only it caught, and drops what the gate and the preflight now answer (#2043)

## Grounding

The tree as read at `bda8bc688`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Judgment is spent where meaning is the question, and a script answers the rest.** | A fact a script reads exactly is taken from the script's exit code and not derived again by reading. *Scope* item 2 and H1 stand on it, and so does P4 of `frame/plan.md` *Alternatives considered* |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **Each agent judges its own target, independently of the others.** | The diff is the proofer's target. The reads this work adds are bound to the cases the audit runs and to the records it reads, and P9 and P14 of `frame/plan.md` *Alternatives considered* stand on it |
| `skills/core/SKILL.md` *The first value: efficient development through the AICD process*, the paragraph opening **A document is cut by who opens it and at which step** | A supporting file names the party that opens it and the step. *Scope* item 3 and H3 stand on it |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A read stays for what it caught: A1 to A8 each name the ground of the reading behind them, and a read with no ground is added nowhere (*Scope*, *Out* item 3). A script decides nothing on a line in a spelling no form gives, and what the line meant is the reading agent's judgment: A12 stands on it. A change that grows is kept where what it adds serves a reader, and a count of lines is context: `frame/plan.md` *Operational impact* states the definition's size on that ground |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the row *No inspection without the broad run* | The row names step 5 of the definition as a holder, and other files cite its steps by number (G9). H2 keeps the numbers |
| `docs/forms/the-inspection.md` *The inspection*, the paragraph opening **It checks a claim against the fact** | The inspector's acts are steps 3 and 4 of its definition, the paragraph names none of them, and each act is a row of `inspection.md`. So the four reads are written into the definition and into no policy document, and `## Rule changes` holds no operation on this section |
| `docs/running/the-broad-gate.md` *What the gate runs*, the paragraph opening **The gate refuses a record of the work item that the record's own reader refuses** | It states who runs the records arm. The first operation of `## Rule changes` changes it |
| `docs/running/what-a-script-gates.md` *The checks*, the row of `skills/verify/scripts/gate_records.py` | Its second cell states when the arm runs. The second operation of `## Rule changes` changes it |
| `skills/settle/rule-changes.md` *A rule has one shape*, the paragraph opening **A file every spawn preloads carries no check line.** | `agents/inspector.md` gains no `check:` line. The cases of *Scope* item 6 hold its sentences, and H4 names their file for the check line of the policy document |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `frame/plan.md` *Operational impact* states the failure direction, the prompt budget, the platforms not tested and what is read, and `## Removes` states what leaves and why no more can |
| `docs/layout/the-record-layout.md` *A change writes fragments, never a shared file*, the paragraph opening **A change to the way of working writes its process row in its own fragment.** | The diff changes `agents/inspector.md` and `skills/code-review/when-a-case-acts.md`, so `changelog.md` ends with a `### Process changes` table (*Scope* item 7) |

The facts below were read or run on 2026-12-20. `<root>` is this repository,
`<owlery>` the clone of Owlery on the framer's machine, and `<scratch>` the
framer's scratch directory. A probe ran from a `git clone --no-local` of
`<root>` under `<scratch>` or read git alone, wrote under `<scratch>` alone,
and ran no check of the repository's. A record of Owlery is named by the
reading's key, the work item and the `vid` of
`docs/experiments/2026-12-19-what-the-inspector-caught-since-0600/kinds.tsv`,
and by no commit, since no `main` or release ref of this repository holds
one.

- **G1, what produces the symptom (read).** The issue reports a cost: the
  definition spends no sentence on part of what the step alone caught, and
  spends reading on facts a script now answers. The producer is the text of
  `agents/inspector.md` *Order of work* and *Rules*, which is what the issue
  asks to change.
- **G2, the nine grounds and the sentence each was found under (executed,
  then read).** A copy of the reading's `probe.py` ran as
  `python3 <scratch>/reading/test_tmp_probe.py <root> <owlery>` and printed
  each verdict's reasons into `<scratch>/reading/verdicts.tsv`; its exit 1
  names verdicts committed after the reading, which `kinds.tsv` does not
  sort. The nine grounds `kinds.tsv` sorts `a`, read against the definition:

  | Kind of the issue | Ground | Found under |
  |---|---|---|
  | a case that holds nothing | Owlery `1797310251` `fde9f921`; Owlery `1797389208` `77e67974` | step 4, the read of a close of a pass small by count: the first judged clause of `skills/implement/orchestration.md` *A small change*. In each the inspector took a part of the fix out and every named case passed |
  | a case that passes at the base | Owlery `1797542336` `600d6195`, reason 1 | the rule *A `seen red` is re-run against the code before the change* |
  | a case that races | Owlery `1797483318` `c0ba9b9e`, reason 2 | step 4, the read of a close, through `skills/code-review/when-a-case-acts.md` |
  | a case that races | Owlery `1797602918` `2bd0f5ae` | no sentence. The case was a phase's, the phase record claimed it by mutation claims and an `executed` claim, round 1 had confirmed that it waits for its state, and it failed in one of the inspector's two runs of it |
  | a case that writes into the tree | Owlery `1797542336` `600d6195`, reason 2 | no sentence. The inspector's run of the case left a file untracked in its clone |
  | shipped text against the change | AgenticSeal `1797303088` `f28f142c` | step 3, the sentence on a `## Removes` row. The sentence that still stated the removed rule stood in a file the diff did not change |
  | shipped text against the code | Owlery `1797364916` `65d59b7c` | step 4, `## Rule changes` among the outgoing records: the `to` of an `add` operation, written into the policy document, said what the code at HEAD did not do |
  | a defect of shipped code | AgenticSeal `1797320447` `47f6b16b` | step 4, a closed row of `gaps.md` read against the tree. The issue's four kinds leave this ground out, and the read stands unchanged |

- **G3, what the definition holds for each kind at the commit read (read).**
  - *Holds nothing.* Step 4 has the inspector read the two judged clauses
    for a pass after the last round. Step 3 puts the mutation claims in the
    sample and says of no claim but a `seen red` how it is re-run or what
    result fails it.
  - *Passes at the base.* The rule *A `seen red` is re-run against the code
    before the change* states the read and its result.
  - *Races.* Step 4 opens `skills/code-review/when-a-case-acts.md` for a
    case that a fix after the last round adds or changes. Step 3 names the
    file for no case.
  - *Writes into the tree.* No sentence of the definition reads what a run
    left.
  - *Shipped text.* Step 3 has the inspector confirm, for a `## Removes` row
    and a removal the changelog names, that "nothing of it stands in the
    tree", which reads two ways: the removed unit alone, or each sentence
    that still states it. Step 4 lists `## Rule changes` among the outgoing
    records and holds a sentence of them to HEAD, and does not say which
    part of an operation a script has read.
- **G4, the sentences on the gate, after #2041 (read).** Pull request #2045
  rewrote the bullet of step 5 opening **Absent, a commit that does not
  resolve** and the sentence of step 4 on the broad run's row. Each other
  sentence of the definition that reads the gate's record has an input that
  still reaches it:
  - step 3's sentence on a row where "no broad run answered it", and step
    5's bullet opening **The same, where your prompt named no PID**, are
    reached by a spawn no gate runs beside, which H3 and A4 of
    `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/design.md`
    keep;
  - the sentences of *The inspection covers HEAD, and a re-run audits what
    came after* on a `no broad run at HEAD` block are reached by that
    verdict and by a block an inspector of an earlier release wrote, A5 of
    the same design, and round 1 of that work item names them as text this
    work must not take for dead;
  - the reads of a file `failing in one run of two` and of an `on-base:`
    line are reads of a run the gate recorded, which that design's *Scope*
    leaves with the inspector.
- **G5, the facts the records arm reads, and the definition's sentences on
  them (read).** `skills/verify/scripts/gate_records.py`, by its docstring,
  refuses a memo and a `## Phases` table their readers refuse, a phase whose
  record and Status cell disagree, and an operation of `## Rule changes` the
  tree does not hold. Step 4 holds one sentence on such a fact, the one
  opening "Where `routing.md`'s `Implementation` row reads `crafter`, every
  phase of `frame/plan.md` whose Status cell holds a commit". For the other
  facts the step holds no sentence: the reading's grounds on them were found
  under the step's test of an outgoing record against HEAD.
- **G6, the part of that sentence the arm does not answer (read).** The arm
  reads a Status cell as a commit where the cell is a commit alone, as
  `agentic path` reads one, and decides nothing on a cell of another shape.
  The case of `tests/skills/test_gate_records.py` on the reading's record
  `402765c4` holds that the arm refuses nothing there: the cell reads
  `built` and `fixed`, each followed by a commit, under a `crafter` route
  with no phase record. That record is the one ground the reading sorts
  `missing-record` for a phase record. So the sentence of G5 still has an
  input the gate passes.
- **G7, a repair of the records after the gate's run reaches the inspector
  with no run of the arm before it (read).**
  `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the
  preflight to the open pull request*, the paragraph opening **Commit
  `inspection.md`; a verdict other than `cleared` opens no pull request.**,
  has the orchestrator commit a repair of the records alone and spawn the
  inspector again at the new HEAD, with neither the preflight nor the broad
  run between. Such a repair rewrites the files the arm reads.
- **G8, the arm runs alone, in a clone, in under a second (executed).** In
  the clone under `<scratch>`, on the branch and again on a detached HEAD,
  `python3 skills/verify/scripts/gate_records.py --base c65fd7a45 --root .`
  exited 0 and printed
  `agentory/threads/1797700919-inspector-reads-what-only-it-caught: read, and nothing refused`;
  `time` gave 0.36 s, and `git status --porcelain` after it printed
  nothing. By the script's docstring and its code, an exit of 0 also
  follows a run that judged no work item, which prints one line saying so
  and names no directory as read.
- **G9, the places that cite the definition's steps and rules (executed).**
  `git grep -n -I -E 'inspector\.md`?,? (\*Order of work\*,? )?step [0-9]|step [0-9] of `agents/inspector\.md`'`
  over the tree, the work items' records left out, prints citations of
  steps 2, 3, 4 and 5 in `agents/`, `docs/`, `skills/`, `templates/`, `lib/`
  and `tests/`. `tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py`
  finds the rule on a `seen red` by its bold lead.
- **G10, the other places that state what the work changes (executed).**
  `git grep -n -I 'when-a-case-acts'`, `git grep -n -I -E 'gate_records|records arm'`
  and `git grep -n -I -E 'declared party|no phase record'`, each over the
  tree with the work items' records left out. The places the work changes
  are *Scope* items 3, 5 and 6 and the operations of `## Rule changes`. These
  hold as they stand: `lib/routing.py`, whose docstring says the arm and the
  inspector at step 4 both read the `Implementation` row, which A12 keeps
  true; the row *`crafter` building with no frame* of
  `skills/implement/agentic-route.md` *Under agentic*, which cites the
  step's read of a missing frame; and
  `skills/code-review/gate-to-pull-request.md`, whose paragraph on the
  preflight states the repair of each refusal the arm prints, which is the
  repair of a `withheld` reason that quotes one (H1).
- **G11, the checks of the tree that hold the phase's commit (read).**
  - `tests/behaviour/test_docs_line_wrap.py` holds the prose of
    `agents/inspector.md` and of the documents under `docs/` to 88 display
    columns.
  - `tests/text/test_no_passage_is_pasted_into_a_second_file.py` refuses a
    run of words one rule document shares with another, so the sentence the
    definition gains on the arm and the `to` of the first operation of
    `## Rule changes` are written in different words.
  - `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`
    classifies `gate_records.py` as a script that "no shipped document shows
    … with a flag", and refuses a command form of a script with no
    subcommand that lacks its path from the repository's top.
  - `bin/agentic rules --check`, in the `Fast checks` key's command, refuses
    a `check:` line that names no file.
  - The records arm, in the preflight, refuses an operation of this design
    whose `to` the policy document does not hold.
  - `agentory/config.json` declares no `File length` key. Its
    `Document token ceiling` reads 25000, a document's bytes halved:
    `wc -c` gives `docs/running/what-a-script-gates.md` 42357 bytes and
    `docs/running/the-broad-gate.md` 16770, and each operation of
    `## Rule changes` adds under 500 bytes.
- **G12, the definition's size before the change (executed).**
  `git show c65fd7a45:agents/inspector.md | wc -w -c` printed 5145 words and
  31179 bytes. The branch's commit after it adds `routing.md` alone.
- **G13, the commits this frame names (executed).**
  `git for-each-ref --format='%(refname)' --contains c65fd7a45` lists
  `refs/remotes/origin/release/next`. `gh pr view 2045` and `gh pr view 2046`
  each read `MERGED` into `release/next`, as `a94572c79` and `c65fd7a45`.
- **G14, where the audit's runs write (read).** The rule *A `seen red` is
  re-run against the code before the change* has the inspector run a case
  in a clone under its scratch directory and never change the tree under
  audit. The broad gate beside the spawn writes `trail/gate.md` and its
  suite's files into the branch's working tree. So a listing of untracked
  paths says what the audit's runs left only in the inspector's own clones.
- **G15, what composing a body needs before the verdict (read).** The
  correction rows of
  `agentory/threads/1797694829-failed-gate-to-orchestrator/frame/plan.md`
  *Judgments of the run* record that `agentic pr-body <item> --records`
  prints no body and that `--body` refuses before `pr.md` stands, and that
  the run which shows a body's text before the preflight is taken on a copy
  of the work item's directory that holds the title's prefix row and a
  placeholder `pr.md`. An open row of `gaps.md` that gives the orchestrator
  a run after the verdict is a `withheld` reason at step 4.

## Scope

In:

1. **The four reads, in `agents/inspector.md`.** Each of A1 to A8 is a read
   the definition states: what opens it, what the inspector does, and which
   result is a `withheld` reason. A2, A3 and A5 stand at the commit read
   and are left as they read. A1, A4, A6, A7 and A8 are written. The
   sentence of step 3 that counts its acts is rewritten to count none.
2. **The facts a script reads go to the script.** The definition has the
   inspector run the records arm (H1, A9 to A11) and compare by reading no
   fact the arm read. The sentence of G5 is rewritten to the part the arm
   decides nothing on (A12), and `## Removes` names what leaves it.
3. **`skills/code-review/when-a-case-acts.md`.** Its opening names each
   place of the definition that opens it (H3), and its closing paragraph
   says what a case found acting before its state gives where the case was
   run for a claim of step 3.
4. **The policy documents** (`## Rule changes`).
5. **The other statements of who runs the arm.** The docstring of
   `skills/verify/scripts/gate_records.py` says the inspector runs it too,
   and the classification of `gate_records.py` in
   `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`
   says which document shows it as a command. The script's code is
   unchanged.
6. **The cases.** New cases read `agents/inspector.md` in the tree and hold
   A1, A4, A6 to A12 and H1 (H4 names their file). The case of
   `tests/text/test_a_moved_rule_leaves_its_definition.py` on the opening
   of `skills/code-review/when-a-case-acts.md` is rewritten to the opening
   of H3. The case of `tests/behaviour/test_the_inspector_inspects.py` on a
   declared `crafter` that left no phase record is rewritten to the
   sentence of A12, which keeps each phrase the case pins, so the case
   loses no assertion.
7. **`changelog.md`**, with the definition's size before and after (H5) and
   the `### Process changes` table.

Out:

1. **The definition's sentences on the gate.** #2041's own pull request
   removed what it made dead, and each sentence that stays has an input
   (G4). Step 4's sentence on the broad run's row restates what step 5
   gives under each bullet; round 1 of #2041 wrote it so that the row adds
   no reason under either, and it stays.
2. **Step 4's reads of meaning.** Which open row of `gaps.md` may stand,
   what closed a row, whether a correction row and a part of the frame
   agree, the drawing `user-flow.md`, the route's rows against the diff and
   the fixes no round read are judgments the issue does not ask about. The
   read of a closed row is the one that found the reading's defect of
   shipped code (G2).
3. **Text the diff adds to a shipped document outside `## Rule changes` and
   `changelog.md`.** No ground of the reading came from such a read, and
   the diff's text is what each round reads
   (P14 of `frame/plan.md` *Alternatives considered*).
4. **The orchestrator's order after a repair of the records.**
   `skills/code-review/gate-to-pull-request.md` is unchanged: the issue
   asks for the inspector's definition, and H1 holds the arm's facts at the
   audited commit whatever ran before the spawn. A preflight before that
   spawn would refuse such a fault before an inspection is spent, and is
   another issue's to weigh.
5. **`skills/verify/scripts/gate_records.py`'s code.** A Status cell of
   another shape still decides nothing there, and A12 is the judgment of
   the same text.
6. **A behaviour case under `evals/behaviour/inspector/`.** The issue's
   *Done when* asks what the definition names, which a case that reads the
   file holds.
7. **The reading.** `docs/experiments/2026-12-19-what-the-inspector-caught-since-0600.md`
   and its directory are a dated measurement and stay as they stand.
8. **The version.** `routing.md` leaves it to the release's own pull
   request.

## User scenarios & acceptance *(mandatory)*

"The audit's cases" are the cases the inspector runs for a claim of step
3's sample or for a close step 4 reads. "A scratch clone" is a clone the
inspector made under its scratch directory and ran a case in. Each "Then"
is what `agents/inspector.md` states after the change, and each `withheld`
reason names what the rule *A verdict names what it rests on* asks.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| A1. A mutation claim whose cases hold nothing | Given a mutation claim of step 3's sample. Then the inspector re-runs it in a scratch clone at HEAD's code: it breaks the unit as the claim names the break, runs the cases the claim names, and restores the unit. Where every named case passes under the break, the claim does not hold and is a `withheld` reason naming the claim, the break and the cases. The tree under audit is not changed | a case of H4's file that reads step 3 or the rule that holds the sentence, shown red with the sentence deleted |
| A2. A fix after the last round that no case holds | Given a close step 4 reads, or a commit no round read. Then the first judged clause of `skills/implement/orchestration.md` *A small change* is read against the fix's diff, as the step states at the commit read | the cases of `tests/behaviour/test_the_inspector_inspects.py` on step 4's read of a close, unchanged |
| A3. A case that passes at the base | Given a `seen red` claim. Then the rule *A `seen red` is re-run against the code before the change* holds, as it reads at the commit read | the cases of `tests/text/test_a_green_run_at_unchanged_code_is_taken_once.py` on that rule, unchanged; `evals/behaviour/inspector/rule-inspector-false-red/` |
| A4. A phase's case that acts before its state | Given a case the diff adds or changes, which the inspector runs for a claim of step 3's sample and which drives a window or a process it does not own. Then the inspector opens `skills/code-review/when-a-case-acts.md` and reads the case as that file states. A case found acting before its state is a `withheld` reason naming the case, the line of its act or read, and the claim that does not hold for it. A case the diff neither adds nor changes is not read this way, and neither is a case the audit does not run | a case of H4's file that reads step 3, shown red with the sentence deleted; the rewritten case of *Scope* item 6 on the file's opening |
| A5. A fix's case that acts before its state | Given a fix after the last round that adds or changes such a case. Then step 4 reads it as it states at the commit read | the case of `tests/text/test_a_moved_rule_leaves_its_definition.py` on each reader of a window case, unchanged |
| A6. A case that writes into the tree | Given a scratch clone. When the audit's runs there have ended and the inspector has restored its own edits. Then it reads `git -C <clone> status --porcelain` against the same listing taken before the first run. A path the listing gained, written by a case the diff adds or changes, is a `withheld` reason naming the case and the path. A path a case the diff neither adds nor changes wrote is named in the read's row and gives no reason. A path git ignores is not listed and not read | a case of H4's file, shown red with the sentence deleted |
| A7. A shipped sentence that still states what the change removed | Given a `## Removes` row or a removal the changelog names. Then "nothing of it stands" has one reading: the unit, sentence or case the row names is gone, and no sentence of a file the tree holds outside the work items' records still states the rule or the behaviour the row removes. The inspector searches the tree for the words of that rule or behaviour, a sample under contract rules 12 and 19. A sentence that still states it is a `withheld` reason naming its coordinate and the row | a case of H4's file that reads step 3, shown red with the clause deleted |
| A8. A rule change that says what the code does not do | Given an `add` or a `change` operation of `## Rule changes`. Then the inspector reads its `to` for whether it says what the code at HEAD does, and a `to` the code contradicts is a `withheld` reason naming the operation and the code's coordinate. Whether the `to` stands in its document is A9's | a case of H4's file that reads step 4, shown red with the sentence deleted |
| A9. The arm reads the records, and the inspector compares none of its facts | Given a run of the inspector that writes a verdict block, a first run or a run after an earlier block. Then it runs the command of H1 once. Where the command exits 0 and names the work item's directory as read, the inspector compares by reading none of the facts G5 lists: whether the memo and the `## Phases` table read, whether a phase's record and its Status cell agree, and whether an operation stands in its document | a case of H4's file that reads the definition for the command of H1 and for the sentence that gives those facts to it |
| A10. The arm refuses | When the command of H1 exits with a code other than 0. Then each line it prints is a `withheld` reason, quoted, and the audit goes on to its other reads, so one verdict names what the arm and the audit found | the same case |
| A11. The arm read nothing of this work item | When the command exits 0 and names the work item's directory on no line, as where it judged no work item. Then no fact was read for this work item, and the inspector reads the facts of A9 itself, against the tree, as an outgoing record is read. No reason is given for the command's silence | the same case |
| A12. A Status cell the arm decides nothing on | Given `routing.md` whose `Implementation` row reads `crafter`, and a phase of `frame/plan.md` whose Status cell names a commit in a shape other than the commit alone, while no `trail/phases/phase-N.md` stands. Then the phase is a `withheld` reason naming it. A cell that is a commit alone is the arm's to refuse, and the definition states no read of it | the rewritten case of *Scope* item 6 on a declared `crafter`; the case of `tests/skills/test_gate_records.py` on the record `402765c4`, unchanged |
| A13. The supporting file names its readers | Then `skills/code-review/when-a-case-acts.md` opens as H3 states, and says what a case found acting before its state gives the inspector at each of its two places | the rewritten case of *Scope* item 6 |
| A14. The body gives the definition's size | Given the work item's records at the phase's close. Then the pull request body `agentic pr-body` composes holds, above its first `<details>`, the sentence of H5 | the run `frame/plan.md` *Phases* names for the issue's second *Done when* item |
| A15. An older build, two runs at once, an interruption | An inspector of an earlier release reads as its own definition states, and an orchestrator of an earlier release spawns this inspector with the same prompt: the command of H1 ships with the inspector's own plugin. The command and the listing of A6 write nothing, so two runs do not meet and a stopped run leaves nothing of them. A record written under an earlier release is read in the forms the arm already reads | `frame/plan.md` *Operational impact* states it; no case |

## User flow

The work changes no flow a user follows: it changes what the inspector reads
inside a run, and a person types nothing new.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The inspector runs `python3 skills/verify/scripts/gate_records.py --base <base> --root <root>`, `<base>` being the commit *Job* resolves and `<root>` the clone, with the script's path from the plugin's root as the definition's other script paths are. The command stands in step 4 of *Order of work*, and the rule *The inspection covers HEAD, and a re-run audits what came after* has a run after an earlier verdict block take it as step 4 does. An exit of 0 with a line that names the work item's directory as read gives no reason. An exit of 0 with no such line means nothing was read for the work item (A11). Any other exit makes each printed line a `withheld` reason, quoted as printed | the orchestrator, which repairs a quoted refusal as `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* states for the arm's refusals; `tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py`, which reads the command's form; the two policy documents of `## Rule changes` |
| H2 | The numbers and the bold leads of the steps of *Order of work*, and the bold leads of the paragraphs of *Rules* that stand at the commit read, stay as they read. A read this work adds stands inside a step or a rule, or as a new paragraph of *Rules*, and renumbers nothing | each file G9 lists |
| H3 | `skills/code-review/when-a-case-acts.md` opens by naming the proofer at step 4 of `agents/proofer.md` *Order of work* and the inspector at step 3 and step 4 of `agents/inspector.md` *Order of work*. Step 3 of the definition names the file by its path and the condition of A4, and step 4 keeps its sentence | the proofer and the inspector, at the step that opens the file; the cases of `tests/text/test_a_moved_rule_leaves_its_definition.py` on the file |
| H4 | The cases that hold the inspector's run of the arm stand in `tests/behaviour/test_the_inspector_inspects.py`, the file the check line of the first operation of `## Rule changes` names | `bin/agentic rules --check`; the settle |
| H5 | `changelog.md` states, in one sentence of its entry, the words and the bytes of `agents/inspector.md` before the change and after it, each as `wc -w -c` prints them: before from `git show <base>:agents/inspector.md`, `<base>` being the commit the branch was cut from (G12 holds that count), and after from the file at the commit that writes the fragment. A later commit of the branch that changes the definition takes the count again and rewrites the sentence in place | `agentic pr-body`, which copies the fragment whole above the fold; the person who reads the pull request body; the inspector, which reads `changelog.md` against HEAD |

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: What the gate runs
  from: Whether an open row may stand through the inspection, whether a closed
    row's second cell shows what closed it, and whether a correction row and a
    part of the frame agree are judgments of meaning, and stay the inspector's.
    check: tests/skills/test_gate_records.py
  to: Whether an open row may stand through the inspection, whether a closed
    row's second cell shows what closed it, and whether a correction row and a
    part of the frame agree are judgments of meaning, and stay the inspector's.
    The inspector also runs the arm itself, at the commit it audits
    (`agents/inspector.md` *Order of work*, step 4): a repair of the records
    made after the gate's run reaches the inspector with no gate before it, and
    the arm's exit code answers there what the inspector would otherwise derive
    by reading.
    check: tests/skills/test_gate_records.py tests/behaviour/test_the_inspector_inspects.py
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: | `skills/verify/scripts/gate_records.py`, as an arm of `agentic gate` | the preflight and the broad run |
  to: | `skills/verify/scripts/gate_records.py`, as an arm of `agentic gate` and as the inspector's own run of it | the preflight and the broad run; the inspector's audit, at step 4 of `agents/inspector.md` *Order of work* |

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| Of the sentence that opens "Where `routing.md`'s `Implementation` row reads `crafter`, every phase of `frame/plan.md` whose Status cell holds a commit has its `trail/phases/phase-N.md`", the read of a phase whose Status cell is a commit alone | `agents/inspector.md` *Order of work*, step 4 | `skills/verify/scripts/gate_records.py`, which the gate runs and the inspector runs again (H1). The sentence keeps the cell the arm decides nothing on (A12). What the sentence caught in the reading is one ground, the record `402765c4`, and that ground is of the part that stays (G6) |

No test is removed, moved or narrowed: the two cases *Scope* item 6
rewrites follow the sentences they pin, and each keeps the behaviour it
held.

The work adds reads, and the contribution guide asks what goes in return.
Beside the row above, the inspector's reading of the arm's other facts
goes, which no sentence of the definition stated (G5): the reading counts
the grounds found that way, `bff8bbe4`, `dd24fcfd`, `11e1c187` and
`642b134d`, and G9 of
`agentory/threads/1797694830-preflight-refuses-record-faults/frame/design.md`
shows the arm refusing each. No more can go. Each sentence on the gate has
an input that still reaches it (G4), and the reads of meaning are judgments
that design leaves with the inspector and the issue does not ask about
(*Scope*, *Out* item 2).

Framed 2026-12-20 by framer, before the build.
