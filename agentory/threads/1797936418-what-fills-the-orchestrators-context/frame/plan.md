# Implementation Plan: what fills the orchestrator's context (#2133)

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The work ends at the measure, and no kind is cut | The next run's orchestrator again grows to 466,000 tokens | chosen: the issue's *Done when* 2 gives the cut to the owner. The largest saving, 11.0 % of the window's priced tokens, is a setting of the person's and not of the plugin, and its cost in rounds was not measured. Of the cuts weighed, the largest single one a text of the plugin could make saves at most 2.0 %. The rows of `frame/grounding.md` *Alternatives dropped* hold the rest, and Q1 of `frame/questions.md` lets the owner take one |
| The measure lands as a dated document under `docs/experiments/` with its probe in a directory of its own beside it | A reader takes one session for every run | chosen: `docs/experiments/README.md` gives a last section for what a measure did not establish, and the probe is a subject of its own |
| The form of the lines the probe prints, its internal structure, and how the build changes the framer's script to pass the tree's checks | A later run reads other lines | left to the build: no later phase, program or script reads the probe's output, and the document states the command line it ran |
| A case of the probe's input that rows S2 to S5 of `frame/design.md` do not name, such as a call with no `api-request` line or an agent with no transcript | The probe stops on it or counts it under another kind | left to the build: no later phase and no program reads the probe's output, so no reader breaks on either way |
| A figure that the probe in the tree prints and that differs from an E statement of `frame/design.md` *Scope* | The document states one figure and the frame another | left to the build: the document states what the probe in the tree printed. The orchestrator and the proofer stand on which figures differ, and read them in `trail/phases/phase-1.md` under `## What this phase found` |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | The measure of what fills an orchestrating session's context, by kind, with what each kind offers a cut, and its probe, kept under `docs/experiments/`. *Scope* item 1 | `bin/test tests/docs -q`, and `bin/test tests/text/test_no_passage_is_pasted_into_a_second_file.py -q`. *Done when* 1: the probe run from its place in the tree, over the transcript the handoff names and up to `2026-12-22T09:54:59`, prints the totals of E1 of `frame/design.md` *Scope*, and the build takes that run. The posting on the issue is the orchestrator's, as *Scope* item 2 states. *Done when* 2: Q1 of `frame/questions.md`, which the owner answers | c53076aae |

## Overlap with the release

Read on 2026-12-22, the other two items of the milestone titled `release: 0.69.1`, each by its issue, since neither frame was committed.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #2134 | `tests/text/test_no_passage_is_pasted_into_a_second_file.py` reads each `*.md` under `docs/`, and #2134's measure of the core may be kept there too. This work adds no sentence to `skills/core/SKILL.md`, so it takes none of the room under the hook's cap | #2133 | This diff is a document, a probe and its cases, and its default waits on no answer, so it is likelier to be cleared first. #2134's broad run then reads both documents |

#2135 does not meet this work. It changes the workflow and the step of `skills/implement/orchestration.md` that dispatches CI, and this work changes neither. Should the owner take the inspectors' shorter hand-back in Q1, it changes `agents/inspector.md`, which neither issue names.

## Operational impact

None: no migration, variable, dependency or compatibility break. The work adds no gate, hook or rule, so `CONTRIBUTING.md` *What a change to a gate must carry* asks nothing of it. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-22 | What did the reading of the frame against the issue propose? 0 proposals: 0 agree, 0 agree with a change, 0 reject | the frame as the framer handed it back, committed with this row | `skills/implement/frame-reading.md` *The frame is read against the issue at the spawn* |
| 2026-12-22 | Which prefix the pull request's title takes: `docs:`. | The change is a measure's document with its probe and the probe's cases, and no text a party acts on changes. | `skills/commit-pr-convention/SKILL.md` |
| 2026-12-22 | Does this work merge before #2134, as *Merges first* says? No: #2134 and #2135 each merge first where they are cleared first. | #2134's and #2135's plans each name their own work as first against this one. The three diffs change no file in common, and #2134 adds no document under `docs/`, so the test file the row names reads nothing new from it. | the *Merges first* rows of the three plans |
