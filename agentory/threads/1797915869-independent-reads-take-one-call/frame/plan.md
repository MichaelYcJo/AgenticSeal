# Implementation Plan: an agent's reads that wait on nothing take one call

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| A generic command, `agentic reads`, whose reads are its arguments, typed from the step's text | An agent mistypes one path of a long line. The output names that path as not read (S4) and the agent sees it in the same call | chosen: the step's text stays the one statement of what the step reads, and the command holds no list that a later change to a definition leaves behind. The same command serves any step of any repository's own texts |
| The command in a module of its own, `skills/implement/scripts/step_reads.py`, beside `agentic section` kept as it is | Two commands read sections. A change to what a heading is reaches one and not the other | chosen: printing several files, directories and sections against a base is a subject `section_read.py` does not answer for, and its bare-path form already means a listing. The new module finds a section through that module's units, so the two cannot differ on a heading. The premise that keeps `agentic section` is in `frame/design.md` `## Removes`, checked against contract rule 24 and its cases |
| The command is named in four step texts: steps 5 and 6 of `agents/proofer.md`, step 1 of `skills/implement/framing.md` and step 4 of `agents/framer.md` | A step outside the four keeps making its reads one call at a time | chosen: these are the steps where `frame/grounding.md` *Facts* M3 shows two such calls or more for each agent, at 160 k to 203 k tokens a call. A text added elsewhere is paid on every call and saves under one call an agent |
| The text is changed, and no wait, retry or rerun is added | The model keeps to one read a call under the new text, and the figure does not move | chosen: of the three producers `frame/grounding.md` *Facts* P1 names, the step texts and the two-call form stand in the repository, and the frame changes them. The model's habit and the harness's inline bound stand outside it and are left |
| A heading that is not found prints the file whole in the same call (S5) | A large file is printed where the agent meant one section, and the output passes the inline bound | chosen: contract rule 24 has the agent read the file whole in that case, so the second call is owed either way, and its path line says why the file is whole |
| An absent path exits 1 with every other read printed (S4) | A step whose text names a path that is absent in the ordinary run, such as a first round's `trail/rounds`, sees exit 1 each time | chosen: the output is whole and names the path, so the agent acts on the text. A silent exit 0 would hide a mistyped path, which is the costlier mistake since the agent would go on without the record |
| The measure lands as `docs/experiments/2026-12-22-which-reads-wait-on-nothing.md` with its probe | The probe's sort of a read is a heuristic, and a reader takes its figures as exact | chosen: `docs/experiments/README.md` has a section for what a measurement did not establish, and the reading after the release needs figures by party and the method that gave them |
| How the path line and the lines that name a read as not found, not read or printed whole are spelt | A later change respells them | left to the build: no later phase, program or script matches them by spelling. Phase 2's texts say what the output names and quote none of it, and the agent reads them as text |
| The order in which a directory's files are printed | Two builds print one directory in two orders | left to the build: each file stands under its own path line, so no reader takes a file by its place |
| How the four texts word their command lines so that `tests/text/test_no_passage_is_pasted_into_a_second_file.py` counts no shared passage | The four lines open with the same words | left to the build: the check's own run on phase 2's tree decides, each line names other files, and no reader stands on the wording beyond H1 |
| Each further place of the tree, outside the policy root, that states what one of the four steps reads or how, which the sample searches of `frame/grounding.md` *The statements the four texts leave standing* did not print | A sentence elsewhere still tells the party to make the reads one by one | left to the build: the proofer and the inspector read what the build found and rewrote in `trail/phases/phase-2.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The command `agentic reads`, which prints several files, directories and sections in one call, each under its path. *Scope* items 1 and 2; H1 | `bin/test tests/skills/test_step_reads.py tests/skills/test_section_read.py tests/skills/test_agentic.py tests/behaviour/test_a_reference_root_is_read_and_never_taken.py tests/behaviour/test_a_document_that_names_a_script_says_how_to_reach_it.py -q`, with each other test file the phase changes or that reads a path it changes. The phase delivers no *Done when* item of the issue | |
| 2 | H1 | Four step texts of the proofer and the framer name the command with the reads each step already named, and the measure with its probe is kept under `docs/experiments/`. *Scope* items 3, 4 and 5 | `bin/test <files> -q` over each test file the phase changes or that reads a path it changes, and over `tests/text/test_no_passage_is_pasted_into_a_second_file.py` by name. *Done when* 1: the probe run from its place in the tree over the transcripts of the measure prints the totals of `frame/grounding.md` *Facts* M1; the build takes it, and the orchestrator posts the measure on the issue. *Done when* 2 is first applied by a later act, the reading of tool calls per model call and context summed for each agent by party over the first work items after the release that carries the command, which the repository owner takes with `agentic cost` on each transcript; before the merge, a case reads the paragraph *Scope* item 5 writes into `docs/running/the-agent-set.md` for that reading and for the document that holds the figures it is set against | |

## Overlap with the release

Read on 2026-12-22 with `gh issue view <N>` for each item, and with `git ls-tree -r --name-only <branch> -- agentory/threads` for each branch `git branch -a` listed. On that date #2117's branch held a committed frame, which was read for the files it names, and no other item's branch held one.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2111 | `agents/proofer.md` and `agents/framer.md`, and the frame's form that step 5 of `agents/proofer.md` has the proofer read | #2111 | It decides what the frame holds and what the proofer reads of it, and the command line of step 5 names those reads as they then stand. It changes text alone, so it is likelier to be cleared first, and this work takes the merge inside rounds it spends anyway |
| #2120 | `docs/running/the-agent-set.md`, in another section than *What a spawn costs*; and the fact its first pair settles, what an opened byte costs, which the paragraph of *Scope* item 5 stands on | #2120 | That paragraph cites the sentence #2120 leaves as the fact's home and states the cost in no words of its own |
| #2119 | The table of `skills/implement/scripts/agentic.py`, the entries of `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py` and the rows of `docs/running/what-a-script-gates.md` *The checks*, where each item adds a command | #2113 | Each adds its own row at the same places, and the case that holds the list of subcommands to the table's length reads both. #2119 held no branch on 2026-12-22, so it is built later and takes the merge where it writes its rows anyway |
| #2117 | `tests/text/test_a_later_round_resumes_its_agent.py`: #2117's frame removes and changes cases of it, and another case of it pins words of step 5 of `agents/proofer.md`, which this work's text keeps | #2117 | It is the smaller change and was framed first. Phase 2 then reads the file as #2117 leaves it, inside the merge it takes anyway |
| #2114 | Nothing in one file. Its hand-back list of the files and sections a crafter read is what a fresh crafter can print with `agentic reads` | #2113 | Its frame can name the command only once H1 stands on the release branch |

#2118, #2116, #2112 and #2107 were read and none meets this work: none changes a file of *Scope*, and the reading after the release uses `agentic cost` as a transcript's own reading, which #2118 leaves.

## Operational impact

- A new subcommand, `agentic reads`. It only reads the paths it is named and prints them. It gates nothing, so it has no failure direction, and it asks a person nothing.
- No new dependency, environment variable or migration. `agentic section` is unchanged, so a definition of an earlier release reads as before.
- The cases were not run on Windows by the build. The legs of the pull request's workflow run them there.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against #2113 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The orchestrator read the uncommitted frame that rides in the routing commit against the issue: `frame/grounding.md` *The measure of the issue's Asked 1* holds *Asked* 1 and was posted on the issue as *Done when* 1; *Scope* item 3 names the command only in the steps where the measure shows runs, as *Asked* 2 asks; *Out* keeps a read that depends on an earlier one as its own call, as *Asked* 3 asks; phase 2 names *Done when* 2 as a later act. Whether the command is built for a saving of at most 2.5 % is Q1 of `frame/questions.md`, a person's, whose default the run goes on. | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
