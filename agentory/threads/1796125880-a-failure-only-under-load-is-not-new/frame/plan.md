# Implementation Plan: a failure that does not hold from run to run is not read as new (#1716)

## Technical context

The tree as read at `5d3f91b57`.

- `skills/verify/scripts/broad_gate.py`: `agentic gate`. It runs the command once at `HEAD`, runs it at the base only where that run's record holds a failing file, and fails the run on any failing file (`frame/design.md` *Grounding* G1). It gains the second run at `HEAD`, the word of H1 and the lines of H2.
- `lib/fields.py`: the one reader of the gate record's blocks. It stays as it stands, since H2 holds no key (G2).
- `skills/code-review/scripts/chain_check.py`: reads the newest run block alone (G3), and stays as it stands.
- `skills/code-review/scripts/pr_body.py`: copies the run blocks alone (G9), and stays as it stands (D5).
- `templates/setup/config.md` *The criterion for choosing a value*, rule 3; `skills/verify/orchestration.md` *The broad gate*; `agents/crafter.md`: the texts that state the gate's reading (G4).
- `agents/inspector.md` *Order of work*: steps 1 and 2 already read `trail/gate.md` and the diff (G5).

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| D1. Where the first run's record holds a failing file, run the whole command a second time at `HEAD` before anything at the base, and send to the base only the files that failed in both runs or that the other run cannot show passing | A change that makes a test fail only some of the time, through load or a race it brought, can pass the second run and read `failing in one run of two`. D6 gives that case to the inspector. A real breakage costs two more runs where today it costs one | chosen: the second run meets the order, the shared state and the load the change brings, as the first did, so a failure that repeats there is the tree's and reads by the base as today (S2). One that does not repeat cannot be pinned on the tree by any run the gate took. On G7's report most failing runs were of this kind, and for them the second run costs what today's base run costs and replaces it |
| Run each file the comparison reads `new` alone at `HEAD`, once or more | The gate runs the key's command unchanged and carries no model of the runner (rule 3 of *The criterion for choosing a value*), so it has no command that runs one file. A file that passes alone can still fail under the full run's order, shared state or load, as the issue states | rejected |
| Keep today's order, base first, and run `HEAD` again only for the files the base reads `new` | A failure that does not repeat then costs two more runs, the base's and `HEAD`'s, and the base run adds nothing to its reading: one pass at the base fits a test that is unsteady there and one that is not | rejected |
| Keep the structure as it stands: one base run, and the orchestrator runs each `new` file by hand before sending it back | The issue's cost: every unsteady test sends the work back or waits on a hand run, and each failed run counts toward the stop | rejected |
| Replace the base run with the second run at `HEAD` alone | A file that fails in both runs at `HEAD` and also fails at the base reads as this work's, and the work is sent back for a failure it did not bring and may not fix. The premise that keeps the base run holds: a red base still happens despite rule 1 of *The criterion for choosing a value*, and that is the case the base run exists for (G1) | rejected |
| Run the base more than once to show the test is unsteady there too | Each run costs as much as the suite, and two or three samples tell a rate of one failure in four from none no better than one sample | rejected |
| Run until the file passes, or a fixed number of times above one | The cost of a failing gate has no bound, or a high one, and every further run lowers the chance of catching a change that made a test unsteady | rejected |
| Load a rerun plugin such as `pytest-rerunfailures` into the command | The gate would append to the command, which rule 3 of *The criterion for choosing a value* forbids, and would depend on a package the repository did not choose. A repository may still put such a plugin in its own command, as its own claim | rejected |
| D2. The suite passes where the second run at `HEAD` passes by its record and by its exit, read as any run is read. Otherwise the run fails, whatever word each file reads | A run in which each failing file reads `failing in one run of two` and no run passed fails (S4), and the orchestrator runs the gate again (D7) | chosen: the gate cannot tell which part of an opaque command gave its exit, so only a whole run that passed shows that nothing else failed. This allows more than today's gate: a change that makes a test fail only some of the time can pass. That is the failure direction `CONTRIBUTING.md` *What a change to a gate must carry* asks for, and D6 reads it |
| Pass the suite where every failing file of both runs reads `failing in one run of two`, though neither run passed | A command such as `pytest; mypy .` fails on its type check while pytest is red on an unsteady file. The exit cannot be split between them, so the type check's failure would pass | rejected |
| D3. The word is `failing in one run of two` (H1) | A reader can take it for a statement about the test rather than about the two runs | chosen: it states what the gate measured and nothing more, beside `failing on base too`, which states a measurement the same way |
| `flaky` or `unstable` | Each names a cause, and the gate measured no cause: a race the change brought gives the same two runs | rejected |
| A new reason under `new?` | `new?` means the comparison was not measured, and this one was | rejected |
| D4. H2 stands as lines below the run block, outside it, and the run block gains no key | No script reads the lines, so nothing refuses a line in another shape | chosen: a pull request check pinned to an older release refuses a key it does not know and reads lines outside a block as prose (G2). The lines then reach the inspector and the pull request body in every repository whatever release its workflow pins, and only an agent reads them, so no script needs a field |
| A key in the run block, such as `once:` | The pull request check of a repository whose workflow pins a release older than this one refuses the record at its line (G2). Unlike `grew:`, which a repository meets only once it sets a key, any run with an unsteady test would meet it | rejected |
| A block kind of its own for each such file | An older reader refuses a block that opens with a key of no kind it knows, and each reader that takes the last block as the newest run would have to tell the kinds apart | rejected |
| D5. The follow-up of a file read `failing in one run of two` is H2 in `trail/gate.md`, which the pull request commits, and the orchestrator's report names the files on a run that passes and on one that fails (*Scope* item 3) | The pull request body does not list the files, since `agentic pr-body` copies the run blocks alone (G9), so a person who reads only the body does not see them | chosen: the record is the gate's own and stands in the pull request's diff, and the report reaches the person at the end of the run. A second list kept elsewhere would be a copy |
| `agentic pr-body` copies the lines of H2 into the body beside the run block | The body arm of a pull request check pinned to an older release composes the body without the lines and refuses the newer body at each line where they differ (G9) | rejected |
| A row of `agentory/follow-up.md` | That file holds schedulable items of a repository with no tracker, each naming a person, and a list of tests kept there would be a copy of the gate's record | rejected |
| A row of `gaps.md` `## Not verified` | That section holds what the work left unproved. An unsteady test of the base is no part of what the work claims | rejected |
| An issue filed in the tracker | Filing leaves the machine, which the run leaves for the person (`docs/running/the-run.md` *The run*) | rejected |
| D6. The inspector reads each file H2 names against the diff, and withholds (H3) where the diff changes the file or the code its tests exercise | An inspector that misreads what a test exercises lets an unsteadiness the change brought pass, or withholds over one the change did not touch | chosen: whether a diff reaches what a test exercises is a question of meaning, which `skills/core/SKILL.md` *The first value: efficient development through the IADD process* gives to an agent and not to a script. The inspector already reads both the record and the diff (G5), and it is the party that judges independently of the work's own parties |
| The orchestrator judges whether the diff reaches the file before it spawns the inspector | The party that ran the work would judge whether its own work caused the failure, and the inspector would read no account of the judgment | rejected |
| Nobody judges, and the gate's word is final | A change that makes a test fail only some of the time passes whenever the second run passes, with no reader of the diff | rejected |
| D7. A failed run whose files read only `failing in one run of two` or `failing on base too` is no return to the implement and review loop and counts no trip. The orchestrator runs the gate again with nothing else running, and where that run fails the same way, it names the files in its report for the person. A `new` file and H3 are each a return and a trip | The orchestrator spends one more gate run where the machine is loaded | chosen: a trip stands for a breakage the narrow scope missed, which a failure that does not repeat does not show. A second run that fails the same way says the suite does not hold under the repository's own command on that machine, which rule 1 of *The criterion for choosing a value* makes the person's, and a third run is no likelier to pass |
| Keep counting every failed run as a trip | The issue's cost: an unrelated timing test stops a run that broke nothing | rejected |
| D8. The second run and the word stand in `skills/verify/scripts/broad_gate.py`, beside the base run and the word each failing file reads from it | The file grows, and G6 sets it no limit | chosen: the word each failing file reads, from the records of the runs, is a subject that file already answers for, and the new word is one more answer of that subject. Splitting it would put one table of words in two files |
| A module of its own for the word a failing file reads, the base's words moved into it | The base's words and their cases move with no change in what they do, and the diff the review reads doubles for a refactor the issue did not ask for | rejected |
| How the passing form lays out its lines for H1, beyond the word and the path | — | left to the build: the orchestrator and the person read the lines, and the frame fixes only the word and the path |
| The name of the file that keeps the second run's output | — | left to the build: the failure form names where each run's output is kept, and a reader opens the file by that name |
| The order of the lines of H2 | — | left to the build: only the inspector reads them, each line on its own |
| How a line of H2 names a path that holds a backtick or a line break | — | left to the build: only an agent reads the line, and the build may name such a path as the `grew:` line of the same record names one |
| Where in `agents/inspector.md` *Order of work* the read of H2 stands | — | left to the build: the inspector reads its order of work whole, and H3 is its one output |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1, 2, 3 and 4; H1 and H2 | `bin/test <the test files the phase changes, and those that read a path it changes> -q`; `bin/test tests/text tests/behaviour -q`; `uvx ruff check . && uvx ruff format --check .`; the crafter's eval cases, `python3 evals/scripts/noninferiority.py run --agent crafter`, which spawns an agent, so the orchestrator takes it. Runs on the real path, each `bin/agentic gate --base <base> --record <item>` in a scratch git repository holding an `agentory/` root, a work item and a `Broad gate` key that runs pytest. For the issue's first and third *Done when* lines: a test that fails in the first run and passes in the next gives exit 0, the passing form naming the file with H1, and `trail/gate.md` holding the run block and H2. For the second line: a test that fails in both runs at `HEAD` only under the run's order, and passes at the base, gives `new`, exit 1 and no `trail/gate.md`. For the first line's clause on the stop: a case reading `skills/verify/orchestration.md` in the tree holds S12 | `26acd095c` |
| 2 | H2 | *Scope* items 5 and 6; H3 | `bin/test <the test files the phase changes, and those that read a path it changes> -q`; `bin/test tests/text tests/behaviour -q`; the inspector's eval cases, `python3 evals/scripts/noninferiority.py run --agent inspector`, which spawns an agent, so the orchestrator takes it. Run on the real path, for the issue's second *Done when* line on a failure the change caused that does not repeat: spawn `agentic:inspector` over a scratch work item whose `trail/gate.md`, written by phase 1's gate, names a file with H2 whose test file the branch's diff changes, and read `withheld` with H3. This spawns an agent, so the orchestrator takes it. A case reading `skills/verify/orchestration.md` in the tree holds *Scope* item 6 | |

## Overlap with the release

No other work item is open against the release branch: the spawn read `gh pr list --base release/next` on 2026-12-01 and it listed none. The issue orders this work against no other item.

## Operational impact

- No migration, no new environment variable and no new dependency.
- A suite that fails now costs up to two more runs of the whole command, where it cost one: once at `HEAD`, and once at the base where S2, S3 or S5 sends a file there. A suite whose failure does not repeat costs one, as today.
- A `trail/gate.md` holding H2 is read by the pull request check of a repository whose workflow pins an older release, with no refusal (G2).
- This pull request carries no version move. It is a `fix:` into the release branch, and the version moves at the release (`routing.md` *Why this way*).

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-01 | What did the orchestrator's reading of the frame against #1716 propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject | the frame as committed at `83fc1d6c1`, read against the issue's *Asked* and *Done when* | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
