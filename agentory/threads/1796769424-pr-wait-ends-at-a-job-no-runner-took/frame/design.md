# Design: pr-wait ends at a job no runner took, which the repository reruns

## Grounding

The tree as read at `8735b9afe`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/layout/one-root-by-lifetime.md` *What the repository decides for itself, and how it is read* | A setting a repository states is a key of `agentory/config.json`, documented in `templates/setup/config.md` with what an absent key means, and reachable from the config skill. *Scope* items 5 and 6 and H1 stand on it. |
| `docs/running/what-a-script-gates.md` *The checks* | The row of `agentic pr-wait` states what the command reads and what it does with what it did not read, and the row of `agentic pr-merge` states the same of the merge. The work adds reads to each command, so `## Rule changes` changes the row of each. |
| `templates/setup/config.md` *A key written twice has no value, and a file that will not read is refused rather than read as absent* | A key that will not read is refused at exit 2 with nothing judged, and never read as absent. The acceptance row *A key that will not read* stands on it. |
| `CONTRIBUTING.md` *What a change to a gate must carry* | The failure direction, the prompt budget, the platforms not tested and what the gate reads stand in `frame/plan.md` *Operational impact*, and what the change removes in `## Removes`. |

Each fact below names the command or the file that gave it. The commands against GitHub ran on 2026-12-09 with `gh` 2.92.0.

- **G1, read.** `skills/code-review/scripts/pr_wait.py` decides on a read of `gh pr checks` that holds nothing pending, once every `pull_request` run on HEAD reads `completed`. A check in `gh`'s `cancel` bucket at that read ends the wait at exit 1. The file reads no key of `agentory/config.json`. This is the cause the issue names: the read cannot tell a job no runner took from a job a person stopped.
- **G2, read.** `skills/code-review/scripts/pr_merge.py` takes its reading of the checks from the wait of `pr_wait.py` and holds no read of the checks of its own. A change to when the wait decides reaches `agentic pr-merge` with no second implementation.
- **G3, executed.** `grep -n "workflow_run\|rerun" -r .github/workflows/` prints one line, a `jq` filter of `test.yml` that reads `.workflow_runs[0].id`. No workflow of this repository starts on `workflow_run` and none asks for a rerun, and `agentory/config.json` holds no key for one. This repository is one that reruns nothing.
- **G4, executed.** `gh api repos/MichaelYcJo/owlery/actions/jobs/147846792147`, a job the repository's rerun workflow named as one no runner took, answers `"conclusion":"cancelled"`, `"runner_id":0`, `"runner_name":""`, `"steps":[]`, `"status":"completed"`, `"run_attempt":1`. A job of the same run that GitHub made without a runner and that passed answers `"runner_id":null`.
- **G5, executed.** `gh api "repos/MichaelYcJo/owlery/actions/runs/48170419437/jobs?filter=all"` lists, in attempt 1, the cancelled job of G4 beside a job named `check` with `"conclusion":"failure"`, a runner and three steps. `gh api repos/MichaelYcJo/owlery/actions/runs/48170419437/attempts/1` answers `"conclusion":"failure"`. A job that needs the one no runner took fails with a runner and steps, so a check no runner took stands beside a failed check at the deciding read.
- **G6, executed.** The same attempt read `"updated_at":"2026-12-08T22:28:58Z"`, and attempt 2 read `"run_started_at":"2026-12-08T22:29:14Z"`. The same two reads of runs 48167756970 and 48164717101 gave 22:08:35 to 22:08:47 and 22:02:06 to 22:02:19. In these three reruns, 12 to 16 seconds passed between the run's end and the rerun's start.
- **G7, executed.** After the rerun started, `gh api repos/MichaelYcJo/owlery/actions/runs/48170419437` answered `"status":"queued"`, and `gh pr checks 1076 -R MichaelYcJo/owlery --json name,workflow,event,bucket,link,state` listed the rerun's job with `"bucket":"pending"` and listed no check of the failed job of G5. Once a rerun starts, the wait as it stands keeps waiting and answers from the rerun.
- **G8, executed.** The same `gh pr checks` read gave each check of GitHub Actions a `link` of the form `https://github.com/<owner>/<repo>/actions/runs/<run id>/job/<job id>`, the job id being the `id` a read of that job answers, as G4's is. `gh pr checks --json` with no field lists `link` among its fields.
- **G9, executed.** In this worktree, `gh api "repos/{owner}/{repo}/actions/jobs/<id>"` with the id of a job of this repository exits 0 with the job, so `gh` fills `{owner}` and `{repo}` from the checkout. With an id no job has, it exits 1 and prints `gh: Not Found (HTTP 404)`.
- **G10, executed.** `gh run view --json` with no field lists `jobs` and no field of a runner, so a job's runner is read through `gh api` alone.
- **G11, executed.** `gh run view 48172420014 -R MichaelYcJo/owlery --log` shows the rerun workflow naming four jobs as cancelled with no runner and no step whose one annotation reads `Canceling since a higher priority waiting request for check-1066 exists`. A job that a newer run cancelled while it was queued holds the three values of G4, and only an annotation's text tells the two apart.
- **G12, read.** `lib/config.py` answers each key it is asked for and lists no key it does not know, so a build released before this work reads a `config.json` that holds the new key as it reads one without it.
- **G13, read.** `tests/text/test_the_settings_have_a_front_door.py` holds the keys the config skill's table names. `tests/text/test_the_rules_have_one_owner.py` reads the exit rows of `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request* by their opening `| <code> |`. `tests/behaviour/test_release_hygiene.py` refuses a version of another product in a loaded file that has no row for it there.
- **G14, executed.** `wc -c docs/running/what-a-script-gates.md` prints 31619, and `agentory/config.json` sets `Document token ceiling` to 25000 estimated tokens, which is 50000 bytes. The `to` values of `## Rule changes` keep the document under it.
- **G15, executed.** `git grep -l "pr-wait\|pr_wait"` lists the places that state or read the wait. *Scope* items 1, 4, 7, 8 and 9 and `## Rule changes` name the ones the work changes. These hold as they stand: `skills/core/SKILL.md` and `skills/code-review/orchestration.md`, which name the command and its exit 0 alone; `skills/implement/scripts/agentic.py` and `tests/skills/test_agentic.py`, which hold the command's script and one line of help; `tests/text/test_the_rules_have_one_owner.py` and `tests/behaviour/test_release_hygiene.py`, for the reasons of G13.
- **G16, executed.** On 2026-12-09 the worktree's `.venv/bin/python`, Python 3.13.9, answered 4300 for `sys.get_int_max_str_digits()`. `int("1" * 4300)` converted. `int("1" * 4301)` and `int("0" * 5000 + "1")` each raised a `ValueError` whose message opens `Exceeds the limit (4300 digits) for integer string conversion`. Python's conversion of a string of digits to an integer has a limit of its own, the conversion counts leading zeros toward it, and a string past it raises. H1 and the acceptance row *A value past the reader's limit* stand on it.
- **G17, read.** `skills/code-review/scripts/pr_wait.py` compares the pull request's `headRefOid` with what `git rev-parse HEAD` answers in the directory the command runs in, and a pull request whose head is not that commit ends the wait at exit 3 with no deciding read. The file holds the same comparison at the commit this section names. A run of the wait on a pull request therefore reaches a deciding read only from a checkout at that pull request's head, and `frame/plan.md` *Phases* row 1 *Verified by* stands on it.

## Scope

Three terms are used below. The deciding read is the read of `gh pr checks` on which the wait decides today (G1). A job no runner took is H2's. A held check is a check in the `cancel` bucket of a deciding read whose job is one no runner took.

In:

1. `skills/code-review/scripts/pr_wait.py`: the wait holds a held check as pending, as the rows of *User scenarios & acceptance* state. Its docstring states the new reads and their reasons in the places that state today's, and its sentences on the wait's time limit and on a cancelled check are amended in place.
2. `lib/rerun_wait.py`, a new module: the key `Rerun wait` of H1, its grammar, its reading through `lib/config.py` from the records root the checkout resolves, and its refusals.
3. `skills/code-review/scripts/unstarted_job.py`, a new module: the judgment whether a check's job is one no runner took, as H2 states it, with the read of the job.
4. `skills/code-review/scripts/pr_merge.py`: its reading of the checks holds as the wait's does (row *The merge*), and its docstring says so where it states that reading.
5. `templates/setup/config.md`: a section for `Rerun wait` that states H1, and the sentence that lists the commands printing a refusal at exit 2 names `agentic pr-wait` and `agentic pr-merge`.
6. `skills/config/SKILL.md`: the key's row in its table and how a person changes it, and the key in the list `tests/text/test_the_settings_have_a_front_door.py` holds.
7. `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: the paragraph on the wait's limits states the hold and its key. The row of exit 1 states that a line saying no runner took a job names no defect of the work, and that the orchestrator reads no log for that check, runs the wait once more, and at a second exit 1 naming the same check says so in its report and does not treat the pull request as checked. The row keeps its opening `| 1 |` (G13).
8. `tests/behaviour/test_a_reference_root_is_read_and_never_taken.py`: the reasons it gives for `agentic pr-wait` and `agentic pr-merge` name the read of the root's `config.json`.
9. The cases that hold each row of *User scenarios & acceptance* whose *Verifiable how* cell names a case.

Out:

- **Asking GitHub for a rerun.** The wait asks GitHub to change nothing. The repository the issue names reruns its own jobs.
- **A job's annotations.** `frame/plan.md` *Alternatives considered* holds why they are not read.
- **`agentic pr-wait <N> --once`.** It reads the pull request's state alone and reads no key.
- **The limit on the start, and a job still waiting for a runner.** Such a job's check is pending, and the wait already waits on it.
- **A rerun workflow or a `Rerun wait` key for this repository.** It reruns nothing (G3).
- **Another repository's config and MichaelYcJo/owlery#1079.** A repository that reruns writes its own key, which `frame/plan.md` *Operational impact* states.
- **The version.** `routing.md` *Why this way* leaves it to the release's own pull request.

## User scenarios & acceptance *(mandatory)*

In each row, S is the number of seconds `Rerun wait` declares, and a series is an unbroken run of polls whose deciding read holds a held check. A poll that reaches no deciding read, because a check is pending or a run has not completed, ends the series, and so does a deciding read with no held check. The wait counts the seconds on its own machine's clock from the series' first read, and compares no time GitHub answers.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| No key | Given no records root, no `config.json`, no `Rerun wait` key or an empty one. When the wait runs. Then every call of `gh` it makes is a call it makes today, argument for argument, and a cancelled check ends it at exit 1 at the first deciding read, with today's lines. To look for the key, the wait finds the records root through `lib/optin.py`, which adds to today's `git` calls `git rev-parse --show-toplevel` and, where the root's `.git` is no directory, as in a linked worktree, `git rev-parse --git-common-dir`. Both run before the pull request is read. | the cases of `agentic pr-wait` that stand at the commit *Grounding* names pass unchanged, and a case whose stub `gh` refuses a call of `gh api` |
| The rerun passes | Given the key, and a deciding read with a held check. When a later poll within S seconds of the series' first read shows a pending check or a run not completed, and the checks then pass. Then the wait exits 0. | a case of `agentic pr-wait` through the stub `gh`, its job answering the values of G4 |
| The rerun fails | As above, and the rerun's check fails. Then the wait exits 1 naming that check as failed. | a case, as above |
| No rerun starts | Given the key, and a series that lasts S seconds. Then the wait decides on that read as it does today: exit 1, each failed and each cancelled check named. The line of each held check also says that no runner took its job and that the wait held S seconds for a rerun. | a case that also pins the line |
| Beside a failed check | Given the key, and a deciding read with a held check and a check that failed, or one cancelled that is not held (G5). Then the wait holds as it does for the held check alone, and at the series' end names each of them. | a case |
| No runner again | Given a rerun whose job no runner took either. Then a new series starts at the first deciding read after the rerun, and holds up to S seconds from that read. | a case |
| A job that ran | Given the key, and a cancelled check whose job answers a `conclusion` other than `cancelled`, a `steps` that is not an empty list, or a `runner_id` that is not the number 0, `null` among them. Then the check is not held, and with no held check the wait exits 1 at that read. | a case for each of the three values |
| No job behind the check | Given the key, and a cancelled check whose `link` is absent, empty or not of H2's form. Then no job is read for it and it is not held. | a case |
| A key that will not read | Given a `Rerun wait` that is not of H1's grammar, such as `0`, `-5`, `1.5`, `5m` or ` 300`, a key written twice, a value that is no string, or a `config.json` that will not read. Then `agentic pr-wait <N>` exits 2 before it reads the pull request, and its lines name the key or print the refusal of `lib/config.py`. `agentic pr-merge` exits 2 and merges nothing. `agentic pr-wait <N> --once` answers as it does today. | a case for each |
| A value past the reader's limit | Given a `Rerun wait` of H1's digits whose conversion to an integer Python refuses (G16). Then it is a key that will not read: `agentic pr-wait <N>` exits 2 before it reads the pull request, its lines name the key, and it prints no traceback. `agentic pr-merge` exits 2 and merges nothing. | a case |
| The root cannot be named | Given a `config.json` that declares the key. When git does not answer where the repository's root is. Then the wait reads that as no records root (H1): it holds nothing, reads no job, and a cancelled check ends it at exit 1 at the first deciding read, with today's lines and no line about the key. | a case |
| The job cannot be read | Given the key and a cancelled check whose `link` names a job. When the `gh api` call for it exits non-zero or prints no JSON object. Then the wait exits 2 with the call and what `gh` said, as it does for every other call. | a case |
| The pull request changes in a series | Given a series. When a poll reads the pull request merged, closed, conflicting, or its head off HEAD. Then the wait exits 4, 5, 6 or 3 as it does today. | a case for one of them; the order of a poll's reads is unchanged |
| The merge | Given the key. When `agentic pr-merge` reads the checks. Then it holds as the wait does and merges only where the wait's answer is a pass. | a case of `agentic pr-merge` through the stub `gh` |
| Started again, or two at once | A wait keeps nothing outside its own process. A wait started after another ended, and two waits running at once, each count their own series from their own first read. | review reads it: the work adds no file a wait writes |
| An older build | A build released before this work reads a `config.json` holding the key as one without it (G12). | review reads G12 |
| The texts | `templates/setup/config.md`, `skills/config/SKILL.md` and `skills/code-review/gate-to-pull-request.md` state what *Scope* items 5 to 7 give them. | a case reading each file in the tree for the key's name, and the round for the rest |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The key `Rerun wait` of `agentory/config.json`, spelt so. Its value is a JSON string of one or more of the digits `0` to `9` and no other character, naming a whole number of seconds of 1 or more, as `"300"` does. No number is named as its upper bound. The bound is the limit of the reader's own conversion of a string of digits to an integer, which Python sets (G16), and a value past that limit is a key that will not read. It declares that the repository reruns a job no runner took, and for how many seconds the wait holds such a job's check as pending for the rerun to start. An absent key, an empty value, no `config.json` and no records root declare nothing: the wait holds nothing and reads no job. Any other value, a value past that limit among them, a key written twice and a file that will not read are refused at exit 2. | a person who writes a repository's `config.json`; `templates/setup/config.md` and `skills/config/SKILL.md`; `agentic pr-wait` and `agentic pr-merge`; `docs/running/what-a-script-gates.md` *The checks*, through `## Rule changes` |
| H2 | A job no runner took. Where the key is declared, the wait asks `gh pr checks` for each check's `link`. For a check in the `cancel` bucket of a deciding read whose link's path ends `/actions/runs/<run id>/job/<job id>`, both ids digits alone (G8), the job is read with `gh api repos/{owner}/{repo}/actions/jobs/<job id>` (G9). It is a job no runner took where the answer is a JSON object whose `conclusion` is the string `cancelled`, whose `steps` is an empty list and whose `runner_id` is the number 0 (G4). No other field and no annotation is read. | GitHub's API through `gh`; `docs/running/what-a-script-gates.md` *The checks*, through `## Rule changes`; the orchestrator, reading an exit 1 line |

## Rule changes

- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: `gh pr view`'s `state`, `mergeable`, `headRefOid` and `statusCheckRollup`, `gh pr checks`'s `event` and `bucket`, and `gh run list`'s `status`, each as `gh`'s JSON
  to: `gh pr view`'s `state`, `mergeable`, `headRefOid` and `statusCheckRollup`, `gh pr checks`'s `event` and `bucket`, and `gh run list`'s `status`, each as `gh`'s JSON; and, where `agentory/config.json` declares `Rerun wait`, that key through `lib/config.py`, the `link` of each check in the `cancel` bucket of a read it would decide on, and the `conclusion`, `steps` and `runner_id` of the job that link names, as `gh api repos/{owner}/{repo}/actions/jobs/<job id>` answers
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a `gh` call that fails is exit 2 with its message, never a reading of the pull request
  to: a `gh` call that fails is exit 2 with its message, never a reading of the pull request; a `Rerun wait` that names no whole number of seconds of 1 or more, names one of more digits than Python converts to an integer, is written twice or stands in a config that will not read is exit 2 before the pull request is read; where git does not name the repository's root, the key is not read and no check is held; a cancelled check whose `link` names no job of GitHub Actions, and one whose job holds a runner or a step, is not held as pending and reads as cancelled; no annotation of a job is read, so a job cancelled while it was queued is held as one no runner took is
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the checks through `pr_wait.py#wait`; the `status` of GitHub's compare of the base with HEAD
  to: the checks through `pr_wait.py#wait`, with the seconds `Rerun wait` declares, that key read through `lib/config.py` before the first read of the pull request; the `status` of GitHub's compare of the base with HEAD
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a `gh` or `git` call that fails, a value `gh` does not name and a base git cannot resolve are exit 2, never a merge
  to: a `gh` or `git` call that fails, a value `gh` does not name, a base git cannot resolve, and a `Rerun wait` or a `config.json` that will not read are exit 2, never a merge

## Removes

- nothing
  why: the work adds a key and a hold to the wait and takes no read out of it. Each read the wait makes today still decides what it decided, and the hold applies only where a repository declares the key. The issue states that the wait ended at such a job three times on 2026-12-09; no mechanism of the tree caught those, so none is replaced.

Framed 2026-12-09 by framer, before the build.
