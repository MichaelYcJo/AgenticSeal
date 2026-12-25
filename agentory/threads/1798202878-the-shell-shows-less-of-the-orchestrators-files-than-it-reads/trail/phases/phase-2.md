# Phase 2: 1798202878-the-shell-shows-less-of-the-orchestrators-files-than-it-reads

## What this phase found

### The comparison of H2

The program of `frame/design.md` H2, run over `17474b956` with old `skills/code-review/orchestration.md` and new `orchestration.md`, `the-rounds.md` and `dispatch-and-opening.md` of `skills/code-review/`, printed these lines. The text moved by a program that cuts at headings and at the paragraph **An orchestrator whose context has compacted**.

```
left 1: It holds the procedure for running a review run: spawning each phase's crafter, obtaining a fix pass, ending the rounds, saying when the pull request opens, and verifying the proofer's report.
left 1: The orchestrator reads both.
left 1: Under `agentic`, a route of this file that ends at a person, or at a row of § that a person answers, is taken on the row's default, and the run goes on.
left 1: Each report to the person that this file names, a finding relayed among them, is worded as § states.
left 1: No round follows, so the fix is the orchestrator's (the paragraph opening Two commits after the build are the orchestrator's).
left 1: | The record | the orchestrator appends a close block to every open finding, its `verdict:` reading `deferred the frame` and its `answer:` naming the regression that sent the work item back, and every such block waits uncommitted for the commit before the redesign's `crafter` spawn, the next point (the paragraph opening The orchestrator commits its records at the points) |
left 1: Where source changed, it starts the round again on the new HEAD, as the paragraph opening A verifying round and an inspection after the work item's first each resume one agent gives for a round of its kind, whose `target:` line names that commit.
came 1: It holds the part of running a review run that spawns each phase's crafter and obtains a fix pass.
came 1: Its other parts each have a file, opened at the step named here: how the rounds end, how a regression is routed and how the proofer's report is verified in §, opened before round 1 is spawned; when the pull request opens and the dispatch of the repository's CI in §, opened when the build's last phase closes.
came 1: "The check" in this file means `skills/code-review/scripts/chain_check.py`.
came 1: Which parts of it the orchestrator opens, and at which step, the table in the opening of that file says.
came 1: Under `agentic`, a route of this file, of § or of § that ends at a person, or at a row of § that a person answers, is taken on the row's default, and the run goes on.
came 1: Each report to the person that this file, § or § names, a finding relayed among them, is worded as § states.
came 1: # code-review, the rounds
came 1: The orchestrator opens this file before round 1 is spawned.
came 1: It holds how the rounds end with a verifying round, how a regression is routed, and what the orchestrator verifies in the proofer's report before it acts on it.
came 1: No round follows, so the fix is the orchestrator's (the paragraph opening Two commits after the build are the orchestrator's of §).
came 1: | The record | the orchestrator appends a close block to every open finding, its `verdict:` reading `deferred the frame` and its `answer:` naming the regression that sent the work item back, and every such block waits uncommitted for the commit before the redesign's `crafter` spawn, the next point (the paragraph opening The orchestrator commits its records at the points of §) |
came 1: Where source changed, it starts the round again on the new HEAD, as the paragraph opening A verifying round and an inspection after the work item's first each resume one agent of § gives for a round of its kind, whose `target:` line names that commit.
came 1: # code-review, the dispatch and the opening
came 1: The orchestrator opens this file when the build's last phase closes.
came 1: It holds when the pull request opens, what a commit after the broad run owes, and the dispatch of the repository's CI with what it gates.
came 1: Where this file says that the check refuses or judges, it means `skills/code-review/scripts/chain_check.py`.
```

Each line is accounted for here:

- J8: the sentences "Under `agentic`, a route of this file" and "Each report to the person", in `left` and in `came`.
- J9: the `left` lines "It holds the procedure" and "The orchestrator reads both", with the `came` lines "It holds the part", "Its other parts" and "Which parts of it".
- J10: the `left` lines "No round follows" and "Where source changed", with the `came` lines that replace them. J10's two citations of *Orchestrator: a phase is a fresh crafter, and a fix pass resumes the implementer* print nothing, since the program leaves citations out.
- J11: the row *The record*, in `left` and in `came`.
- Titles and openings: the `came` lines of the two new titles and of the sentences under each.
- The two sentences on "the check", which no joint gives: the second departure below.

J29's sentences stand in `skills/implement/orchestration.md`, which this comparison does not read.

### Departures from the frame

- **J9's pointer is worded apart from J3's.** J3's sentence, repeated in the second orchestration file, was a run `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counts as a copy. The list of parts is worded apart from the first file's for the same check.
- **"The check" is defined in two openings.** The sentence that defines it moved to `the-rounds.md` with its section. `orchestration.md` still says "the check holds nothing open on it", and `dispatch-and-opening.md` still says "The check refuses at a ready pull request", where the word could read as the check `Test runner` names. Each opening now says what the word means: `"The check" in this file means` the chain check in `orchestration.md`, and `Where this file says that the check refuses or judges` in `dispatch-and-opening.md`, whose paragraph on a commit after the broad run also says "the check" of the one `Test runner` names.
- **One citation in `the-rounds.md` gives the path alone.** The paragraph on the default close of a `should` cited **The orchestrator commits its records at the points** with its section's name, which `orchestration.md` cites in the same words. The paste check counted the pair as a copy, so the citation in `the-rounds.md` ends at `skills/implement/orchestration.md`, as J11's does.
- **J9 points at a table that phase 4 writes**, as J3 did in phase 1. The sentence of `skills/code-review/orchestration.md` on `skills/code-review/SKILL.md` is false until phase 4's commit.
- **One assertion of a test changed beyond a path.** `test_a_route_that_ends_at_a_person_is_taken_on_its_default_under_agentic` in `tests/behaviour/test_waiver_decided_at_start.py` pins the lead J8 rewrote.

### Choices taken from `left to the build`

- **The wording of the openings and of J29's sentences** (row "The wording of the new files' openings"). Step 2 of the order gains one sentence for each of the three files, and keeps "The proofer's rounds follow the build's last phase.", which `tests/text/test_ci_is_dispatched_before_the_inspector.py` reads.
- **The conditions of the two new entries hold the path too.** Step 2 cites `the-rounds.md` and `dispatch-and-opening.md` for other reasons, so a case that reads the path anywhere in the step stayed green with the opening sentence's path removed (the survivor below). The `named by` words of the two entries in `tests/text/test_a_moved_rule_leaves_its_definition.py` are now the sentence with its path.
- **Which test holds each re-pointed path** (row "Which test holds each re-pointed path"). The suites of the row named the cases.

### What the next phase needs

- The table row of the AICD process's own steps in `README.md` and `README.ko.md` still links `skills/code-review/orchestration.md`, while the push and the dispatch now stand in `dispatch-and-opening.md`. R3 gives that row to phase 3.
- The list of files in `docs/layout/the-record-layout.md` does not hold the two new files yet. Phase 3 rewrites it whole.
- `skills/code-review/SKILL.md` still says the orchestrator reads that file with `orchestration.md`. R6 is phase 4's.
- The citations of the three sections that left are re-pointed in `skills/code-review/gate-to-pull-request.md`, which phase 3 cuts.

### Runs

The row's suites: `bin/test tests/text tests/behaviour tests/lib tests/skills/test_chain_check.py tests/skills/test_pr_body.py -q`. The `Fast checks` command ran over the tree and exited 0.

The new entries over the files as `e2089eee8` holds them. Two of the paths did not stand there, so this run shows no more than that the cases read the tree, and the breaks below are the proof:

```
agentic red --from e2089eee8 --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -q -p no:xdist -k cut_from" skills/code-review/orchestration.md skills/code-review/the-rounds.md skills/code-review/dispatch-and-opening.md skills/implement/orchestration.md skills/implement/SKILL.md
agentic red: red (exit 1 with the paths as e2089eee8 holds them, exit 0 at HEAD c9486e77f; 2 of 5 paths did not stand at e2089eee8, and 2 files of HEAD's were taken out; 0.7s)
```

In the breaks, `<cut>` stands for `"bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -x -q -p no:xdist -k cut_from"`. `<scratch>` is the phase's scratch directory, and `<newline>` a line break inside an argument.

In `the-rounds.md`, the opening's condition and two moved leads:

```
agentic mutate skills/code-review/the-rounds.md --replace "file before round 1 is spawned. It holds how" "file. It holds how" --replace "**A `should` is deferred unless its fix is small," "**A `should` waits," --replace "**An orchestrator whose context has compacted works from the round record," "**An orchestrator after a compaction works from the round record," --tests <cut> --out <scratch>/mutants-rounds
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (0.7s)
```

In `dispatch-and-opening.md`, the opening's condition and one moved lead:

```
agentic mutate skills/code-review/dispatch-and-opening.md --replace "file when the build's last phase closes." "file." --replace "**The newest dispatched run is waited on before the runs on the real" "**The newest run is waited on before the runs on the real" --tests <cut> --out <scratch>/mutants-dispatch
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```

In `skills/implement/orchestration.md`, the first run had one survivor, step 2's path of `the-rounds.md` at its opening sentence:

```
agentic mutate skills/implement/orchestration.md --replace "Before round 1 is spawned, the orchestrator opens" "The orchestrator opens" --replace "When the build's last phase closes, it<newline>   opens" "It also<newline>   opens" --replace "`skills/code-review/the-rounds.md`. When" "that file. When" --tests <cut> --out <scratch>/mutants-order
agentic mutate: 3 mutants, 2 red, 1 SURVIVED, 0 with no verdict (0.7s)
```

After the two entries held the path, the case `test_the_text_of_the_step_names_each_file_cut_from_an_orchestration_file` was red on each path removed from step 2 and from the opening of `skills/code-review/orchestration.md`:

```
agentic mutate skills/implement/orchestration.md --replace "`skills/code-review/the-rounds.md`. When" "that file. When" --replace "opens `skills/code-review/dispatch-and-opening.md`. At" "opens that file. At" --tests <cut> --out <scratch>/mutants-order-2
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
agentic mutate skills/code-review/orchestration.md --replace "`skills/code-review/the-rounds.md`, opened before round 1" "that file, opened before round 1" --replace "`skills/code-review/dispatch-and-opening.md`, opened when" "that file, opened when" --tests <cut> --out <scratch>/mutants-own-2
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.6s)
```

The opening's two conditions in `skills/code-review/orchestration.md`, and the two paths the bar of `skills/implement/SKILL.md` gained:

```
agentic mutate skills/code-review/orchestration.md --replace "opened before round 1 is spawned; when the" "opened; when the" --replace "opened when the build's last<newline>phase closes." "opened then." --tests <cut> --out <scratch>/mutants-own
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
agentic mutate skills/implement/SKILL.md --replace "`skills/code-review/the-rounds.md`," "that file," --replace "`skills/code-review/dispatch-and-opening.md` or" "that file or" --tests "bin/test tests/text/test_a_moved_rule_leaves_its_definition.py -x -q -p no:xdist -k crafter_takes_its_act" --out <scratch>/mutants-skill
agentic mutate: 2 mutants, 2 red, 0 SURVIVED, 0 with no verdict (0.5s)
```
