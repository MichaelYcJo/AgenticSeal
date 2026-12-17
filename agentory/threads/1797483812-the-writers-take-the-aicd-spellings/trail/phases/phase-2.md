# Phase 2: 1797483812-the-writers-take-the-aicd-spellings

## What this phase found

The frame holds against the tree as phase 2 reads it, with the departures and fills below.

**Departure: the keep file grew by two lines, and one row was not rewritten as the spawn expected.** The row of `docs/running/what-a-script-gates.md` that names `IADD-Routing` states which trailers the check reads, `IADD-Routing` and `AICD-Routing`, so it is a reader statement, the kind `frame/design.md` G2 keeps and *Scope* item 16 asks to keep. Phase 1 had rewritten its other words, which moved it out of the lines `frame/keep-4.txt` held. Phase 2 left the sentence as it stands and wrote the line into `frame/keep-4.txt`, so phase 4's content search prints no `<` line for it. The row of `docs/method/iadd.md` naming the trailer key is written the same way: it names `AICD-Routing:` as the key a session writes and `IADD-Routing` as one the readers take, and its line is in the keep file under the old path, which phase 4 changes in both places when it moves the document (as phase 1's record states for the form's row). Nothing else of the phase's changes leaves a line with `iadd` in it.

**What the build wrote.** `chain_check.py#TRAILER` is `AICD-Routing`, and `KEYS` holds both keys as before. The texts that state what a session's commit carries name `AICD-Routing`: `skills/commit-pr-convention/SKILL.md` (the instruction and its example), `skills/implement/routing-question.md`, `skills/settle/SKILL.md` *A settle is not a work item*, `skills/implement/scripts/agentic.py` (three sentences naming what a local-mode session's commit carries), `docs/checks/the-fold.md`, `docs/checks/the-routing-check.md` (two sentences), `docs/layout/one-root-by-lifetime.md` and its `.ko.md` edition, `docs/method/iadd.md` (two places), `docs/releasing/branch-and-release.md` and `docs/releasing/release-checklist.md`. The texts that state what a reader takes already named both keys at step 1 and are untouched: `docs/checks/the-pull-request-check.md`, `docs/checks/the-routing-check.md` on the check's reading, `docs/running/the-review-and-parity-arms.md`, `docs/running/what-a-script-gates.md`, `skills/settle/SKILL.md` on the section it lists, `skills/settle/scripts/settle.py`, `skills/settle/scripts/no_item_commits.py` and the docstring of `chain_check.py`.

**Gap filled: what a local-mode session's commit "carries no" names.** Four sentences say a local-mode session's commit carries no routing trailer (`agentic.py` three times, `docs/layout/one-root-by-lifetime.md` and its `.ko.md` edition, `docs/checks/the-routing-check.md` on a session that never opened the orchestration). They state what a session writes, which H3 names `AICD-Routing`, and a commit written under an older release in local mode carries no trailer of either key. The build took `AICD-Routing` in each and left the sentences naming a commit made before the switch as they stood. The readers of the result are the proofer at the round and a person reading `agentic mode local`'s notice.

**Left to the build, the places outside the policy root.** The comments of `tests/behaviour/test_waiver_decided_at_start.py` that said `chain_check.py#TRAILER` is what the check "reads" now say it is what a session writes, since `KEYS` is what the check reads, and the docstring of `tests/text/test_the_direct_answer_owes_the_inspectors_record.py` names the key a session writes. The fixtures that build a commit in the old key, `tests/skills/test_chain_check.py`, `tests/skills/test_broad_gate.py`, `tests/skills/test_no_item_commits.py` and `tests/skills/test_settle.py`, keep `IADD-Routing` on purpose (S7). The reader is the proofer at the round.

**Cases written, and which of them are red against the old code.** `tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py` holds one case for each text that states what a commit carries (14 parameters, S6) and one for each text that states what a reader takes (8 parameters, S7). The 8 reader cases stay green at `4a14bf82` by design, since they pin a reading step 1 already held. The rehearsal case of `tests/skills/test_chain_check.py` that replaced the line `TRAILER = "IADD-Routing"` and asserted the move is now a case asserting the state: `TRAILER` is `AICD-Routing` and `KEYS` holds both keys. Six cases of that file built a message's key from `chain.TRAILER` over a fixture commit carrying `IADD-Routing`, and now pass the key the commit carries, as *Scope* item 4 asks. `tests/skills/test_agentic.py` pins the notice of `agentic mode local` in its new words (contract rule 14).

**Seen red.** Each command ran in this worktree at the phase's last commit and put the paths back from HEAD.

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/text/test_a_session_ends_its_commit_with_the_aicd_routing_trailer.py -q -p no:cacheprovider" skills/commit-pr-convention/SKILL.md skills/implement/routing-question.md skills/implement/scripts/agentic.py skills/settle/SKILL.md docs/checks/the-fold.md docs/checks/the-routing-check.md docs/layout docs/method docs/releasing
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 58c5a8ed; 0 of 9 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 3.5s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/skills/test_chain_check.py -q -p no:cacheprovider -k 'the_key_a_session_writes or Test_routing_trailers'" skills/code-review/scripts/chain_check.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 58c5a8ed; 0 of 1 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 9.7s)
```

```
bin/agentic red --from 4a14bf82 --tests "bin/test tests/skills/test_agentic.py -q -p no:cacheprovider -k 'local'" skills/implement/scripts/agentic.py
agentic red: red (exit 1 with the paths as 4a14bf82 holds them, exit 0 at HEAD 58c5a8ed; 0 of 1 paths did not stand at 4a14bf82, and 0 files of HEAD's were taken out; 4.8s)
```

**Mutation.** The unit this phase adds behaviour to is `chain_check.py#TRAILER`, and its seam is the writer to the reader: `TRAILER` against `KEYS`, and `TRAILER` against the texts that quote it. The first call broke `TRAILER` back to the old key, then dropped `AICD-Routing` from `KEYS`, then dropped `IADD-Routing` from it, under the cases of `Test_routing_trailers`. The second broke `TRAILER` under the two files that build a text's expected sentence from it, which fail on `test_the_routing_question_names_the_trailer_that_records_no_work_item`. No mutant survived.

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace 'TRAILER = "AICD-Routing"' 'TRAILER = "IADD-Routing"' --replace 'KEYS = ("IADD-Routing", "AICD-Routing")' 'KEYS = ("AICD-Routing",)' --replace 'KEYS = ("IADD-Routing", "AICD-Routing")' 'KEYS = ("IADD-Routing",)' --tests "bin/test tests/skills/test_chain_check.py -q -x -p no:cacheprovider -k Test_routing_trailers" --out <scratch>/mut-chain
agentic mutate: 3 mutants, 3 red, 0 SURVIVED, 0 with no verdict (14.0s)
```

```
bin/agentic mutate skills/code-review/scripts/chain_check.py --replace 'TRAILER = "AICD-Routing"' 'TRAILER = "IADD-Routing"' --tests "bin/test tests/text/test_settle_reads_before_it_removes.py tests/behaviour/test_waiver_decided_at_start.py -q -x -p no:cacheprovider" --out <scratch>/mut-chain3
red: the cases failed against the mutation (exit 2) (6.8s)
```

**The run on the real path is not taken.** The promise of S6 on the real path spawns a session, which the *Verified by* cell gives to the orchestrator, and `gaps.md` holds its row. What the phase ran in its place is the cases above, which read the convention and the other texts in the tree.

**The suites run.** At `58c5a8ed`, `bin/test` over the four files of the *Verified by* cell and over each test file `git grep -l -F -e <path> -- tests` lists for a file the phase changed, the documents among them (41 files): 2143 passed, 23 skipped. The two files the last test commit changed (`tests/behaviour/test_waiver_decided_at_start.py`, `tests/text/test_the_direct_answer_owes_the_inspectors_record.py`) ran again at `30259f1a`: 54 passed. The `Fast checks` command ran once over the tree and exited 0. The runs were on macOS only.
