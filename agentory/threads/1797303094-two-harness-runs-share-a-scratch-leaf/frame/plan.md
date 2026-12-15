# Implementation Plan: two harness runs share a scratch leaf (#1980)

## Technical context

The tree as read at `ead72190`.

- `docs/experiments/2026-12-10-iadd-against-vanilla/run.sh`, `lean.sh`, `resume.sh` and `review.sh`: the scripts that start a Claude Code session. The plan assumes they are every such start (`frame/design.md` *Grounding* G4) and that each run has a directory of its own, named after the run (G4).
- `measure.py`, `actsum.py` and `crafter_measure.py` in the same folder: the readers of a run's output. The plan assumes none of them reads under Claude Code's temp root (G8).
- `docs/experiments/2026-12-10-iadd-against-vanilla.md`: the record whose *Method* the scripts serve, which gains a dated note as the policy clause of `frame/design.md` *Grounding* on `docs/experiments/README.md` gives it.
- Claude Code's `CLAUDE_CODE_TMPDIR`: the plan assumes the session's scratchpad moves with it. G7 shows the variable exists, and `frame/questions.md` Q1 holds whether the scratchpad follows it.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| One module, `run-claude.sh` (H1), starts every session with `CLAUDE_CODE_TMPDIR` set to a directory inside the run's own directory (H2) | Claude Code keeps a session's scratchpad outside the variable's root when the working directory lies inside another session's scratchpad. The run on the real path shows it, and Q1 sends the work back to the framer. | chosen: the run directory is named after the run and setup removes it whole (G4), so a root inside it is the run's own and goes with it. The root depends on the run alone, so concurrent and sequential runs are kept apart the same way. One module states it once for `run.sh`, `lean.sh`, `resume.sh` and `review.sh`. |
| Set the variable inline in `run.sh`, `lean.sh`, `resume.sh` and `review.sh` | A script added later that starts a session copies `run.sh`'s older line and shares a scratchpad again. A fact stated in each script is corrected in some of them and missed in others. | rejected |
| Remove the starting session's Claude Code variables from each session's environment | G3 shows that two runs started by one session, in one environment, took different scratchpads by their working directory, so no variable is shown to decide. A scratchpad per session is named after no run. Removing variables such as the configuration directory changes the settings the run is measured under, which the 2026-12-10 record's *Method* fixes as the person's own. | rejected |
| Tell the person who measures to copy the folder outside any session's scratchpad (G3) | A person who forgets gets the shared scratchpad with no sign. The runs G1 and G2 read were started from inside one. | rejected |
| Make `run.sh` refuse a run directory inside a Claude Code scratchpad, matched on the two layouts of G7 | The match reads the platform's path layout, which a Claude Code version can change. A refusal also gives no directory named after the run, which the issue's *Done when* asks. It is the alternative a fold weighs where Q1 finds that the variable does not move the scratchpad. | rejected |
| Give each run a work item id of its own, by committing the frame again under a new id at setup | The crafter-alone pair compares two builds of one frame commit (G5). A new id changes the paths the frame cites, so the two sides no longer read the same frame. | rejected |
| Change rule 17 so that an agent checks that its leaf is empty before its first write | Rule 17 already tells an agent to add `-2` where its directory stands, and crA3's crafter wrote before it checked (G1). The rule's assumption of one scratchpad per session is what the harness broke. With the harness fixed, no other run's files stand in a run's scratchpad, so a stricter rule catches nothing in a run of this harness. | rejected |
| Give each session's `TMPDIR` a directory of its run's too | It changes the environment Owlery's tests run under, a longer temp path for their own files among it, so it changes what is measured. No read shows a test reading another run's temp files. | rejected |
| Replace the run directory layout `$E/<run>` with runs under a root that a variable names | Every script and `actsum.py` read runs as `$E/<run>`, so each changes. The layout is no cause of the sharing: G6 shows each run's directory is its own. The premise that keeps it is G4's: the directory is named after the run and a setup removes it whole. | rejected |

No choice is left to the build.

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | Each run of the measurement harness starts its Claude Code sessions with a temp directory inside the run's own directory, so the scratch files of one run stand apart from every other run's. *Scope* items 1 to 3; H1 and H2. | The cases of S1, S2 and S4 to S6, run with `uv run --no-project tests/run_tests.py -q <the phase's test file>`, and `uvx ruff check` and `uvx ruff format --check` over the Python files the phase adds. The issue's *Done when* item is held by a run on the real path that starts `claude -p` sessions, so it spawns agents, and the orchestrator takes it. The orchestrator copies the branch's folder into a directory inside its own session's scratchpad, as in G1. In the copy it makes the run directories `p1` and `p2`, each with an `owlery` directory that holds an empty git repository. It writes `prompt-probe.txt`, which tells the session to print the absolute path of its scratchpad directory, to list the files in it, to write `here.txt` there, and to do nothing else. It runs `PROMPT=probe ./run.sh p1 vanilla`, then `PROMPT=probe ./run.sh p2 vanilla`. The run holds where each `run.json` result names a scratchpad under its own `p<N>/tmp/`, `p2`'s listing names no `here.txt`, each `exit` file reads `exit 0`, and each session's transcript stands under the Claude Code projects directory by its session id. The same two runs with the folder at `ead72190` print one scratchpad, the orchestrator's own, which shows the run reproduces G1. The run answers Q1. | 3d3a954b |

## Overlap with the release

Read on 2026-12-15: the files each item touches as the spawn prompt gives them, the issues of #1979 and #1982, and #1987's frame, the one frame committed on an item's branch that day. #1985, #1983, #1981, #1982, #1978, #1986 and #1987 change no file under `docs/experiments/` and no test of it, and the harness reads no text they change, so none of them meets this work.

| Work item | Where both change | Merges first | Grounds |
|---|---|---|---|
| #1979 | #1979 takes one measured crafter run through this harness once it is built, so that run reads the isolation this work adds. | #1980 | #1979's measured run repeats a run of the kind that shared a leaf (G1). Where #1980 merges first, that run gets a scratchpad of its own. In the other order, its measurement can read another run's files, as S6 did. This work is the smaller diff and is likely cleared first. |

## Operational impact

No deployer is affected: the work changes the measurement scripts under `docs/experiments/` alone. A person who measures with them finds each session's scratch files under `<run directory>/tmp` from now on, clones and copies of dependencies among them. Removing a run directory removes them.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-15 | What did the reading of the frame against #1980 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. | The frame as the framer handed it back on 2026-12-15, committed with this row. Asked 1 is design G1 to G6, the scratchpad the session took as what two runs shared; the *Done when*, each run writing into a scratch directory of its own named after the run, is H2's `<run>/tmp` root and phase 1's run on the real path, which the orchestrator takes because it starts sessions and which answers `frame/questions.md` Q1. `## Removes` holds the no-change block, so the route's one review stands. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| 2026-12-15 | Which frame statement this corrects: `frame/design.md` *User scenarios & acceptance*, row S5, its clause "and `lean.sh` logs it as at `ead72190`". In its place: S5 holds that `run-claude.sh` returns `claude`'s exit status and that `run.sh` writes `exit <n>` from it. `lean.sh`'s log line reads `$?` after its own `$(date …)` has run, so it logs `exit 0` for every step at `ead72190` as after this work; that defect stands outside this work and is named in `gaps.md` `## Not done`. | Phase 1's hand-back and `trail/phases/phase-1.md` name the clause as one HEAD and the base both contradict. Fixing `lean.sh`'s log is no part of #1980's *Done when*, a run's own scratch directory. | `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket*, the paragraph opening **A decision made after the frame is committed stands as a correction row** |
| 2026-12-15 | What does the run on the real path send back? Q1 is answered `it does not`, so the work returns to the framer, as Q1's second answer states: `run-claude.sh` moves the temp root, but a `claude -p` session is given no scratchpad, and the agents it spawns infer the starting session's scratchpad from the working directory's path. | `frame/questions.md` Q1's status, with the six runs it names; the transcripts stand under the Claude Code projects directory by each `run.json`'s session id, and the runs under the orchestrator's scratchpad, `1797303094-two-harness-runs-share-a-scratch-leaf/orchestrator/`. | `frame/questions.md` Q1; `frame/plan.md` *Alternatives considered*, the chosen row's failure scenario |
