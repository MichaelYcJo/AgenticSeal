# Implementation Plan: a merge after the inspection lapses it where its resolution changed a path no party read (#1709)

## Technical context

The tree as read at `4d5b4cfb2`.

- `skills/code-review/scripts/chain_check.py`: the inspection arm, and the listing of what follows a commit that the arms share (`frame/design.md` G1).
- `skills/code-review/scripts/pr_body.py`: the reader of the inspection mark, which the hook `hooks/ask-under-automation.py` reads too (G1, G2).
- `skills/code-review/scripts/pr_merge.py`: its read 6, which this work changes by what the arm answers and not by its code (G3).
- `lib/small_change.py`: the count the records arm passes a small tail on (G7).
- `lib/gitcmd.py`: the git every script starts, and the oldest git the scripts are written for (G8).
- `skills/code-review/orchestration.md` *Orchestrator: the pull request opens once the work item is cleared*: the command, and what a merge owes.
- `.github/workflows/hygiene.yml` and `templates/setup/hygiene.yml`: the checkout the check runs in at a pull request (G6).
- What git answers for the command is G4 and G5.

## Alternatives considered

| Approach | Failure scenario | Verdict |
|---|---|---|
| The inspection's readers take the merge reading, and the other two arms do not: `chain_check.py#inspection` and `pr_body.py#cleared_at_head` ask it, through one unit of `chain_check.py` | A merge resolved by hand after the last round and before the inspection still reaches a round only through the orchestrator's reading. The inspector then reads the merged tree at HEAD, so a party reads the resolution either way. | chosen: the issue asks that the merge lapse the inspection, and each of the other two arms asks a question the reading does not answer. The broad gate arm asks whether the checks ran on this tree, and a clean merge moves the tree as much as one resolved by hand, which is why the owner section lets the pull request's checks stand in "whatever the command above names". The records arm passes a tail that is small by count, and `lib/small_change.py` counts no merge (G7). The premise that keeps `--no-merges` for those two arms was checked in both places. |
| The reading goes inside `follows` for every caller, replacing the `--no-merges` listing | At a pull request whose checks stood in for the broad run after a merge resolved by hand, the broad gate arm refuses: the newest gate run is behind the merge, and the rule gave that merge no local run. The orchestrator then runs the broad gate again for every such merge, the cost #1631 took out. In the records arm the merge is listed and then passed, because a tail holding the merge alone counts no path (G7), so the arm changes nothing until `lib/small_change.py` also counts a resolution's lines, a change to the rule of a small last pass that the issue does not ask. | rejected |
| The reading goes in the inspection arm alone, and `cleared_at_head` keeps the listing with no merge | After S1's merge the arm says the inspection has lapsed while `agentic pr-body` composes the inspection mark and the hook drops the work item as ended. `docs/forms/the-inspection.md` *The three states* gives the mark to a cleared work item alone. | rejected |
| The reading lives in `lib/merge_resolution.py` | A reader of `chain_check.py` opens a second file to see what a merge's listing is. | chosen: what a merge's resolution changed is one input and one judgment, and `chain_check.py` answers for the arms of the pull request's check, as `lib/small_change.py` holds the count beside it. |
| The reading is a unit of `chain_check.py`, beside the unit that lists a commit's paths | The file gains a second way of reading a commit, with its own failure rules, inside the module that judges every record of a work item, and the hook's reading loads it through two modules to reach it. | rejected |
| A merge of more than two parents is told by its parents, read from git | None found: git lists a commit's parents exactly. | chosen: the command exits 0 for such a merge and prints a warning in place of a listing (G4), and a script decides nothing on the words of a message (`skills/core/SKILL.md` *The rule a mechanism is kept against*). |
| A merge of more than two parents is told by the warning's line | Another release of git words the warning otherwise, the line is read as a path outside the records, and the refusal names a file that does not exist. | rejected |
| The oldest git stays 2.30, and a git older than 2.36 reads each merge after the inspection as one it cannot read | A runner whose git is older than 2.36 refuses every ready pull request at the inspection arm, since HEAD there is GitHub's test merge (G6). The line holds git's own error, which names the option. | chosen: a merge that cannot be read counts as changed, as the issue asks, and a refusal with git's error costs less than a check that passes a merge it did not read. |
| `lib/gitcmd.py#OLDEST` moves to 2.36 | `agentic range` refuses a git between 2.30 and 2.35 for a reading it does not make. | rejected |
| The check leaves out GitHub's test merge at a pull request | No fact the check reads tells that merge from one the orchestrator committed at HEAD, except the run's event payload, which is absent at `agentic gate` and `agentic pr-merge`. An exemption keyed on it leaves a merge at HEAD unread at the one place a hand-made merge is most likely to stand. G5 shows the exemption buys nothing. | rejected |
| The sentences of the policy root are carried by `## Rule changes` | Until the settle, the documents its items name state the old fact, and the issue's third *Done when* line reads as unmet for them. | chosen: `skills/implement/SKILL.md` *Document layout — two roots, three lifetimes* gives a work item whose subject is the code this route, and #1689's sentence reached `docs/forms/the-inspection.md` by it (G11). `frame/questions.md` Q1 puts it to a person. |
| The build rewrites those documents of the policy root in place | Two work items of one release that rewrite the same section each quote a text the other moved, which is the reason the layout gives for the route above. | rejected |
| A script sends a merge's resolution to a round | It needs the count of a resolution's lines in `lib/small_change.py` first (G7), and the inspector re-reads a lapsed work item either way. | rejected: `frame/design.md` *Scope* item 7. |
| A hook on the session's `git merge` call names the resolution when the merge is made | It reads a command's text, so a merge typed another way passes it, and it fires in the session and not at the pull request or at `agentic pr-merge`, where the gate stands. | rejected |
| How the two readers reach the reading: an argument of `follows`, or a unit beside it | — | left to the build: every caller is built in this phase (G1), and *Scope* item 3 fixes what the other two arms get, so no reader outside the phase sees the difference. |
| The shape of the answer a merge gets inside `chain_check.py` | — | left to the build: `pr_body.py` reads the answer in the same phase. The two answers that say the inspection's commit is not in this history keep their meaning there, which S7's cases hold. |
| An option added to H1's command that changes only how paths are separated or quoted | — | left to the build: the orchestrator's command and the script's then list the same paths. A printed line the reading cannot place under the work item's directory counts as outside it. |
| The words of H2's message beyond what H2 lists, and which follower it names where a commit and a merge both follow | — | left to the build: a reader acts on the state, the merge and the path, which H2 fixes. |
| Whether the text case holds the command as a literal or reads it from the module | — | left to the build: either fails where the section and the script state different commands. |

## Phases

| Phase | Stands on | Delivers | Verified by | Status |
|---|---|---|---|---|
| 1 | nothing | *Scope* items 1 to 5 of `frame/design.md`, with H1 and H2, the cases of S1 to S10 and S12, and the rows of `## Removes`, in one commit | **Suite.** `bin/test <files> -q`, the unit runner `CONTRIBUTING.md` gives a contributor, over the test files the build finds for the paths it changes. The eval harness is not reached: no file under `agents/` or `evals/` changes. **Search**, from the top level: `git grep --no-color --no-line-number -P 'reads no merge commit\|passes that merge\|resolution changed something and still owes' -- agents docs hooks lib skills templates tests ':!agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it' \| LC_ALL=C sort \| diff - agentory/threads/1796161678-a-merge-after-the-inspection-lapses-it/frame/keep-1.txt` prints nothing and exits 0 (G12). **Runs on the real path.** *Done when* 1, the arm: a case that starts `chain_check.py` as a process, as CI starts it, in a repository git built with S1's merge, exits 1 and prints H2's line. *Done when* 1, `agentic pr-merge`: the run with the real `gh` needs this work item's own open pull request, which no machine of the run has before the pull request opens, so the build holds S6 by its case and `frame/questions.md` Q2 holds the run. *Done when* 2: the same process over S2's merge exits 0. *Done when* 3: the text case of S12 reads `skills/code-review/orchestration.md` in the tree, and the search above reads the shipped files. | `ce7ada9d7` |

## Overlap with the release

The items read are #1731 and #1692, the two the spawn names, as they stood on 2026-12-02 (`frame/design.md` G13). Neither meets this work: #1731 changes `skills/implement/orchestration.md`, #1692 changes the stamp's script, its document and `skills/code-review/gate-to-pull-request.md`, and this work changes none of those files and adds no check that reads the whole tree. So either order of merge costs the same, and this work waits for neither.

## Operational impact

The inspection arm, `agentic pr-body`, `agentic pr-merge` and the hook start `git show --remerge-diff` for each merge commit after a cleared inspection's commit, and that option needs git 2.36 or newer (G8). On an older git the command fails, each such merge reads as one that cannot be read, and a ready pull request is refused at the inspection arm with git's error in the line, because HEAD at a pull request is GitHub's test merge (G6). No migration, environment variable or dependency is added. This pull request carries no version move.

## Judgments of the run

| Date | Judgment | Grounds | Judged against |
|---|---|---|---|
| 2026-12-02 | What did the reading of the frame against the issue propose? 0 proposals; agree 0, agree with a change 0, reject 0. | The reading read the frame at `927a979e7` against the issue's *Asked*, its *Rewritten in place, not added to* and its *Done when*. The policy-root sentences the third *Done when* item reaches go to the settle by `## Rule changes`, a section that outranks the ticket, and `frame/questions.md` Q1 holds the owner's choice with that default. | `skills/implement/orchestration.md` *The frame is read against the issue at the spawn* |
