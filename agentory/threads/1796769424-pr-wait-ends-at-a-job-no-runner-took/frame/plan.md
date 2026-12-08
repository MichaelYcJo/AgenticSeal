# Implementation Plan: pr-wait ends at a job no runner took, which the repository reruns

## Technical context

The tree as read at `8735b9afe`.

- `skills/code-review/scripts/pr_wait.py`: the wait, and the read it decides on (`frame/design.md` *Grounding*, G1).
- `skills/code-review/scripts/pr_merge.py`: takes the wait's reading of the checks (G2).
- `lib/config.py`: the one reader of `agentory/config.json`, through which the new key is read (G12).
- `templates/setup/config.md` and `skills/config/SKILL.md`: where a key is stated for the person who writes it (G13).
- `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: what the orchestrator does at each exit of the wait (G13).
- `tests/skills/test_pr_wait.py` and `tests/skills/test_pr_merge.py`: the cases of both commands, run through a stub `gh` first on `PATH`.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| Keep the wait's loop, and at a deciding read hold each cancelled check whose job no runner took, for the seconds the repository declares | A hold shorter than the repository's rerun takes to start ends at exit 1 as today, and the orchestrator runs the wait again | chosen: the premise that keeps the loop is that a started rerun reads as pending to today's reads, and G7 shows it: the run reads `queued` and the rerun's check `pending`, so once the hold spans the gap of G6 the loop answers from the rerun with no new state |
| Replace the reliance on the repository's rerun: the wait asks GitHub to rerun the job itself | The wait becomes a command that writes to CI and needs a token that may rerun; it reruns in a repository that asked for none, and twice where the repository's own workflow also reruns | rejected: the issue's repository reruns its own jobs, and its *Done when* asks the wait to answer from that rerun |
| Tell a job no runner took by the three values of H2, read with one `gh api` call for each cancelled check, the job found by the check's `link` | A job cancelled while it was queued, by a person or by a newer run, holds the same three values (G11), so the wait holds S seconds before the exit 1 it gives today | chosen: the issue's *Done when* names a job cancelled with no runner and no step, each value is a field GitHub's API answers (G4), and the link's id is the job's own (G8). A link of another form holds nothing and gives today's answer |
| Also read the job's annotations for GitHub's sentence that no runner acquired the job, as the rerun script of the issue's repository does | GitHub rewords a sentence no page of its documentation states, and the hold turns off with no line saying so | rejected: `skills/core/SKILL.md` *The rule a mechanism is kept against* keeps a script off a label's spelling. The cost of not reading it is the S seconds of the row above |
| Hold every cancelled check for S seconds, with no read of the job | A job that ran and timed out, or that a person stopped, reads `cancelled` too, so each such pull request waits S seconds for nothing | rejected: the issue asks for the job with no runner and no step |
| Find the jobs through `gh run list` and each run's jobs, joined to the checks by workflow and job name | A run on the same commit that a newer one replaced holds jobs no runner took whose checks are no longer listed, and two jobs can share a name; it also costs a read for each run | rejected for the `link` |
| Read the job with `gh run view --json jobs` | That JSON holds no field of a runner (G10) | rejected |
| A key of `agentory/config.json`, `Rerun wait`, as H1 states it, and with it absent no hold and no new call | A repository that reruns and writes no key gets today's answer | chosen: the issue's last sentence asks that a repository rerunning nothing gets today's answer, and with no key the wait's calls are today's, argument for argument. `docs/layout/one-root-by-lifetime.md` *What the repository decides for itself, and how it is read* places a repository's setting in that file |
| A hold of a default length in every repository | A repository that reruns nothing waits that long before each exit 1 that a job no runner took causes, and its wait makes calls it did not make before | rejected by the issue's last sentence |
| A flag of `agentic pr-wait` in place of the key | The orchestrator has to know each repository's answer and type it at each wait, and `agentic pr-merge` needs the same flag | rejected |
| Read `.github/workflows/` for a workflow that starts on `workflow_run` | A workflow on that event may rerun nothing, and a repository may rerun by other means; the wait would decide on a guess from a file's words | rejected |
| Count the hold from the first deciding read of a series, on the machine's own clock | A wait started again after an exit 1 holds S seconds again where no rerun is coming | chosen: it compares no clock with GitHub's and needs no read of the run. `frame/design.md` *User scenarios & acceptance* defines the series |
| Count the hold from the time GitHub says the run ended | The machine's clock is compared with GitHub's, and each poll of a series reads the run's time | rejected |
| Hold a held check that stands beside a failed check | A pull request with a failure of its own and a job no runner took answers S seconds later | chosen: in the issue's repository a job that needs the one no runner took fails (G5), so a hold that waited for every bad check to be a held one would never hold there. It also keeps the wait's rule that every bad check is named at once |
| A key that will not read ends the wait at exit 2, before the pull request is read | Every wait and merge in that repository stops at exit 2 until a person corrects the key | chosen: `templates/setup/config.md` *A key written twice has no value, and a file that will not read is refused rather than read as absent* asks it, and the refusal shows before minutes of waiting |
| Read a key that will not read as absent | A person who wrote a value the wait cannot use gets today's exit 1 with nothing saying the key was not read | rejected |
| The key's grammar and reading in `lib/rerun_wait.py`, and the judgment of a job in `skills/code-review/scripts/unstarted_job.py` | Two more files to open for a reader of the wait | chosen: each is a subject of its own, a key's grammar and a judgment on another kind of input, as `lib/small_change.py` and `lib/file_length.py` each hold a key |
| The series and its count in `skills/code-review/scripts/pr_wait.py` | The file grows | chosen: when a deciding read decides is the wait's own subject, and the loop that polls is the only place that sees one read follow another |
| The series and its count in a module of its own | The loop hands each poll's reading to another module and takes back whether to decide, which splits one decision over two files | rejected |
| How the declared seconds reach the wait where `agentic pr-merge` calls it | Either way, the acceptance rows *A key that will not read* and *The merge* hold both commands to one result | left to the build: no other person, program or later phase reads the call between the two scripts |
| A further place that states what the wait reads or when it ends, beyond those G15 lists | The search of G15 is a sample: a sentence that states the fact in other words is not in it | left to the build: the proofer stands on which further places the build changed outside the policy root, and reads them in `trail/phases/phase-1.md` under `## What this phase found` |
| Whether a docstring the work writes names the build of `gh` or the date its readings were taken on | A named version of another product needs its row in `tests/behaviour/test_release_hygiene.py` (G13) | left to the build: no other person, program or later phase reads the docstring's choice, and the case refuses the one way that lacks its row |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | `agentic pr-wait` and `agentic pr-merge` hold a cancelled check whose job no runner took as pending, for the seconds a repository declares in the new key `Rerun wait`, and the config template, the config skill and the orchestrator's steps state the key and the hold. *Scope* items 1 to 9; H1 and H2. | `bin/test <each test module the change touches> -q`, the suite under `tests/` (`CONTRIBUTING.md` *Running the checks*). The issue's first promise, the hold and the answer from the rerun: a run on the real path needs a pull request whose HEAD holds a job no runner took, in a repository that reruns it, a platform neither the build's machine nor the orchestrator's has; `frame/questions.md` Q1 holds it, and the cases of the rows *The rerun passes*, *The rerun fails* and *No rerun starts* stand in, each running `agentic pr-wait` through the stub `gh` with a job answering the values of G4. The issue's second promise, today's answer where nothing is rerun: `<worktree>/bin/agentic pr-wait <N>` on this work item's own pull request, in this repository, which declares no key (G3); it needs the open pull request, which the build's machine lacks, so the orchestrator takes it when the pull request opens, with the worktree's `bin/agentic` because `agentic` on `PATH` is the installed release's. | 38e61569a |

## Overlap with the release

The release's other items, #1905, #1902, #1875, #1864 and #1862, change no file this item changes and read nothing it changes. That is read from their issues with `gh issue view` on 2026-12-09, and from the frame of #1902 at `98de3c2fc`; no frame of the other four was committed on that date. This item merges as it is cleared.

## Operational impact

- **A new key, and nothing a deployer must do.** `Rerun wait` of `agentory/config.json` is optional. A repository that writes none gets the wait it has today. A repository that reruns a job no runner took writes the key, as `"Rerun wait": "300"`, with a number of seconds longer than its rerun takes to start after the run ends; in the three reruns of G6 that was 12 to 16 seconds.
- **No migration, no environment variable and no dependency.** A build released before this work reads a `config.json` holding the key as one without it (G12).
- **Failure direction.** Where the key is declared, the change makes the wait answer later and never differently: a hold that no rerun follows ends at the exit 1 it gives today, S seconds on. That is the cheaper mistake, because the other one is today's, a wait that ends while the repository's rerun is on its way. A key that will not read stops each wait and each merge of that repository at exit 2 until a person corrects it, as the config's other keys do.
- **Prompt budget.** The change puts no question to a person.
- **Platforms not tested.** No party of the run can make a job no runner took at a pull request's HEAD, so the hold runs against a stub `gh` whose job answers what GitHub answered for such a job on 2026-12-09 (G4), and `frame/questions.md` Q1 holds the run on the real path. The change inspects no process.
- **What the gate reads.** The form is H1's key and H2's job. The wait reads no job for a cancelled check whose `link` names none, and holds nothing for a job with a runner or a step. The orchestrator judges an exit 1 line, at the step `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* gives.
- **What it removes.** `frame/design.md` `## Removes`.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-09 | What did the reading of the frame against the issue propose? 0 proposals; 0 agree, 0 agree with a change, 0 reject. The *Done when* item's three parts stand in rows of *User scenarios & acceptance*: the hold for a declared time (*The rerun passes*, *No rerun starts*), the answer from the rerun (*The rerun passes*, *The rerun fails*), and today's answer where nothing reruns (*No key*). The hold beside a failed check stands on the frame's read of the issue's repository (G5), without which the hold would never run there. | the frame at `c8476591b`, read against #1906's body as `gh issue view 1906` printed it on 2026-12-09 | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
| | | | |
