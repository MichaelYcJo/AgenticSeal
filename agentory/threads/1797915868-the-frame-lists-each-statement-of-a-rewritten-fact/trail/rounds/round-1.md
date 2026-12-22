# Review round 1: 1797915868-the-frame-lists-each-statement-of-a-rewritten-fact

```aicd
target: a58a71ce7 against release/next
```

This is the work item's first round, so no fact is carried from an earlier one. Every verdict below was reached at the target in a `git clone --no-local` of the branch, written `<clone>` where a command needs it. Stage 1 read issue #2111, `routing.md`, the diff against 23f3c6bc7 outside the work item's directory, and the files the diff cites or that read the design: `skills/implement/framing.md` whole around the changed checklist item, `skills/settle/rule-changes.md` *The no-change block*, `lib/frame_parts.py`, the section readers of `skills/code-review/scripts/pr_body.py` and `skills/code-review/scripts/chain_check.py`, `docs/layout/the-record-layout.md`, `skills/implement/decisions-after-the-frame.md` and `CONTRIBUTING.md` *What a change to a gate must carry*. Stage 2 read the frame, `gaps.md`, `changelog.md` and `trail/phases/phase-1.md`, and read each row of `frame/design.md` `## Statements of a rewritten fact` at the target.

## Findings

### 1. framing.md's rule on a search cell still names a changed line in a *Scope* item and puts the search's run in grounding.md, while the rewritten checklist item puts both in the new section

```aicd
severity: must
kind: unforeseen defect
location: `skills/implement/framing.md:133-140`, `templates/records/sdd-grounding.md:11`
evidence: executed `git grep -n -i -E 'account for each line|named by a \*Scope\* item|The run goes into|holds no copy of them|search cell' -- . ':!agentory/threads' ':!docs/experiments'` at a58a71ce7 (7 lines); read `skills/implement/framing.md:129-140`, `skills/implement/framing.md:225-242`, `templates/records/sdd-grounding.md:11`, `skills/verify/SKILL.md:94-97`, `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/frame/design.md:62-75`
```

Why it matters: the change rewrote where a frame names a place that its search prints, which is fact R1 of the frame. It also rewrote where the search's commands stand. At the target, the checklist item **Another place that states, cites or reads what the work changes** (`skills/implement/framing.md:225-237`) has each place stand as a row of `## Statements of a rewritten fact`. A place the build takes out also stands as a `## Removes` row, and "`frame/grounding.md` holds no copy of" the search's commands. The rule of the same file opening **A search you write into a cell is run before the cell states its result** (`skills/implement/framing.md:129-140`) still states the fact as the base held it. For a search cell, "a line the build removes, or changes so that the search no longer matches it, is named by a *Scope* item or a `## Removes` row", and "The run goes into `## Facts` of `frame/grounding.md`, labelled `executed`, with its command". The design template agrees with the old fact: `templates/records/sdd-grounding.md:11` lists "each run of a search cell" among the facts of `## Facts`.

A rename meets both rules. Its search cell is the absence search for the old spelling, and its checklist search for the fact's words is the same command, which prints the same places. A framer that follows the search-cell rule names each changed place in a *Scope* item and puts the run in `frame/grounding.md`. That is the place #2101's frame judged its stale sentence in, and no crafter opens that file. A framer that follows the checklist item writes the run into the design and keeps no copy in grounding. A framer that follows both states the fact twice, against `agents/framer.md` *Job*, "A fact stands in one place across the four files". So after this change two sentences of the tree say different things about the same line and the same command. That is the defect the issue's ask exists to stop.

The frame's search for R1 (`frame/design.md:67`) searched for the item's own words, so it printed neither sentence. The R1 table therefore lists neither of them. The phase record claimed that its searches "printed no further statement of R1 to R5 to rewrite". That holds of what the searches printed, but `skills/implement/framing.md:134-140` states R1's fact in other words. No case pins the search-cell paragraph or the grounding template's comment: the same search over `tests evals` printed nothing for these words.

The command above is a search on the fact's words, so it is a sample under contract rules 12 and 19. A sentence that states the fact in other words escapes it. It printed the two places the snippet covers. It also printed `agents/framer.md:143`, which names a search cell as a thing framing.md governs and states no home for one, and `skills/implement/framing.md:237` and `tests/text/test_a_frame_names_what_the_build_fills.py:137`, which are the rewritten sentence and its pin. The snippet stops before `skills/verify/SKILL.md:94-97`, which has the design name a kept line that a later phase changes "by that phase's *Scope* items". Whether that sentence states the same fact, now that the phase's *Delivers* cell cites an `R<n>`, is the fix pass's reading. The frame's R1 table gains a `rewritten` row for each sentence the fix rewrites. That row is a frame line the builder does not write, so the fix pass names it in its hand-back for the orchestrator's rewrite in place.

```text
skills/implement/framing.md, lines 133-140, replace
  the cell, you run the search from the repository's top level at the commit
  `frame/design.md` names, and you account for each line it prints: a line the
  build removes, or changes so that the search no longer matches it, is named
  by a *Scope* item or a `## Removes` row, and a line the design keeps is a
  line of a keep file. The search's form, what a keep file holds and whether
  the search can fail are stated in `skills/verify/SKILL.md` *An absence
  claim is only as good as the search behind it*. The run goes into
  `## Facts` of `frame/grounding.md`, labelled `executed`, with its command.
with
  the cell, you run the search from the repository's top level at the commit
  `frame/design.md` names, and you account for each line it prints: a line the
  build removes, or changes so that the search no longer matches it, is a row
  of `## Statements of a rewritten fact` of `frame/design.md` under the fact
  it states, and also a `## Removes` row where the build takes it out, as the
  checklist item opening **Another place that states, cites or reads what the
  work changes** below gives it, and a line the design keeps is a line of a
  keep file. The search's form, what a keep file holds and whether the search
  can fail are stated in `skills/verify/SKILL.md` *An absence claim is only as
  good as the search behind it*. The search's command stands in that fact's
  fenced block, and `frame/grounding.md` holds no copy of it.

templates/records/sdd-grounding.md, line 11, replace
  each structural assumption of the plan and each run of a search cell among them,
with
  each structural assumption of the plan among them,
```

```aicd
verdict: fixed a721b0c8a
answer: The search-cell paragraph now has a changed line stand as a row of `## Statements of a rewritten fact` and keeps no run in `frame/grounding.md`; its last sentence departs from the paste-ready fix, which would have left the command with no home but a fact's block, and says the command stands in the cell and in the block of each fact whose statements it printed. The grounding template no longer lists the run. `skills/verify/SKILL.md`, which the finding left to this pass, states the same fact (where a changed printed line is named), so it now names the facts the phase's *Delivers* cell cites instead of its *Scope* items; a case in `tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py` pins all three, seen red against 30afcd564, and three mutants, one per file, were red with none surviving; `changelog.md` says the same. The evidence command run again at a721b0c8a still prints `agents/framer.md:143`, which names a search cell and no home for it; `skills/implement/framing.md:130` and `:134`, the rewritten paragraph; `:144` and `:241`, the new home; and `tests/text/test_a_frame_names_what_the_build_fills.py:137`, the pin of `:241`, with lines of the new test file that quote the new and the absent wording. The R1 table of `frame/design.md` holds no row for `skills/verify/SKILL.md`, a frame line this pass does not write. `trail/phases/phase-1.md` says its searches printed no further statement to rewrite, which held of what they printed at its commit.
location: `skills/implement/framing.md:129-144`, `templates/records/sdd-grounding.md:11`, `skills/verify/SKILL.md:94-97`
```

## Confirmations

What matched: the change does what the issue asks, apart from finding 1. *Asked* 1: the framer writes each fact, its statements and its search into the design (`skills/implement/framing.md:225-237`, `agents/framer.md:73` and `:86`, `templates/records/sdd-design.md:35-49`). *Asked* 2: the builder of a citing phase rewrites the listed statements (`agents/crafter.md:23-26` and `:103-106`, `skills/implement/sentences-against-the-code.md:57-70`, `skills/implement/SKILL.md:449-453`, `templates/records/sdd-plan.md:13`). The orchestrator's reading looks for a missing fact, a missing statement and a false `stands` row (`skills/implement/frame-reading.md:30-35`). A finding round reads each listed statement at the target (`agents/proofer.md:137` and `:225-229`). *Asked* 3: the builder's own search still runs and takes the section as one of its sources (`skills/implement/sentences-against-the-code.md:93-97`). *Done when* 1's form is the template's section, which keeps the search above the line `The search printed no other statement.`, so a frame whose search found nothing still shows the search. Read at the target.

What matched: what worked before still works. A design with no such section has no `R<n>` for a *Delivers* cell to cite, so no builder opens the new section and no round reads a listed statement (`frame/design.md` A9). No script reads the design's new section or its level-3 headings. `skills/code-review/scripts/pr_body.py:439` copies `## Removes` by its heading, so the section placed before it changes nothing of the body's copy. `lib/frame_parts.py` names level-2 headings, and the new heading holds no code span for `lib/closing.py#misread` to read. `skills/code-review/scripts/chain_check.py:1286-1309` reads only the design's mark. The no-change block that the template cites is defined for any section that holds nothing (`skills/settle/rule-changes.md` *The no-change block*), and no script reads it (`git grep -n -i -e 'no.change' -e 'NO_CHANGE' -- lib skills/*/scripts hooks bin`, executed, printed no reader).

What matched: the tests protect the change. The diff touches one seam, the behaviour that `tests/text/test_a_frame_names_what_the_build_fills.py#test_another_place_that_states_what_the_work_changes_is_named_or_left` held and that the change moved: the old home of a searched place. The case's new asserts pin each clause of the new home verbatim. So a break of any clause fails an assert by its own words, and reading settles it without a run. The eight cases of `tests/text/test_the_frame_lists_each_statement_of_a_rewritten_fact.py` each pin one acceptance row's phrases in the file that row names, and none covers what an existing case of its group covers. The build's `agentic red` and `agentic mutate` claims in `trail/phases/phase-1.md` were read as claims, and their commands match the files and phrases the cases pin.

## Nits

| What differs | Location |
|---|---|
| The row says the framer lists "every statement of it the tree holds", and the policy sentence the build wrote for it says "the statements of it that its search prints". The settle reads the row against that document. | `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/frame/design.md` *Rule changes* |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether a framer started from a clone of the branch writes the section with its searches and statements for a work that rewrites a fact (*Done when* 1, A2). The run spawns an agent, and its `gaps.md` row names the orchestrator before the preflight. | `agentory/threads/1797915868-the-frame-lists-each-statement-of-a-rewritten-fact/gaps.md` *Not verified*, row 1 | the orchestrator |
| The full suite, the repository-wide lint and the typecheck of the `Broad gate` command, which the crafter labelled `unverified`, and that label is honest. | `agentory/config.json` `Broad gate` | the orchestrator, at its broad run |

## Probes

| Command | Result |
|---|---|
| `git grep -n -i -E 'account for each line\|named by a \*Scope\* item\|The run goes into\|holds no copy of them\|search cell' -- . ':!agentory/threads' ':!docs/experiments'` at a58a71ce7 | 7 lines: `agents/framer.md:143`, `skills/implement/framing.md:130`, `:134`, `:139` and `:237`, `templates/records/sdd-grounding.md:11`, `tests/text/test_a_frame_names_what_the_build_fills.py:137` |
| `git grep -n -i -E 'run goes into\|named by a \*Scope\* item\|account for each line\|run of a search cell\|search cell' -- tests evals` at a58a71ce7 | no line: no case pins the search-cell paragraph or the grounding template's comment |
| `git grep -n -i -e 'no.change' -e 'NO_CHANGE' -- lib skills/*/scripts hooks bin` at a58a71ce7 | 5 lines, each a comment or a message on git's "no change", none a reader of the no-change block |
