# Design: 1797828518-ci-is-the-broad-runs-evidence

## Grounding

The tree as read at `952dcb9ba`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script gates on an exact read only: the key of H2 and `gh`'s JSON (H4), never a reading of the ruleset or of a workflow file's meaning. The mechanisms this work adds stand against the record they remove (`## Removes`) |
| `skills/core/SKILL.md` *Judgment is not licence to skip a party* | Invariant 3 keeps a holder in both kinds of repository (*Scope* item 8) |
| `skills/implement/SKILL.md` *Document layout* | The subject is the code and the parties' texts, not the policy root, so the policy documents change through `## Rule changes` |
| `CONTRIBUTING.md` *What a change to a gate must carry* | `## Removes` names what the added mechanisms take out, and `frame/plan.md` *Operational impact* holds the failure direction, the prompt budget and the platforms |
| `docs/releasing/branch-and-release.md` *Work accumulates on a release branch* | It states which checks the rulesets require and why no `pytest` job is among them, so it changes with the job of *Scope* item 1 |

- **G1, the rulesets** (`executed`, 2026-12-21). `gh api repos/{owner}/{repo}/rulesets/23858898` and `.../23856929` print the ruleset `main` (`~DEFAULT_BRANCH`) and `release` (`refs/heads/release/**/*`), each requiring the contexts `lint` and `release` with `strict_required_status_checks_policy: false`. `gh api repos/{owner}/{repo}/rules/branches/release/next` lists `lint` and `release`. Neither required check runs the suite, so the ruleset cannot tell which check runs the `Broad gate` command (*Alternatives considered*, the declaration).
- **G2, the names a run reports** (`executed`). `gh pr checks 2072 --json name,workflow,event,bucket` lists each `pytest` leg under a name carrying its matrix values, such as `pytest (ubuntu-latest, 3.12, 5)` and four Windows shard names. `gh pr checks 2061` (the version move into `release/next`, one file `.claude-plugin/plugin.json`) lists `pytest` alone, `skipping`, with no matrix value, `version move only` `pass`, and the unexpanded name of `pytest-wide` `skipping`. A required leg name is never reported on a version move, so it would hold that pull request pending.
- **G3, what CI runs** (`read`, `.github/workflows/test.yml`). `lint` runs `ruff check .` and `ruff format --check .`; `pytest` runs the whole suite and is skipped where `version-only`'s output `skip` is `true`; `pytest-wide` is skipped on a pull request whose base starts with `release/`. The `Broad gate` key of `agentory/config.json` runs the same two ruff commands and `tests/run_tests.py`, so a job needing `lint`, `pytest` and `pytest-wide` holds what that key runs.
- **G4, the readers of `trail/gate.md`** (`executed`: `git grep -n -l 'gate\.md\|OPTIN\.GATE\|Broad gate\|broad run\|broad gate' -- ':!agentory/threads' ':!docs/experiments'` prints 149 files at `952dcb9ba`, a sample under contract rule 12; the scripts among them were read). The scripts that read the record: `skills/code-review/scripts/chain_check.py` (its broad gate arm refuses a record absent or behind HEAD), `skills/code-review/scripts/pr_body.py` (its `## Broad gate` section copies the run blocks or names the record absent), `skills/code-review/scripts/run_path.py` (it draws a run of the gate to come where the record holds no run block), `skills/code-review/scripts/checks_release.py` (it clones the release the last run block's `plugin:` line names, and runs the checks from the pin where no record names one), and `skills/verify/scripts/stamp.py`, whose stamp leaves out the row of an absent record and changes with nothing here.
- **G5, the wait and the merge** (`read`). `skills/code-review/scripts/pr_wait.py` exits 0 where the deciding read holds only checks that passed or were skipped, and reads `Rerun wait` through `lib/rerun_wait.py`. `skills/code-review/scripts/pr_merge.py` read 7 is `pr_wait.py#wait` and read 8 refuses a head that does not hold the base's tip. So a check the wait requires is required by the orchestrator's merge too, and a skipped check passes the wait today.
- **G6, a key's shape** (`read`). `lib/rerun_wait.py` holds one key's grammar and its one reader; `templates/setup/config.md` *Rerun wait* is the key's home, `skills/config/SKILL.md` holds its row and its edit item, and `tests/text/test_the_settings_have_a_front_door.py` lists every key.
- **G7, the inspector and the frame's rows** (`read`, `agents/inspector.md`). Steps 1, 3 and 5, *Job* and *Rules* read `trail/gate.md`, and *Rules*, the rule *A withhold names the change, and a record of the run is a note*, names `frame/plan.md` a record that only describes the run, which the inspector opens to look for no note. So `skills/code-review/merge-of-the-base.md`'s sentence "The inspector reads the row." on a merge's *Judgments of the run* row states a reader that #2066 removed, and #2066's frame (`agentory/threads/1797823018-the-inspector-judges-the-change/frame/design.md` *Scope*, its first item out) left that row to this work.
- **G8, the stand-in** (`read`, `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*). After a merge past the newest broad run, the pull request's checks stand in for the broad run where the orchestrator judges in the workflow files that they run each check the `Broad gate` command runs, and `agentic pr-wait` exits 0. It is the one way a repository with no declared check passes a merge of the base without a second broad run.
- **G9, the invariant's name** (`executed`: `git grep -n -i -e 'inspection without the broad' -- ':!agentory/threads'`). It prints `skills/core/SKILL.md`, `skills/code-review/orchestration.md` (a wrapped citation), `tests/behaviour/test_the_inspector_inspects.py` (three lines) and `tests/text/test_a_run_that_failed_only_at_the_base_is_read.py`. Over `.` with this work item's directory excluded it also prints eight lines of earlier work items' records, which `frame/keep-2.txt` holds: they are history, and they leave with their directories at the settle.
- **G10, no other open pull request** (`executed`: `gh pr list --state open` printed none on 2026-12-21). A run of `agentic pr-wait` against a pull request that lists `broad gate` can first be taken on this work item's own pull request.
- **G11, the limits of the tree** (`read`, `agentory/config.json`). No `File length` key is declared. `Document token ceiling` is 25000, which `agentic fold` reports past and which fails nothing (`tests/behaviour/test_this_repository_passes_its_own_checks.py`); each policy document this work changes is under 50 KB (`executed`: `wc -c`). No check of the tree limits a phase's commit here.

## Scope

**In.**

1. **The `broad gate` job** of `.github/workflows/test.yml` (H1, H3), with its comment, and the paragraph of `CONTRIBUTING.md` *Running the checks* that lists CI's jobs. Results: *User scenarios & acceptance* rows 1 to 3 and 12.
2. **The key `Test runner`** (H2), its grammar and its one reader in a module of its own, `lib/broad_gate_check.py`. The key's home is a section *Test runner* of `templates/setup/config.md`, which states the key's form, that the check it names must run what the `Broad gate` command runs, that a person's merge is held only where the base branch's ruleset requires the check, and row 11's two costs for a repository whose pull-request workflow runs from a pinned release. `skills/config/SKILL.md` gains its row and its edit item, and `tests/text/test_the_settings_have_a_front_door.py` its name.
3. **`agentic pr-wait` requires the declared check** (H4), in `skills/code-review/scripts/pr_wait.py`. `agentic pr-merge` takes it through `pr_wait.py#wait` with no read of its own, and its docstring says so. Rows 4 and 5.
4. **The broad gate arm** (H5), in `skills/code-review/scripts/chain_check.py#broad_gate` and the arm's entry of the module's docstring. Row 6.
5. **`agentic pr-body` and `agentic path`** (H6, H7), in `skills/code-review/scripts/pr_body.py` and `skills/code-review/scripts/run_path.py`, each docstring with its code. Rows 7 and 8.
6. **The release the checks run from**: `skills/code-review/scripts/checks_release.py` reads as it reads now, so a declaring repository's work item, which holds no gate record, runs its checks from the pin. Its docstring and the comment of `templates/setup/hygiene.yml` on the pin name that case. Row 11, and `frame/questions.md` Q2.
7. **The policy operations of phase 1**: `## Rule changes` on `docs/checks/the-pull-request-check.md` and `docs/running/what-a-script-gates.md`.
8. **The core's invariant row** of `skills/core/SKILL.md` *Judgment is not licence to skip a party* is renamed `No merge without the broad gate`, spelt so. It protects that the tree that merges passed the `Broad gate` command: where `agentory/config.json` names a check in `Test runner`, that check passed on the pull request's head; otherwise the inspector cleared a tree with a broad run recorded at HEAD, or at a commit only the work item's records follow. It is held, where the key is declared, by `agentic pr-wait` and `agentic pr-merge`, and for a person's merge by the base branch's ruleset where it requires the check; otherwise by `agents/inspector.md` step 5 and the broad gate arm, and after a merge of the base by the orchestrator's broad run or `agentic pr-wait`. Each citation G9 prints outside the records is re-pointed. Row 13.
9. **The inspector**, `agents/inspector.md`: its `description`, *Job*, steps 1, 3 and 5, and *Rules* (the paragraph on `cleared`, ground (d), and the bullet on the gate's record in *The inspection covers HEAD, and a re-run audits what came after*). Where the key is declared, no gate runs beside the spawn and no PID is named, step 5 reads no gate record and goes on to write `inspection.md`, and step 3 re-runs no `executed` claim of the `Broad gate` command's suites: its row names the declared check, which `agentic pr-wait` reads on the pull request after the verdict. Without the key the definition reads as it reads now. Row 9.
10. **The orchestrator's texts.** Where the key is declared:
    - `skills/verify/orchestration.md` *The broad gate* says no broad run is taken, and *Three returns and stop* counts a return the declared check's failure sends.
    - `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*: the inspector is spawned after the preflight with no gate run and no PID. The `--base` of `agentic pr-body` is the ref `skills/verify/scripts/gate_base.py#resolve_base` gives. The exit 1 row of `agentic pr-wait` gives the declared check's failure its reading: where the failing legs' logs show a failure in a file the diff does not reach, the orchestrator reruns the failed jobs once with `gh run rerun <run> --failed` and waits again, and a second failure, or a failure the diff reaches, returns the work to the implement and review loop. The `on-base:` exception of that row stands where a gate record does. The broad run's memo row, spelt `the broad run`, stays open into the pull request, where `agentic pr-wait` reads its answer.
    - `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch*: a merge owes no broad run and no stand-in, since the declared check runs again at the merge's push. The sentence `## Removes` names goes, in both kinds of repository.
    - `skills/code-review/orchestration.md` (the paragraph naming the rows the check prints before the pull request, and *A commit after the newest broad run*), `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* step 2, `skills/implement/before-the-preflight.md` (the broad run's row), `skills/implement/SKILL.md` *4. The closing memo holds only what the diff cannot show* (the `broad-run` kind: the orchestrator's broad run answers it, or the declared check where the key is declared), and `skills/implement/agentic-route.md` *Under agentic* (the combination *a work item whose pull request opens without the broad run*).
    Without the key each reads as it reads now. Row 10.
11. **The policy operations of phase 2**: `## Rule changes` on `docs/running/the-broad-gate.md`, `docs/forms/the-inspection.md`, `docs/running/the-review-and-parity-arms.md`, `docs/releasing/branch-and-release.md` and `docs/method/aicd.md`.
12. **`README.md` and `README.ko.md`**: the inspector's row of the agent table and the paragraph on the broad gate and the verdict say what a declaring repository does.
13. **This repository names its check in the key**: `agentory/config.json` gains `"Test runner": "broad gate"`, in phase 2, after the texts that read it stand. The setup, `skills/implement/bootstrap.md`, writes `"Test runner": "local"` beside the `Broad gate` key in a new repository, so a person who opens `config.json` sees the switch, and asks, beside the `Broad gate` question, whether a check of the pull-request workflow runs that command, naming it only on the person's answer.
14. **The cases.** Each case that pins a sentence this work rewrites pins the new sentence (contract rule 14), and each result of *User scenarios & acceptance* has a case.

**Out.**

1. **The ruleset change** is the owner's, an act outside the tree that no party of the run takes: `frame/questions.md` Q1.
2. **The fix of a `should`** is #2068's.
3. **`agentic gate` and the recorded run**: `skills/verify/scripts/broad_gate.py`, the gate record's form, and the readings of `skills/verify/one-run-of-two.md` and `skills/verify/failing-on-base.md` stay as they read, and hold where no key is declared (*Asked* 3).
4. **The stand-in of G8** stays for a repository with no key (*Alternatives considered*, the stand-in).
5. **A carrier for the plugin release** in a declaring repository: `frame/questions.md` Q2.
6. **No script reads a ruleset or a branch protection** (*Alternatives considered*).
7. ***Done when* 3**, the probe of #2064 run again after the release, is the owner's next measurement and a leftover of the run (`routing.md`).

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| 1. A change's pull request | Given a pull request into a release branch that changes code, when `lint` and every `pytest` leg pass, then `broad gate` reports `pass` | a case reading `.github/workflows/test.yml` in the tree; the orchestrator's dispatched run of the workflow on the pushed branch |
| 2. A red or stopped leg | When a leg fails, times out or is cancelled, or `lint` fails, then `broad gate` reports `fail`; it is never reported skipped, a cancelled run included | a case reading `.github/workflows/test.yml` |
| 3. The version move | Given the pull request that changes `.claude-plugin/plugin.json` alone into a release branch, when `version-only` gives `skip` and the `pytest` legs skip, then `broad gate` reports `pass` | a case reading `.github/workflows/test.yml`; the release's version-move pull request, a later act |
| 4. The wait on a declared check | Given `Test runner` naming a check, when the deciding read lists the check as passed, then `agentic pr-wait` exits 0; when it lists it failed, cancelled or skipped, or lists no check of that name, then exit 1 naming it; when the key will not read, exit 2 before the pull request is read; with no key, the wait reads as it reads now | cases of `tests/skills/test_pr_wait.py` over `gh`'s JSON; the orchestrator's wait on this work item's own pull request (G10) |
| 5. The merge | Given row 4's exit 1, then `agentic pr-merge` refuses at exit 1 and merges nothing | a case of the merge's tests |
| 6. The pull request's check | Given the key declared at the tree the check reads, then the broad gate arm refuses no absent and no stale `trail/gate.md`, and prints one notice naming the key and the check, at a ready pull request and under `--inspecting`; a gate record that stands anyway is not read; a key that will not read is refused at `agentory/config.json`; with no key the arm refuses as it does now | cases of `tests/skills/test_chain_check.py`; the crafter's run of the check in a scratch clone of the branch whose config declares the key |
| 7. The body | Given the key declared, then `## Broad gate` holds the fixed line of H6 and no copied block | cases of `tests/skills/test_pr_body.py` |
| 8. The path | Given the key declared, then `agentic path` draws no run of the gate to come | cases of `tests/skills/test_run_path.py` |
| 9. The inspector | Given the key declared, the inspector is spawned with no PID, reads no gate record, and writes its verdict; its step 3 rows name the check. With no key it reads as now | cases reading `agents/inspector.md` in the tree; this work item's own inspection, which the orchestrator reads as `frame/plan.md` phase 2's *Verified by* cell gives |
| 10. The orchestrator | Given the key declared, the orchestrator runs no `agentic gate --record`, a merge of the base owes no broad run, and a failure of the check is read as *Scope* item 10 gives | cases reading the texts of *Scope* item 10 in the tree |
| 11. An older build | Given a declaring repository whose pull-request workflow runs from a pinned release that reads no key, then its check refuses the work item's absent `trail/gate.md`; and a pinned workflow that reads the key runs its checks from the pin, since no gate record names a release. The key's home says both, and that `agentic pr-checks remove` then `agentic pr-checks install` writes the workflow again | a case reading `templates/setup/config.md` *Test runner* |
| 12. Concurrent pushes and a moving base | When a newer push cancels the run of the commit before it, `broad gate` fails on that older commit and the wait reads HEAD's checks alone; when the base moves after the check ran, `agentic pr-merge` read 8 refuses a head without the base's tip, as it does now | a case reading `.github/workflows/test.yml`; the merge's existing cases |
| 13. The invariant | `skills/core/SKILL.md` holds the row `No merge without the broad gate` with the protection and the holders of *Scope* item 8 | the cases that read the row (G9) |

## User flow

The work changes no flow a user follows: the steps it changes are the orchestrator's, the inspector's and CI's, which *Scope* items 1 and 8 to 10 state.

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The job of `.github/workflows/test.yml` whose `name:` is `broad gate`, spelt so: the name `gh pr checks <N> --json name` lists for it, carrying no matrix value | phase 2 (this repository's key, the texts naming the check); the owner's rulesets (Q1); `agentic pr-wait` through H2 |
| H2 | The key `Test runner` of `agentory/config.json`, spelt so, which only a person writes, after confirming the check it names runs what the `Broad gate` command runs; no party writes or proposes a check's name. Its value is `local`, the default, which setup writes and an absent key, no `config.json` and no records root read as, where the recorded run stands; or a JSON string naming one check exactly as `gh pr checks <N> --json name` lists it, holding no line break and no blank at either end, so a mistyped `local` names a check no pull request lists and `agentic pr-wait` exits 1 naming it. An empty value, a value that is no string, a JSON boolean among them, a key written twice and a `config.json` that `lib/config.py` will not read are a refusal, never read as `local`. `lib/broad_gate_check.py` is its one reader | `chain_check.py`, `pr_wait.py` and through it `pr_merge.py`, `pr_body.py`, `run_path.py`; phase 2's texts; a person who sets the key |
| H3 | The result of `broad gate`. It runs on every run of the workflow, a cancelled one among them, so it is never reported skipped. It passes exactly where `lint` succeeded, `pytest` succeeded or was skipped on a run where `version-only` gave `skip` as `true`, and `pytest-wide` succeeded or was skipped on a pull request whose base starts with `release/`. Every other result of those three fails it, a leg that failed, timed out or was cancelled among them. The result of `version-only` itself decides nothing | the owner's rulesets (Q1); `agentic pr-wait`; phase 2's texts |
| H4 | `agentic pr-wait` where H2 is declared: the deciding read passes only where it lists at least one check of that name and each check of that name stands in the bucket `pass`; otherwise exit 1, one line naming the check with its bucket or saying the read lists none. A key that will not read is exit 2 before the pull request is read. `--once` and a repository with no key read as now | the orchestrator (`skills/code-review/gate-to-pull-request.md`, phase 2); `agentic pr-merge` |
| H5 | The broad gate arm of `chain_check.py` where H2 is declared at the tree the check reads: it opens no `trail/gate.md`, refuses nothing for it and prints one notice naming the key and the check, under `--inspecting` too. A key that will not read is refused at `agentory/config.json`. With no key the arm reads as now | the orchestrator through the preflight and the pull request's check; `run_path.py`, which reads the arm's answer; phase 2's texts |
| H6 | `agentic pr-body`'s `## Broad gate` section where H2 is declared: the heading and one fixed line naming the check as the broad gate's evidence on the pull request's head, and no block and no file line of `trail/gate.md`, whatever that file holds. A key that will not read is a `refused:` line naming `agentory/config.json` | `chain_check.py`'s body arm, which composes through the same code; the pull request's reader |
| H7 | `agentic path` where H2 is declared draws no run of the gate to come. A run block that stands is drawn as now. A key that will not read is named on stderr, and the drawing is the one with no key | a person who follows a run; the drawing `agentic pr-body` copies |

## Rule changes

- change
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  from: **The broad run has one home, `trail/gate.md`, on either routing answer.**
  to: **Where `agentory/config.json` names no check in `Test runner`, the broad run has one home, `trail/gate.md`, on either routing answer.**
- add
  file: docs/checks/the-pull-request-check.md
  section: What the check reads at the pull request
  to: **Where `agentory/config.json` names a check in `Test runner`, the broad gate arm reads no `trail/gate.md`.** The check the key names runs the broad gate on the pull request's head, in the same workflow run as this check or in a run beside it, so this check cannot read its result: `agentic pr-wait` and `agentic pr-merge` read it, and the base branch's ruleset holds a person's merge where it requires the check. The arm opens no gate record, refuses none that is absent or behind HEAD, and prints one notice naming the key and the check. A key that will not read is refused at `agentory/config.json`, since a key read as absent would ask a record the repository no longer writes. The value `local` is the key written out and reads as an absent key does. `lib/broad_gate_check.py` is the key's one reader.
    check: tests/skills/test_chain_check.py
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the `aicd` blocks of the round records, `trail/gate.md` and `inspection.md` through `lib/fields.py`
  to: the `aicd` blocks of the round records, of `inspection.md` and, where `agentory/config.json` names no check in `Test runner` (`lib/broad_gate_check.py`), of `trail/gate.md`, through `lib/fields.py`
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: and, where `agentory/config.json` declares `Rerun wait`, that key through `lib/rerun_wait.py`,
  to: where `agentory/config.json` names a check in `Test runner`, that key through `lib/broad_gate_check.py` and the bucket of each check of that name in the deciding read; and, where `agentory/config.json` declares `Rerun wait`, that key through `lib/rerun_wait.py`,
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: a `Rerun wait` that names no whole number of seconds of 1 or more
  to: a `Test runner` that will not read is exit 2 before the pull request is read, and a deciding read that lists the check it names as anything but passed, or lists none, is exit 1 naming it; a `Rerun wait` that names no whole number of seconds of 1 or more
- add
  file: docs/running/the-broad-gate.md
  section: The broad gate
  to: **Where `agentory/config.json` names a check in `Test runner`, a CI check takes the broad gate, and the orchestrator takes no broad run.** The key names a check of the repository's pull request workflow that runs what the `Broad gate` key's command runs, and that check passing on the pull request's head is the broad gate's evidence. `agentic pr-wait` and `agentic pr-merge` read it there, and the base branch's ruleset holds a person's merge where it requires the check. So no `trail/gate.md` is written, the pull request check's broad gate arm asks for none, the inspector reads none, and a merge of the base owes no broad run, since the check runs again at the merge's push. A local run that records its timing beside a CI run of the same suite cost 17 of the inspector's 88 withhold grounds from `v0.60.0` to 2026-12-19 (#2064). A repository whose key reads `local`, which an absent key reads as, keeps the recorded run the rest of this document states. `templates/setup/config.md` *Test runner* gives the key's form.
    check: tests/skills/test_chain_check.py tests/skills/test_pr_wait.py
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: It is spawned once the changelog fragment is written, beside the orchestrator's broad run, on both routing answers, and before the pull request body is written; before its verdict it waits for that run to end and reads the record the run writes to `trail/gate.md`, it runs nothing broad, and its order of work is `agents/inspector.md`'s. Where that run ends with no run recorded at the audited commit, the inspector writes no verdict: the gate's exit code has told the orchestrator, which answers the failure and spawns the inspector again beside the next run.
  to: It is spawned once the changelog fragment is written, on both routing answers, and before the pull request body is written, it runs nothing broad, and its order of work is `agents/inspector.md`'s. Where `agentory/config.json` holds `Test runner` at `local`, or holds no such key, it is spawned beside the orchestrator's broad run, and before its verdict it waits for that run to end and reads the record the run writes to `trail/gate.md`. Where that run ends with no run recorded at the audited commit, the inspector writes no verdict: the gate's exit code has told the orchestrator, which answers the failure and spawns the inspector again beside the next run. Where the key names a check, no run stands beside it and it reads no gate record, since the check the key names runs on the pull request's head after the verdict.
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: and the broad run's `trail/gate.md` and the inspector's `inspection.md` beside it
  to: and, where `agentory/config.json` holds `Test runner` at `local` or no such key, the broad run's `trail/gate.md`, and the inspector's `inspection.md` beside it
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: `trail/gate.md` beside the work item's records, naming the one broad run the orchestrator took at a SHA the tree can see, and the inspector's `inspection.md` reading `cleared` at HEAD.
  to: where `agentory/config.json` holds `Test runner` at `local` or no such key, `trail/gate.md` beside the work item's records, naming the one broad run the orchestrator took at a SHA the tree can see; and the inspector's `inspection.md` reading `cleared` at HEAD. A draft pull request prints instead of failing, and the declaration is printed either way
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: **`straight to the PR` owes the broad run's `trail/gate.md` and the inspector's `inspection.md` and turns off the reviewer alone, and `Review` has two answers, not three.**
  to: **`straight to the PR` owes the inspector's `inspection.md`, and the broad run's `trail/gate.md` where `Test runner` reads `local` or is absent, and turns off the reviewer alone, and `Review` has two answers, not three.**
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: What an author's own check leaves that CI can read is what it ran, the broad gate at a SHA against a base, and that is the broad run's record `straight to the PR` already owes.
  to: What an author's own check leaves that CI can read is what it ran, the broad gate at a SHA against a base, and that is the broad run's record `straight to the PR` already owes, or, where a `Test runner` is declared, the check CI runs on the pull request's head.
- change
  file: docs/running/the-review-and-parity-arms.md
  section: The declaration, and where the check went
  from: and `straight to the PR` against the broad run's record,
  to: and `straight to the PR` against the inspection and the broad run's record or declared check,
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: **Both rulesets require the `lint` job of `.github/workflows/test.yml` and the `release` job of `.github/workflows/hygiene.yml` to pass at the commit that merges.**
  to: **Both rulesets require the `lint` and `broad gate` jobs of `.github/workflows/test.yml` and the `release` job of `.github/workflows/hygiene.yml` to pass at the commit that merges.**
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: Neither `pytest` job, `pytest` nor `pytest-wide`, is required. Their check names carry the matrix values, so a required name is a copy of `test.yml` that stops matching when the matrix changes, and the chain check already refuses a work item's ready pull request where a commit that changes a path outside the work item's records follows its newest broad run.
  to: Neither `pytest` job, `pytest` nor `pytest-wide`, is required by its own names, which carry the matrix values, so a required name would be a copy of `test.yml` that stops matching when the matrix changes, and a version move, which skips the legs, would wait on it forever. The `broad gate` job stands for both under one name that carries no matrix value, passes where a version move skips the legs, and is the check this repository's `Test runner` key names, so no pull request whose suite is red merges, whoever merges it.
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: The merge still moves HEAD past the work item's broad run and inspection.
  to: The merge still moves HEAD past the work item's inspection.
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: the broad run again or the pull request's checks in its place, and the inspector
  to: no broad run, since the `broad gate` check runs again at the merge's push, and the inspector
- change
  file: docs/method/aicd.md
  section: What AICD is
  from: The orchestrator takes the one broad run of the whole tree.
  to: The orchestrator takes the one broad run of the whole tree, or, where the repository declares a CI check that runs it, reads that check on the pull request.

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The sentence "The inspector reads the row." on a merge's row of *Judgments of the run* | `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* | No inspector reads it since #2066 (G7). The row stays the orchestrator's record of its judgment, read as every row of *Judgments of the run* is |
| The invariant's name *No inspection without the broad run* | `skills/core/SKILL.md` *Judgment is not licence to skip a party* | Renamed *No merge without the broad gate* (*Scope* item 8), since in a declaring repository the inspector clears with no broad run; each citation G9 prints outside the records is re-pointed |
| In a repository that names a check in `Test runner`: the orchestrator's `agentic gate --record` beside the inspector's spawn, the broad gate arm's refusal of a gate record absent or behind HEAD, the inspector's wait on the gate's PID and its reading of `trail/gate.md`, the broad run owed after a merge of the base with the stand-in that spares it, and `agentic pr-wait`'s `on-base:` exception | `skills/verify/orchestration.md` *The broad gate*; `skills/code-review/gate-to-pull-request.md` *Orchestrator: from the preflight to the open pull request*; `skills/code-review/scripts/chain_check.py#broad_gate`; `agents/inspector.md` step 5; `skills/code-review/merge-of-the-base.md` *Orchestrator: a merge of the base into the branch* | The declared check on the pull request's head holds the broad gate (H3, H4), and the rulesets hold a person's merge (Q1). This is what the added job, key and wait take out in return. What the record caught is a failure of the suite before the pull request, which the check catches on the same tree; what it cost is 17 of the 88 withhold grounds of #2064, and a second broad run after each merge of the base. The record's reading at the base, `failing on base too`, has no stand-in: a declaring repository's base passed the same check before it merged, and a failure the diff does not reach is rerun once (*Scope* item 10). In a repository with no key nothing of it goes |

Framed 2026-12-21 by framer, before the build.
