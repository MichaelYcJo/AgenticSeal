# Design: a merge after the inspection lapses it where its resolution changed a path no party read (#1709)

## Grounding

The tree as read at `4d5b4cfb2`.

| Policy clause | What it fixes for this work |
|---|---|
| `docs/forms/the-inspection.md` *The three states* | A body carries the inspection mark only where the work item is cleared, and a message that describes a state names it in the section's words. So the mark's reader takes the same reading as the inspection arm (*Scope* item 2), and the refusal opens with the words for *lapsed* (H2). |
| `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | The pull request's checks stand in for the broad run after a merge "whatever the command above names". A broad gate arm that refused a merge resolved by hand would take that stand-in away, so the broad gate arm is out (*Scope* item 3). |
| `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* | A work item whose subject is the code states the rules it changes in `## Rule changes`, for the settle. This work's subject is a check's reading, so the sentences of the policy root go there (*Scope* item 6), and `frame/questions.md` Q1 holds the issue's third *Done when* line against it. |
| `skills/core/SKILL.md` *The rule a mechanism is kept against* | A script holds a gate only on a fact it reads exactly and carries no list of spellings. So the reading takes a merge's parents from git and never from the words of the warning git prints (H1). |

Each row below is a fact a *Scope* edge, a decision or the phase's order stands on.

| # | Fact | Label, and what gave it |
|---|---|---|
| G1 | `skills/code-review/scripts/chain_check.py#follows` lists the commits after a commit with `git rev-list --reverse --no-merges HEAD ^<commit> ^<base>`. Its callers outside `tests/` are the records arm, the broad gate arm and the inspection arm of the same file, and `skills/code-review/scripts/pr_body.py#cleared_at_head`. The inspection arm and `cleared_at_head` both ask it with `only=CLOSING_RECORDS`. | executed: `git grep -n 'follows(' 4d5b4cfb2 -- '*.py' ':!tests'`; read: the four call sites |
| G2 | `hooks/ask-under-automation.py` reads whether a run has ended through `pr_body.py#cleared_at_head`, and `pr_body.py` reads the inspection mark through the same unit. | read: both files |
| G3 | `skills/code-review/scripts/pr_merge.py` takes its read 6 from `chain_check.py#inspection` and prints each problem the arm names. Where read 3 refuses because HEAD is not the pull request's head, read 6 is still made, and the command returns before reads 7 to 9 and before `gh pr merge`. | read: `skills/code-review/scripts/pr_merge.py`, the unit that makes reads 1 to 9 |
| G4 | `git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>` on git 2.50.1: exit 0 and no output for a clean merge; exit 0 and the path for a conflict resolved by hand to one parent's side; exit 0 and the path for a clean merge with an edit added before the commit; exit 0 and the one line `diff: warning: Skipping remerge-diff for octopus merges.` on stdout for a merge of three parents; exit 128 for a ref git cannot resolve. On a commit with one parent it prints that commit's own paths, so the command is asked of merges alone. | executed: `test_tmp_remerge.sh` under the framer's scratch directory, on a repository it built there |
| G5 | The test merges GitHub makes for open pull requests remerge to an empty listing: of 40 `refs/pull/<N>/merge` commits of `actions/checkout` fetched on 2026-12-02, the command printed nothing for 40 and failed for none. This repository had no open pull request and no such ref on that date (`gh pr list --state open`, `git ls-remote origin 'refs/pull/*/merge'`), so another public repository was read. | executed: `test_tmp_github_merges.sh` under the framer's scratch directory |
| G6 | `.github/workflows/hygiene.yml` checks out with `fetch-depth: 0` and no `ref`, so at a pull request HEAD is GitHub's test merge, and runs `chain_check.py --baseline origin/<base>`. `templates/setup/hygiene.yml` checks out with `fetch-depth: 0` too. So at every pull request the reading of *Scope* item 2 meets one merge commit, GitHub's own, which G5 shows it reads as clean. | read: both workflow files |
| G7 | `lib/small_change.py#read` lists the tail with `--no-merges` and reads a tail with no counted path as small. The records arm drops its refusal of a commit after the last round where the tail is small. So a records arm that listed a merge would pass a tail holding the merge alone. | read: `lib/small_change.py`, `chain_check.py#records` |
| G8 | `--remerge-diff` arrived in git 2.36: git's release notes for 2.36.0 name it and those for 2.35.0 do not. `lib/gitcmd.py#OLDEST` is `(2, 30)`, and `skills/implement/scripts/range_read.py` is the one script that refuses an older git. | executed: `gh api -H 'Accept: application/vnd.github.raw' 'repos/git/git/contents/Documentation/RelNotes/<v>.txt?ref=v2.40.0'` for both versions; `git grep -n 'older(' -- lib skills hooks` |
| G9 | The read takes under 0.02 s on each of the four newest merge commits HEAD holds, and leaves no temporary directory under `.git/objects`. | executed: `time git show --remerge-diff …` in a `git clone --no-local` under the framer's scratch directory |
| G10 | The clause of `pr_merge.py`'s docstring the issue quotes, that the command "would clear an inspection a later commit lapsed", is about a base git cannot resolve, and stays true after this work. The bullet it stands in, **The inspection is the inspection arm's own reading**, is the place that says what the arm reads of a merge. | read: the module docstring |
| G11 | The sentence of `docs/forms/the-inspection.md` *The three states* on a merge of the base was written by a settle, `1d1d9b1f8`, from #1689's rule change, not by #1689's own pull request. | executed: `git log --oneline -S'A merge of the base is not' -- docs/forms/the-inspection.md` |
| G12 | The `git grep` of phase 1's *Verified by* cell in `frame/plan.md`, run without its `diff`, prints three lines at `4d5b4cfb2`: one of `docs/releasing/branch-and-release.md`, which `frame/keep-1.txt` keeps, one of `hooks/ask-under-automation.py` and one of `skills/code-review/orchestration.md`, which *Scope* item 5 rewrites. | executed: that `git grep` piped to `LC_ALL=C sort`, from the top level at `4d5b4cfb2` |
| G13 | #1692's frame, read at `ed18ae19b` on 2026-12-02, changes `skills/verify/scripts/stamp.py`, `docs/checks/the-stamp.md`, `skills/code-review/gate-to-pull-request.md` and the stamp's test files, and reads `chain_check.py` through its `FIELDS` reader alone. #1731's work item held a routing record and an uncommitted skeleton on that date, and its issue names `skills/implement/orchestration.md` alone. | read: #1692's `frame/design.md` and `frame/plan.md` in its worktree; `gh issue view 1731` |

## Scope

1. **The reading of what a merge's resolution changed is a module of its own, `lib/merge_resolution.py`.** Its subject is one input, a merge commit, and one judgment, which paths the merge's resolution changed or that it cannot be read. H1 states the command and the judgment. The units inside it are the build's.
2. **The inspection's two readers take that reading for each merge after the inspection's commit.** They are `chain_check.py#inspection` and `pr_body.py#cleared_at_head` (G1). A merge after the inspection's commit is a merge commit that HEAD holds and that neither that commit nor the base holds. Such a merge lapses a cleared inspection as a commit of the branch's own does: where its resolution changed a path other than the closing records, or where it cannot be read (S1, S3 to S5). Both readers get the answer from one unit of `chain_check.py`, so the arm and the mark cannot differ (S7). A merge the command prints nothing for leaves the inspection cleared (S2).
3. **The records arm and the broad gate arm read no merge, as before.** `follows` asked as those two arms ask it answers as it does at `4d5b4cfb2` (S8). So `agents/inspector.md` step 1, the docstring of `lib/small_change.py` and the core's invariant rows, which cite that reading, stand unchanged. `frame/plan.md` *Alternatives considered* holds why.
4. **The refusal names the merge.** H2 states what the line holds. `agentic pr-merge` prints it through its read 6 and merges nothing (S6), with no change to its code (G3).
5. **The texts that state the old fact are rewritten in place, in the phase's commit.**
   - `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*, the paragraph opening **What a merge owes a round is read from the merge commit**: the orchestrator still runs the command and still spawns the round. Its reason becomes that the records arm and the broad gate arm list commits with `--no-merges` and read no merge commit, while the inspection arm reads the same command for each merge after the inspection's commit. The paragraph keeps the flag's name, so the case that holds it stays.
   - The same section, the paragraph opening **A merge after the inspector's verdict owes**: where the command names a path other than the closing records, or the merge cannot be read, the paragraph says the inspection has lapsed and names its readers, the inspection arm at the pull request, the mark `agentic pr-body` composes and `agentic pr-merge`. It keeps what a merge that names nothing leaves standing.
   - `skills/code-review/scripts/pr_merge.py`, the docstring's bullet **The inspection is the inspection arm's own reading**: it says which merge of the base lapses the inspection and that the command then refuses (G10).
   - `hooks/ask-under-automation.py`, the module docstring: the wrong allow after a merge whose resolution changed something goes, and the sentence listing the git commands the reading starts states the reading as built.
   - The docstrings of each unit this work changes, and the docstring of the case in `tests/text/test_the_rules_have_one_owner.py` that says the chain check reads no merge commit.
6. **The sentences of the policy root are carried by `## Rule changes`.** They are in `docs/forms/the-inspection.md`, `docs/releasing/branch-and-release.md` and `docs/running/what-a-script-gates.md`. The build edits no file of the policy root. So the search of phase 1 keeps one line, the sentence of `docs/releasing/branch-and-release.md` that the second item of `## Rule changes` rewrites at the settle, and `frame/keep-1.txt` holds it. `frame/questions.md` Q1 holds the other way.
7. **Out of scope.**
   - A script that sends a merge's resolution to a round. The round stays the orchestrator's to spawn from the same command. The issue asks for the inspection, and G7 shows what a records arm would need first: a count of a resolution's lines in `lib/small_change.py`, which is a change to the rule of a small last pass.
   - The broad gate arm, by the stand-in the second row of the table above cites.
   - `skills/core/SKILL.md`, `agents/inspector.md` and `agents/proofer.md`. No sentence of theirs says the orchestrator alone catches the merge, and each stays true under item 3.
   - A higher floor for git. On a git older than 2.36 the command fails, and the merge is read as one that cannot be read (S5, G8).
   - An exemption for GitHub's test merge at a pull request (G5, G6).
   - `agentory/follow-up.md`. Its row from #1631 measures what merges cost and waits on no part of this work.

## User scenarios & acceptance *(mandatory)*

Each scenario starts from a work item whose newest verdict block reads `cleared` at a commit of its branch, unless it says otherwise. "Refuses" means the inspection arm returns the problem of H2 and `chain_check.py`, started as a process against a ready pull request or under `--inspecting`, exits 1.

| Scenario | Given / When / Then | Verifiable how |
|---|---|---|
| S1 a merge resolved by hand | The base and the branch both change a file outside the work item's records, and the branch merges the base with the conflict resolved by hand. Then the arm refuses, and the line is H2's. | a case over a repository git built, in the module of `chain_check.py`'s cases; the run on the real path of phase 1 |
| S2 a clean merge | The branch merges a base that moved in other files, and git makes the merge on its own. Then the arm names no problem, as #1689 made it. | the case of that module that reads the arms across a merge of the base, which stays green; the run on the real path of phase 1 |
| S3 a resolution inside the closing records | The merge's resolution changed `trail/gate.md` or `inspection.md` of the work item and no other path. Then the arm names no problem. A resolution that changed another file of the work item's records refuses, as a commit touching that file does. | cases over H1's reading with each listing |
| S4 a merge of more than two parents | A merge of three parents follows the inspection. Then the arm refuses, the line says the merge cannot be read and why, and no word of git's warning decides it. | a case over a repository git built; shown red with the parent count left unread |
| S5 the command fails | The command exits non-zero for a merge after the inspection, as on a git older than 2.36. Then the arm refuses, and the line holds the first line git wrote to stderr. | a case with git's answer for that command replaced by a failing one |
| S6 `agentic pr-merge` | The pull request's head, or the checkout, holds S1's merge. Then `agentic pr-merge <N>` exits 1, prints H2's line, and calls no `gh pr merge`. | a case in the module of `pr_merge.py`'s cases, over a real repository and the real `chain_check.py`, with `gh` answered by that module's stand-in; `frame/questions.md` Q2 holds the run with the real `gh` |
| S7 the mark and the hook | In S1, S4 and S5, `cleared_at_head` answers that the work item is not cleared. So `agentic pr-body` composes no inspection mark, and the hook keeps the work item and refuses a question with no stated reason. In S2 both read cleared. | cases in the modules of `pr_body.py`'s and the hook's cases |
| S8 the other two arms | S1's merge follows the newest gate run and the last round's `target:`. Then the broad gate arm and the records arm name no problem for it. | a case for each arm, beside the existing cases that read those arms across a merge of the base |
| S9 an inspection after the merge | The inspector clears again at the merge commit of S1 or after it. Then the arm names no problem: a merge the inspection's commit holds is not read. | a case |
| S10 GitHub's test merge | HEAD is a merge of the branch into the base that git made on its own, as CI checks out. Then the arm names no problem. | the existing case of `chain_check.py`'s module that accepts the body at a merge past a later base commit, which stays green |
| S11 two releases of the plugin | The check at the pull request holds this work and the installed plugin does not, or the other way round. Then the side that holds it refuses S1's merge and the other does not. Where the installed side is the older, the body it wrote carries a mark the check's composition lacks, so the body arm refuses beside the inspection arm, and the inspector's next run clears both. | read by the proofer; no case can hold two releases |
| S12 the texts | The owner section of `skills/code-review/orchestration.md` names `chain_check.py#inspection` as a reader of the command, and no file the plugin ships outside the policy root says the chain check reads no merge commit after the inspection. | a text case that reads the section in the tree; the search of phase 1, whose kept line is the policy root's |

Concurrent runs and an interrupted run need no scenario: the reading writes nothing to the tree or to a ref, and keeps nothing between two runs (G9).

## Data & interfaces

| # | Handover | Read by |
|---|---|---|
| H1 | The reading of one merge commit. The command is `git show --remerge-diff --ignore-submodules=none --format= --name-only <merge>`, the one the owner section gives the orchestrator. A merge of exactly two parents for which the command exits 0 changed the paths the command prints, and none where it prints nothing. A merge of more than two parents cannot be read, and the reading takes the parents from git's own listing of the commit, never from the warning. A merge for which the command exits non-zero cannot be read. A merge that cannot be read counts as one whose resolution changed a path outside what may follow the inspection. | the orchestrator and the proofer, who run the same command on the merge and must get the script's answer; `chain_check.py` |
| H2 | The inspection arm's problem for a cleared inspection that such a merge lapsed. It stands at the work item's `inspection.md`, line 0. Its message opens with `the inspection has lapsed`, the words `chain_check.py#LAPSED` holds. It then names the merge by the first eight characters of its commit and says it is a merge. It names one path its resolution changed outside the closing records, or says the resolution could not be read and why: more than two parents, or the first line git wrote to stderr. It cites `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* for what the merge owes, and ends by saying the inspector runs again. | the orchestrator, at `agentic gate`, at the pull request's check and in `agentic pr-merge`'s output; a person reading the check's log |

## Rule changes

- change
  file: docs/forms/the-inspection.md
  section: The three states
  from: A merge of the base is not a commit of the branch's own: the base's commits it brings were each inspected in their own pull request, and it owes the inspector again only where its resolution changed a path other than the closing records, as `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* reads the merge commit.
  to: A merge of the base is not a commit of the branch's own: the base's commits it brings were each inspected in their own pull request. After such a merge the inspection has lapsed only where the merge's resolution changed a path other than the closing records, or where the resolution cannot be read. `chain_check.py` reads the resolution from the merge commit, with the command `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* gives the orchestrator, which prints nothing for a merge git made on its own. A merge of more than two parents, and one the command fails on, cannot be read.
- change
  file: docs/releasing/branch-and-release.md
  section: Work accumulates on a release branch
  from: The chain check reads no merge commit, so it passes that merge (`skills/code-review/scripts/chain_check.py#follows`).
  to: The chain check's records arm and broad gate arm read no merge commit, and its inspection arm reads only what the merge's resolution changed, so the check passes a merge git made on its own (`skills/code-review/scripts/chain_check.py#inspection`).
- change
  file: docs/running/what-a-script-gates.md
  section: The checks
  from: the branch's commits and `IADD-Routing` trailers;
  to: the branch's commits and `IADD-Routing` trailers; for the inspection, each merge commit after the commit it names, by its parents and by the paths `git show --remerge-diff` prints for it;

## Removes

| Removes | Coordinate | Where it lands, or why it can go |
|---|---|---|
| The orchestrator's reading as the one thing that says a merge after the verdict owes the inspector again. Its record as that catch is empty: the issue names no merge after an inspection that resolved a path by hand. | `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared* | The paragraphs *Scope* item 5 names say what `chain_check.py#inspection` reads. The orchestrator keeps the command for the round and for its row of *Judgments of the run*. |
| The clause that the chain check reads no merge commit | the same section; the docstring of the case in `tests/text/test_the_rules_have_one_owner.py` that holds the section's commands | Rewritten to the arms that read none and the arm that reads the resolution. |
| The wrong allow after a merge whose resolution changed something | `hooks/ask-under-automation.py`, the module docstring | `cleared_at_head` reads that merge as lapsed, so the hook keeps the work item (S7). |

Framed 2026-12-02 by framer, before the build.
