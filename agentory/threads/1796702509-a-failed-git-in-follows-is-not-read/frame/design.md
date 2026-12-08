# Design: a failed git in follows is not read (#1885)

## Grounding

The tree as read at `8757ac56d`.

| Policy clause | What it fixes for this work |
|---|---|
| `skills/core/SKILL.md` *Judgment is not licence to skip a party*, the rows *No pull request without a cleared inspection*, *No fix that no round reads* and *No inspection without the broad run* | The inspection arm, the records arm and the broad gate arm hold these three invariants, and each asks the reading of the commits after a recorded commit (`skills/code-review/scripts/chain_check.py#follows`). A reading git did not answer passes none of them (*Scope* items 1 and 2, S2 to S4). |
| `docs/running/what-a-script-gates.md` *Which gate a script holds* | The runners read no exit code unless asked, and for `merge-base --is-ancestor` exit 1 is an answer. So the reading reads each exit itself: exit 1 of the two commands G2 names stays an answer, and every other non-zero exit is no answer (*Scope* item 1, H1). A git that does not start or finish stays `lib/gitcmd.py#Unrun`, which every reader already answers. |
| `docs/forms/the-inspection.md` *The three states* | A newest block whose reading git did not answer is *not cleared*, and the arm's message names that state in its words (S2). A merge whose resolution cannot be read stays a lapse, as the section states, so `lib/merge_resolution.py` is out of scope. The section's list of the *not cleared* cases gains this case (`## Rule changes`, item 1). |
| `docs/forms/the-inspection.md` *The inspection*, the paragraph on the inspection mark | A reading that cannot be read puts no mark and is named, as a base git cannot resolve is named today (S5, `## Rule changes`, item 2). |
| `docs/running/what-a-script-gates.md` *The checks*, the rows of the `PreToolUse` hook, `agentic path` and `agentic pr-merge` | The hook keeps a work item whose reading was not read (S6, `## Rule changes`, item 3). `agentic path` draws no step to come and says so on stderr where whether the inspection has lapsed is not read, as its row already states (S7). `agentic pr-merge` resolves the base before it asks the inspection arm, and a base git cannot resolve stays its exit 2 (`frame/plan.md` *Alternatives considered*, the rows on the base reads). |

| # | Fact | Shown by |
|---|---|---|
| G1 | **The defect.** In a scratch repository whose branch holds a commit touching `code.py` after the inspected commit, the reading answers `('after', <commit>, 'code.py')` against a base that resolves. Against a base `rev-list` cannot resolve, where `rev-list` exits 128, `follows` and `follows_inspection` both answer `None`. With the later commit's tree object removed, `diff-tree` on that commit exits 128 with `fatal: unable to read tree`, `rev-list` still lists the commit, and `follows` answers `None`. `None` is the answer for "only the allowed paths follow". | executed: `python3 -I test_tmp_follows.py` in `<scratch>/frame/`, loading `skills/code-review/scripts/chain_check.py` from a `git clone --no-local` of the worktree at `8757ac56d`, git 2.50.1 |
| G2 | **The exit codes the reading meets.** `git rev-parse --verify --quiet <name>^{commit}` exits 1 for a name that resolves to nothing, and exits 1 for a tree asked as a commit. `git merge-base --is-ancestor` exits 0 for an ancestor, 1 for a commit that is not one, and 128 for a name that is no commit. `git rev-list` exits 128 for a bad revision. | executed: the same probe, its first block |
| G3 | **The git commands the reading starts**, found by taking `follows` apart (contract rule 12, its second method): `rev-parse --verify --quiet` of the asked commit; `merge-base --is-ancestor` of that commit and HEAD, through `lib/gitcmd.py#is_ancestor`, which answers a bool and reads exit 128 as "not an ancestor"; one `rev-list` of the commits after it, with or without merges; one `diff-tree` for each listed commit that is no merge, through `chain_check.py#touched`, which answers `None` for a non-zero exit, read by `follows` as no path; and for each merge, `lib/merge_resolution.py#read`, which already reads its exits and answers a merge it cannot read. | read: `skills/code-review/scripts/chain_check.py`, `follows`, `touched` and `git`; `lib/gitcmd.py`, `is_ancestor`; `lib/merge_resolution.py`, its module docstring and `read` |
| G4 | **The readers of the reading**, listed by their calls (contract rule 12, its first method): the records arm, the broad gate arm and the inspection arm of `chain_check.py`; `skills/code-review/scripts/pr_body.py#cleared_at_head`, read by `inspection_mark` and by `hooks/ask-under-automation.py`; `skills/code-review/scripts/run_path.py`, which asks the reading for a lapse and asks the records arm and the broad gate arm for the steps owed; and `skills/code-review/scripts/pr_merge.py`, which asks the inspection arm. `lib/record_history.py` holds an unrelated function of the same name. | executed: `git grep -n -E 'CHAIN\.(records\|broad_gate\|inspection\|follows\w*\|touched\|records_only\|LATER\|BEHIND)\b\|\bfollows\(\|follows_inspection\(\|records_only\(\|touched\(' -- lib hooks skills .github evals` at `8757ac56d` |
| G5 | **Structural assumption of H1: an answer that is not `None` and not in `chain_check.py#LATER` already reaches a refusal or a named note in each reader of G4.** The inspection arm refuses it opening with the *not cleared* words; the records arm and the broad gate arm refuse it in `follows_reason`'s sentence; `cleared_at_head` answers not cleared; `run_path.py`'s lapse reading answers "not read" with `follows_reason`'s sentence; its round and gate readings draw nothing owed unless the arm's sentence holds the words of `VERIFYING_ROUND` or of `BEHIND`. A new answer of that kind therefore needs a sentence in `follows_reason` and a note in `cleared_at_head`, and no reader's branch changes. | read: `chain_check.py`, `records`, `broad_gate`, `inspection`, `follows_reason`; `pr_body.py`, `cleared_at_head`; `run_path.py`, `_lapsed`, `_round_owed`, `_gate_owed` |
| G6 | **What a reader does where the reading raises.** The hook catches every `Exception` and `SystemExit` around `cleared_at_head`. `run_path.py`'s round and gate readings catch `Exception` alone, and `lib/gitcmd.py#Failed` is a `SystemExit`, so a raise there would end `agentic path`, which its row says exits 0 whatever it read. `pr_body.py#inspection_mark`'s docstring says nothing in the mark refuses. | read: `hooks/ask-under-automation.py`, `_ended`; `run_path.py`, `_round_owed` and `_gate_owed`; `lib/gitcmd.py`, `Failed`; `pr_body.py`, `inspection_mark` |
| G7 | **The base is resolved before the reading in three readers.** `cleared_at_head`, `run_path.py`'s lapse reading and `pr_merge.py`'s read 6 each resolve the base first and answer a base that does not resolve in their own words, and `chain_check.py#main` refuses a `--baseline` that does not resolve. So in these readers a git failure reaches `follows` through another cause, such as the missing object of G1. | read: the three units named; `chain_check.py`, `_checked` |
| G8 | **`lib/gitcmd.py#is_ancestor` has other callers**: `skills/verify/scripts/stamp.py`, `skills/settle/scripts/settle.py`, `skills/settle/scripts/rule_changes.py`, `lib/record_history.py`, `.github/scripts/plugin_directory_check.py`, and `chain_check.py#verdict_problems`. | executed: `git grep -n -E 'is_ancestor\(' -- . ':!agentory'` at `8757ac56d` |
| G9 | **The sentences that state the old answer.** The search printed three lines: `hooks/ask-under-automation.py:77`, `skills/code-review/scripts/pr_body.py:854` and `skills/code-review/scripts/pr_merge.py:92`. Each is a `## Removes` row, so no line is kept. The search is a sample under contract rule 12. | executed: `git grep -n -E 'would list no later\|no later commit\|lists no commit after' 8757ac56d -- . ':!agentory'` |
| G10 | **What a check of the tree holds the commit to.** `agentory/config.json` holds no `File length` key, so no file's length is limited. The `Document token ceiling` of 25000 is read at the settle. `docs/running/what-a-script-gates.md` measures 5224 words and `docs/forms/the-inspection.md` 2594, and `## Rule changes` adds one clause to each. | read: `agentory/config.json`. executed: `wc -w` of the two files at `8757ac56d` |

## Scope

In:

1. **The reading reads the exit of each git command it starts** (G3), in `skills/code-review/scripts/chain_check.py`. Exit 0 gives the answer as today. Exit 1 of `rev-parse --verify --quiet` stays `unseen`, and exit 1 of `merge-base --is-ancestor` stays `off`. Every other non-zero exit of those two, and every non-zero exit of `rev-list` and of `diff-tree`, is H1's new answer, and the reading stops there. `lib/merge_resolution.py`'s answer for a merge, and `Unrun` for a git that does not start or finish, stay as they are. S1.
2. **`follows_reason` states the new answer** in the sentence the three arms of `chain_check.py` refuse with, naming git's line. S2, S3, S4.
3. **`agentic pr-body`'s reading of a cleared inspection** (`skills/code-review/scripts/pr_body.py`) answers not cleared with a note for the new answer, and the docstrings of `cleared_at_head` and `inspection_mark` state it. S5.
4. **The hook's docstring** (`hooks/ask-under-automation.py`) states that a git command of that reading that exits non-zero keeps the work item, and drops the wrong allow G9 printed. The hook's code is unchanged, since it reads `cleared_at_head`'s answer (G6). S6.
5. **`agentic path`'s lapse reading** (`skills/code-review/scripts/run_path.py`) answers "not read" for the new answer through `follows_reason`, and its docstring names the case. S7, S8.
6. **`pr_merge.py`'s module docstring** states that its read 6 refuses at exit 1 where the inspection arm names a reading git did not answer, and gives exit 2 for a base git cannot resolve the reason that the inspection cannot be read against it, in place of the sentence G9 printed. S2.
7. **The policy sentences** of `## Rule changes`.

Out:

- **The other readers of `touched` and of `git()` in `chain_check.py`.** `records_only` reads a `diff-tree` that exits non-zero as "not records alone", and `verdict_problems` reads it as a commit that changed no path the finding names. Both refuse, so neither passes a gate on a fact not read. Other calls of `git()` there read `None` in their own ways. The issue asks for `follows`, and these are other readings. The list is a sample under contract rule 12.
- **`lib/gitcmd.py#is_ancestor`'s answer to its other callers** (G8), which reads exit 128 as "not an ancestor". The reading of item 1 reads its own ancestry check's exit, and the other callers keep theirs (`frame/plan.md` *Alternatives considered*).
- **`skills/verify/scripts/stamp.py`'s reading of a lapse**, which asks `is_ancestor` and not `follows`.
- **What `agentic path` says where the records arm or the broad gate arm answers H1's new answer.** The drawing draws no round and no run of the gate to come for it, as at `8757ac56d`, and writes no line (S8). `agentic path` gates nothing, and naming the arm's answer on stderr is a change to the drawing that the issue does not ask for.
- **An older build.** The pull request's check runs the release a gate record's `plugin:` line names (`docs/running/what-a-script-gates.md` *The checks*, the row of `checks_release.py`). A work item gated under a release without this work is judged by that release's reading.
- **Concurrent runs and interruption.** Every reader of G4 writes nothing to the tree or to a ref, so two runs at once, or a run stopped part way, leave nothing to repair.

## User scenarios & acceptance *(mandatory)*

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1. The reading reads each exit | Given a commit asked about and a git command of G3 that exits non-zero with an exit that is no answer by *Scope* item 1, when the reading runs, then it answers H1's new answer naming that command's line, and never `None`. Where `rev-parse` exits 1 it answers `unseen`, and where `merge-base --is-ancestor` exits 1 it answers `off`, as today. Where every command exits 0 it answers as at `8757ac56d` | Cases of `tests/skills/test_chain_check.py`: one for the `rev-list` failure and one for the `diff-tree` failure, each seen red at `8757ac56d` answering `None`; one for an exit of `rev-parse` and one for an exit of `merge-base`, each other than 0 and 1, seen red at `8757ac56d` answering `unseen` and `off` |
| S2. The inspection arm | Given a newest verdict block of `inspection.md`, reading `cleared` or any other verdict, whose reading git did not answer, when the pull request's check or `agentic pr-merge` asks the inspection arm, then the arm names one problem at `inspection.md` line 0 that opens with `the work item is not cleared` and names git's line. A ready pull request fails on it, a draft prints it, and `agentic pr-merge` refuses at exit 1 naming it and merges nothing. The problem says neither that the inspection has lapsed nor that the inspector runs again | A case of `tests/skills/test_chain_check.py` seen red at `8757ac56d`; `agentic pr-merge`'s refusal on an arm problem is its existing case in `tests/skills/test_pr_merge.py` |
| S3. The records arm | Given a last round record whose `target:` commit's reading git did not answer, when the records arm runs, then it names one problem at that record, line 0, naming git's line and not in the words of `VERIFYING_ROUND` | A case of `tests/skills/test_chain_check.py` seen red at `8757ac56d` |
| S4. The broad gate arm | Given a newest run block of `trail/gate.md` whose reading git did not answer, when the broad gate arm runs, then it names one problem at `trail/gate.md` line 0 naming git's line, and not in the words `the newest gate run is behind HEAD` | A case of `tests/skills/test_chain_check.py` seen red at `8757ac56d` |
| S5. `agentic pr-body`'s mark | Given the `Pull request inspection mark` key reading `yes` and a newest block reading `cleared` whose reading git did not answer, when `agentic pr-body` composes the body, then it writes no mark, and the line it prints about the mark, as it prints the note on a base it cannot resolve, says that whether the inspection has lapsed is not read, names git's line and ends with the words of `pr_body.py#NO_MARK`. The rest of the body is composed as before | A case of `tests/skills/test_pr_body.py` seen red at `8757ac56d` |
| S6. The hook | Given a work item whose `Automation` row does not read `no`, whose `Branch` row names the branch checked out, and whose newest block reads `cleared` with a reading git did not answer, when a session calls `AskUserQuestion` with a question that holds no marker, then the hook refuses the call, as it does for a work item with no `inspection.md` | A case of `tests/hooks/test_ask_under_automation.py` seen red at `8757ac56d` |
| S7. `agentic path`'s lapse | Given a newest block reading `cleared` whose reading git did not answer, on the branch the `Branch` row names, when `agentic path` runs, then it draws no step to come, the drawing ends as the verdict reads, one line on stderr opening `agentic path:` says whether the inspection has lapsed was not read and names git's line, and the command exits 0 | A case of `tests/skills/test_run_path.py` seen red at `8757ac56d` |
| S8. `agentic path`'s round and gate | Given a last round record or a newest gate run whose reading git did not answer, when `agentic path` runs, then it draws no round and no run of the gate to come for it and writes no line about it, as at `8757ac56d` | A case of `tests/skills/test_run_path.py`, green at `8757ac56d` and at the build's commit |
| S9. Nothing fails | Given a repository where every git command of the reading exits 0, when any reader of G4 runs, then it answers as at `8757ac56d` | The existing cases of the suites phase 1 names, kept green |

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | **The answer of `chain_check.py#follows`.** It stays `None` or a triple `(kind, <commit>, <text>)`. The kinds `unseen`, `off`, `after`, `merged` and `unread` keep their meaning, and `chain_check.py#LATER` keeps its three members. One new kind answers a git command of the reading that exits non-zero with an exit that is no answer (*Scope* item 1). Its `<text>` is git's line in the form `lib/gitcmd.py#Exited` gives a line: the command, `exited <code>` and git's first line on stderr. The new kind is not a member of `LATER` | The readers of G4; the builds of #1884 and #1888, which change the records arm, the broad gate arm and the inspection arm that read it |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The three states
  from: a block that does not parse, or a commit HEAD does not descend from.
  to: a block that does not parse, a commit HEAD does not descend from, or a
    commit whose later commits git does not read, where a command of that
    reading other than the one that reads a merge's resolution exits
    non-zero, since whether the inspection has lapsed is then not read.
- change
  file: docs/forms/the-inspection.md
  section: The inspection
  from: A base that git cannot resolve there, and a cleared commit that checkout's HEAD does not hold, put no mark either, and are named, since whether the inspection has lapsed cannot then be read.
  to: A base that git cannot resolve there, a cleared commit that
    checkout's HEAD does not hold, and a command of the reading of the
    commits after that commit that exits non-zero there, other than the one
    that reads a merge's resolution, put no mark either, and are named,
    since whether the inspection has lapsed cannot then be read.
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: or a git command of that reading does not start;
  to: or a git command of that reading does not start or exits non-zero;

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The wrong allow "where the `rev-list` or a `diff-tree` that `follows` starts exits non-zero, which it reads as no later commit" | `hooks/ask-under-automation.py`, its module docstring | Nowhere: the hook no longer allows there (S6), and *Scope* item 4 states what it does |
| The reason "where `follows` would list no later commit" given for naming a base it cannot resolve | `skills/code-review/scripts/pr_body.py#cleared_at_head`, its docstring | The base is still named (`frame/plan.md` *Alternatives considered*, the rows on the base reads), for the reason that whether the inspection has lapsed cannot be read against it |
| The reason "against it `chain_check.py#follows` lists no commit after the inspection, and would clear an inspection a later commit lapsed" given for exit 2 on a base git cannot resolve | `skills/code-review/scripts/pr_merge.py`, its module docstring | The exit 2 stays, with the reason *Scope* item 6 gives |

Framed 2026-12-08 by framer, before the build.
