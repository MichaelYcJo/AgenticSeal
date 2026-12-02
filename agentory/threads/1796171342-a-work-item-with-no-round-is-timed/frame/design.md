# Design: a work item with no review round is timed like one with rounds (#1710)

## Grounding

The tree as read at `25c8efa25`. The branch's head at framing, `c41ab6cec`, adds only `routing.md` under the work item's directory (`git diff --stat 25c8efa25 c41ab6cec`, executed).

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A fact has one source and every other place links to it, and a change removes in the same commit what stood on the old fact, a comment among it. So the moment stands once, in the owner of *Scope* item 1, the texts that time an act by it cite it (*Scope* items 2 to 5), and the test comments that state the old moment are rewritten too (*Scope* item 5). |
| `skills/writing-style/SKILL.md` *에이전트와 검사가 읽는 글은 한 가지로만 읽히게 쓴다* | One thing is called by one term, and one value stands in one place. So the texts that only describe when the broad run comes use one phrase (`frame/plan.md` *Alternatives considered* A7), and none restates the owner's two conditions. |
| `skills/agent-contract/SKILL.md` rules 12 and 19 | The fix is owed to every instance of the class, and the other statements of the old fact are found at least with `git grep`, which makes a sample. So the frame enumerates the class by the search of G5 and the probe of G6 and names what each found (*Scope* item 5, `frame/keep-1.txt`). |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | A work item whose subject is the code states the rules it changes in `## Rule changes`, for the settle. This work's subject is the plugin's skills and texts, so the two sentences of the policy root go there (*Scope* item 6). |
| `docs/running/the-review-and-parity-arms.md` *The declaration, and where the check went* | `straight to the PR` owes the broad run's `trail/gate.md` and the inspector's `inspection.md`, and turns off the reviewer alone. So a work item with no round takes the drain, the preflight, the broad run, `agentic pr-body`, the inspector and the opening of the pull request, and each text that times one of them is in the class. |
| `skills/verify/SKILL.md` *An absence claim is only as good as the search behind it* | The absence the issue's second *Done when* line promises is held by one search with a keep file, written before the build (`frame/plan.md` *Phases*, `frame/keep-1.txt`). |

Each row below is a fact a *Scope* edge, a decision or the phase's order stands on.

| # | Fact | Label, and what gave it |
|---|---|---|
| G1 | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2, already places the orchestrator's runs on the real path for both cases: "Once the last round leaves no finding open, or once `pr.md` is committed where `routing.md` answers `Review` with `straight to the PR` and no round runs". The same step then orders `agentic gate --preflight`, `agentic gate --record`, `agentic pr-body`, the inspector and the pull request. Two cases of `tests/text/test_the_rules_have_one_owner.py` hold that sentence's order, `test_the_orchestrator_takes_its_runs_on_the_real_path_after_the_rounds_and_before_the_broad_run` and `test_the_order_places_the_runs_on_the_real_path_where_no_round_runs`. | read: the section and the two cases |
| G2 | #1702's design *Scope* item 39 wrote the sentence of G1 and left "the sentences that name the moment of the preflight and of the drain by the last round alone" as they read. | read: `agentory/threads/1796021870-a-frame-states-the-plan/frame/design.md` *Scope* |
| G3 | `pr.md` is written for every work item that has a directory, whatever its `Review` row. `skills/code-review/scripts/pr_body.py#read_own` refuses where `pr.md` is absent and reads no routing row first, and `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* says "Where no round runs, the orchestrator writes it before the broad run". So "once `pr.md` is committed" is a moment a work item with no round reaches, and it comes before the broad run and its figures in both routes. | read: both files |
| G4 | `skills/code-review/gate-to-pull-request.md` opens by saying it is "opened at the step `skills/code-review/SKILL.md` names", and `skills/code-review/orchestration.md` says "The orchestrator reads both" halves of the review skill. So `skills/code-review/SKILL.md` owns the step that opens that file, in every route. | read: the opening paragraphs of the three files |
| G5 | The search of phase 1's *Verified by* cell in `frame/plan.md`, run without its `diff`, prints 57 lines. *Scope* items 2 to 5 rewrite 26 of them, and `frame/keep-1.txt` holds the other 31. Run with its `diff` against that file, it prints those 26 lines, each opening with `<`, and exits 1, so the search can fail. | executed: that `git grep`, piped to `LC_ALL=C sort`, from the top level at `c41ab6cec`, whose tree outside `agentory/` is `25c8efa25`'s |
| G6 | A search by line misses a wording that a line break splits. A probe over every tracked file outside `agentory/`, with the search's pattern taking any run of white space between words, found seven such instances. Two of them hold the class and no line of them is printed by G5's search: `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*, "the gate prints it after the last round", and the module docstring of `tests/text/test_the_chain_section_has_one_shape.py`, "the table comes after the last round". *Scope* item 5 names both. A third, in `skills/implement/bootstrap.md`, is also printed by G5's search on its other line. The other four are kept kinds of `frame/keep-1.txt`'s table below. | executed: `test_tmp_flat_search2.py` under the framer's scratch directory |
| G7 | A wider search of other spellings, "rounds have ended", "after a work item's last round" and the like, found one more instance of the class: `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, "before its broad run where its rounds have ended", on the merge of the base. *Scope* item 5 names it. The other lines it printed are kinds the keep table names. | executed: `git grep -n -i -P` with those spellings, from the top level |
| G8 | `bin/agentic --help` prints the gate's line as "the one broad run, taken once after the review rounds", and `bin/agentic gate --help` opens its description with "The one broad run, after the rounds settle". No case under `tests/` or `evals/` holds either string, nor any other wording *Scope* items 2 to 5 rewrite outside the test comments item 5 names. | executed: both commands from the worktree's top level, and `git grep -n` of the wordings over `tests` and `evals` |
| G9 | The `README.md` lines G5's search prints narrate the route through the review chain: the diagram's edge from the proofer to the broad gate, the paragraph that walks the framer, the crafter, the proofer and the fix pass in turn, and the paragraph under *The review chain*. `README.ko.md` holds the same three in Korean, which the search does not match. | read: both editions |
| G10 | `docs/running/the-broad-gate.md` states the moment twice, in the opening paragraph under *The broad gate* and in the first paragraph under *One act, one owner, and the owner is the orchestrator*. Two unsettled designs carry rule changes on that file, `1796098499-a-new-subject-lives-in-its-own-module` on *What the gate runs* and `1796125880-a-failure-only-under-load-is-not-new` on another sentence of *One act, one owner, and the owner is the orchestrator*; neither touches these two sentences. The index row of the file in `docs/README.md` names no `.ko.md` edition. | executed: `grep -l "file: docs/running/the-broad-gate.md" agentory/threads/*/frame/design.md`; read: both operations and the index |
| G11 | `tests/text/test_no_passage_is_pasted_into_a_second_file.py` names a pair of rule documents that share a run of 15 consecutive words, the `WINDOW` of `skills/settle/scripts/passages.py`, and counts a backticked `.md` path followed by its italic heading as one word. A citation of the owner in several files therefore shares no window, and a restated two-condition sentence in several files would. | read: the module docstring and `passages.py` |
| G12 | A work item routed `straight to the PR` takes the review chain where its diff reaches what its grounds did not name (`skills/implement/orchestration.md` *A route is raised when the work outgrows it, and never lowered* under *Under agentic*). Rounds then run, and the owner's first condition, not its second, gives the moment. | read: the section |

## Scope

1. **The owner of the moment is `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, step 2's sentence of G1 (`frame/plan.md` *Alternatives considered* A1).** Its heading is kept, since the texts of items 2 to 5 cite it. Whether the sentence also names the drain and the opening of `skills/code-review/gate-to-pull-request.md` at that moment is the build's (`frame/plan.md` *Alternatives considered* A16). Where the build rewords the sentence, the two cases of G1 move with it and keep holding the round case and the no-round case.
2. **`skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records* reads for a work item with no round.** The rows that move out after the rounds keep the moment the owner gives the round case. Where no round runs, every row moves out at the owner's no-round moment and before `agentic gate --preflight`, whatever its destination. The section cites the owner for the moment in place of a wording of its own. The paragraph opening **A row whose destination stands outside** keeps its round case and names when such a row moves out where no round runs. The paragraph opening **A row that first arises once no round is to follow**, and the `Doable within this pull request` row's clause on who reviews the fix, name the case where no round runs: the fix is the build's and no round is owed to read it unless the route is raised, as step 2 of the owner's section states.
3. **`skills/code-review/SKILL.md`, the sentence that names when the orchestrator opens `skills/code-review/gate-to-pull-request.md`, reads for a work item with no round.** Its subject is the orchestrator of any work item, not of a review run alone, and its moment is the owner's, cited (G4).
4. **`skills/verify/orchestration.md` *The broad gate* reads for a work item with no round.** The paragraph opening **It fires after the review rounds settle** and the paragraph that defines the phrase as a row keep their point, that the run comes after the edits and the moment is read from a record, and cite the owner for which record that is in each case. The label of the last row of the table in `skills/verify/SKILL.md` *Scope: cheap and often, broad and once*, which that paragraph quotes, changes in the same commit to A7's phrase, and the quote follows it.
5. **Every other text that times a step before the pull request by the rounds alone, where a work item with no round takes that step too, is rewritten in place.** A text that places an act of the orchestrator cites the owner, and a text that only describes when the broad run comes uses the phrase of `frame/plan.md` *Alternatives considered* A7. None restates the owner's two conditions. The list was made by G5, G6 and G7 and is a sample by contract rule 12; each of its lines G5 prints that the build leaves standing is in `frame/keep-1.txt`.
   - `skills/agent-contract/SKILL.md` rule 2, the sentence on the broad gate.
   - `agents/inspector.md`, the `description` in its front matter.
   - `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*: the paragraph opening **Where the work's risk is platform-specific**, on when a failing leg is repaired; the paragraph opening **A conflict with the base is integrated by merging the base** (G7); and, in the paragraph opening **The pull request body's first part**, the sentence on the broad run's figures, which come after `pr.md` is committed in both routes (G3).
   - `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: the broad run's "now that the rounds have settled", and the sentence on what the gate prints "after the last round" (G6).
   - `skills/config/SKILL.md`, the `Broad gate` row; `templates/setup/config.md` *Broad gate*, its opening sentence.
   - `skills/implement/bootstrap.md`, the two sentences on when the gate's refusal lands.
   - `skills/implement/scripts/agentic.py`, the gate's line in the table of subcommands, and `skills/verify/scripts/broad_gate.py`, the module docstring's opening two sentences and the parser's description. The two help texts are what a person reads (G8), and a case holds each new text (contract rule 14).
   - `CONTRIBUTING.md`, the paragraph opening **A contributor names a module** and the paragraph opening "The broad runs come once"; the comment in `bin/test` and the module docstring of `tests/run_tests.py` that say when the full suite runs.
   - The test comments that state the old moment: the comment above `GATE_TO_PR` in `tests/text/test_the_rules_have_one_owner.py`, the docstring of the case in `tests/behaviour/test_the_stamp_reaches_the_person_it_is_drawn_for.py` that reads `skills/code-review/gate-to-pull-request.md`, and the module docstring of `tests/text/test_the_chain_section_has_one_shape.py` (G6).
6. **The two sentences of `docs/running/the-broad-gate.md` (G10) are carried by `## Rule changes`.** The build edits no file of the policy root, so the search of phase 1 keeps both lines until the settle.
7. **Cases hold the rewritten sentences.** Each of the three texts the issue names, and the owner, are read in the tree by a text case that holds the no-round case and the citation of the owner. Each case is seen red against the text at `25c8efa25` (contract rule 15). The two help texts of item 5 are each held by a case. Which test files hold the cases is the build's (`frame/plan.md` *Alternatives considered* A17).
8. **Out of scope.**
   - `README.md` and `README.ko.md`. Their sentences narrate the route through the review chain beside the proofer and the fix pass (G9), so each times the broad run for that route alone, and a reader with no round takes no moment from them. `frame/plan.md` *Alternatives considered* holds the row.
   - `pr.md` timed by the first round: "commits `pr.md` before the first round" in `skills/commit-pr-convention/SKILL.md`, the `pr.md` row of `docs/layout/the-record-layout.md` *agentory/threads/<work-item-id>/*, the module docstring and the two refusal texts of `skills/code-review/scripts/pr_body.py`, and a comment of `evals/scripts/rule_cases.py`. The issue's class is the moment after the last round. `pr.md`'s own moment, once the build's last phase has closed, stands for both routes in step 2 of the owner's section and in `skills/implement/SKILL.md` *3. The SDD file set*, and `skills/code-review/orchestration.md` places it where no round runs (G3).
   - The qualifier "where the work runs through the review chain" on who writes `pr.md` and where `Closes` comes from, in `skills/implement/SKILL.md` *3. The SDD file set*, step 3 of the owner's section and `skills/commit-pr-convention/SKILL.md`. It says who writes a record, not when a step comes, and G3 shows the record is written in both routes. The framer's hand-back names it and the item above to the orchestrator as candidates for an issue of their own.
   - The lines `frame/keep-1.txt` holds, by the kinds of the table below.
   - `agentory/follow-up.md`: no row there waits on this work.

| Kind of kept line | Why it stays |
|---|---|
| A commit, a fix or a count after the last round record | Only a work item with rounds has such a commit, and the count is the one the records arm reads. Nothing a work item with no round takes is timed by it. |
| A sentence inside a step only a work item with rounds takes, or a clause that names a round only where one is owed | A round's own reading, a repair a round reads, or a requirement a no-round work item meets with no round owed. No moment of a no-round work item stands on it. |
| The owner's round case, beside its no-round case in one sentence | It is the owner's first condition (*Scope* item 1). A line the build writes that names the round case beside the no-round case in one sentence is of this kind, and the builder adds it to `frame/keep-1.txt`. |
| `README.md`'s narration of the route through the review chain | *Scope* item 8. |
| A test's docstring or comment that names what its case asserts of the round case, or a past work item's history | It describes a case or a past change, and times no step. |
| A line of the policy root that this design's `## Rule changes` rewrites at the settle | *Scope* item 6. |

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 no round | Given a work item whose `routing.md` answers `Review` with `straight to the PR`, when the build's last phase has closed and `pr.md` is committed, then the drain section, `skills/code-review/SKILL.md` and `skills/verify/orchestration.md` *The broad gate* each place their step at that moment by citing the owner, and the owner places the runs on the real path there and the preflight after them. | the text cases of *Scope* item 7, reading the files in the tree |
| S2 rounds | Given a work item through the review chain, when the last round record has no finding open, then each of the same texts places its step there, as before. | the same cases, and the two cases of G1, which stay green |
| S3 a raised route | Given a work item routed `straight to the PR` whose route is raised after `pr.md` is committed (G12), when rounds then run, then the owner's round case gives the moment, because its no-round case holds only where no round runs. | read by the round against the owner's sentence |
| S4 the class | No text the plugin ships outside `agentory/` times a step before the pull request by the rounds alone, where a work item with no round takes that step too. | the search of phase 1 against `frame/keep-1.txt`, and the instances G6 and G7 found, read at the phase's close |
| S5 the help texts | `agentic --help` and `agentic gate --help` print a gate line and a description that name no round as the moment alone. | a case for each, and both commands run from the top level |
| S6 a work item in flight | A work item running when this work merges reads the new texts at its next step. No record's form and no check changes, so nothing refuses its records. | read: the diff changes no form and no check |

Concurrent runs and an interrupted run need no scenario: the work changes text that sessions read and writes nothing a run keeps.

## Data & interfaces

This work has no handover. It changes no format, field, grammar, default or interface. The texts it rewrites cite a heading that stands and that *Scope* item 1 keeps.

## Rule changes

- change
  file: docs/running/the-broad-gate.md
  section: The broad gate
  from: The full suite, the repository-wide lint and the typecheck are a **single act**, taken after the review rounds settle and before the pull request opens.
  to: The full suite, the repository-wide lint and the typecheck are a **single act**, taken once the build and any review rounds have ended, at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it, and before the pull request opens.
- change
  file: docs/running/the-broad-gate.md
  section: One act, one owner, and the owner is the orchestrator
  from: The orchestrator runs `agentic gate --base <base> --record <item>` once the rounds settle, with nothing else running, commits the record, and then spawns the inspector, which reads that record and runs nothing broad.
  to: The orchestrator runs `agentic gate --base <base> --record <item>` at the place `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives it, with nothing else running, commits the record, and then spawns the inspector, which reads that record and runs nothing broad.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The drain's own wording of its moment, the last round record alone | `skills/implement/orchestration.md` *Orchestrator: drain the rows before the broad run, and keep the records* | The owner, cited (*Scope* items 1 and 2). |
| The opening step's own wording of its moment, and its subject "a session orchestrating a review run" | `skills/code-review/SKILL.md`, the paragraph under its title | The owner, cited (*Scope* item 3). |
| The definition of "After the rounds settle" as the last round record alone | `skills/verify/orchestration.md` *The broad gate*, and the label it quotes in `skills/verify/SKILL.md` *Scope: cheap and often, broad and once* | The owner names the record for each case, and A7's phrase replaces the label (*Scope* item 4). |
| "After the review rounds settle" and its other spellings as the broad run's moment | each text *Scope* item 5 lists | A7's phrase, or a citation of the owner. |

This work adds no mechanism: no check, hook, mark or rule grammar. A script that refused round-only wording was weighed and rejected in `frame/plan.md` *Alternatives considered*.

Framed 2026-12-02 by framer, before the build.
