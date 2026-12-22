# Review round 2: 1797918242-a-long-crafter-hands-over-at-a-commit

```aicd
target: cd9718f3b, fixes f67998acf..1055f596f
```

This verifying round reads the fix pass's commits 2da2903c2 to 1055f596f, together with the code they call. It also reads the records the range changed: the document, `changelog.md` and the orchestrator's frame rewrites 5503b2fd2 and cd9718f3b. In the commands below, `<transcripts>` is the directory of this repository's session transcripts that the document's *Method* names, `<scratch>` is this round's scratch directory, and `<items>` is the six work items' directory names that the document's command line lists.

## Findings

None.

## Confirmations

```aicd
confirms: round-1#1
```
What holds: `_is_commit` (`docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py:89-100`) now takes a call as a commit only where `git`, after a start, a space, `;`, `&`, `|`, `(` or `/`, and after options, is followed by `commit` as a whole word, in a command that runs no `git init`. The close lists what the replaced regex handled and which forms it keeps. `test_accepts_each_form_of_a_commit_as_the_hand_back_point` holds each kept form, and `test_refuses_a_probe_repository_and_a_grep_as_a_commit` holds each refused one. The round ran the fixed probe over the eight crafters and listed every call it takes as a commit. aad58b1a's commits are calls 20, 22, 31, 41, 48 and 51, the six real commits round 1 found. The probe run as the *Method* gives prints every figure of the document's items 1 to 9 and both tables as the document states them. Round 1's statement search, run again, now prints only the new figures and the framer's dated count in `frame/grounding.md`, apart from the nit below. Round 1 wrote that seven crafters' matches were all commits in their worktrees. That was wrong: crafter a7a7f19e's calls 23 and 24 commit in a clone under its scratch directory (`C=$S/clone`), as the close says and the document now states under *What it did not establish*.

```aicd
confirms: round-1#2
```
What holds: the hand-back at the next commit now falls only where `i > noticed` (`probe.py:177-179`), as M3 and row S3 state. `test_refuses_a_commit_in_the_call_that_gives_the_notice` holds it. The compaction case's commit stands at a later call, and the case's +0.16 M follows from 210,000 shed less the 50,000 start. The document's next-commit columns and items 6 and 9 match what the probe prints at the target.

What matched: the fix diff touches no seam. The probe still imports nothing of the tree, and its cases reach it only through its command line.

What matched: the census exemption the fix pass added at `tests/docs/test_2026_12_22_at_what_context_a_handover_to_a_fresh_crafter_pays_probe.py:129` takes the form `tests/censuses.py` reads (`EXEMPTION`, line 38). Its reason holds: `USER_PATH_RE` reads the macOS home-directory alternative of the S5 pattern, followed by its `|`, as a user path, and the pattern names no machine.

One new risk in the fix diff is no finding. The option-argument pattern `(?:"[^"]*"|'[^']*'|\S)+` inside `_is_commit` can match a run of quotes in more than one way, so its backtracking grows exponentially. `test_tmp_regex2.py` timed `git -c` followed by 14 pairs of empty quotes at 0.08 s, rising about eightfold for every two pairs. The first probe, at 20 and 22 pairs, did not finish within 120 s. No transcript of the measure holds such a command, and the probe finished over all of them, so no figure and no reader is affected. Writing the last alternative as `[^\s"']` would remove the ambiguity, if the probe is ever pointed at other transcripts.

## Nits

| What differs | Location |
|---|---|
| *Not established* says the simulation takes the start "from three crafters"; the document and E2 say four | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/frame/design.md:37` |
| E9 says the priced loss of both hand-back points is smallest at 250,000. Under the hand-back two calls after the notice, the median-start loss is 0.30 M at 250,000 and 0.19 M at 275,000. The document's item 9 states it rightly, as smaller at 250,000 than at 225,000 | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/frame/design.md:24` |
| The third row of *Alternatives dropped* keeps the framer's figures, seven or more handovers and 7.9 %, without the "as the probe counts" label the two rows above it now carry, beside the new 137 k. The probe at the target prints 6 handovers and 7.6 % at 200,000 | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/frame/grounding.md:79` |

## Not judged

| What | Location | Who answers |
|---|---|---|
| Whether the issue's *Done when* 2 may go unbuilt. The issue asks for the hook, the hand-back's list and the orchestrator's step, and the frame ends the work at the measure by Q1's default. Q1 now cites the corrected figures | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/frame/questions.md` Q1 | the owner, through the orchestrator |
| The full suite, the repository-wide lint and the typecheck over the branch, `unverified` | `agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/gaps.md` *Not verified* | the orchestrator's broad run |

## Probes

| Command | Result |
|---|---|
| `python3 -I docs/experiments/2026-12-22-at-what-context-a-handover-to-a-fresh-crafter-pays/probe.py <transcripts> 1797893000 <items>`, in the clone at cd9718f3b | exit 0. 4 starts, median 136,629 / 958,378 / 297,682. F4 at 250 reads 2 (2), +2.36 M, -0.17 M. Every figure of the document's items 1 to 9 and both tables, as stated |
| a listing, in the clone, of each call the fixed `_is_commit` takes as a commit for the eight crafters over `<transcripts>` | aad58b1a: 20, 22, 31, 41, 48, 51. a7a7f19e: 19, 23, 24, 29, where calls 23 and 24 set `C=$S/clone` and commit in a scratch clone. The other six are unchanged from round 1's listing |
| the `git grep` of the `evidence:` line of `round-1.md` finding 1, at cd9718f3b, with the pathspec `':!agentory/threads/1797918242-a-long-crafter-hands-over-at-a-commit/trail/rounds'` added | new figures in the document, E7 and Q1. The framer's dated table in `frame/grounding.md`. `frame/design.md:37`, the first nit |
| `timeout 120 python3 -I <scratch>/test_tmp_regex.py` | exit 124. Its buffered output was lost at the timeout, on the 20- and 22-pair quote inputs |
| `timeout 120 python3 -I -u <scratch>/test_tmp_regex2.py`, the same probe with 8 to 14 pairs | exit 0. Eight commands gave the expected answer, among them a quoted `-C` path, a heredoc commit, `$(git commit)`, `echo 'git commit'`, `git log … commit`, `commit--amend` and an init followed by a worktree commit, which is refused as the *Method* states. Prose holding `git commit` in a heredoc reads as a commit. Quote pairs 8, 10, 12, 14: 0.00, 0.00, 0.01, 0.08 s |

No run of the round needed pytest, so the worktree's `.venv` was not copied into the clone. Nothing is left open in this round. Next come the orchestrator's runs on the real path, then its broad run, in the order `skills/implement/orchestration.md` *Orchestrator: the order inside a ticket* gives, and after them the inspector's spawn.
