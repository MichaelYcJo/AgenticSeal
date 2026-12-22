# Review round 1: 1797916029-a-settle-turns-second-statements-into-citations

```aicd
target: e702bcd6e against release/next
```

This is the work item's first round, so no fact is carried from an earlier one. Every verdict below was reached at the target in a `git clone --no-local` of the branch, written `<clone>` in the commands. Stage 1 read issue #2112, `routing.md`, the diff from `23f3c6bc7`, and the code the new step cites: `skills/settle/scripts/rules.py#rule_files`, `skills/settle/scripts/rules.py#policy_documents`, `skills/settle/scripts/rules.py#main`, `skills/settle/scripts/fold_check.py#documents`, the policy index `docs/README.md`, and the rest of `skills/settle/SKILL.md` *The settling session's procedure*. Stage 2 read the frame, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`.

## Findings

### 1. Step 12 tells the owner that no copy of a fact outside the released work items' decisions was read, while step 8 reads each decision a promoted document adds

```aicd
severity: must
kind: unforeseen defect
location: `skills/settle/SKILL.md:328`, `skills/settle/SKILL.md:400-401`, `tests/text/test_settle_reads_before_it_removes.py:342-343`, `tests/text/test_settle_reads_before_it_removes.py:348-349`, `tests/text/test_settle_reads_before_it_removes.py:369`, `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/changelog.md:3`
evidence: executed `git grep -n -F -e "released work items decided" -e "none of them decided" -- .` in `<clone>` at e702bcd6e (10 lines); read `skills/settle/SKILL.md:229-231`, `skills/settle/SKILL.md:328-337`, `skills/settle/SKILL.md:396-403`
```

Why it matters: step 8 opens with "Read the facts the released work items decided" (`skills/settle/SKILL.md:328`). Its third sentence then lists the facts it reads, and that list includes "each decision a promoted document adds to a group" (`skills/settle/SKILL.md:333-334`). A promoted document is a file from a directory the person named, such as an architecture decision record. Step 4 has it join a group (`skills/settle/SKILL.md:229-231`), but no released work item decided what it states. Step 12 then has the pull request body say "the read started from the facts the released work items decided, so a copy of a fact none of them decided was not read" (`skills/settle/SKILL.md:400-401`). Step 8 does read the copies of a promoted document's decisions. So two sentences the change wrote into one shipped file say different things about what the read covered. The second sentence also tells the owner something false about the settle's pull request. This round found the disagreement in the code. The frame told the build to write both sentences: `frame/design.md` A1 and H1 give the narrow start, and A2 gives the list that holds promoted documents. Finding 2 is that frame defect, and the crafter's hand-back named the same difference.

The search printed the two sentences of `skills/settle/SKILL.md`, the two pins in `tests/text/test_settle_reads_before_it_removes.py`, the changelog's first entry, and the frame lines finding 2 names. The test's docstring at lines 342-343 says the same thing over a line break, which the search does not print. A search on these words is a sample under contract rules 12 and 19, because a sentence can state the fact in other words. The changelog sentence is corrected below even though the next one ("It reads for the facts that steps 4 and 5 of the procedure read") is accurate, because the release note keeps both.

```text
skills/settle/SKILL.md, step 8, replace
  8. Read the facts the released work items decided for a fact that more than one
     rule file states,
with
  8. Read the facts steps 4 and 5 read for a fact that more than one rule file
     states,
(the third sentence, "The facts are the decisions steps 4 and 5 read: ...", stays and lists them)

skills/settle/SKILL.md, step 12, replace
  The list says that the read started from the facts the released
  work items decided, so a copy of a fact none of them decided was not read.
with
  The list says that the read started from the facts steps 4 and 5 read,
  the released work items' decisions and those of each promoted document,
  so a copy of any other fact was not read.

tests/text/test_settle_reads_before_it_removes.py, test_step_8_turns_a_second_statement_into_a_citation:
  the docstring's "Step 8 reads the facts the released work items decided, starting from
  the decisions steps 4 and 5 read" becomes "Step 8 reads the facts steps 4 and 5 read";
  the pin "Read the facts the released work items decided for a fact that more "
  "than one rule file states" becomes "Read the facts steps 4 and 5 read for a fact "
  "that more than one rule file states".

tests/text/test_settle_reads_before_it_removes.py, test_the_pull_request_step_lists_what_step_8_found:
  the pin "a copy of a fact none of them decided was not read" becomes
  "the released work items' decisions and those of each promoted document, so a copy of "
  "any other fact was not read".

agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/changelog.md, line 3, replace
  It reads the facts the released work items decided for a fact that more than one rule file states,
with
  It reads the decisions of the settle's released work items and promoted documents for a fact that more than one rule file states,
```

Each new pin is seen red with the sentence it pins deleted, as contract rule 15 asks.

```aicd
verdict: fixed d2e7c166d
answer: step 8 now opens on the facts steps 4 and 5 read, and step 12's sentence is frame/design.md H1's as folded at d7fac8562; the pins and the docstring follow, and 86f4ef6cd rewrites the changelog entry. The paste-ready fix was applied as written except step 8's opening, whose second clause follows row A4 for finding 3. The `evidence:` command `git grep -n -F -e "released work items decided" -e "none of them decided" -- .`, run at 86f4ef6cd, prints nothing. `agentic mutate` over the two pinned sentences of this fix: red.
```

### 2. The frame's A1, H1 and `## Removes` say step 8 reads only the released work items' decisions, while its A2 has it read each decision a promoted document adds

```aicd
severity: should
kind: acted-on record
location: `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md:60`, `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md:82`, `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md:106`
evidence: executed `git grep -n -F -e "released work items decided" -e "none of them decided" -- .` in `<clone>` at e702bcd6e; read `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md:60-61`, `:82`, `:104-107`
```

Why it matters: two statements of one fact in `frame/design.md` disagree. A1 (line 60) says step 8 reads "the facts the released work items decided". H1 (line 82) has the pull request say that "a copy of a fact none of them decided was not read". The closing paragraph of `## Removes` (line 106) says "Step 8 reads only the facts released work items decided". A2 (line 61) lists "each decision a promoted document adds to a group" among the facts the step reads. The target's step 8 reads what A2 lists, so the target contradicts A1, H1 and `## Removes`. Those rows sit in the frame where the builder read them, and the build copied H1 word for word into step 12, which is finding 1. A fix pass, a later round and the inspector compare step 12 with H1 word for word (`skills/code-review/SKILL.md` *A handover and a fixed decision are compared word for word*). So until H1 changes, they would take the fix of finding 1 for a handover mismatch. `## Removes` is copied into the pull request body by `agentic pr-body`, so the owner would read the narrow claim there too. The `frame/plan.md` *Alternatives considered* row "Step 8 starts from the facts the released work items decided, as row A2 gives them" points to A2 for the list, so it says no less than A2 does, and it is left as it stands.

```text
frame/design.md A1, replace "read the facts the released work items decided for a fact stated in more than one file"
  with "read the facts steps 4 and 5 read, as A2 gives them, for a fact stated in more than one file".
frame/design.md H1, replace "The list says that the read started from the facts the released work items decided,
  so a copy of a fact none of them decided was not read."
  with "The list says that the read started from the facts steps 4 and 5 read, the released work items'
  decisions and those of each promoted document, so a copy of any other fact was not read."
frame/design.md ## Removes, replace "Step 8 reads only the facts released work items decided"
  with "Step 8 reads only the facts steps 4 and 5 read".
```

```aicd
verdict: fixed d7fac8562
answer: the framer's fold rewrote A1, H1, `## Removes` and the statements beside them to start the read from steps 4 and 5. The `evidence:` command, run at 86f4ef6cd, prints nothing.
```

### 3. Step 8 lets a fact's home be a file that does not state the fact, and says nothing about writing the fact there before every statement becomes a citation of it

```aicd
severity: should
kind: frame gap
location: `skills/settle/SKILL.md:328-330`, `skills/settle/SKILL.md:339-341`, `skills/settle/SKILL.md:347-357`
evidence: read `skills/settle/SKILL.md:328-357`; executed `git show 7b0d1b092 -- skills/settle/SKILL.md` in `<clone>`
```

Why it matters: the home test of step 8 (`skills/settle/SKILL.md:347-354`) picks a file by who opens it. The file the acting party opens, or the document the policy index names for the question, need not be one of the files the search printed. For a fact stated only under `skills/`, the index's document is a file under `docs/`, which `docs/README.md` indexes, and that file may hold no statement of the fact. Commit `7b0d1b092` widened the opening from "keep each such fact in one of those files, its home" to "keep each such fact in one file, its home", so that the index's document can be the home. Lines 339-341 then turn each printed line into a citation "where it states the fact and stands in a rule file other than the home". Where the home states nothing, every printed line stands in a file other than the home, so every statement becomes a citation. Each citation then points to a file that does not state the fact. Step 8 writes the home only where two statements disagree (lines 354-357). A settling session that follows the step as written leaves the fact stated nowhere, and step 9's `check:` targets do not catch a citation of a section that does not state the fact. The frame's A3 and A4 hold the same two halves as the build, so neither the frame nor the build decides this case. The reader that breaks is the settling session, and the owner who reviews its pull request receives a policy that lost the fact.

```text
The choice the frame leaves open: where step 8's home test picks a file that states none of the
fact's statements, does the settle (a) write the fact into the home first, in the words of which
statement (the one the code bears out, as A5 decides between two), and then turn every statement
into a citation of it; or (b) keep the home among the files the search printed, using the acting
party's file and the index only to choose among them, so that a fact no printed file is the home for
takes the default of step 7? Either answer also fixes what step 12's list names as the home in that case.
```

```aicd
verdict: fixed d2e7c166d
answer: the fold took choice (b). Step 8 chooses the home only among the rule files whose printed lines state the fact and writes no statement into any other; a citation names the heading the home's statement stands under (rows A3 and A4). Of what the replaced home test handled, kept and now restricted to those files: the acting party's file, the shared form for two parties, the index's document, the default of step 7; kept unchanged: two disagreeing statements and no question to the person. Dropped: a home in a file that states none of the fact. New pins for the candidate set and the heading were each seen red under `agentic mutate`. 86f4ef6cd moves the changelog with it, and d2e7c166d also has `docs/checks/the-fold.md` give the purpose of the later step's writes, as the second row of `## Rule changes` states.
location: `skills/settle/SKILL.md`, `tests/text/test_settle_reads_before_it_removes.py`, `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/changelog.md`, `docs/checks/the-fold.md`
```

## Confirmations

What matched: whether what worked before still works. The renumbered steps are cited correctly everywhere. Step 5 names step 12 (`skills/settle/SKILL.md:264`), step 9 names step 11 (`:369`), and the new step names steps 7, 11 and 12 as the renumbered procedure numbers them. `git grep -n -i -E "step (6|7|8|9|10|11|12)([^0-9]|$)"` over every file that cites the settle's skill printed no other citation of a renumbered settle step. The case in `tests/text/test_a_correction_the_person_gives_is_kept_in_the_repository.py:285` reads `step(12)`. The modules that read the edited documents pass at the target (row 1 of `## Probes`). No test pinned the release checklist's removed sentences or the old sentence of `docs/checks/the-fold.md`: `git grep -n -F` on each of their phrases printed no line under `tests/`.

What matched: whether the change does what the issue asks, apart from findings 1 and 3 and the narrowing that Q1 leaves to the person. Step 8 of `skills/settle/SKILL.md` *The settling session's procedure* (`:328-363`) holds the read, the home and the citation, which is *Done when* 2. Step 12 (`:396-403`) has the pull request list each fact with its home and its citations, which is the text *Done when* 1 asks of the next settle. The step's definition of a rule file matches what `agentic rules --check` reads: `rules.py#main` runs `check`, which reads `rules.py#rule_files`, the patterns `RULE_FILES` and the documents `fold_check.py#documents` lists, so both files the issue's examples name are rule files.

What matched: whether the tests protect the change. The diff changes prose and one text case. It wires in no call, and it removes, moves or narrows no behaviour a case held, so it touches no seam that the row of `skills/verify/SKILL.md` *The narrow command still has to be able to fail* names, and no break was owed. The two new cases pin the sentences of steps 8 and 12 that A1, A2 and A6 state. The phase record's `agentic red --from fde7b0622` run and its mutation runs are claims this round read and accepts: each pinned sentence is new text that `fde7b0622` does not hold.

The hand-back labels the suite `unverified` and names the broad run as its answerer (`gaps.md` row 2), which is an honest label.

## Nits

| What differs | Location |
|---|---|
| The second row of `## Rule changes` says the later step writes other rule files "to turn a second statement into a citation", and `docs/checks/the-fold.md:79` says only that it "writes other rule files too", without the purpose | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md` *Rule changes* |
| `## Removes` says why the builder's search and the paste check both stay, and gives the builder's search's catch record as still to come. It does not say what the paste check has caught against what it costs, which `CONTRIBUTING.md` *What a change to a gate must carry* asks of a pull request that adds a rule, and `agentic pr-body` copies the section into the body | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/design.md` *Removes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a settle may start its read from the decisions of its released work items and promoted documents, where the issue's *Asked* 1 says a settle reads the policy root for facts stated in more than one file. The build stands on Q1's default | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/frame/questions.md` Q1 | the owner, through the orchestrator |
| Whether the next settle's pull request lists each fact it found stated twice, its home and its citations, which is the issue's *Done when* 1 | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/gaps.md` row 1 | a later act: the settling session of the first settle after the release that carries this work |
| The full suite, the repository-wide lint and the typecheck | `agentory/threads/1797916029-a-settle-turns-second-statements-into-citations/gaps.md` row 2 | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `bin/test tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py tests/behaviour/test_docs_line_wrap.py tests/behaviour/test_the_contributor_has_a_procedure.py tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py tests/text/test_the_direct_answer_owes_the_inspectors_record.py tests/text/test_the_release_tail_does_not_end_at_the_tag.py tests/text/test_a_release_milestone_names_the_release.py tests/behaviour/test_whether_a_line_is_live_is_asked_by_what_the_line_does.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py -q -p no:randomly` in `<clone>` at e702bcd6e | exit 0, 231 passed, 28 skipped: the modules that read the release checklist, `docs/checks/the-fold.md` and the settle's skill, outside the build's own cases |
| `git grep -n -F -e "released work items decided" -e "none of them decided" -- .` in `<clone>` | 10 lines: `skills/settle/SKILL.md:328` and `:401`, the two pins of `tests/text/test_settle_reads_before_it_removes.py`, `changelog.md:3`, `frame/design.md:60`, `:82` and `:106`, `frame/plan.md:7`, `frame/questions.md:18` |
